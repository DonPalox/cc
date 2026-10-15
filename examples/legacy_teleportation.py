"""Legacy Quantum Teleportation example using Qiskit 0.x syntax.

This script uses removed APIs:
  - execute()
  - Aer from qiskit
  - .cnot() instead of .cx()
  - .toffoli() instead of .ccx()
  - plot_histogram from qiskit.tools.visualization
"""

from qiskit import ClassicalRegister, QuantumCircuit, QuantumRegister, execute, Aer
from qiskit.tools.visualization import plot_histogram

# Create teleportation circuit
qr = QuantumRegister(3, name="q")
crz = ClassicalRegister(1, name="crz")
crx = ClassicalRegister(1, name="crx")
qc = QuantumCircuit(qr, crz, crx)

# Prepare state to teleport on qubit 0: |psi> = H|0>
qc.h(0)

# Entangled Bell pair between Alice (q1) and Bob (q2)
qc.h(1)
qc.cnot(1, 2)

# Alice's Bell measurement
qc.cnot(0, 1)
qc.h(0)
qc.measure(0, crz)
qc.measure(1, crx)

# Bob's conditional corrections
# In modern Qiskit, c_if on gates is replaced with if_test context managers
qc.x(2).c_if(crx, 1)
qc.z(2).c_if(crz, 1)

backend = Aer.get_backend("qasm_simulator")
job = execute(qc, backend, shots=1000, seed_simulator=42)
result = job.result()
counts = result.get_counts()
print("Teleportation simulation complete. Counts:", counts)
