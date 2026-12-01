import math
import numpy as np
from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector

# 1. Exact QFI = 4 * Var(H) for separable |+>^N (SQL) vs |GHZ_N> (Heisenberg Limit)
for n in (4, 6):
    dim = 1 << n
    # H = 0.5 * sum_i Z_i evaluated diagonally on computational basis
    h_diag = np.zeros(dim, dtype=float)
    for idx in range(dim):
        z_sum = sum(1.0 if ((idx >> bit) & 1) == 0 else -1.0 for bit in range(n))
        h_diag[idx] = 0.5 * z_sum

    psi_sep = np.full(dim, 1.0 / math.sqrt(dim), dtype=complex)
    psi_ghz = np.zeros(dim, dtype=complex)
    psi_ghz[0] = 1.0 / math.sqrt(2.0)
    psi_ghz[-1] = 1.0 / math.sqrt(2.0)

    def pure_qfi(psi: np.ndarray) -> float:
        p = np.abs(psi) ** 2
        mean_h = float(np.sum(p * h_diag))
        mean_h2 = float(np.sum(p * (h_diag ** 2)))
        return 4.0 * (mean_h2 - mean_h ** 2)

    fq_sep = pure_qfi(psi_sep)
    fq_ghz = pure_qfi(psi_ghz)
    assert abs(fq_sep - float(n)) < 1e-11
    assert abs(fq_ghz - float(n * n)) < 1e-11

# Parallel Markovian dephasing decay ratio at gamma*t = 0.25, N=6
coherence_1 = math.exp(-0.25)
coherence_6 = math.exp(-6.0 * 0.25)
assert abs(coherence_6 / coherence_1 - math.exp(-5.0 * 0.25)) < 1e-12

# 2. Financial European Call option pricing via QAE on 3 price qubits + 1 payoff ancilla
prices = np.linspace(80.0, 120.0, 8)
probs = np.array([0.05, 0.10, 0.16, 0.22, 0.20, 0.14, 0.08, 0.05])
probs /= probs.sum()
payoffs = np.maximum(prices - 100.0, 0.0)
max_pay = float(np.max(payoffs))
f_norm = payoffs / max_pay

vec = np.zeros(16, dtype=complex)
for i in range(8):
    vec[i] = math.sqrt(probs[i] * (1.0 - f_norm[i]))
    vec[8 + i] = math.sqrt(probs[i] * f_norm[i])

qc = QuantumCircuit(4)
qc.prepare_state(vec, [0, 1, 2, 3])
sv0 = Statevector.from_instruction(qc).data
a_exact = float(np.sum(np.abs(sv0[8:]) ** 2))
theta_a = math.asin(math.sqrt(a_exact))
expected_call = a_exact * max_pay

# Iterate Grover operator Q = -A S0 A^dagger S_chi for k=0, 1, 2
sv = sv0.copy()
for k in range(3):
    pk = float(np.sum(np.abs(sv[8:]) ** 2))
    target = math.sin((2 * k + 1) * theta_a) ** 2
    assert abs(pk - target) < 1e-10, f"QAE mismatch at k={k}: {pk} vs {target}"
    # Apply S_chi (phase flip on anc=1 subspace, indices 8..15) then A S0 A^dagger = 2|sv0><sv0| - I
    s = sv.copy()
    s[8:] *= -1.0
    sv = 2.0 * np.vdot(sv0, s) * sv0 - s

print(f"Metrology N=6: F_Q(sep)={fq_sep:.1f} vs F_Q(GHZ)={fq_ghz:.1f} | Dephasing survival e^(-6*0.25)={coherence_6:.5f}")
print(f"Expected Call=${expected_call:.4f} | sin^2((2k+1)theta_a) at k=0,1,2 verified to < 1e-10 (k=0 -> {a_exact:.5f}, k=1 -> {math.sin(3*theta_a)**2:.5f})")
