import numpy as np


def reconstruct_1q_density(exp_x: float, exp_y: float, exp_z: float) -> np.ndarray:
    i2 = np.eye(2, dtype=complex)
    x = np.array([[0.0, 1.0], [1.0, 0.0]], dtype=complex)
    y = np.array([[0.0, -1j], [1j, 0.0]], dtype=complex)
    z = np.array([[1.0, 0.0], [0.0, -1.0]], dtype=complex)
    return 0.5 * (i2 + float(exp_x) * x + float(exp_y) * y + float(exp_z) * z)


def project_psd_density(rho: np.ndarray) -> np.ndarray:
    herm = 0.5 * (rho + rho.conj().T)
    evals, vecs = np.linalg.eigh(herm)
    clipped = np.maximum(evals, 0.0)
    total = float(np.sum(clipped))
    if total <= 0.0:
        return np.eye(rho.shape[0], dtype=complex) / rho.shape[0]
    clipped = clipped / total
    return vecs @ np.diag(clipped) @ vecs.conj().T


def pauli_transfer_matrix(kraus_ops: list[np.ndarray]) -> np.ndarray:
    paulis = [
        np.eye(2, dtype=complex),
        np.array([[0.0, 1.0], [1.0, 0.0]], dtype=complex),
        np.array([[0.0, -1j], [1j, 0.0]], dtype=complex),
        np.array([[1.0, 0.0], [0.0, -1.0]], dtype=complex),
    ]
    ptm = np.zeros((4, 4), dtype=float)
    for j, pj in enumerate(paulis):
        out = np.zeros((2, 2), dtype=complex)
        for k_op in kraus_ops:
            out += k_op @ pj @ k_op.conj().T
        for i, pi in enumerate(paulis):
            ptm[i, j] = float(np.real(np.trace(pi @ out)) / 2.0)
    return ptm
