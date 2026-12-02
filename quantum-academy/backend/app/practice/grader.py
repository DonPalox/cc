"""AST-validated isolated subprocess grader for Qiskit 2.x exercises and capstones."""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import time
from typing import Any

from app.practice.schema import CodingChallenge, GradeResponse, GradeTestResult
from app.quantum.sandbox import (
    _MAX_OUTPUT_CHARS,
    build_sanitized_subprocess_env,
    get_quanta_hw_source,
    validate_sandbox_ast,
)

_GRADER_SENTINEL = "__QUANTA_GRADER_JSON__:"

_GRADER_HARNESS = r"""
import builtins
import contextlib
import io
import json
import sys
import types as _types

try:
    import resource
    resource.setrlimit(resource.RLIMIT_CPU, (12, 12))
    resource.setrlimit(resource.RLIMIT_FSIZE, (1024 * 1024, 1024 * 1024))
except Exception:
    pass

_REAL_STDOUT = sys.stdout
_ALLOWED_ROOTS = {
    "qiskit",
    "qiskit_aer",
    "numpy",
    "scipy",
    "rustworkx",
    "quanta_hw",
    "math",
    "cmath",
    "json",
    "stim",
    "pymatching",
}
_DISALLOWED_PREFIXES = ("scipy.io", "scipy.datasets", "scipy.misc", "scipy.odr")
_FORBIDDEN_BUILTINS = {
    "open", "exec", "eval", "compile", "globals", "locals", "vars",
    "getattr", "setattr", "delattr", "input", "breakpoint", "memoryview",
    "help", "exit", "quit", "SystemExit", "BaseException", "KeyboardInterrupt",
}
_real_import = builtins.__import__

def _is_disallowed_import(name):
    for pref in _DISALLOWED_PREFIXES:
        if name == pref or name.startswith(pref + "."):
            return True
    return False

def _safe_import(name, globals=None, locals=None, fromlist=(), level=0):
    mod_name = name or ""
    root = mod_name.split(".")[0]
    if level != 0 or root not in _ALLOWED_ROOTS or _is_disallowed_import(mod_name):
        raise ImportError(f"Disallowed import '{name}'")
    for item in (fromlist or ()):
        if _is_disallowed_import(f"{mod_name}.{item}"):
            raise ImportError(f"Disallowed import '{mod_name}.{item}'")
    return _real_import(name, globals, locals, fromlist, level)

_safe_builtins = {
    k: v for k, v in builtins.__dict__.items() if k not in _FORBIDDEN_BUILTINS
}
_safe_builtins["__import__"] = _safe_import

payload = json.loads(sys.stdin.read())
_hw_mod = _types.ModuleType("quanta_hw")
exec(compile(payload["quanta_hw_source"], "<quanta_hw>", "exec"), _hw_mod.__dict__, _hw_mod.__dict__)
sys.modules["quanta_hw"] = _hw_mod

user_code = payload["user_code"]
grader_script = payload["grader_script"]

buf = io.StringIO()
ns = {"__builtins__": _safe_builtins}
results = []
user_error = ""

try:
    with contextlib.redirect_stdout(buf):
        exec(compile(user_code, "<student_submission>", "exec"), ns, ns)
except BaseException as exc:
    user_error = f"{type(exc).__name__}: {exc}"

def check(name_es, name_en, fn):
    try:
        out = fn()
        if isinstance(out, tuple):
            ok, detail = bool(out[0]), str(out[1])
        else:
            ok, detail = bool(out), ""
        results.append({
            "name_es": str(name_es),
            "name_en": str(name_en),
            "passed": ok,
            "detail": detail,
        })
    except BaseException as exc:
        results.append({
            "name_es": str(name_es),
            "name_en": str(name_en),
            "passed": False,
            "detail": f"{type(exc).__name__}: {exc}",
        })

grader_env = {"ns": ns, "check": check}
grader_error = ""
if not user_error:
    try:
        with contextlib.redirect_stdout(buf):
            exec(compile(grader_script, "<quantum_grader>", "exec"), grader_env, grader_env)
    except BaseException as exc:
        grader_error = f"Grader internal error: {type(exc).__name__}: {exc}"

circuit_summary = None
try:
    import inspect
    from qiskit import QuantumCircuit, qasm3
    qc = ns.get("qc")
    if not isinstance(qc, QuantumCircuit):
        for val in ns.values():
            if isinstance(val, QuantumCircuit):
                qc = val
                break
    if not isinstance(qc, QuantumCircuit):
        for val in list(ns.values()):
            if callable(val) and getattr(getattr(val, "__code__", None), "co_filename", "") == "<student_submission>":
                try:
                    sig = inspect.signature(val)
                    req_params = [
                        p for p in sig.parameters.values()
                        if p.default is inspect.Parameter.empty
                        and p.kind in (inspect.Parameter.POSITIONAL_ONLY, inspect.Parameter.POSITIONAL_OR_KEYWORD, inspect.Parameter.KEYWORD_ONLY)
                    ]
                    if len(req_params) == 0:
                        maybe = val()
                        if isinstance(maybe, QuantumCircuit):
                            qc = maybe
                            break
                except Exception:
                    pass
    if not isinstance(qc, QuantumCircuit) and callable(ns.get("build_bv_circuit")):
        try:
            maybe = ns["build_bv_circuit"]("101")
            if isinstance(maybe, QuantumCircuit):
                qc = maybe
        except Exception:
            pass
    if isinstance(qc, QuantumCircuit):
        qasm_txt = ""
        try:
            qasm_txt = qasm3.dumps(qc)
        except Exception:
            qasm_txt = ""
        circuit_summary = {
            "num_qubits": qc.num_qubits,
            "num_clbits": qc.num_clbits,
            "depth": int(qc.depth()),
            "gate_counts": {str(k): int(v) for k, v in qc.count_ops().items()},
            "ascii_diagram": str(qc.draw(output="text", fold=100)),
            "openqasm3": qasm_txt,
        }
except Exception:
    pass

_REAL_STDOUT.write("__QUANTA_GRADER_JSON__:" + json.dumps({
    "user_error": user_error[:8192],
    "grader_error": grader_error[:8192],
    "stdout": buf.getvalue()[:32768],
    "results": results,
    "circuit_summary": circuit_summary,
}) + "\n")
_REAL_STDOUT.flush()
"""


def grade_submission(
    challenge: CodingChallenge, user_code: str, timeout_seconds: int = 12
) -> GradeResponse:
    """Validate AST and execute user code against the challenge's server-side grader."""
    ast_err = validate_sandbox_ast(user_code)
    if ast_err is not None:
        return GradeResponse(
            challenge_id=challenge.id,
            passed=False,
            passed_tests=0,
            total_tests=len(challenge.milestones),
            results=[
                GradeTestResult(
                    name_es="Validación de seguridad AST",
                    name_en="AST security validation",
                    passed=False,
                    detail=ast_err,
                )
            ],
            stdout="",
            stderr=f"Security/Validation error: {ast_err}",
            execution_ms=0,
            circuit_summary=None,
        )

    started = time.perf_counter()
    env = build_sanitized_subprocess_env()
    try:
        with tempfile.TemporaryDirectory(prefix="quanta_grd_") as tmp_dir:
            proc = subprocess.run(
                [sys.executable, "-I", "-X", "utf8", "-c", _GRADER_HARNESS],
                input=json.dumps(
                    {
                        "user_code": user_code,
                        "grader_script": challenge.grader_script,
                        "quanta_hw_source": get_quanta_hw_source(),
                    }
                ),
                text=True,
                encoding="utf-8",
                capture_output=True,
                timeout=timeout_seconds,
                env=env,
                cwd=tmp_dir,
            )
    except subprocess.TimeoutExpired:
        elapsed = int((time.perf_counter() - started) * 1000)
        return GradeResponse(
            challenge_id=challenge.id,
            passed=False,
            passed_tests=0,
            total_tests=len(challenge.milestones),
            results=[],
            stdout="",
            stderr=f"Execution timed out after {timeout_seconds}s.",
            execution_ms=elapsed,
            circuit_summary=None,
        )

    elapsed = int((time.perf_counter() - started) * 1000)
    if proc.returncode != 0:
        return GradeResponse(
            challenge_id=challenge.id,
            passed=False,
            passed_tests=0,
            total_tests=len(challenge.milestones),
            results=[],
            stdout="",
            stderr=(proc.stderr.strip() or f"Process exited with code {proc.returncode}")[:_MAX_OUTPUT_CHARS],
            execution_ms=elapsed,
            circuit_summary=None,
        )

    try:
        json_line = ""
        for ln in reversed(proc.stdout.strip().splitlines()):
            if ln.startswith(_GRADER_SENTINEL):
                json_line = ln[len(_GRADER_SENTINEL) :]
                break
        if not json_line:
            raise ValueError("Missing grader sentinel output")
        data: dict[str, Any] = json.loads(json_line)
    except Exception:
        return GradeResponse(
            challenge_id=challenge.id,
            passed=False,
            passed_tests=0,
            total_tests=len(challenge.milestones),
            results=[],
            stdout=proc.stdout[:_MAX_OUTPUT_CHARS],
            stderr=(proc.stderr or "Failed to parse grader output.")[:_MAX_OUTPUT_CHARS],
            execution_ms=elapsed,
            circuit_summary=None,
        )

    user_error = str(data.get("user_error", ""))
    grader_error = str(data.get("grader_error", ""))
    stderr = "\n".join(x for x in (user_error, grader_error, proc.stderr.strip()) if x)[:_MAX_OUTPUT_CHARS]
    raw_results = data.get("results") or []
    results = [GradeTestResult(**r) for r in raw_results]
    passed_count = sum(1 for r in results if r.passed)
    total_count = len(results)
    all_passed = not user_error and not grader_error and total_count > 0 and passed_count == total_count

    return GradeResponse(
        challenge_id=challenge.id,
        passed=all_passed,
        passed_tests=passed_count,
        total_tests=total_count,
        results=results,
        stdout=str(data.get("stdout", ""))[:_MAX_OUTPUT_CHARS],
        stderr=stderr,
        execution_ms=elapsed,
        circuit_summary=data.get("circuit_summary"),
    )
