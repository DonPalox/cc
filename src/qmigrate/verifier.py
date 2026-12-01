"""Verification module for qmigrate.

Validates that:
  1. Migrated code/notebooks execute cleanly under modern Qiskit (>=1.0/2.x) without errors.
  2. (Optional) Compares execution with legacy Qiskit interpreter if one is provided (e.g. .legacy-venv).
  3. Tests circuit operator / statevector equivalence when applicable.
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
import time
from dataclasses import dataclass
from pathlib import Path

from .engine import code_chunks, migrate_path

_OP_SENTINEL = "__QMIGRATE_OPERATORS__:"

_OP_EPILOGUE_TEMPLATE = """
try:
    import json as _qm_json
    from qiskit import QuantumCircuit as _qm_QC
    from qiskit.quantum_info import Operator as _qm_Op
    _qm_ops = {{}}
    for _qm_name, _qm_val in list(globals().items()):
        if _qm_name.startswith("_qm_"):
            continue
        if isinstance(_qm_val, _qm_QC) and 1 <= _qm_val.num_qubits <= {max_qubits}:
            try:
                _qm_clean = _qm_val.remove_final_measurements(inplace=False)
                _qm_data = _qm_Op(_qm_clean).data
                _qm_ops[_qm_name] = [
                    [[float(_qm_c.real), float(_qm_c.imag)] for _qm_c in _qm_row]
                    for _qm_row in _qm_data
                ]
            except Exception:
                pass
    print("{sentinel}" + _qm_json.dumps(_qm_ops))
except Exception:
    pass
"""


@dataclass
class ExecutionCheck:
    success: bool
    stdout: str
    stderr: str
    returncode: int
    duration_s: float
    error_summary: str | None = None


@dataclass
class VerificationReport:
    target_path: str | None
    migrated_success: bool
    migrated_check: ExecutionCheck
    legacy_check: ExecutionCheck | None = None
    original_failed_on_modern: bool | None = None
    circuit_equivalent: bool | None = None
    notes: list[str] | None = None

    @property
    def is_fixed(self) -> bool:
        """True only if the original code failed on modern Qiskit and migrated code now succeeds."""
        return self.original_failed_on_modern is True and self.migrated_success

    @property
    def status(self) -> str:
        """Unambiguous outcome: 'fixed' | 'already_working' | 'executed' | 'failed'."""
        if not self.migrated_success:
            return "failed"
        if self.original_failed_on_modern is True:
            return "fixed"
        if self.original_failed_on_modern is False:
            return "already_working"
        return "executed"


def run_code_in_python(
    code: str,
    python_executable: str | Path | None = None,
    timeout: float = 30.0,
    cwd: str | Path | None = None,
) -> ExecutionCheck:
    """Execute python code string in a subprocess using the specified interpreter."""
    exe = str(python_executable) if python_executable else sys.executable
    t0 = time.perf_counter()

    with tempfile.NamedTemporaryFile("w", suffix=".py", delete=False, encoding="utf-8") as f:
        f.write(code)
        temp_path = f.name

    try:
        proc = subprocess.run(
            [exe, temp_path],
            capture_output=True,
            text=True,
            timeout=timeout,
            cwd=str(cwd) if cwd else None,
            env={**os.environ, "PYTHONIOENCODING": "utf-8"},
        )
        duration = time.perf_counter() - t0
        err_sum = None
        if proc.returncode != 0:
            lines = [line for line in proc.stderr.splitlines() if line.strip()]
            err_sum = lines[-1] if lines else f"Process exited with code {proc.returncode}"

        return ExecutionCheck(
            success=(proc.returncode == 0),
            stdout=proc.stdout,
            stderr=proc.stderr,
            returncode=proc.returncode,
            duration_s=duration,
            error_summary=err_sum,
        )
    except subprocess.TimeoutExpired:
        duration = time.perf_counter() - t0
        return ExecutionCheck(
            success=False,
            stdout="",
            stderr="Execution timed out",
            returncode=-1,
            duration_s=duration,
            error_summary=f"Timeout after {timeout} seconds",
        )
    finally:
        try:
            os.remove(temp_path)
        except OSError:
            pass


def find_legacy_python(workspace_root: str | Path | None = None) -> Path | None:
    """Search for a legacy virtualenv in standard locations (.legacy-venv)."""
    candidates = []
    if workspace_root:
        root = Path(workspace_root)
        candidates.extend([
            root / ".legacy-venv" / "Scripts" / "python.exe",
            root / ".legacy-venv" / "bin" / "python",
        ])
    cwd = Path.cwd()
    candidates.extend([
        cwd / ".legacy-venv" / "Scripts" / "python.exe",
        cwd / ".legacy-venv" / "bin" / "python",
    ])
    for cand in candidates:
        if cand.is_file():
            return cand.resolve()
    return None


def verify_file(
    file_path: str | Path,
    legacy_python: str | Path | None = None,
    timeout: float = 30.0,
) -> VerificationReport:
    """Migrates a file in-memory and verifies that it executes under modern Qiskit.

    Also tests whether the original file failed on modern Qiskit and/or worked on legacy Qiskit.
    """
    path = Path(file_path)
    res = migrate_path(path)
    notes: list[str] = []

    # Prepare combined runnable script for notebooks or regular scripts
    if path.suffix == ".ipynb":
        orig_chunks = code_chunks(path, res.original)
        migr_chunks = code_chunks(path, res.migrated)
        orig_runnable = "\n\n".join(c for c in orig_chunks if c.strip())
        migr_runnable = "\n\n".join(c for c in migr_chunks if c.strip())
    else:
        orig_runnable = res.original
        migr_runnable = res.migrated

    # 1. Run original on modern Qiskit to check if it was broken
    orig_modern_check = run_code_in_python(orig_runnable, timeout=timeout)
    original_failed = not orig_modern_check.success
    if original_failed:
        notes.append(f"Original failed on modern Qiskit: {orig_modern_check.error_summary}")
    else:
        notes.append("Original already succeeded on modern Qiskit.")

    # 2. Run migrated code on modern Qiskit
    migrated_check = run_code_in_python(migr_runnable, timeout=timeout)
    if migrated_check.success:
        notes.append("Migrated code executed successfully on modern Qiskit.")
    else:
        notes.append(f"Migrated code failed on modern Qiskit: {migrated_check.error_summary}")

    # 3. If legacy interpreter available, verify original on legacy Qiskit
    leg_py = Path(legacy_python) if legacy_python else find_legacy_python()
    legacy_check = None
    if leg_py and leg_py.is_file():
        legacy_check = run_code_in_python(orig_runnable, python_executable=leg_py, timeout=timeout)
        if legacy_check.success:
            notes.append("Original verified working under legacy Qiskit environment.")
        else:
            notes.append(f"Original also failed under legacy environment: {legacy_check.error_summary}")

    # 4. Compare circuit operators when both migrated and an original baseline succeed
    circuit_equivalent: bool | None = None
    has_orig_baseline = (legacy_check is not None and legacy_check.success) or (not original_failed)
    if migrated_check.success and has_orig_baseline:
        orig_py = leg_py if (legacy_check is not None and legacy_check.success) else None
        orig_ops = _extract_circuit_operators(orig_runnable, python_executable=orig_py, timeout=timeout)
        migr_ops = _extract_circuit_operators(migr_runnable, timeout=timeout)
        circuit_equivalent, eq_names = _compare_circuit_operators(orig_ops, migr_ops)
        if circuit_equivalent is True:
            notes.append(f"Circuit operator equivalence verified for: {', '.join(eq_names)}.")
        elif circuit_equivalent is False:
            notes.append(f"Circuit operator mismatch detected for: {', '.join(eq_names)}.")

    return VerificationReport(
        target_path=str(path),
        migrated_success=migrated_check.success,
        migrated_check=migrated_check,
        legacy_check=legacy_check,
        original_failed_on_modern=original_failed,
        circuit_equivalent=circuit_equivalent,
        notes=notes,
    )


def _extract_circuit_operators(
    code: str,
    python_executable: str | Path | None = None,
    timeout: float = 30.0,
    max_qubits: int = 6,
) -> dict[str, list[list[list[float]]]] | None:
    """Execute code with a trailing hook that serializes small unitary circuit operators."""
    epilogue = _OP_EPILOGUE_TEMPLATE.format(max_qubits=max_qubits, sentinel=_OP_SENTINEL)
    check = run_code_in_python(
        code + "\n" + epilogue,
        python_executable=python_executable,
        timeout=timeout,
    )
    if not check.success:
        return None
    for line in reversed(check.stdout.splitlines()):
        if line.startswith(_OP_SENTINEL):
            try:
                data = json.loads(line[len(_OP_SENTINEL):])
                return data if isinstance(data, dict) else None
            except json.JSONDecodeError:
                return None
    return None


def _compare_circuit_operators(
    orig_ops: dict[str, list[list[list[float]]]] | None,
    migr_ops: dict[str, list[list[list[float]]]] | None,
) -> tuple[bool | None, list[str]]:
    """Compare extracted complex operator matrices for common circuit names."""
    if not orig_ops or not migr_ops:
        return None, []
    common = sorted(set(orig_ops) & set(migr_ops))
    if not common:
        return None, []

    import numpy as np
    from qiskit.quantum_info import Operator

    mismatched: list[str] = []
    for name in common:
        a = np.array([[complex(c[0], c[1]) for c in row] for row in orig_ops[name]], dtype=complex)
        b = np.array([[complex(c[0], c[1]) for c in row] for row in migr_ops[name]], dtype=complex)
        if a.shape != b.shape or not Operator(a).equiv(Operator(b)):
            mismatched.append(name)

    if mismatched:
        return False, mismatched
    return True, common


def verify_circuit_equivalence(circ1, circ2) -> bool:
    """Check mathematical equivalence of two quantum circuits using Operator if unitary."""
    try:
        from qiskit.quantum_info import Operator
        op1 = Operator(circ1)
        op2 = Operator(circ2)
        return op1.equiv(op2)
    except Exception:
        # Non-unitary or circuits have different measurements/qubits
        return False
