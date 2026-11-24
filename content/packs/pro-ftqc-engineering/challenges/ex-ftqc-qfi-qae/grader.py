import math
import numpy as np


def _c_qfi():
    # Build 3-qubit collective generator H = 0.5 * (ZII + IZI + IIZ)
    z = np.diag([1.0, -1.0]).astype(complex)
    i2 = np.eye(2, dtype=complex)
    h = 0.5 * (
        np.kron(np.kron(z, i2), i2)
        + np.kron(np.kron(i2, z), i2)
        + np.kron(np.kron(i2, i2), z)
    )
    prod = np.ones(8, dtype=complex) / math.sqrt(8.0)
    ghz = np.zeros(8, dtype=complex)
    ghz[0] = 1.0 / math.sqrt(2.0)
    ghz[-1] = 1.0 / math.sqrt(2.0)
    f_prod = ns["pure_state_qfi"](prod, h)
    f_ghz = ns["pure_state_qfi"](ghz, h)
    sql, heis = ns["ghz_vs_sql_qfi"](3)
    ok = abs(f_prod - 3.0) < 1e-7 and abs(f_ghz - 9.0) < 1e-7 and (sql, heis) == (3.0, 9.0)
    return ok, f"f_prod={f_prod:.2f}, f_ghz={f_ghz:.2f}"


def _c_qae_and_call():
    p_k2 = ns["grover_qae_prob"](0.15, 2)  # sin^2(0.75)
    expected_p = math.sin(0.75) ** 2
    prices = np.array([90.0, 100.0, 110.0, 120.0])
    probs = np.array([0.25, 0.25, 0.25, 0.25])
    pay = ns["expected_call_payoff"](prices, probs, 100.0)  # 0.25*(10+20) = 7.5
    ok = abs(p_k2 - expected_p) < 1e-8 and abs(pay - 7.5) < 1e-8
    return ok, f"p_k2={p_k2:.4f}, call_payoff={pay:.2f}"


check("QFI en estados producto (N) vs GHZ (N²)", "QFI on product (N) vs GHZ (N^2) probes", _c_qfi)
check("Amplificación QAE y payoff de opción Call", "QAE amplification probability and European Call payoff", _c_qae_and_call)
