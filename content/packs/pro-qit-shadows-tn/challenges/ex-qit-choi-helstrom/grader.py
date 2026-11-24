import math
import numpy as np


def _c_choi():
    gamma = 0.3
    k0 = np.array([[1.0, 0.0], [0.0, math.sqrt(1.0 - gamma)]], dtype=complex)
    k1 = np.array([[0.0, math.sqrt(gamma)], [0.0, 0.0]], dtype=complex)
    j_ad = ns["choi_matrix"]([k0, k1])
    valid_ad = ns["is_cptp"](j_ad, 2)
    # Transpose map Choi = 0.5 * SWAP -> not PSD (eigenvalue -0.5)
    swap = np.array([[1, 0, 0, 0], [0, 0, 1, 0], [0, 1, 0, 0], [0, 0, 0, 1]], dtype=complex)
    bad_t = ns["is_cptp"](0.5 * swap, 2)
    # Non-TP scaled map
    bad_tp = ns["is_cptp"](0.5 * j_ad, 2)
    return valid_ad and (not bad_t) and (not bad_tp), f"valid_ad={valid_ad}, bad_t={bad_t}"


def _c_helstrom():
    rho0 = np.array([[1.0, 0.0], [0.0, 0.0]], dtype=complex)
    ket_p = np.array([1.0, 1.0], dtype=complex) / math.sqrt(2.0)
    rho_p = np.outer(ket_p, ket_p.conj())
    td = ns["trace_distance"](rho0, rho_p)
    ps = ns["helstrom_success_prob"](rho0, rho_p, 0.5)
    expected_td = 1.0 / math.sqrt(2.0)
    expected_ps = 0.5 * (1.0 + expected_td)
    ok = abs(td - expected_td) < 1e-7 and abs(ps - expected_ps) < 1e-7
    return ok, f"td={td:.4f}, p_helstrom={ps:.4f}"


check("Matriz de Choi y validación CPTP vs transposición", "Choi matrix and CPTP validation vs transpose", _c_choi)
check("Distancia de traza y probabilidad de Helstrom", "Trace distance and Helstrom bound", _c_helstrom)
