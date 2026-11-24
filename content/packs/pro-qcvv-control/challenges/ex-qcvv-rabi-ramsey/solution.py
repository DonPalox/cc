import math
import numpy as np


def rabi_p1(omega: float, delta: float, t: float) -> float:
    omega_eff = math.hypot(omega, delta)
    if omega_eff == 0.0:
        return 0.0
    amp = (omega / omega_eff) ** 2
    return float(amp * (math.sin(0.5 * omega_eff * t) ** 2))


def ramsey_p0(delta: float, t: float, t2_star: float) -> float:
    return float(0.5 * (1.0 + math.exp(-t / t2_star) * math.cos(delta * t)))


def drag_quadrature(
    omega_i: np.ndarray, dt: float, alpha: float, lam: float = 0.5
) -> np.ndarray:
    arr = np.asarray(omega_i, dtype=float)
    return -(lam / alpha) * np.gradient(arr, dt)
