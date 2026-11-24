import numpy as np


def von_neumann_entropy(rho: np.ndarray) -> float:
    # TODO: return S(rho) in bits (log2)
    return 0.0


def mutual_information_2q(rho_ab: np.ndarray) -> float:
    # TODO: return I(A:B) = S(A) + S(B) - S(AB)
    return 0.0


def holevo_chi(probs: list[float], rhos: list[np.ndarray]) -> float:
    # TODO: return Holevo quantity S(sum p_x rho_x) - sum p_x S(rho_x)
    return 0.0
