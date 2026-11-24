import math
import numpy as np


def _c_qae_pricing():
    prices = np.linspace(80.0, 120.0, 8)
    probs = np.array([0.05, 0.10, 0.16, 0.22, 0.20, 0.14, 0.08, 0.05])
    probs /= probs.sum()
    strike = 100.0
    exact_call = float(np.sum(probs * np.maximum(prices - strike, 0.0)))

    sv_a, max_pay = ns["build_call_oracle_state"](prices, probs, strike)
    psi1 = ns["apply_grover_q_power"](sv_a, 1)
    p1_k1 = float(np.sum(np.abs(psi1[8:]) ** 2))
    # a_true = 0.19571 -> theta_a = 0.4581 -> 3*theta_a = 1.374 <= pi/2 = 1.5708!
    est_k0 = ns["extract_expected_call_qae"](sv_a, 0, max_pay)
    est_k1 = ns["extract_expected_call_qae"](sv_a, 1, max_pay)
    ok = (
        p1_k1 > 0.90
        and abs(est_k0 - exact_call) < 1e-4
        and abs(est_k1 - exact_call) < 1e-4
    )
    return ok, f"exact=${exact_call:.4f}, k=1 P(1)={p1_k1:.4f}, est_k1=${est_k1:.4f}"


def _c_qfi_suite():
    res = ns["metrology_qfi_comparison"](4)
    ok = (
        abs(res["sql_qfi"] - 4.0) < 1e-7
        and abs(res["ghz_qfi"] - 16.0) < 1e-7
        and abs(res["heisenberg_ratio"] - 4.0) < 1e-7
    )
    return ok, f"QFI(4): {res}"


check("Codificación QAE, amplificación Q^1 y valoración Call", "QAE amplitude encoding, Q^1 amplification, and Call pricing", _c_qae_pricing)
check("Comparativa SQL vs Heisenberg QFI en 4 sondas", "4-probe SQL vs Heisenberg QFI comparison", _c_qfi_suite)
