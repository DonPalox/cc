"""CLI exit code and error handling tests for qmigrate."""

from pathlib import Path

from qmigrate.cli import EXIT_ERROR, EXIT_FINDINGS, EXIT_OK, main


def test_cli_scan_invalid_notebook_returns_error_code(tmp_path: Path):
    bad_nb = tmp_path / "broken.ipynb"
    bad_nb.write_text("{not valid json", encoding="utf-8")
    assert main(["scan", str(bad_nb)]) == EXIT_ERROR


def test_cli_scan_syntax_error_py_returns_error_code(tmp_path: Path):
    bad_py = tmp_path / "broken.py"
    bad_py.write_text("def broken(:\n", encoding="utf-8")
    assert main(["scan", str(bad_py)]) == EXIT_ERROR


def test_cli_scan_clean_file_returns_zero(tmp_path: Path):
    clean_py = tmp_path / "clean.py"
    clean_py.write_text("from qiskit import QuantumCircuit\nqc = QuantumCircuit(1)\nqc.cx(0, 0)\n", encoding="utf-8")
    assert main(["scan", str(clean_py)]) == EXIT_OK


def test_cli_scan_legacy_file_returns_one(tmp_path: Path):
    legacy_py = tmp_path / "legacy.py"
    legacy_py.write_text("from qiskit import QuantumCircuit\nqc = QuantumCircuit(2)\nqc.cnot(0, 1)\n", encoding="utf-8")
    assert main(["scan", str(legacy_py)]) == EXIT_FINDINGS


def test_cli_verify_invalid_notebook_returns_error_code(tmp_path: Path):
    bad_nb = tmp_path / "broken.ipynb"
    bad_nb.write_text("{not valid json", encoding="utf-8")
    assert main(["verify", str(bad_nb)]) == EXIT_ERROR
