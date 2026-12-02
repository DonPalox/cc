import math
import numpy as np


def _c_group():
    g = ns["clifford_1q_group"]()
    is_unitary = all(np.allclose(u @ u.conj().T, np.eye(2), atol=1e-6) for u in g)
    return len(g) == 24 and is_unitary, f"group_size={len(g)}"


def _c_rb_sim():
    lengths = [2, 10, 30, 50]
    p_true = 0.98
    surv = ns["simulate_rb_curve"](lengths, p_true, trials=15, seed=7)
    slope, _ = np.polyfit(lengths, np.log(np.clip(np.array(surv) - 0.5, 1e-8, 1.0)), 1)
    p_fit = math.exp(float(slope))
    return len(surv) == 4 and abs(p_fit - p_true) < 1e-4, f"p_fit={p_fit:.6f}"


def _c_xeb():
    rng = np.random.default_rng(11)
    # Generate Porter-Thomas-like exponential weights on 2^6 = 64 states
    pt = rng.exponential(scale=1.0, size=64)
    pt /= np.sum(pt)
    idx_ideal = rng.choice(64, size=4000, p=pt).tolist()
    idx_unif = rng.integers(0, 64, size=4000).tolist()
    f_ideal = ns["linear_xeb_fidelity"](pt, idx_ideal)
    f_unif = ns["linear_xeb_fidelity"](pt, idx_unif)
    return f_ideal > 0.75 and abs(f_unif) < 0.15, f"f_ideal={f_ideal:.3f}, f_unif={f_unif:.3f}"


check("Grupo completo de 24 Cliffords de 1 qubit", "Complete 24-element 1Q Clifford group", _c_group)
check("Curva de supervivencia RB y recuperación de p", "RB survival curve recovering p_true", _c_rb_sim)
check("Linear XEB distinguiendo Porter-Thomas de ruido", "Linear XEB separating Porter-Thomas from uniform noise", _c_xeb)
