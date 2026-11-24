import math
import numpy as np


def _c_rx():
    X = np.array([[0, 1], [1, 0]], dtype=complex)
    Y = np.array([[0, -1j], [1j, 0]], dtype=complex)
    u_target = -1j * X  # Rx(pi)
    u_act = ns["piecewise_unitary"]([math.pi / 4.0] * 4, [0.0] * 4, 1.0)
    fid = ns["unitary_process_fidelity"](u_target, u_act)
    # Also test non-commuting X then Y sequence order
    u_xy = ns["piecewise_unitary"]([math.pi, 0.0], [0.0, math.pi], 1.0)
    u_expected_xy = (-1j * Y) @ (-1j * X)
    fid_xy = ns["unitary_process_fidelity"](u_expected_xy, u_xy)
    return fid > 0.999999 and fid_xy > 0.999999, f"fid_rx={fid:.6f}, fid_xy={fid_xy:.6f}"


def _c_phase_and_ortho():
    fid_fn = ns["unitary_process_fidelity"]
    I2 = np.eye(2, dtype=complex)
    X = np.array([[0, 1], [1, 0]], dtype=complex)
    f_phase = fid_fn(I2, 1j * I2)
    f_ortho = fid_fn(I2, X)
    return abs(f_phase - 1.0) < 1e-8 and abs(f_ortho) < 1e-8, f"f_phase={f_phase:.4f}, f_ortho={f_ortho:.4f}"


check("Propagador ordenado en tiempo para Rx y secuencia X->Y", "Time-ordered GRAPE propagator for Rx and X->Y", _c_rx)
check("Invariancia a fase global y ortogonalidad I vs X", "Global phase invariance and I vs X orthogonality", _c_phase_and_ortho)
