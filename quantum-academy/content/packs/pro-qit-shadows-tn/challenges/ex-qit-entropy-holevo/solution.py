import numpy as np


def von_neumann_entropy(rho: np.ndarray) -> float:
    herm = 0.5 * (rho + rho.conj().T)
    evals = np.linalg.eigvalsh(herm)
    evals = evals[evals > 1e-12]
    if len(evals) == 0:
        return 0.0
    return float(-np.sum(evals * np.log2(evals)))


def mutual_information_2q(rho_ab: np.ndarray) -> float:
    r4 = np.asarray(rho_ab, dtype=complex).reshape(2, 2, 2, 2)
    rho_a = np.einsum("abcb->ac", r4)
    rho_b = np.einsum("abac->bc", r4)
    return von_neumann_entropy(rho_a) + von_neumann_entropy(rho_b) - von_neumann_entropy(rho_ab)


def holevo_chi(probs: list[float], rhos: list[np.ndarray]) -> float:
    rho_avg = np.zeros_like(rhos[0], dtype=complex)
    cond_sum = 0.0
    for p, rho in zip(probs, rhos):
        pf = float(p)
        rho_avg = rho_avg + pf * rho
        cond_sum += pf * von_neumann_entropy(rho)
    return von_neumann_entropy(rho_avg) - cond_sum
