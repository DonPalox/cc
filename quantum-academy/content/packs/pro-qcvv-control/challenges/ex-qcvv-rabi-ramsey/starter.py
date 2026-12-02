import math
import numpy as np


def rabi_p1(omega: float, delta: float, t: float) -> float:
    # TODO: return RWA Rabi excitation probability P(|1>)
    return 0.0


def ramsey_p0(delta: float, t: float, t2_star: float) -> float:
    # TODO: return Ramsey probability P(|0>)
    return 0.0


def drag_quadrature(
    omega_i: np.ndarray, dt: float, alpha: float, lam: float = 0.5
) -> np.ndarray:
    # TODO: return -(lam / alpha) * d(omega_i)/dt
    return np.zeros_like(omega_i, dtype=float)
