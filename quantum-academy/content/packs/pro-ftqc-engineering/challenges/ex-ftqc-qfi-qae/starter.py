import math
import numpy as np


def pure_state_qfi(psi: np.ndarray, generator_h: np.ndarray) -> float:
    # TODO: return 4 * (<H^2> - <H>^2)
    return 0.0


def ghz_vs_sql_qfi(n: int) -> tuple[float, float]:
    # TODO: return (SQL_QFI, Heisenberg_QFI) = (float(n), float(n^2))
    return (0.0, 0.0)


def grover_qae_prob(theta_a: float, k_iters: int) -> float:
    # TODO: return sin^2((2*k_iters + 1) * theta_a)
    return 0.0


def expected_call_payoff(
    prices: np.ndarray, probs: np.ndarray, strike: float
) -> float:
    # TODO: return sum(probs * max(prices - strike, 0))
    return 0.0
