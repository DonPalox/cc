from qiskit import QuantumCircuit, qasm3


def build_adaptive_parity_circuit() -> QuantumCircuit:
    qc = QuantumCircuit(2, 2)
    qc.h(0)
    qc.measure(0, 0)
    with qc.if_test((0, 1)):
        qc.x(1)
        qc.reset(0)
    qc.measure([0, 1], [0, 1])
    return qc


def classify_qir_profile(qc: QuantumCircuit) -> dict[str, object]:
    seen_measure = False
    is_adaptive = False
    for inst in qc.data:
        name = inst.operation.name
        if name in {"if_else", "reset", "while_loop", "for_loop"}:
            is_adaptive = True
            break
        if name == "measure":
            seen_measure = True
        elif seen_measure and name != "barrier":
            is_adaptive = True
            break

    ops = qc.count_ops()
    t_count = int(ops.get("t", 0)) + int(ops.get("tdg", 0))
    return {
        "profile": "adaptive" if is_adaptive else "base",
        "has_midcircuit_control": is_adaptive,
        "t_count": t_count,
        "openqasm3": qasm3.dumps(qc),
    }
