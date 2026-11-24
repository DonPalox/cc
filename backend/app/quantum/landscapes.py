"""Variational quantum landscape calculators (H2 VQE & K3 MaxCut QAOA) via Qiskit 2.x."""

from __future__ import annotations

import math
from functools import lru_cache
from typing import Any

import numpy as np
from pydantic import BaseModel, Field
from qiskit.quantum_info import SparsePauliOp

H2_TERMS: list[tuple[str, float]] = [
    ("II", -1.0523732),
    ("IZ", 0.3979374),
    ("ZI", -0.3979374),
    ("ZZ", -0.0112801),
    ("XX", 0.1809312),
]
H2_OP = SparsePauliOp.from_list(H2_TERMS)
H2_MAT = H2_OP.to_matrix()
_H2_H11 = float(np.real(H2_MAT[1, 1]))
_H2_H22 = float(np.real(H2_MAT[2, 2]))
_H2_H12 = float(np.real(H2_MAT[1, 2] + H2_MAT[2, 1]))
CHEMICAL_ACCURACY_HA = 0.0016

K3_EDGES: list[tuple[int, int]] = [(0, 1), (1, 2), (0, 2)]
K3_CUT_STATES = {"001", "010", "011", "100", "101", "110"}
_K3_BASIS_BITS = np.array([[(i >> 0) & 1, (i >> 1) & 1, (i >> 2) & 1] for i in range(8)])
_K3_Z_VALS = 1 - 2 * _K3_BASIS_BITS
_K3_COST_ZZ_SUM = sum(_K3_Z_VALS[:, u] * _K3_Z_VALS[:, v] for u, v in K3_EDGES)
_K3_CUT_MASK = np.array([format(i, "03b") in K3_CUT_STATES for i in range(8)])


class VqeStepRequest(BaseModel):
    """Input parameters for a single H2 VQE Parameter-Shift step."""

    theta: float = Field(ge=-6.5, le=6.5)
    lr: float = Field(default=0.6, gt=0.0, le=2.5)


class QaoaPointRequest(BaseModel):
    """Input (gamma, beta) angles for K3 MaxCut QAOA evaluation."""

    gamma: float = Field(ge=-6.5, le=6.5)
    beta: float = Field(ge=-6.5, le=6.5)


def _vqe_h2_energies_batch(thetas: np.ndarray) -> np.ndarray:
    """Vectorized expectation value <psi(theta)|H_H2|psi(theta)> for X(0)-RY(theta,1)-CX(1,0)."""
    half = 0.5 * thetas
    c = np.cos(half)
    s = np.sin(half)
    return _H2_H11 * (c * c) + _H2_H22 * (s * s) + _H2_H12 * (c * s)


def _vqe_h2_energy(theta: float) -> float:
    half = 0.5 * float(theta)
    c = math.cos(half)
    s = math.sin(half)
    return float(_H2_H11 * (c * c) + _H2_H22 * (s * s) + _H2_H12 * (c * s))


@lru_cache(maxsize=1)
def get_vqe_h2_landscape() -> dict[str, Any]:
    """Return exact H2 ground-state reference and 1D variational curve over [-pi, pi]."""
    exact_e0 = float(np.linalg.eigvalsh(H2_MAT)[0])
    hf_energy = _vqe_h2_energy(0.0)

    fine_thetas = np.linspace(-math.pi, math.pi, 2001)
    fine_energies = _vqe_h2_energies_batch(fine_thetas)
    opt_idx = int(np.argmin(fine_energies))
    optimal_theta = float(fine_thetas[opt_idx])

    grid_thetas = np.linspace(-math.pi, math.pi, 65)
    grid_energies = _vqe_h2_energies_batch(grid_thetas)
    points = [
        {"theta": round(float(t), 5), "energy": round(float(e), 6)}
        for t, e in zip(grid_thetas, grid_energies, strict=True)
    ]

    return {
        "points": points,
        "exact_e0": round(exact_e0, 6),
        "hf_energy": round(hf_energy, 6),
        "optimal_theta": round(optimal_theta, 5),
        "chemical_accuracy_ha": CHEMICAL_ACCURACY_HA,
        "hamiltonian_terms": [
            {"pauli": label, "coeff": coeff} for label, coeff in H2_TERMS
        ],
    }


def step_vqe_h2(req: VqeStepRequest) -> dict[str, Any]:
    """Compute Parameter-Shift gradient and take one gradient-descent step on H2 VQE."""
    ref = get_vqe_h2_landscape()
    exact_e0 = float(ref["exact_e0"])

    energy = _vqe_h2_energy(req.theta)
    grad = 0.5 * (
        _vqe_h2_energy(req.theta + math.pi / 2.0)
        - _vqe_h2_energy(req.theta - math.pi / 2.0)
    )
    next_theta = ((req.theta - req.lr * grad + math.pi) % (2.0 * math.pi)) - math.pi
    next_energy = _vqe_h2_energy(next_theta)
    diff_ha = abs(next_energy - exact_e0)

    return {
        "theta": round(float(req.theta), 5),
        "energy": round(energy, 6),
        "gradient": round(grad, 6),
        "next_theta": round(float(next_theta), 5),
        "next_energy": round(next_energy, 6),
        "error_mha": round(diff_ha * 1000.0, 4),
        "within_chemical_accuracy": bool(diff_ha <= CHEMICAL_ACCURACY_HA),
    }


def _eval_qaoa_k3(gamma: float, beta: float) -> tuple[float, dict[str, float]]:
    psi = np.exp(-0.5j * float(gamma) * _K3_COST_ZZ_SUM) / math.sqrt(8.0)
    c = math.cos(float(beta))
    s = -1j * math.sin(float(beta))
    rx = np.array([[c, s], [s, c]], dtype=complex)
    rx3 = np.kron(rx, np.kron(rx, rx))
    probs_arr = np.abs(rx3 @ psi) ** 2
    probs = {format(i, "03b"): float(probs_arr[i]) for i in range(8)}
    p_cut = float(np.sum(probs_arr[_K3_CUT_MASK]))
    return p_cut, probs


def _count_cut_edges(bitstring: str) -> int:
    # Qiskit bitstring convention: index 0 is q2, index 2 is q0 (we check all pairs cleanly by position).
    bits = [int(bitstring[2]), int(bitstring[1]), int(bitstring[0])]
    return sum(1 for u, v in K3_EDGES if bits[u] != bits[v])


@lru_cache(maxsize=1)
def get_qaoa_k3_landscape() -> dict[str, Any]:
    """Evaluate 2D p=1 QAOA MaxCut probability landscape on triangle graph K3."""
    gammas = [round(float(g), 5) for g in np.linspace(0.0, math.pi, 25)]
    betas = [round(float(b), 5) for b in np.linspace(0.0, math.pi / 2.0, 17)]

    # Precompute 8x25 phase matrix for all gammas
    g_arr = np.asarray(gammas, dtype=float)
    psi_gammas = np.exp(-0.5j * np.outer(_K3_COST_ZZ_SUM, g_arr)) / math.sqrt(8.0)

    grid: list[list[float]] = []
    best_prob = -1.0
    best_gamma = 0.0
    best_beta = 0.0

    for b in betas:
        c = math.cos(b)
        s = -1j * math.sin(b)
        rx = np.array([[c, s], [s, c]], dtype=complex)
        rx3 = np.kron(rx, np.kron(rx, rx))
        probs_mat = np.abs(rx3 @ psi_gammas) ** 2
        p_cuts = np.sum(probs_mat[_K3_CUT_MASK, :], axis=0)

        row: list[float] = []
        for g, p_cut_val in zip(gammas, p_cuts, strict=True):
            p_cut = float(p_cut_val)
            row.append(round(p_cut, 5))
            if p_cut > best_prob:
                best_prob = p_cut
                best_gamma = g
                best_beta = b
        grid.append(row)

    return {
        "gammas": gammas,
        "betas": betas,
        "grid": grid,
        "best_gamma": best_gamma,
        "best_beta": best_beta,
        "best_cut_prob": round(best_prob, 5),
        "uniform_cut_prob": 0.75,
    }


def evaluate_qaoa_k3_point(req: QaoaPointRequest) -> dict[str, Any]:
    """Return bitstring probability distribution and cut expectation at (gamma, beta)."""
    p_cut, probs = _eval_qaoa_k3(req.gamma, req.beta)
    entries = []
    expected_edges = 0.0
    for bs in sorted(probs.keys()):
        p = probs[bs]
        cut_edges = _count_cut_edges(bs)
        expected_edges += cut_edges * p
        entries.append(
            {
                "bitstring": bs,
                "prob": round(p, 5),
                "cut_edges": cut_edges,
                "is_max_cut": cut_edges == 2,
            }
        )

    return {
        "gamma": round(float(req.gamma), 5),
        "beta": round(float(req.beta), 5),
        "cut_probability": round(p_cut, 5),
        "expected_cut_edges": round(expected_edges, 5),
        "probabilities": entries,
    }
