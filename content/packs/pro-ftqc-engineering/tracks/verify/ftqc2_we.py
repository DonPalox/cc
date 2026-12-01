import math
import numpy as np
from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector

# 1. Verify clean 1-bit full adder over all 8 binary inputs (a, b, cin) -> (sum, cout)
# Qubit layout: q0=a, q1=b, q2=cin, q3=sum, q4=cout
for a in (0, 1):
    for b in (0, 1):
        for cin in (0, 1):
            qc = QuantumCircuit(5)
            if a:
                qc.x(0)
            if b:
                qc.x(1)
            if cin:
                qc.x(2)
            # Reversible sum = a ^ b ^ cin
            qc.cx(0, 3)
            qc.cx(1, 3)
            qc.cx(2, 3)
            # Clean majority carry: ((a^cin) & (b^cin)) ^ cin using clean ancilla q4
            qc.cx(2, 0)
            qc.cx(2, 1)
            qc.ccx(0, 1, 4)
            qc.cx(2, 0)
            qc.cx(2, 1)
            qc.cx(2, 4)
            sv = Statevector.from_instruction(qc)
            probs = sv.probabilities_dict()
            assert len(probs) == 1
            bitstring = list(probs.keys())[0]
            # Qiskit bitstring is q4 q3 q2 q1 q0
            cout_meas = int(bitstring[0])
            sum_meas = int(bitstring[1])
            expected_total = a + b + cin
            assert sum_meas == (expected_total & 1) and cout_meas == (expected_total >> 1)

# 2. Verify Gidney 0-T measurement-based uncomputation of temporary logical-AND
# Start in uniform superposition over (a, b) with target ancilla q2 = a & b
qc_and = QuantumCircuit(3)
qc_and.h(0)
qc_and.h(1)
qc_and.ccx(0, 1, 2)
qc_and.h(2)  # X-basis rotation on ancilla before Z readout
sv_full = Statevector.from_instruction(qc_and).data

# Project onto q2=0 (indices 0..3) and q2=1 (indices 4..7) in Qiskit endianness (q2 is MSB)
branch0 = math.sqrt(2.0) * sv_full[:4]
branch1_raw = math.sqrt(2.0) * sv_full[4:]
# Apply Clifford CZ(q0, q1) on 2-qubit substate |q1 q0> -> flips sign of |11> (index 3)
cz_fix = np.array([1.0, 1.0, 1.0, -1.0], dtype=complex)
branch1_fixed = cz_fix * branch1_raw
expected_plus2 = np.array([0.5, 0.5, 0.5, 0.5], dtype=complex)

err_m0 = float(np.linalg.norm(branch0 - expected_plus2))
err_m1_raw = float(np.linalg.norm(branch1_raw - expected_plus2))
err_m1_fixed = float(np.linalg.norm(branch1_fixed - expected_plus2))
assert err_m0 < 1e-12
assert err_m1_raw > 0.9
assert err_m1_fixed < 1e-12

# 3. Verify SelectSwap (QROAM) optimization for N=10000, b=16
n_entries = 10000
word_bits = 16
unary_toffoli = n_entries - 1
best_lam = 1
best_cost = unary_toffoli
for lam in range(1, 200):
    cost = math.ceil(n_entries / lam) - 1 + word_bits * (lam - 1)
    if cost < best_cost:
        best_cost = cost
        best_lam = lam

assert best_lam == 25, f"Expected optimal lambda=25, got {best_lam}"
assert unary_toffoli / best_cost > 12.0

print(f"Clean 1-bit full adder: all 8 truth-table states verified exact")
print(f"Gidney 0-T uncompute errors: m=0 -> {err_m0:.2e}, m=1 before CZ -> {err_m1_raw:.3f}, m=1 after CZ -> {err_m1_fixed:.2e}")
print(f"QROM unary Toffolis={unary_toffoli} vs QROAM (lambda={best_lam}) Toffolis={best_cost} ({unary_toffoli/best_cost:.2f}x reduction)")
