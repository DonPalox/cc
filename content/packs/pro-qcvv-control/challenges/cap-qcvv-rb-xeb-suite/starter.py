import math
import numpy as np


def clifford_1q_group() -> list[np.ndarray]:
    # TODO: generate the 24 single-qubit Clifford unitaries modulo global phase
    return [np.eye(2, dtype=complex)]


def simulate_rb_curve(
    lengths: list[int], p_true: float, trials: int = 20, seed: int = 42
) -> list[float]:
    # TODO: simulate RB survival probability for each sequence length m
    return [0.0 for _ in lengths]


def linear_xeb_fidelity(
    ideal_probs: np.ndarray, sampled_indices: list[int]
) -> float:
    # TODO: return 2^n * mean(ideal_probs[sampled_indices]) - 1.0
    return 0.0
