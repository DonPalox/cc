from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator


def _c_adaptive():
    qc = ns["build_adaptive_parity_circuit"]()
    sim = AerSimulator()
    counts = sim.run(transpile(qc, sim), shots=400, seed_simulator=42).result().get_counts()
    # q1 q0 bitstring: q0 was reset to 0 whenever it measured 1, so only '00' and '10' can occur!
    valid_keys = set(counts.keys()).issubset({"00", "10"}) and len(counts) == 2
    info = ns["classify_qir_profile"](qc)
    ok = (
        valid_keys
        and info["profile"] == "adaptive"
        and info["has_midcircuit_control"] is True
        and "if (" in info["openqasm3"]
    )
    return ok, f"counts={counts}, profile={info['profile']}"


def _c_base():
    qc_base = QuantumCircuit(2, 2)
    qc_base.h(0)
    qc_base.t(0)
    qc_base.tdg(1)
    qc_base.cx(0, 1)
    qc_base.measure([0, 1], [0, 1])
    info = ns["classify_qir_profile"](qc_base)
    ok = (
        info["profile"] == "base"
        and info["has_midcircuit_control"] is False
        and info["t_count"] == 2
        and "OPENQASM 3" in info["openqasm3"]
    )
    return ok, f"base_info={{profile:{info['profile']}, t_count:{info['t_count']}}}"


check("Ejecución Aer de circuito dinámico if_test + reset", "Aer execution of dynamic if_test + reset circuit", _c_adaptive)
check("Clasificación de perfil QIR Base vs Adaptive y T-count", "QIR Base vs Adaptive profile classification and T-count", _c_base)
