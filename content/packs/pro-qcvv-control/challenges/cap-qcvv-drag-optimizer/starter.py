import math
import numpy as np


def gaussian_pi_envelope(
    steps: int, total_ns: float, sigma_ns: float
) -> np.ndarray:
    # TODO: build zero-edged Gaussian envelope with integral sum(env)*dt == pi
    return np.zeros(steps, dtype=float)


def simulate_transmon_3lvl(
    omega_i: np.ndarray, dt: float, alpha: float, lam: float
) -> dict[str, float]:
    # TODO: propagate 3-level transmon from |0> and return {'p0', 'p1', 'p2'}
    return {"p0": 1.0, "p1": 0.0, "p2": 0.0}


def optimize_drag_lambda(
    steps: int,
    total_ns: float,
    sigma_ns: float,
    alpha: float,
    lambdas: list[float],
) -> tuple[float, float, float]:
    # TODO: sweep lambdas and return (best_lam, best_p1, best_p2) maximizing p1
    return (0.0, 0.0, 0.0)
