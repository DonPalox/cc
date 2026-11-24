import numpy as np


def piecewise_unitary(
    controls_x: list[float], controls_y: list[float], dt: float
) -> np.ndarray:
    x_mat = np.array([[0.0, 1.0], [1.0, 0.0]], dtype=complex)
    y_mat = np.array([[0.0, -1j], [1j, 0.0]], dtype=complex)
    u_tot = np.eye(2, dtype=complex)
    for ux, uy in zip(controls_x, controls_y):
        ham = 0.5 * (float(ux) * x_mat + float(uy) * y_mat)
        evals, vecs = np.linalg.eigh(ham)
        u_step = vecs @ np.diag(np.exp(-1j * evals * dt)) @ vecs.conj().T
        u_tot = u_step @ u_tot
    return u_tot


def unitary_process_fidelity(u_target: np.ndarray, u_actual: np.ndarray) -> float:
    dim = int(u_target.shape[0])
    overlap = np.trace(u_target.conj().T @ u_actual)
    return float((abs(overlap) ** 2) / (dim ** 2))
