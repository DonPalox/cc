import math
import numpy as np


def _c_rabi():
    fn = ns["rabi_p1"]
    p_res = fn(2.0, 0.0, math.pi / 2.0)
    p_det = fn(2.0, 2.0, math.pi / (2.0 * math.sqrt(2.0)))
    p_zero = fn(0.0, 0.0, 1.0)
    ok = (
        abs(p_res - 1.0) < 1e-7
        and abs(p_det - 0.5) < 1e-7
        and abs(p_zero) < 1e-9
    )
    return ok, f"p_res={p_res:.4f}, p_det={p_det:.4f}"


def _c_ramsey():
    fn = ns["ramsey_p0"]
    v0 = fn(1.5, 0.0, 10.0)
    vt = fn(math.pi, 1.0, 2.0)
    expected_vt = 0.5 * (1.0 - math.exp(-0.5))
    ok = abs(v0 - 1.0) < 1e-8 and abs(vt - expected_vt) < 1e-7
    return ok, f"v0={v0:.4f}, vt={vt:.4f}"


def _c_drag():
    fn = ns["drag_quadrature"]
    dt = 0.1
    t = np.linspace(0.0, 2.0, 21)
    omega_i = t ** 2
    oq = np.asarray(fn(omega_i, dt, alpha=-2.0, lam=0.5), dtype=float)
    expected = 0.25 * (2.0 * t)
    ok = oq.shape == t.shape and bool(np.allclose(oq[2:-2], expected[2:-2], atol=1e-4))
    return ok, f"max_err={float(np.max(np.abs(oq[2:-2] - expected[2:-2]))):.2e}"


check("Probabilidad de Rabi resonante y desintonizada", "On/off-resonance Rabi probability", _c_rabi)
check("Franjas de Ramsey con decaimiento T2*", "Ramsey fringes with T2* decay", _c_ramsey)
check("Envolvente en cuadratura DRAG", "DRAG quadrature derivative envelope", _c_drag)
