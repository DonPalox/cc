import math
import numpy as np


def _c_env():
    env = ns["gaussian_pi_envelope"](120, 8.0, 1.8)
    dt = 8.0 / 120.0
    area = float(np.sum(env) * dt)
    ok = env.shape == (120,) and abs(float(env[0])) < 1e-8 and abs(area - math.pi) < 1e-6
    return ok, f"area={area:.6f}"


def _c_sim_and_opt():
    alpha = -2.0 * math.pi * 0.28
    env = ns["gaussian_pi_envelope"](120, 8.0, 1.8)
    dt = 8.0 / 120.0
    no_drag = ns["simulate_transmon_3lvl"](env, dt, alpha, 0.0)
    best_lam, best_p1, best_p2 = ns["optimize_drag_lambda"](
        120, 8.0, 1.8, alpha, [0.0, 0.25, 0.5, 0.75, 1.0]
    )
    ok = (
        best_p1 > no_drag["p1"]
        and best_p1 > 0.999
        and best_p2 < no_drag["p2"]
        and 0.3 <= best_lam <= 0.8
    )
    return ok, f"lam0_p1={no_drag['p1']:.5f}, best=({best_lam}, p1={best_p1:.6f}, leak={best_p2:.2e})"


check("Envolvente gaussiana de área π y borde cero", "Zero-edged Gaussian pi-pulse area", _c_env)
check("Supresión DRAG frente a pulso gaussiano puro", "DRAG leakage and phase suppression vs Gaussian", _c_sim_and_opt)
