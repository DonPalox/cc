import math
import numpy as np
from qiskit import QuantumCircuit
from qiskit.quantum_info import SparsePauliOp, Statevector


def build_call_oracle_state(
    prices: np.ndarray, probs: np.ndarray, strike: float
) -> tuple[np.ndarray, float]:
    # TODO: prepare 4-qubit QAE state A|0> using QuantumCircuit.prepare_state and Statevector
    return np.zeros(16, dtype=complex), 0.0


def apply_grover_q_power(state_a: np.ndarray, k_iters: int) -> np.ndarray:
    # TODO: apply Q^k to state_a
    return state_a.copy()


def extract_expected_call_qae(
    state_a: np.ndarray, k_iters: int, max_payoff: float
) -> float:
    # TODO: amplify k_iters times and invert sin^2((2k+1)*theta_a) * max_payoff
    return 0.0


def metrology_qfi_comparison(n_probes: int) -> dict[str, float]:
    # TODO: compute exact SQL vs GHZ QFI and Heisenberg ratio
    return {"sql_qfi": 0.0, "ghz_qfi": 0.0, "heisenberg_ratio": 0.0}
