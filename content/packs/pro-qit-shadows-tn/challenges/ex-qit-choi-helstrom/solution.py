import numpy as np


def choi_matrix(kraus_ops: list[np.ndarray]) -> np.ndarray:
    dim = int(kraus_ops[0].shape[0])
    choi = np.zeros((dim * dim, dim * dim), dtype=complex)
    for k_op in kraus_ops:
        vec = np.asarray(k_op, dtype=complex).reshape(-1, order="C")
        choi = choi + np.outer(vec, vec.conj())
    return choi / float(dim)


def is_cptp(choi: np.ndarray, dim: int, tol: float = 1e-7) -> bool:
    herm = 0.5 * (choi + choi.conj().T)
    if not np.allclose(choi, herm, atol=tol):
        return False
    evals = np.linalg.eigvalsh(herm)
    if float(np.min(evals)) < -tol:
        return False
    tr_out = np.einsum("ijik->jk", choi.reshape(dim, dim, dim, dim))
    return bool(np.allclose(tr_out, np.eye(dim, dtype=complex) / float(dim), atol=tol))


def trace_distance(rho: np.ndarray, sigma: np.ndarray) -> float:
    svals = np.linalg.svd(rho - sigma, compute_uv=False)
    return float(0.5 * np.sum(svals))


def helstrom_success_prob(
    rho0: np.ndarray, rho1: np.ndarray, p0: float = 0.5
) -> float:
    delta = float(p0) * rho0 - (1.0 - float(p0)) * rho1
    norm1 = float(np.sum(np.linalg.svd(delta, compute_uv=False)))
    return float(0.5 * (1.0 + norm1))
