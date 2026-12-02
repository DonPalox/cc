import numpy as np


def choi_matrix(kraus_ops: list[np.ndarray]) -> np.ndarray:
    # TODO: build normalized Choi matrix using row-major vec (|out, in>)
    dim = int(kraus_ops[0].shape[0])
    return np.zeros((dim * dim, dim * dim), dtype=complex)


def is_cptp(choi: np.ndarray, dim: int, tol: float = 1e-7) -> bool:
    # TODO: verify J >= 0 and Tr_out(J) == I_dim / dim
    return False


def trace_distance(rho: np.ndarray, sigma: np.ndarray) -> float:
    # TODO: return 0.5 * ||rho - sigma||_1
    return 0.0


def helstrom_success_prob(
    rho0: np.ndarray, rho1: np.ndarray, p0: float = 0.5
) -> float:
    # TODO: return 0.5 * (1 + ||p0*rho0 - (1-p0)*rho1||_1)
    return 0.0
