from qiskit import QuantumCircuit


def _maj(qc: QuantumCircuit, c: int, b: int, a: int) -> None:
    qc.cx(a, b)
    qc.cx(a, c)
    qc.ccx(c, b, a)


def _uma(qc: QuantumCircuit, c: int, b: int, a: int) -> None:
    qc.ccx(c, b, a)
    qc.cx(a, c)
    qc.cx(c, b)


def build_2bit_adder_circuit() -> QuantumCircuit:
    qc = QuantumCircuit(6)
    # Layout: q0=a0, q1=a1, q2=b0, q3=b1, q4=cout, q5=anc(cin=0)
    _maj(qc, 5, 2, 0)
    _maj(qc, 0, 3, 1)
    qc.cx(1, 4)
    _uma(qc, 0, 3, 1)
    _uma(qc, 5, 2, 0)
    return qc
