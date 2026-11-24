import numpy as np


def statevector_to_mps(
    psi: np.ndarray, n_qubits: int, max_bond: int | None = None
) -> list[np.ndarray]:
    # TODO: sequential left-to-right SVD decomposition into rank-3 tensors
    return []


def mps_to_statevector(mps: list[np.ndarray]) -> np.ndarray:
    # TODO: contract MPS tensors back to 1D vector
    return np.array([], dtype=complex)


def middle_cut_entropy(psi: np.ndarray, n_qubits: int) -> float:
    # TODO: return bipartite von Neumann entropy in bits across n_qubits // 2
    return 0.0
