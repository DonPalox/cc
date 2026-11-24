import math
import numpy as np


def gaussian_pi_envelope(
    steps: int, total_ns: float, sigma_ns: float
) -> np.ndarray:
    dt = total_ns / float(steps)
    t = np.linspace(0.5 * dt, total_ns - 0.5 * dt, steps)
    env = np.exp(-0.5 * ((t - total_ns / 2.0) / sigma_ns) ** 2)
    env = env - env[0]
    area = float(np.sum(env) * dt)
    return env * (math.pi / area)


def simulate_transmon_3lvl(
    omega_i: np.ndarray, dt: float, alpha: float, lam: float
) -> dict[str, float]:
    oi_arr = np.asarray(omega_i, dtype=float)
    oq_arr = -(lam / alpha) * np.gradient(oi_arr, dt)
    s2 = math.sqrt(2.0)
    h0 = np.diag([0.0, 0.0, alpha]).astype(complex)
    hi = 0.5 * np.array([[0, 1, 0], [1, 0, s2], [0, s2, 0]], dtype=complex)
    hq = 0.5 * np.array([[0, -1j, 0], [1j, 0, -1j * s2], [0, 1j * s2, 0]], dtype=complex)

    psi = np.array([1.0, 0.0, 0.0], dtype=complex)
    for oi, oq in zip(oi_arr, oq_arr):
        ham = h0 + float(oi) * hi + float(oq) * hq
        evals, vecs = np.linalg.eigh(ham)
        psi = vecs @ (np.exp(-1j * evals * dt) * (vecs.conj().T @ psi))

    probs = np.abs(psi) ** 2
    return {"p0": float(probs[0]), "p1": float(probs[1]), "p2": float(probs[2])}


def optimize_drag_lambda(
    steps: int,
    total_ns: float,
    sigma_ns: float,
    alpha: float,
    lambdas: list[float],
) -> tuple[float, float, float]:
    dt = total_ns / float(steps)
    env = gaussian_pi_envelope(steps, total_ns, sigma_ns)
    best = (-1.0, -1.0, 1.0)
    for lam in lambdas:
        res = simulate_transmon_3lvl(env, dt, alpha, float(lam))
        if res["p1"] > best[1]:
            best = (float(lam), res["p1"], res["p2"])
    return best
