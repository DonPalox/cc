import numpy as np


def reconstruct_1q_density(exp_x: float, exp_y: float, exp_z: float) -> np.ndarray:
    # TODO: linear Pauli tomography
    return np.zeros((2, 2), dtype=complex)


def project_psd_density(rho: np.ndarray) -> np.ndarray:
    # TODO: project onto positive semidefinite unit-trace matrices
    return np.zeros((2, 2), dtype=complex)


def pauli_transfer_matrix(kraus_ops: list[np.ndarray]) -> np.ndarray:
    # TODO: compute 4x4 real PTM R_ij = 0.5 * Tr(P_i E(P_j))
    return np.zeros((4, 4), dtype=float)
