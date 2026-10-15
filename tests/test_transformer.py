"""Unit tests for AST-based code transformations in qmigrate."""

import pytest
from qmigrate.engine import migrate_source


def test_migrate_execute_basic():
    code = """from qiskit import QuantumCircuit, execute, Aer
qc = QuantumCircuit(2)
backend = Aer.get_backend("qasm_simulator")
job = execute(qc, backend)
"""
    res = migrate_source(code)
    assert res.changed
    assert "from qiskit import QuantumCircuit, transpile" in res.migrated
    assert "from qiskit_aer import Aer" in res.migrated
    assert "backend.run(transpile(qc, backend))" in res.migrated


def test_migrate_execute_with_run_and_transpile_kwargs():
    code = """from qiskit import QuantumCircuit, execute, Aer
qc = QuantumCircuit(2)
backend = Aer.get_backend("qasm_simulator")
job = execute(qc, backend, shots=2048, optimization_level=2, seed_transpiler=42, memory=True)
"""
    res = migrate_source(code)
    assert res.changed
    # shots and memory should go to backend.run
    # optimization_level and seed_transpiler should go to transpile
    assert "transpile(qc, backend, optimization_level=2, seed_transpiler=42)" in res.migrated
    assert "backend.run(" in res.migrated
    assert "shots=2048" in res.migrated
    assert "memory=True" in res.migrated


def test_migrate_circuit_methods_renames():
    code = """from qiskit import QuantumCircuit
qc = QuantumCircuit(3)
qc.cnot(0, 1)
qc.toffoli(0, 1, 2)
qc.fredkin(0, 1, 2)
qc.mct([0, 1], 2)
qc.bind_parameters({})
qc.u1(3.14, 0)
"""
    res = migrate_source(code)
    assert res.changed
    assert "qc.cx(0, 1)" in res.migrated
    assert "qc.ccx(0, 1, 2)" in res.migrated
    assert "qc.cswap(0, 1, 2)" in res.migrated
    assert "qc.mcx([0, 1], 2)" in res.migrated
    assert "qc.assign_parameters({})" in res.migrated
    assert "qc.p(3.14, 0)" in res.migrated


def test_migrate_qasm_dump():
    code = """from qiskit import QuantumCircuit
qc = QuantumCircuit(1)
s = qc.qasm()
"""
    res = migrate_source(code)
    assert res.changed
    assert "from qiskit import qasm2" in res.migrated
    assert "s = qasm2.dumps(qc)" in res.migrated


def test_migrate_c_if_to_if_test():
    code = """from qiskit import QuantumCircuit, ClassicalRegister
cr = ClassicalRegister(2)
qc = QuantumCircuit(2, cr)
qc.x(0).c_if(cr, 3)
"""
    res = migrate_source(code)
    assert res.changed
    assert "with qc.if_test((cr, 3)):" in res.migrated
    assert "    qc.x(0)" in res.migrated


def test_migrate_module_moves():
    code = """from qiskit.tools.visualization import plot_histogram
from qiskit.extensions import DiagonalGate
from qiskit.providers.basicaer import QasmSimulatorPy
"""
    res = migrate_source(code)
    assert res.changed
    assert "from qiskit.visualization import plot_histogram" in res.migrated
    assert "from qiskit.circuit.library import DiagonalGate" in res.migrated
    assert "from qiskit.providers.basic_provider import BasicSimulator" in res.migrated


def test_migrate_star_import():
    code = """from qiskit import *
backend = Aer.get_backend("qasm_simulator")
"""
    res = migrate_source(code)
    assert res.changed
    assert "from qiskit import *" in res.migrated
    assert "from qiskit_aer import Aer" in res.migrated


def test_flag_removed_apis():
    code = """from qiskit.opflow import PauliSumOp
from qiskit.pulse import Play
"""
    res = migrate_source(code)
    assert len(res.manual) >= 2
    rule_names = {f.rule for f in res.manual}
    assert "removed-api" in rule_names
