"""Realistic 2025-2026 QPU calibration profiles, CouplingMaps, and Aer NoiseModels.

This module has zero local-application imports and zero file I/O so its source
can also be safely injected as `quanta_hw` inside the AST-validated Python sandbox
and grading subprocesses.
"""

from __future__ import annotations

import copy
from typing import Any

QPU_PROFILES: dict[str, dict[str, Any]] = {
    "heron_heavy_hex_12q": {
        "name": "IBM Heron r2 Subgraph (12Q Heavy-Hex)",
        "modality": "superconducting",
        "num_qubits": 12,
        "basis_gates": ["rz", "sx", "x", "cz"],
        "coupling_map": [
            [0, 1], [1, 0],
            [1, 2], [2, 1],
            [2, 3], [3, 2],
            [3, 4], [4, 3],
            [4, 5], [5, 4],
            [5, 0], [0, 5],
            [2, 6], [6, 2],
            [6, 7], [7, 6],
            [7, 8], [8, 7],
            [8, 9], [9, 8],
            [9, 4], [4, 9],
            [7, 10], [10, 7],
            [9, 11], [11, 9],
        ],
        "t1_us": [210.0, 185.0, 235.0, 165.0, 245.0, 190.0, 155.0, 220.0, 175.0, 240.0, 145.0, 200.0],
        "t2_us": [150.0, 130.0, 175.0, 115.0, 188.0, 140.0, 105.0, 165.0, 120.0, 180.0, 98.0, 148.0],
        "gate_error_1q": [
            2.2e-4, 2.5e-4, 2.0e-4, 2.9e-4, 1.9e-4, 2.4e-4,
            3.1e-4, 2.1e-4, 2.7e-4, 2.0e-4, 3.3e-4, 2.3e-4,
        ],
        "cz_error": {
            "0-1": 1.6e-3,
            "1-2": 1.4e-3,
            "2-3": 2.1e-3,
            "3-4": 1.8e-3,
            "4-5": 1.5e-3,
            "0-5": 2.4e-3,
            "2-6": 2.8e-3,
            "6-7": 2.2e-3,
            "7-8": 1.9e-3,
            "8-9": 1.7e-3,
            "4-9": 1.3e-3,
            "7-10": 3.2e-3,
            "9-11": 2.6e-3,
        },
        "readout_error": [
            0.011, 0.013, 0.009, 0.017, 0.008, 0.014,
            0.019, 0.010, 0.015, 0.009, 0.022, 0.012,
        ],
        "dt_ns": 4.0,
        "gate_time_1q_ns": 32.0,
        "gate_time_2q_ns": 68.0,
    },
    "sycamore_grid_9q": {
        "name": "Willow/Sycamore 3x3 Planar Grid (9Q)",
        "modality": "superconducting",
        "num_qubits": 9,
        "basis_gates": ["rz", "sx", "x", "cz"],
        "coupling_map": [
            [0, 1], [1, 0], [1, 2], [2, 1],
            [3, 4], [4, 3], [4, 5], [5, 4],
            [6, 7], [7, 6], [7, 8], [8, 7],
            [0, 3], [3, 0], [3, 6], [6, 3],
            [1, 4], [4, 1], [4, 7], [7, 4],
            [2, 5], [5, 2], [5, 8], [8, 5],
        ],
        "t1_us": [68.0, 74.0, 62.0, 81.0, 88.0, 70.0, 65.0, 77.0, 69.0],
        "t2_us": [52.0, 58.0, 49.0, 64.0, 72.0, 55.0, 50.0, 61.0, 54.0],
        "gate_error_1q": [5.5e-4, 4.8e-4, 6.2e-4, 4.5e-4, 3.9e-4, 5.1e-4, 6.0e-4, 4.9e-4, 5.6e-4],
        "cz_error": {
            "0-1": 3.1e-3,
            "1-2": 3.6e-3,
            "3-4": 2.4e-3,
            "4-5": 2.7e-3,
            "6-7": 3.4e-3,
            "7-8": 3.0e-3,
            "0-3": 2.9e-3,
            "3-6": 3.5e-3,
            "1-4": 2.3e-3,
            "4-7": 2.6e-3,
            "2-5": 3.3e-3,
            "5-8": 3.2e-3,
        },
        "readout_error": [0.014, 0.012, 0.018, 0.011, 0.009, 0.015, 0.017, 0.013, 0.016],
        "dt_ns": 2.0,
        "gate_time_1q_ns": 25.0,
        "gate_time_2q_ns": 32.0,
    },
    "ion_qccd_8q": {
        "name": "QCCD Trapped-Ion All-to-All (8Q)",
        "modality": "trapped_ions",
        "num_qubits": 8,
        "basis_gates": ["rx", "ry", "rz", "rxx"],
        "coupling_map": [[i, j] for i in range(8) for j in range(8) if i != j],
        "t1_us": [10_000_000.0] * 8,
        "t2_us": [1_500_000.0] * 8,
        "gate_error_1q": [1.4e-4, 1.6e-4, 1.3e-4, 1.5e-4, 1.4e-4, 1.7e-4, 1.5e-4, 1.4e-4],
        "rxx_error": 1.5e-3,
        "readout_error": [0.0035, 0.0040, 0.0032, 0.0038, 0.0041, 0.0036, 0.0039, 0.0034],
        "dt_ns": 100.0,
        "gate_time_1q_ns": 10_000.0,
        "gate_time_2q_ns": 220_000.0,
    },
}


def list_qpu_profiles() -> list[str]:
    """Return available realistic QPU calibration profile names."""
    return list(QPU_PROFILES.keys())


def get_qpu_profile(name: str = "heron_heavy_hex_12q") -> dict[str, Any]:
    """Return a deep copy of the requested QPU calibration profile."""
    if name not in QPU_PROFILES:
        available = ", ".join(QPU_PROFILES.keys())
        raise KeyError(f"Unknown QPU profile '{name}'. Available: {available}")
    return copy.deepcopy(QPU_PROFILES[name])


def build_qpu_coupling_map(name: str = "heron_heavy_hex_12q") -> Any:
    """Construct a Qiskit CouplingMap for the specified QPU profile."""
    from qiskit.transpiler import CouplingMap

    prof = get_qpu_profile(name)
    return CouplingMap(prof["coupling_map"])


def build_qpu_noise_model(name: str = "heron_heavy_hex_12q") -> Any:
    """Construct a realistic heterogeneous Qiskit Aer NoiseModel for the QPU profile."""
    from qiskit_aer.noise import (
        NoiseModel,
        ReadoutError,
        depolarizing_error,
        thermal_relaxation_error,
    )

    prof = get_qpu_profile(name)
    n_qubits = int(prof["num_qubits"])
    basis_gates = list(prof["basis_gates"])
    t1_ns_list = [float(v) * 1000.0 for v in prof["t1_us"]]
    t2_ns_list = [
        min(float(t2) * 1000.0, 2.0 * float(t1) * 1000.0)
        for t1, t2 in zip(prof["t1_us"], prof["t2_us"], strict=True)
    ]
    g1_errors = [float(v) for v in prof["gate_error_1q"]]
    ro_errors = [float(v) for v in prof["readout_error"]]
    t_1q = float(prof["gate_time_1q_ns"])
    t_2q = float(prof["gate_time_2q_ns"])

    nm = NoiseModel(basis_gates=basis_gates)
    physical_1q_gates = [g for g in basis_gates if g in {"sx", "x", "rx", "ry"}]

    for q in range(n_qubits):
        t1 = t1_ns_list[q]
        t2 = t2_ns_list[q]
        therm_1q = thermal_relaxation_error(t1, t2, t_1q)
        dep_1q = depolarizing_error(g1_errors[q], 1)
        err_1q = therm_1q.compose(dep_1q)
        for gname in physical_1q_gates:
            nm.add_quantum_error(err_1q, [gname], [q])

        p_ro = ro_errors[q]
        nm.add_readout_error(
            ReadoutError([[1.0 - p_ro, p_ro], [p_ro, 1.0 - p_ro]]),
            [q],
        )

    edge_errors = prof.get("cz_error")
    uniform_2q = float(prof.get("rxx_error", 2.0e-3))
    gate_2q_names = [g for g in basis_gates if g in {"cz", "cx", "rxx", "ecr"}]

    for u, v in prof["coupling_map"]:
        if isinstance(edge_errors, dict):
            key_a = f"{min(u, v)}-{max(u, v)}"
            p2 = float(edge_errors.get(key_a, uniform_2q))
        else:
            p2 = uniform_2q
        therm_2q = thermal_relaxation_error(t1_ns_list[u], t2_ns_list[u], t_2q).tensor(
            thermal_relaxation_error(t1_ns_list[v], t2_ns_list[v], t_2q)
        )
        dep_2q = depolarizing_error(p2, 2)
        err_2q = therm_2q.compose(dep_2q)
        for g2 in gate_2q_names:
            nm.add_quantum_error(err_2q, [g2], [u, v])

    return nm
