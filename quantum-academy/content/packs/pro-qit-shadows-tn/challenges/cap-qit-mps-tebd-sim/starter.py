import math
import numpy as np


def apply_2q_gate_mps(
    mps: list[np.ndarray], site: int, gate_4x4: np.ndarray, max_bond: int
) -> list[np.ndarray]:
    # TODO: contract mps[site], mps[site+1], apply gate_4x4, SVD truncate to max_bond
    return [t.copy() for t in mps]


def tebd_ising_evolve(
    n_qubits: int,
    j_coupling: float,
    hx_field: float,
    dt: float,
    steps: int,
    max_bond: int,
) -> list[np.ndarray]:
    # TODO: initialize |0...0> MPS and evolve with 1st-order Trotter steps
    return []


def mps_zz_expectation(mps: list[np.ndarray], site: int) -> float:
    # TODO: return <Z_site Z_{site+1}>
    return 0.0
