"""Execution and circuit verification tests under live Qiskit 2.x."""

import tempfile
from pathlib import Path

from qmigrate.engine import migrate_source
from qmigrate.verifier import (
    _compare_circuit_operators,
    find_legacy_python,
    run_code_in_python,
    verify_circuit_equivalence,
    verify_file,
)


def test_live_execution_bell_state():
    legacy_code = """from qiskit import QuantumCircuit, execute, Aer
qc = QuantumCircuit(2, 2)
qc.h(0)
qc.cnot(0, 1)
qc.measure([0, 1], [0, 1])

backend = Aer.get_backend("qasm_simulator")
job = execute(qc, backend, shots=500, seed_simulator=123)
counts = job.result().get_counts()
assert '00' in counts and '11' in counts
print("Bell state executed successfully!")
"""
    # Verify legacy code fails under modern Qiskit (cannot import execute/cnot removed)
    check_orig = run_code_in_python(legacy_code)
    assert not check_orig.success, "Original legacy code unexpectedly succeeded on modern Qiskit"

    # Migrate
    res = migrate_source(legacy_code)
    assert res.changed

    # Verify migrated code succeeds under modern Qiskit
    check_migrated = run_code_in_python(res.migrated)
    assert check_migrated.success, f"Migrated code failed: {check_migrated.stderr}"
    assert "Bell state executed successfully!" in check_migrated.stdout


def test_live_execution_bernstein_vazirani():
    legacy_code = """from qiskit import QuantumCircuit, execute, Aer

# Secret string: '101'
s = '101'
n = len(s)
qc = QuantumCircuit(n + 1, n)

qc.h(range(n))
qc.x(n)
qc.h(n)

for i, bit in enumerate(reversed(s)):
    if bit == '1':
        qc.cnot(i, n)

qc.h(range(n))
qc.measure(range(n), range(n))

backend = Aer.get_backend("qasm_simulator")
job = execute(qc, backend, shots=100, seed_simulator=42)
counts = job.result().get_counts()
assert counts.get('101') == 100
print("Bernstein-Vazirani secret recovered:", counts)
"""
    res = migrate_source(legacy_code)
    assert res.changed
    check_migrated = run_code_in_python(res.migrated)
    assert check_migrated.success, f"Migrated code failed: {check_migrated.stderr}"
    assert "Bernstein-Vazirani secret recovered: {'101': 100}" in check_migrated.stdout


def test_circuit_operator_equivalence():
    from qiskit import QuantumCircuit

    # Original circuit using cx
    qc1 = QuantumCircuit(2)
    qc1.h(0)
    qc1.cx(0, 1)

    # Equivalent circuit
    qc2 = QuantumCircuit(2)
    qc2.h(0)
    qc2.cx(0, 1)

    assert verify_circuit_equivalence(qc1, qc2)


def test_verify_file_end_to_end():
    legacy_code = """from qiskit import QuantumCircuit, execute, Aer
qc = QuantumCircuit(1, 1)
qc.x(0)
qc.measure(0, 0)
backend = Aer.get_backend("qasm_simulator")
job = execute(qc, backend, shots=50)
counts = job.result().get_counts()
assert counts == {'1': 50}
"""
    with tempfile.NamedTemporaryFile("w", suffix=".py", delete=False, encoding="utf-8") as f:
        f.write(legacy_code)
        temp_path = Path(f.name)

    try:
        report = verify_file(temp_path)
        assert report.original_failed_on_modern is True
        assert report.migrated_success is True
        assert report.is_fixed is True
        assert report.status == "fixed"
    finally:
        temp_path.unlink(missing_ok=True)


def test_verify_file_already_working_is_not_fixed():
    modern_code = """from qiskit import QuantumCircuit
qc = QuantumCircuit(1)
qc.x(0)
assert qc.num_qubits == 1
"""
    with tempfile.NamedTemporaryFile("w", suffix=".py", delete=False, encoding="utf-8") as f:
        f.write(modern_code)
        temp_path = Path(f.name)

    try:
        report = verify_file(temp_path)
        assert report.migrated_success is True
        assert report.original_failed_on_modern is False
        assert report.is_fixed is False
        assert report.status == "already_working"
        assert report.circuit_equivalent is True
    finally:
        temp_path.unlink(missing_ok=True)


def test_compare_circuit_operators_equiv_and_mismatch():
    h_op = [
        [[0.7071067811865475, 0.0], [0.7071067811865475, 0.0]],
        [[0.7071067811865475, 0.0], [-0.7071067811865475, 0.0]],
    ]
    x_op = [
        [[0.0, 0.0], [1.0, 0.0]],
        [[1.0, 0.0], [0.0, 0.0]],
    ]
    eq, names = _compare_circuit_operators({"qc": h_op}, {"qc": h_op})
    assert eq is True
    assert names == ["qc"]

    eq_bad, bad_names = _compare_circuit_operators({"qc": h_op}, {"qc": x_op})
    assert eq_bad is False
    assert bad_names == ["qc"]


def test_verify_file_non_unitary_circuit_leaves_equivalence_none():
    code = """from qiskit import QuantumCircuit
qc = QuantumCircuit(1, 1)
qc.h(0)
qc.measure(0, 0)
with qc.if_test((0, 1)):
    qc.x(0)
"""
    with tempfile.NamedTemporaryFile("w", suffix=".py", delete=False, encoding="utf-8") as f:
        f.write(code)
        temp_path = Path(f.name)

    try:
        report = verify_file(temp_path)
        assert report.migrated_success is True
        assert report.circuit_equivalent is None
    finally:
        temp_path.unlink(missing_ok=True)


def test_verify_file_grover_legacy_equivalence_if_legacy_venv_present():
    if find_legacy_python() is None:
        return
    grover = Path(__file__).resolve().parent.parent / "examples" / "legacy_grover.py"
    report = verify_file(grover)
    assert report.is_fixed is True
    assert report.circuit_equivalent is True
