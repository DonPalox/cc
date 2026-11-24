import math
import numpy as np


def pauli_shadow_1q(basis: str, outcome: int) -> np.ndarray:
    # TODO: return 3 |psi_b><psi_b| - I_2
    return np.eye(2, dtype=complex)


def shadow_pauli_expectation(
    snapshots: list[tuple[str, list[int]]], pauli_str: str
) -> float:
    # TODO: return average shadow estimate for pauli_str
    return 0.0


def median_of_means(samples: list[float], num_groups: int) -> float:
    # TODO: return median of chunk means across num_groups splits
    return 0.0
