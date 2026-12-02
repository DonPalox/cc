import math
import numpy as np
from qiskit import QuantumCircuit
from qiskit.quantum_info import SparsePauliOp, Statevector


def build_call_oracle_state(
    prices: np.ndarray, probs: np.ndarray, strike: float
) -> tuple[np.ndarray, float]:
    p_arr = np.asarray(probs, dtype=float)
    p_arr = p_arr / np.sum(p_arr)
    payoffs = np.maximum(np.asarray(prices, dtype=float) - float(strike), 0.0)
    max_pay = float(np.max(payoffs))
    f_norm = payoffs / max_pay if max_pay > 0.0 else payoffs

    vec = np.zeros(16, dtype=complex)
    for i in range(8):
        vec[i] = math.sqrt(float(p_arr[i]) * (1.0 - float(f_norm[i])))
        vec[8 + i] = math.sqrt(float(p_arr[i]) * float(f_norm[i]))

    qc = QuantumCircuit(4)
    qc.prepare_state(vec, [0, 1, 2, 3])
    sv = Statevector.from_instruction(qc).data
    return sv, max_pay


def apply_grover_q_power(state_a: np.ndarray, k_iters: int) -> np.ndarray:
    psi = np.asarray(state_a, dtype=complex).copy()
    ref = np.asarray(state_a, dtype=complex)
    for _ in range(k_iters):
        s = psi.copy()
        s[8:] *= -1.0
        psi = 2.0 * np.vdot(ref, s) * ref - s
    return psi


def extract_expected_call_qae(
    state_a: np.ndarray, k_iters: int, max_payoff: float
) -> float:
    psi_k = apply_grover_q_power(state_a, k_iters)
    p1 = float(np.sum(np.abs(psi_k[8:]) ** 2))
    theta_hat = math.asin(math.sqrt(min(1.0, max(0.0, p1)))) / float(2 * k_iters + 1)
    return float((math.sin(theta_hat) ** 2) * max_payoff)


def metrology_qfi_comparison(n_probes: int) -> dict[str, float]:
    qc_sql = QuantumCircuit(n_probes)
    for q in range(n_probes):
        qc_sql.h(q)
    psi_sql = Statevector.from_instruction(qc_sql).data

    qc_ghz = QuantumCircuit(n_probes)
    qc_ghz.h(0)
    for q in range(n_probes - 1):
        qc_ghz.cx(q, q + 1)
    psi_ghz = Statevector.from_instruction(qc_ghz).data

    h_op = SparsePauliOp.from_sparse_list(
        [("Z", [j], 0.5) for j in range(n_probes)], num_qubits=n_probes
    ).to_matrix()

    def _qfi(psi: np.ndarray) -> float:
        hp = h_op @ psi
        m1 = float(np.real(np.vdot(psi, hp)))
        m2 = float(np.real(np.vdot(hp, hp)))
        return float(4.0 * (m2 - m1 * m1))

    sql_qfi = _qfi(psi_sql)
    ghz_qfi = _qfi(psi_ghz)
    return {
        "sql_qfi": sql_qfi,
        "ghz_qfi": ghz_qfi,
        "heisenberg_ratio": ghz_qfi / sql_qfi,
    }
