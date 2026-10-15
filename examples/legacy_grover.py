"""Legacy 2-qubit Grover Search example.

Demonstrates:
  - execute()
  - Aer from qiskit
  - .cnot() and .toffoli()
  - .u1() phase gate
  - qiskit.tools.visualization.plot_histogram
"""

import math
from qiskit import ClassicalRegister, QuantumCircuit, QuantumRegister, execute, Aer
from qiskit.tools.visualization import plot_histogram

# Oracle for state |11>
qr = QuantumRegister(2, "q")
cr = ClassicalRegister(2, "c")
qc = QuantumCircuit(qr, cr)

# Step 1: Equal superposition
qc.h(0)
qc.h(1)

# Step 2: Oracle (|11> phase flip)
# In legacy code, cz could be expressed via h + cnot + h
qc.h(1)
qc.cnot(0, 1)
qc.h(1)

# Step 3: Diffuser (inversion about the average)
qc.h(0)
qc.h(1)
qc.x(0)
qc.x(1)

qc.h(1)
qc.cnot(0, 1)
qc.h(1)

qc.x(0)
qc.x(1)
qc.h(0)
qc.h(1)

# Measurement
qc.measure([0, 1], [0, 1])

# Simulation
backend = Aer.get_backend("qasm_simulator")
job = execute(qc, backend, shots=1000, seed_simulator=100)
counts = job.result().get_counts()
print("Grover search completed. Marked state |11> counts:", counts)
