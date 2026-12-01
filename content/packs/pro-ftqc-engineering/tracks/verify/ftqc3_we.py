from qiskit import QuantumCircuit, qasm3, transpile
from qiskit_aer import AerSimulator

# 1. Dynamic QIR Adaptive-style parity check + conditional feedforward + active reset
qc = QuantumCircuit(3, 2)
qc.h(0)
qc.cx(0, 1)       # Bell pair on data qubits q0, q1
qc.x(1)           # Inject single bit-flip error on q1
qc.cx(0, 2)       # Z0Z1 parity check onto ancilla q2
qc.cx(1, 2)
qc.measure(2, 0)
with qc.if_test((0, 1)):
    qc.x(1)       # Real-time feedforward correction
    qc.reset(2)   # Active ancilla reset before potential reuse
qc.cx(0, 1)       # Disentangle ideal |Phi+> -> |00> or |+0> check
qc.h(0)
qc.measure(0, 0)
qc.measure(1, 1)

qasm3_str = qasm3.dumps(qc)
assert "if (" in qasm3_str and "reset " in qasm3_str, "Missing OpenQASM 3 dynamic control flow"

sim = AerSimulator()
counts = sim.run(transpile(qc, sim), shots=1024, seed_simulator=42).result().get_counts()
# After correcting X error on q1 and reversing Bell encoder, c1c0 must strictly be "00"
assert list(counts.keys()) == ["00"] and counts["00"] == 1024, f"Unexpected counts: {counts}"

# 2. Terhal exponential decoder backlog model across L sequential non-Clifford layers
layers = 10
r_fast = 0.8   # t_decode < t_cycle: backlog cleared
r_slow = 1.5   # t_decode > t_cycle: geometric backlog explosion
t0 = 1.0
delay_fast = t0 * (r_fast ** layers)
delay_slow = t0 * (r_slow ** layers)
assert delay_fast < 0.2 and delay_slow > 50.0

print(f"OpenQASM 3 dynamic export: has_if={'if (' in qasm3_str}, has_reset={'reset ' in qasm3_str}")
print(f"Dynamic parity recovery counts (1024 shots): {counts}")
print(f"Terhal backlog factor at k={layers} T-layers: r={r_fast} -> {delay_fast:.4f}x vs r={r_slow} -> {delay_slow:.2f}x")
