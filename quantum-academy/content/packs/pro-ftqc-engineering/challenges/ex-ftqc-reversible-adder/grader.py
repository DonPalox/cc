from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector


def _c_adder_truth():
    adder = ns["build_2bit_adder_circuit"]()
    if not isinstance(adder, QuantumCircuit) or adder.num_qubits != 6:
        return False, "Must return a 6-qubit QuantumCircuit"
    for a in range(4):
        for b in range(4):
            prep = QuantumCircuit(6)
            if a & 1:
                prep.x(0)
            if (a >> 1) & 1:
                prep.x(1)
            if b & 1:
                prep.x(2)
            if (b >> 1) & 1:
                prep.x(3)
            prep.compose(adder, inplace=True)
            probs = Statevector.from_instruction(prep).probabilities_dict()
            # Qiskit string order: q5 q4 q3 q2 q1 q0
            top_bitstr = max(probs, key=probs.get)
            if probs[top_bitstr] < 0.9999:
                return False, f"Non-deterministic output for a={a}, b={b}"
            q5 = int(top_bitstr[0])
            q4 = int(top_bitstr[1])
            q3 = int(top_bitstr[2])
            q2 = int(top_bitstr[3])
            q1 = int(top_bitstr[4])
            q0 = int(top_bitstr[5])
            a_out = q0 + 2 * q1
            s_out = q2 + 2 * q3 + 4 * q4
            if q5 != 0 or a_out != a or s_out != (a + b):
                return False, f"a={a}, b={b} -> a_out={a_out}, s_out={s_out}, anc={q5}"
    return True, "All 16 additions exact and ancilla q5 uncomputed to |0>"


check("Tabla de verdad completa de 16 sumas y descomputación de ancilla", "All 16 additions exact with clean ancilla uncomputation", _c_adder_truth)
