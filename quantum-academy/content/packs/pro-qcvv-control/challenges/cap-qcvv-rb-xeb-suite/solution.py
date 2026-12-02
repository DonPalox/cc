import math
import numpy as np


def _canon(u: np.ndarray) -> np.ndarray:
    for val in u.flat:
        if abs(val) > 1e-7:
            return u * (abs(val) / val)
    return u


def clifford_1q_group() -> list[np.ndarray]:
    h_gate = np.array([[1.0, 1.0], [1.0, -1.0]], dtype=complex) / math.sqrt(2.0)
    s_gate = np.array([[1.0, 0.0], [0.0, 1j]], dtype=complex)
    group = [np.eye(2, dtype=complex)]
    queue = [group[0]]
    while queue:
        cur = queue.pop(0)
        for gen in (h_gate, s_gate):
            cand = _canon(gen @ cur)
            if not any(np.allclose(cand, existing, atol=1e-6) for existing in group):
                group.append(cand)
                queue.append(cand)
    return group


def simulate_rb_curve(
    lengths: list[int], p_true: float, trials: int = 20, seed: int = 42
) -> list[float]:
    cliffords = clifford_1q_group()
    rng = np.random.default_rng(seed)
    i2 = np.eye(2, dtype=complex)
    survivals: list[float] = []
    for m in lengths:
        vals = []
        for _ in range(trials):
            rho = np.array([[1.0, 0.0], [0.0, 0.0]], dtype=complex)
            u_tot = np.eye(2, dtype=complex)
            for idx in rng.integers(0, len(cliffords), size=m):
                u = cliffords[int(idx)]
                u_tot = u @ u_tot
                rho = p_true * (u @ rho @ u.conj().T) + (1.0 - p_true) * 0.5 * i2
            u_inv = u_tot.conj().T
            rho = p_true * (u_inv @ rho @ u_inv.conj().T) + (1.0 - p_true) * 0.5 * i2
            vals.append(float(np.real(rho[0, 0])))
        survivals.append(float(np.mean(vals)))
    return survivals


def linear_xeb_fidelity(
    ideal_probs: np.ndarray, sampled_indices: list[int]
) -> float:
    probs = np.asarray(ideal_probs, dtype=float)
    dim = len(probs)
    return float(dim * np.mean(probs[sampled_indices]) - 1.0)
