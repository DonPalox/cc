import math
import numpy as np

# Fit synthetic SPAM-contaminated 1Q RB and IRB decay curves: F(m) = A * p^m + 0.5
lengths = np.array([1, 5, 10, 20, 40, 80, 120], dtype=float)
A_spam = 0.44  # imperfect prep+readout reduces initial amplitude below 0.5
B_asym = 0.50
p_ref_true = 0.992
p_int_true = 0.986

surv_ref = A_spam * (p_ref_true ** lengths) + B_asym
surv_int = A_spam * (p_int_true ** lengths) + B_asym

slope_ref, int_ref = np.polyfit(lengths, np.log(surv_ref - B_asym), 1)
slope_int, _ = np.polyfit(lengths, np.log(surv_int - B_asym), 1)

p_ref_fit = math.exp(float(slope_ref))
p_int_fit = math.exp(float(slope_int))
r_epc = (1.0 - p_ref_fit) / 2.0
r_irb = (1.0 - (p_int_fit / p_ref_fit)) / 2.0

# 100-qubit Layer Fidelity -> EPLG
n_qubits = 100
lf = 0.42
eplg = 1.0 - (lf ** (1.0 / (n_qubits - 1)))

print(f"Fitted A={math.exp(float(int_ref)):.4f}, p_ref={p_ref_fit:.6f}, EPC={r_epc:.6f}")
print(f"Fitted p_int={p_int_fit:.6f}, IRB_gate_error={r_irb:.6f}")
print(f"100Q chain LF={lf:.2f} -> EPLG={eplg * 100.0:.4f}%")

assert abs(p_ref_fit - 0.992) < 1e-6
assert abs(r_epc - 0.004) < 1e-6
assert abs(r_irb - 0.00302419) < 1e-5
assert abs(eplg - 0.0087243) < 1e-5
