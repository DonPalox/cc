"""Real-hardware-grade Surface Code QEC simulation & MWPM decoding with Stim + PyMatching."""

from __future__ import annotations

import time
from typing import Any

import numpy as np
import pymatching
import stim
from pydantic import BaseModel, Field, field_validator


class StimThresholdRequest(BaseModel):
    distances: list[int] = Field(default=[3, 5, 7], min_length=1, max_length=4)
    noise_rates: list[float] = Field(
        default=[0.002, 0.004, 0.006, 0.008, 0.010, 0.012],
        min_length=2,
        max_length=8,
    )
    shots: int = Field(default=1500, ge=200, le=10000)
    rounds_factor: int = Field(default=1, ge=1, le=2)
    seed: int = Field(default=42, ge=0, le=2_147_483_647)

    @field_validator("distances")
    @classmethod
    def _validate_distances(cls, v: list[int]) -> list[int]:
        valid = {3, 5, 7, 9}
        for d in v:
            if d not in valid:
                raise ValueError(f"Distance {d} invalid; allowed odd distances: {sorted(valid)}")
        return sorted(set(v))

    @field_validator("noise_rates")
    @classmethod
    def _validate_noise_rates(cls, v: list[float]) -> list[float]:
        for p in v:
            if not (0.0005 <= p <= 0.05):
                raise ValueError(f"Noise rate {p} must be in [0.0005, 0.05]")
        return sorted(set(float(p) for p in v))


class StimSampleRequest(BaseModel):
    distance: int = 5
    rounds: int = Field(default=3, ge=1, le=7)
    noise_rate: float = Field(default=0.005, ge=0.0005, le=0.05)
    shots: int = Field(default=512, ge=1, le=5000)
    seed: int = Field(default=42, ge=0, le=2_147_483_647)

    @field_validator("distance")
    @classmethod
    def _validate_distance(cls, v: int) -> int:
        if v not in {3, 5, 7}:
            raise ValueError(f"Distance {v} must be one of 3, 5, 7")
        return v


def _build_rotated_memory_circuit(distance: int, rounds: int, p: float) -> stim.Circuit:
    return stim.Circuit.generated(
        "surface_code:rotated_memory_z",
        rounds=rounds,
        distance=distance,
        after_clifford_depolarization=p,
        after_reset_flip_probability=p,
        before_measure_flip_probability=p,
        before_round_data_depolarization=p,
    )


def run_stim_threshold_sweep(req: StimThresholdRequest) -> dict[str, Any]:
    """Run Stim + PyMatching circuit-level noise sweeps across code distances."""
    started = time.perf_counter()
    curves: list[dict[str, Any]] = []

    for d in req.distances:
        points: list[dict[str, Any]] = []
        rounds = d * req.rounds_factor
        for p_idx, p in enumerate(req.noise_rates):
            circuit = _build_rotated_memory_circuit(d, rounds, p)
            dem = circuit.detector_error_model(decompose_errors=True)
            matcher = pymatching.Matching.from_detector_error_model(dem)
            sampler = circuit.compile_detector_sampler(seed=req.seed + d * 100 + p_idx)
            dets, obs = sampler.sample(shots=req.shots, separate_observables=True)
            preds = matcher.decode_batch(dets)
            logical_errors = int(np.sum(np.any(preds != obs, axis=1)))
            rate = float(logical_errors / req.shots)
            points.append(
                {
                    "p": p,
                    "logical_errors": logical_errors,
                    "logical_error_rate": round(rate, 6),
                }
            )
        curves.append({"distance": d, "points": points})

    # Compute per-step (Delta d = 2) suppression factor Lambda = (P_L(d_low) / P_L(d_high)) ** (2 / (d_high - d_low))
    suppression_lambda: float | None = None
    if len(curves) >= 2:
        candidate_pairs = [(curves[0], curves[-1])]
        if len(curves) > 2:
            candidate_pairs.append((curves[0], curves[1]))
        for i in range(len(req.noise_rates)):
            for c_low, c_high in candidate_pairs:
                r_low = c_low["points"][i]["logical_error_rate"]
                r_high = c_high["points"][i]["logical_error_rate"]
                d_step = (c_high["distance"] - c_low["distance"]) / 2.0
                if r_high > 0 and r_low > 0 and d_step > 0:
                    suppression_lambda = round(float((r_low / r_high) ** (1.0 / d_step)), 3)
                    break
            if suppression_lambda is not None:
                break

    # Linearly interpolate threshold crossing between smallest two distances
    estimated_threshold: float | None = None
    if len(curves) >= 2:
        pts0 = curves[0]["points"]
        pts1 = curves[1]["points"]
        for i in range(len(req.noise_rates) - 1):
            diff0 = pts0[i]["logical_error_rate"] - pts1[i]["logical_error_rate"]
            diff1 = pts0[i + 1]["logical_error_rate"] - pts1[i + 1]["logical_error_rate"]
            # Below threshold d0 has higher error than d1 (diff > 0); above threshold diff < 0
            if (diff0 > 0 >= diff1) or (diff0 >= 0 > diff1):
                denom = diff0 - diff1
                if abs(denom) > 1e-12:
                    frac = diff0 / denom
                    p0, p1 = req.noise_rates[i], req.noise_rates[i + 1]
                    estimated_threshold = round(p0 + frac * (p1 - p0), 5)
                    break

    elapsed_ms = int((time.perf_counter() - started) * 1000)
    return {
        "distances": req.distances,
        "noise_rates": req.noise_rates,
        "shots": req.shots,
        "curves": curves,
        "suppression_lambda": suppression_lambda,
        "estimated_threshold": estimated_threshold,
        "execution_ms": elapsed_ms,
        "stim_version": stim.__version__,
        "pymatching_version": pymatching.__version__,
    }


def run_stim_decode_sample(req: StimSampleRequest) -> dict[str, Any]:
    """Sample detector events under circuit-level noise and decode with PyMatching MWPM."""
    started = time.perf_counter()
    circuit = _build_rotated_memory_circuit(req.distance, req.rounds, req.noise_rate)
    dem = circuit.detector_error_model(decompose_errors=True)
    matcher = pymatching.Matching.from_detector_error_model(dem)
    sampler = circuit.compile_detector_sampler(seed=req.seed)
    dets, obs = sampler.sample(shots=req.shots, separate_observables=True)
    preds = matcher.decode_batch(dets)

    mismatches = np.any(preds != obs, axis=1)
    logical_errors = int(np.sum(mismatches))
    logical_error_rate = float(logical_errors / req.shots)
    fired_counts = np.sum(dets, axis=1)
    avg_fired_detectors = float(np.mean(fired_counts))

    sample_traces: list[dict[str, Any]] = []
    limit = min(12, req.shots)
    for idx in range(limit):
        fired_indices = [int(k) for k in np.flatnonzero(dets[idx])[:24]]
        actual_flip = bool(obs[idx, 0]) if obs.shape[1] > 0 else False
        predicted_flip = bool(preds[idx, 0]) if preds.shape[1] > 0 else False
        sample_traces.append(
            {
                "shot_index": idx,
                "fired_detectors": fired_indices,
                "fired_count": int(fired_counts[idx]),
                "actual_flip": actual_flip,
                "predicted_flip": predicted_flip,
                "decoded_ok": bool(not mismatches[idx]),
            }
        )

    elapsed_ms = int((time.perf_counter() - started) * 1000)
    raw_lines = str(circuit).splitlines()
    coord_lines = [ln for ln in raw_lines if ln.startswith("QUBIT_COORDS")]
    op_lines = [ln for ln in raw_lines if not ln.startswith("QUBIT_COORDS")]
    preview_lines: list[str] = []
    if coord_lines:
        preview_lines.extend(coord_lines[:3])
        if len(coord_lines) > 3:
            preview_lines.append(f"# ... ({len(coord_lines)} QUBIT_COORDS total)")
    preview_lines.extend(op_lines[:32])

    return {
        "distance": req.distance,
        "rounds": req.rounds,
        "noise_rate": req.noise_rate,
        "shots": req.shots,
        "logical_errors": logical_errors,
        "logical_error_rate": round(logical_error_rate, 6),
        "avg_fired_detectors": round(avg_fired_detectors, 3),
        "num_qubits": int(circuit.num_qubits),
        "num_detectors": int(circuit.num_detectors),
        "num_observables": int(circuit.num_observables),
        "num_dem_errors": int(dem.num_errors),
        "execution_ms": elapsed_ms,
        "sample_traces": sample_traces,
        "stim_circuit_preview": "\n".join(preview_lines),
    }
