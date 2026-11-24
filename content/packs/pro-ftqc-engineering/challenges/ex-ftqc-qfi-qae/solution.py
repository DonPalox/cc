import math
import numpy as np


def pure_state_qfi(psi: np.ndarray, generator_h: np.ndarray) -> float:
    vec = np.asarray(psi, dtype=complex)
    h_vec = np.asarray(generator_h, dtype=complex) @ vec
    mean_h = float(np.real(np.vdot(vec, h_vec)))
    mean_h2 = float(np.real(np.vdot(h_vec, h_vec)))
    return float(4.0 * max(0.0, mean_h2 - (mean_h ** 2)))


def ghz_vs_sql_qfi(n: int) -> tuple[float, float]:
    return (float(n), float(n * n))


def grover_qae_prob(theta_a: float, k_iters: int) -> float:
    return float(math.sin((2 * k_iters + 1) * theta_a) ** 2)


def expected_call_payoff(
    prices: np.ndarray, probs: np.ndarray, strike: float
) -> float:
    p_arr = np.asarray(probs, dtype=float)
    s_arr = np.asarray(prices, dtype=float)
    return float(np.sum(p_arr * np.maximum(s_arr - float(strike), 0.0)))
