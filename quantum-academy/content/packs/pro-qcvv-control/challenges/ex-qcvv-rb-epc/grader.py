import math


def _c_fit():
    lengths = [1, 5, 10, 20, 40, 80]
    p_true = 0.988
    surv = [0.47 * (p_true ** m) + 0.50 for m in lengths]
    p_fit = ns["fit_rb_decay"](lengths, surv, 0.50)
    return abs(p_fit - p_true) < 1e-5, f"p_fit={p_fit:.6f}"


def _c_epc():
    r1 = ns["epc_from_p"](0.992, 2)
    r2 = ns["epc_from_p"](0.96, 4)
    ok = abs(r1 - 0.004) < 1e-8 and abs(r2 - 0.03) < 1e-8
    return ok, f"r1={r1:.5f}, r2={r2:.5f}"


def _c_irb():
    r_cz = ns["interleaved_gate_epc"](0.96, 0.9408, 4)  # 0.9408 / 0.96 = 0.98 -> 0.75 * 0.02 = 0.015
    return abs(r_cz - 0.015) < 1e-6, f"r_cz={r_cz:.5f}"


check("Ajuste exponencial de decaimiento RB", "Exponential RB decay fit", _c_fit)
check("Cálculo EPC en d=2 y d=4", "EPC calculation in d=2 and d=4", _c_epc)
check("Error de compuerta Interleaved RB", "Interleaved RB gate EPC", _c_irb)
