"""AST-validated Python subprocess sandbox for executing Qiskit 2.x code safely."""

from __future__ import annotations

import ast
import json
import os
import subprocess
import sys
import tempfile
import time
from pathlib import Path
from typing import Any

from pydantic import BaseModel, Field

ALLOWED_ROOT_MODULES = {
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
DISALLOWED_MODULE_PREFIXES = ("scipy.io", "scipy.datasets", "scipy.misc", "scipy.odr")
_MAX_OUTPUT_CHARS = 32_768
_OUTPUT_SENTINEL = "__QUANTA_SANDBOX_JSON__:"

_SAFE_ENV_KEYS = {
    "PATH",
    "SYSTEMROOT",
    "WINDIR",
    "COMSPEC",
    "PATHEXT",
    "TEMP",
    "TMP",
    "TMPDIR",
    "HOME",
    "USERPROFILE",
    "HOMEDRIVE",
    "HOMEPATH",
    "APPDATA",
    "LOCALAPPDATA",
    "PROGRAMFILES",
    "PROGRAMFILES(X86)",
    "COMMONPROGRAMFILES",
    "NUMBER_OF_PROCESSORS",
    "PROCESSOR_ARCHITECTURE",
    "LANG",
    "LC_ALL",
    "PYTHONPATH",
    "VIRTUAL_ENV",
    "CONDA_PREFIX",
}

FORBIDDEN_CALLS = {
    "open",
    "exec",
    "eval",
    "compile",
    "__import__",
    "globals",
    "locals",
    "vars",
    "getattr",
    "setattr",
    "delattr",
    "input",
    "breakpoint",
    "memoryview",
    "help",
    "exit",
    "quit",
    "SystemExit",
    "BaseException",
    "KeyboardInterrupt",
    "GeneratorExit",
}

FORBIDDEN_ATTRS = {
    "__builtins__",
    "__globals__",
    "__subclasses__",
    "__code__",
    "__closure__",
    "__import__",
    "__loader__",
    "__spec__",
    "__dict__",
    "__class__",
    "__base__",
    "__bases__",
    "__mro__",
    "system",
    "popen",
    "spawn",
    "fork",
    "kill",
    "environ",
    "getenv",
    "putenv",
    "listdir",
    "scandir",
    "walk",
    "remove",
    "unlink",
    "rmdir",
    "mkdir",
    "makedirs",
    "loadtxt",
    "savetxt",
    "genfromtxt",
    "fromfile",
    "tofile",
    "load",
    "save",
    "savez",
    "savez_compressed",
    "memmap",
    "ctypeslib",
    "f2py",
    "distutils",
    "from_file",
    "to_file",
    "from_qasm_file",
    "qpy",
    "loadmat",
    "savemat",
    "mmread",
    "mmwrite",
    "wavfile",
    "format",
    "format_map",
    "subprocess",
    "shutil",
    "pathlib",
    "socket",
    "urllib",
    "builtins",
}


def get_quanta_hw_source() -> str:
    """Read the standalone QPU profiles module source for safe sandbox injection."""
    return Path(__file__).with_name("qpu_profiles.py").read_text(encoding="utf-8")


def _is_disallowed_module(module_name: str) -> bool:
    return any(
        module_name == prefix or module_name.startswith(f"{prefix}.")
        for prefix in DISALLOWED_MODULE_PREFIXES
    )


def build_sanitized_subprocess_env() -> dict[str, str]:
    """Return a minimal environment dictionary stripped of all application/API secrets."""
    env = {k: v for k, v in os.environ.items() if k.upper() in _SAFE_ENV_KEYS}
    env["PYTHONIOENCODING"] = "utf-8"
    env["PYTHONUTF8"] = "1"
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    env.setdefault("OMP_NUM_THREADS", "1")
    env.setdefault("OPENBLAS_NUM_THREADS", "1")
    env.setdefault("MKL_NUM_THREADS", "1")
    return env


class SandboxRequest(BaseModel):
    code: str = Field(min_length=1, max_length=12000)


class SandboxResponse(BaseModel):
    success: bool
    stdout: str
    stderr: str
    execution_ms: int
    circuit_summary: dict[str, Any] | None = None
    chart_data: dict[str, Any] | None = None


def validate_sandbox_ast(code: str) -> str | None:
    """Validate user code AST against strict allowlisted imports and calls.

    Returns an error message if unsafe, or None if valid.
    """
    try:
        tree = ast.parse(code, mode="exec")
    except SyntaxError as exc:
        return f"SyntaxError (line {exc.lineno}): {exc.msg}"

    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                root = alias.name.split(".")[0]
                if root not in ALLOWED_ROOT_MODULES or _is_disallowed_module(alias.name):
                    return f"Disallowed import '{alias.name}'. Allowed roots: {sorted(ALLOWED_ROOT_MODULES)}"
        elif isinstance(node, ast.ImportFrom):
            if (node.level or 0) > 0:
                return "Relative imports are disallowed in quantum sandbox"
            mod = node.module or ""
            root = mod.split(".")[0]
            if root not in ALLOWED_ROOT_MODULES or _is_disallowed_module(mod):
                return f"Disallowed import from '{mod}'. Allowed roots: {sorted(ALLOWED_ROOT_MODULES)}"
            for alias in node.names:
                if _is_disallowed_module(f"{mod}.{alias.name}"):
                    return f"Disallowed import '{mod}.{alias.name}'."
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id in FORBIDDEN_CALLS:
                return f"Disallowed builtin call '{node.func.id}()'"
        elif isinstance(node, ast.Name):
            if node.id in FORBIDDEN_CALLS:
                return f"Disallowed builtin call or reference '{node.id}'"
        elif isinstance(node, ast.Attribute):
            if node.attr in FORBIDDEN_ATTRS or (
                node.attr.startswith("__") and node.attr.endswith("__")
            ):
                return f"Disallowed attribute access '.{node.attr}'"

    return None


_RUNNER_HARNESS = r"""
import builtins
import contextlib
import io
import json
import sys

try:
    import resource
    resource.setrlimit(resource.RLIMIT_CPU, (10, 10))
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

import types as _types
payload = json.loads(sys.stdin.read())
_hw_mod = _types.ModuleType("quanta_hw")
exec(compile(payload["quanta_hw_source"], "<quanta_hw>", "exec"), _hw_mod.__dict__, _hw_mod.__dict__)
sys.modules["quanta_hw"] = _hw_mod

user_code = payload["user_code"]
buf = io.StringIO()
ns = {"__builtins__": _safe_builtins}
error_text = ""
ok = True

try:
    with contextlib.redirect_stdout(buf):
        exec(compile(user_code, "<quantum_sandbox>", "exec"), ns, ns)
except BaseException as exc:
    ok = False
    error_text = f"{type(exc).__name__}: {exc}"

circuit_summary = None
try:
    from qiskit import QuantumCircuit, qasm3
    qc = ns.get("qc")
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

chart_data = None
try:
    def _build_bar_chart(title_txt, labels, vals):
        pairs = []
        for lbl, val in zip(labels, vals):
            try:
                fval = float(val)
            except Exception:
                continue
            if fval >= 0.0:
                pairs.append((str(lbl), fval))
        if not pairs:
            return None
        total = sum(v for _, v in pairs)
        pairs = pairs[:16]
        return {
            "kind": "bar",
            "title": str(title_txt),
            "items": [
                {
                    "label": lbl,
                    "value": round(val, 6),
                    "prob": round(val / total, 6) if total > 0 else 0.0,
                }
                for lbl, val in pairs
            ],
        }

    custom_chart = ns.get("chart")
    if isinstance(custom_chart, dict) and isinstance(custom_chart.get("labels"), (list, tuple)) and isinstance(custom_chart.get("values"), (list, tuple)):
        chart_data = _build_bar_chart(
            custom_chart.get("title", "Chart"),
            custom_chart["labels"],
            custom_chart["values"],
        )

    if chart_data is None:
        for var_name, title_txt in (
            ("counts", "Measurement Counts"),
            ("ideal", "Ideal Counts"),
            ("noisy", "Noisy Counts"),
            ("probs", "Probabilities"),
            ("probabilities", "Probabilities"),
        ):
            mapping = ns.get(var_name)
            if isinstance(mapping, dict) and mapping:
                numeric_items = []
                valid_map = True
                for k, v in mapping.items():
                    if isinstance(v, bool) or not isinstance(v, (int, float)):
                        valid_map = False
                        break
                    numeric_items.append((str(k), float(v)))
                if valid_map and numeric_items:
                    numeric_items.sort(key=lambda kv: kv[1], reverse=True)
                    chart_data = _build_bar_chart(
                        title_txt,
                        [k for k, _ in numeric_items],
                        [v for _, v in numeric_items],
                    )
                    if chart_data is not None:
                        break

    if chart_data is None:
        sv = ns.get("sv")
        if sv is not None and hasattr(sv, "num_qubits") and getattr(sv, "num_qubits", 99) <= 4 and hasattr(sv, "probabilities_dict"):
            pdict = sv.probabilities_dict()
            items = [(str(k), float(v)) for k, v in sorted(pdict.items(), key=lambda kv: kv[1], reverse=True) if float(v) > 1e-6]
            if items:
                chart_data = _build_bar_chart(
                    "Statevector Probabilities",
                    [k for k, _ in items],
                    [v for _, v in items],
                )
except Exception:
    chart_data = None

_REAL_STDOUT.write("__QUANTA_SANDBOX_JSON__:" + json.dumps({
    "ok": ok,
    "stdout": buf.getvalue()[:32768],
    "error": error_text[:8192],
    "circuit_summary": circuit_summary,
    "chart_data": chart_data,
}) + "\n")
_REAL_STDOUT.flush()
"""


def run_sandbox(req: SandboxRequest, timeout_seconds: int = 10) -> SandboxResponse:
    """Validate and execute user Qiskit 2.x code in an isolated Python subprocess."""
    ast_error = validate_sandbox_ast(req.code)
    if ast_error is not None:
        return SandboxResponse(
            success=False,
            stdout="",
            stderr=f"Security/Validation error: {ast_error}",
            execution_ms=0,
            circuit_summary=None,
        )

    started = time.perf_counter()
    clean_env = build_sanitized_subprocess_env()
    payload_input = json.dumps(
        {
            "user_code": req.code,
            "quanta_hw_source": get_quanta_hw_source(),
        }
    )
    try:
        with tempfile.TemporaryDirectory(prefix="quanta_sbx_") as tmp_dir:
            proc = subprocess.run(
                [sys.executable, "-I", "-X", "utf8", "-c", _RUNNER_HARNESS],
                input=payload_input,
                text=True,
                encoding="utf-8",
                capture_output=True,
                timeout=timeout_seconds,
                env=clean_env,
                cwd=tmp_dir,
            )
    except subprocess.TimeoutExpired:
        elapsed = int((time.perf_counter() - started) * 1000)
        return SandboxResponse(
            success=False,
            stdout="",
            stderr=f"Execution timed out after {timeout_seconds}s.",
            execution_ms=elapsed,
            circuit_summary=None,
        )

    elapsed = int((time.perf_counter() - started) * 1000)
    if proc.returncode != 0:
        return SandboxResponse(
            success=False,
            stdout="",
            stderr=(proc.stderr.strip() or f"Process exited with code {proc.returncode}")[:_MAX_OUTPUT_CHARS],
            execution_ms=elapsed,
            circuit_summary=None,
        )

    try:
        json_line = ""
        for ln in reversed(proc.stdout.strip().splitlines()):
            if ln.startswith(_OUTPUT_SENTINEL):
                json_line = ln[len(_OUTPUT_SENTINEL) :]
                break
        if not json_line:
            raise ValueError("Missing sandbox sentinel output")
        payload = json.loads(json_line)
    except Exception:
        return SandboxResponse(
            success=False,
            stdout=proc.stdout[:_MAX_OUTPUT_CHARS],
            stderr=(proc.stderr or "Failed to parse sandbox output.")[:_MAX_OUTPUT_CHARS],
            execution_ms=elapsed,
            circuit_summary=None,
        )

    return SandboxResponse(
        success=bool(payload.get("ok")),
        stdout=str(payload.get("stdout", ""))[:_MAX_OUTPUT_CHARS],
        stderr=(str(payload.get("error", "")) or proc.stderr.strip())[:_MAX_OUTPUT_CHARS],
        execution_ms=elapsed,
        circuit_summary=payload.get("circuit_summary"),
        chart_data=payload.get("chart_data"),
    )


SANDBOX_TEMPLATES: dict[str, dict[str, Any]] = {
    "pre0_numpy_quantum_kit": {
        "id": "pre0_numpy_quantum_kit",
        "title": {
            "es": "Pre-Fase 0: Toolkit Cuántico Puro en NumPy (Euler, Adjunto y Kronecker)",
            "en": "Pre-Phase 0: Pure NumPy Quantum Toolkit (Euler, Adjoint & Kronecker)",
        },
        "code": (
            "import math\n"
            "import numpy as np\n\n"
            "ket0 = np.array([1.0, 0.0], dtype=complex)\n"
            "ket1 = np.array([0.0, 1.0], dtype=complex)\n"
            "H = np.array([[1.0, 1.0], [1.0, -1.0]], dtype=complex) / math.sqrt(2.0)\n"
            "phase = np.exp(1j * math.pi / 3.0)\n"
            "psi = (ket0 + phase * ket1) / math.sqrt(2.0)\n"
            "print('Norm check <psi|psi>:', round(float(abs(np.vdot(psi, psi))), 6))\n\n"
            "CNOT = np.array([\n"
            "    [1, 0, 0, 0],\n"
            "    [0, 1, 0, 0],\n"
            "    [0, 0, 0, 1],\n"
            "    [0, 0, 1, 0],\n"
            "], dtype=complex)\n"
            "prod = np.kron(H @ ket0, ket0)\n"
            "bell = CNOT @ prod\n"
            "probs = {\n"
            "    '00': round(float(abs(bell[0]) ** 2), 4),\n"
            "    '01': round(float(abs(bell[1]) ** 2), 4),\n"
            "    '10': round(float(abs(bell[2]) ** 2), 4),\n"
            "    '11': round(float(abs(bell[3]) ** 2), 4),\n"
            "}\n"
            "print('KRON_BELL_OK probs:', probs)\n"
            "chart = {'title': 'Bell |Phi+> Probabilities in Pure NumPy', 'labels': list(probs.keys()), 'values': list(probs.values())}\n"
        ),
    },
    "bell_aer": {
        "id": "bell_aer",
        "title": {"es": "Qiskit 2.x: Par de Bell con AerSimulator", "en": "Qiskit 2.x: Bell Pair with AerSimulator"},
        "code": (
            "from qiskit import QuantumCircuit, transpile\n"
            "from qiskit_aer import AerSimulator\n\n"
            "qc = QuantumCircuit(2, 2)\n"
            "qc.h(0)\n"
            "qc.cx(0, 1)\n"
            "qc.measure([0, 1], [0, 1])\n\n"
            "sim = AerSimulator()\n"
            "counts = sim.run(transpile(qc, sim), shots=1024, seed_simulator=42).result().get_counts()\n"
            "print('Counts:', counts)\n"
        ),
    },
    "dynamic_if_test": {
        "id": "dynamic_if_test",
        "title": {"es": "Circuito Dinámico con if_test (Qiskit 2.x)", "en": "Dynamic Circuit with if_test (Qiskit 2.x)"},
        "code": (
            "from qiskit import QuantumCircuit, transpile\n"
            "from qiskit_aer import AerSimulator\n\n"
            "qc = QuantumCircuit(2, 2)\n"
            "qc.h(0)\n"
            "qc.measure(0, 0)\n"
            "with qc.if_test((0, 1)):\n"
            "    qc.x(1)\n"
            "qc.measure(1, 1)\n\n"
            "sim = AerSimulator()\n"
            "counts = sim.run(transpile(qc, sim), shots=1000, seed_simulator=7).result().get_counts()\n"
            "print('Dynamic conditional counts:', counts)\n"
        ),
    },
    "grover_2q": {
        "id": "grover_2q",
        "title": {"es": "Búsqueda de Grover 2 Qubits (|10⟩)", "en": "2-Qubit Grover Search (|10⟩)"},
        "code": (
            "from qiskit import QuantumCircuit, transpile\n"
            "from qiskit_aer import AerSimulator\n\n"
            "qc = QuantumCircuit(2, 2)\n"
            "qc.h([0, 1])\n"
            "# Oracle marking |10> (q1=1, q0=0)\n"
            "qc.x(0)\n"
            "qc.cz(0, 1)\n"
            "qc.x(0)\n"
            "# Diffuser\n"
            "qc.h([0, 1])\n"
            "qc.z([0, 1])\n"
            "qc.cz(0, 1)\n"
            "qc.h([0, 1])\n"
            "qc.measure([0, 1], [0, 1])\n\n"
            "sim = AerSimulator()\n"
            "print('Grover counts:', sim.run(transpile(qc, sim), shots=512).result().get_counts())\n"
        ),
    },
    "noise_comparison": {
        "id": "noise_comparison",
        "title": {"es": "Comparativa Ideal vs. Ruido Térmico T1/T2", "en": "Ideal vs. Thermal T1/T2 Noise Comparison"},
        "code": (
            "from qiskit import QuantumCircuit, transpile\n"
            "from qiskit_aer import AerSimulator\n"
            "from qiskit_aer.noise import NoiseModel, thermal_relaxation_error\n\n"
            "qc = QuantumCircuit(3, 3)\n"
            "qc.h(0)\n"
            "qc.cx(0, 1)\n"
            "qc.cx(0, 2)\n"
            "qc.measure([0, 1, 2], [0, 1, 2])\n\n"
            "noise = NoiseModel()\n"
            "err1 = thermal_relaxation_error(60_000, 45_000, 50)\n"
            "err2 = thermal_relaxation_error(60_000, 45_000, 300).tensor(\n"
            "    thermal_relaxation_error(60_000, 45_000, 300)\n"
            ")\n"
            "noise.add_all_qubit_quantum_error(err1, ['h'])\n"
            "noise.add_all_qubit_quantum_error(err2, ['cx'])\n\n"
            "ideal = AerSimulator().run(transpile(qc, AerSimulator()), shots=1024).result().get_counts()\n"
            "noisy_sim = AerSimulator(noise_model=noise)\n"
            "noisy = noisy_sim.run(transpile(qc, noisy_sim), shots=1024).result().get_counts()\n"
            "print('Ideal:', ideal)\n"
            "print('Noisy:', noisy)\n"
        ),
    },
    "qft_statevector": {
        "id": "qft_statevector",
        "title": {"es": "Statevector Exacto y Entrelazamiento", "en": "Exact Statevector & Entanglement Entropy"},
        "code": (
            "import math\n"
            "from qiskit import QuantumCircuit\n"
            "from qiskit.quantum_info import Statevector, partial_trace, entropy\n\n"
            "qc = QuantumCircuit(3)\n"
            "qc.h(0)\n"
            "qc.p(math.pi / 3, 0)\n"
            "qc.cx(0, 1)\n"
            "qc.cx(1, 2)\n\n"
            "sv = Statevector.from_instruction(qc)\n"
            "rho0 = partial_trace(sv, [1, 2])\n"
            "print('Statevector probabilities:', {k: round(v, 4) for k, v in sv.probabilities_dict().items()})\n"
            "print('Qubit 0 entropy (bits):', round(float(entropy(rho0, base=2)), 4))\n"
        ),
    },
    "stim_surface_decode": {
        "id": "stim_surface_decode",
        "title": {"es": "QEC Real: Surface Code d=5 con Stim + PyMatching", "en": "Real QEC: d=5 Surface Code via Stim + PyMatching"},
        "code": (
            "import numpy as np\n"
            "import stim\n"
            "import pymatching\n\n"
            "p = 0.004\n"
            "circuit = stim.Circuit.generated(\n"
            "    'surface_code:rotated_memory_z',\n"
            "    rounds=5,\n"
            "    distance=5,\n"
            "    after_clifford_depolarization=p,\n"
            "    after_reset_flip_probability=p,\n"
            "    before_measure_flip_probability=p,\n"
            "    before_round_data_depolarization=p,\n"
            ")\n"
            "dem = circuit.detector_error_model(decompose_errors=True)\n"
            "matcher = pymatching.Matching.from_detector_error_model(dem)\n"
            "shots = 2000\n"
            "dets, obs = circuit.compile_detector_sampler(seed=42).sample(shots=shots, separate_observables=True)\n"
            "preds = matcher.decode_batch(dets)\n"
            "fails = int(np.sum(np.any(preds != obs, axis=1)))\n"
            "ok = shots - fails\n"
            "counts = {'Protected (OK)': ok, 'Logical Flip': fails}\n"
            "print(f'd=5, p={p}, shots={shots}: logical error rate = {fails/shots:.4%}')\n"
        ),
    },
    "stim_threshold_mini": {
        "id": "stim_threshold_mini",
        "title": {"es": "Umbral Stim: d=3 vs d=5 (Debajo/Encima)", "en": "Stim Threshold Mini: d=3 vs d=5"},
        "code": (
            "import numpy as np\n"
            "import stim\n"
            "import pymatching\n\n"
            "def logical_err(d, p, shots=2000, seed=7):\n"
            "    c = stim.Circuit.generated(\n"
            "        'surface_code:rotated_memory_z',\n"
            "        rounds=d, distance=d,\n"
            "        after_clifford_depolarization=p,\n"
            "        after_reset_flip_probability=p,\n"
            "        before_measure_flip_probability=p,\n"
            "        before_round_data_depolarization=p,\n"
            "    )\n"
            "    m = pymatching.Matching.from_detector_error_model(c.detector_error_model(decompose_errors=True))\n"
            "    dets, obs = c.compile_detector_sampler(seed=seed).sample(shots=shots, separate_observables=True)\n"
            "    return float(np.mean(np.any(m.decode_batch(dets) != obs, axis=1)))\n\n"
            "labels = ['d3@0.3%', 'd5@0.3%', 'd3@1.5%', 'd5@1.5%']\n"
            "values = [logical_err(3, 0.003), logical_err(5, 0.003), logical_err(3, 0.015), logical_err(5, 0.015)]\n"
            "chart = {'title': 'Stim Logical Error Rate', 'labels': labels, 'values': values}\n"
            "for l, v in zip(labels, values):\n"
            "    print(f'{l}: {v:.4%}')\n"
        ),
    },
    "rabi_drag_pulse": {
        "id": "rabi_drag_pulse",
        "title": {"es": "QCVV: Pulso Rabi Gaussiano vs. DRAG (Transmon 3 Niveles)", "en": "QCVV: Gaussian vs. DRAG Pi-Pulse (3-Level Transmon)"},
        "code": (
            "import math\n"
            "import numpy as np\n\n"
            "T_ns = 8.0\n"
            "steps = 160\n"
            "dt = T_ns / steps\n"
            "t = np.linspace(0.5 * dt, T_ns - 0.5 * dt, steps)\n"
            "sigma = 1.8\n"
            "alpha = -2.0 * math.pi * 0.28  # -280 MHz anharmonicity (rad/ns)\n\n"
            "gauss = np.exp(-0.5 * ((t - T_ns / 2.0) / sigma) ** 2)\n"
            "gauss -= gauss[0]\n"
            "omega_i = gauss * (math.pi / float(np.sum(gauss) * dt))\n"
            "d_omega_i = np.gradient(omega_i, dt)\n\n"
            "s2 = math.sqrt(2.0)\n"
            "H0 = np.diag([0.0, 0.0, alpha]).astype(complex)\n"
            "HI = 0.5 * np.array([[0, 1, 0], [1, 0, s2], [0, s2, 0]], dtype=complex)\n"
            "HQ = 0.5 * np.array([[0, -1j, 0], [1j, 0, -1j * s2], [0, 1j * s2, 0]], dtype=complex)\n\n"
            "def run_pulse(lam: float) -> tuple[float, float]:\n"
            "    omega_q = -(lam / alpha) * d_omega_i\n"
            "    psi = np.array([1.0, 0.0, 0.0], dtype=complex)\n"
            "    for oi, oq in zip(omega_i, omega_q):\n"
            "        H = H0 + float(oi) * HI + float(oq) * HQ\n"
            "        evals, vecs = np.linalg.eigh(H)\n"
            "        psi = vecs @ (np.exp(-1j * evals * dt) * (vecs.conj().T @ psi))\n"
            "    probs = np.abs(psi) ** 2\n"
            "    return float(probs[1]), float(probs[2])\n\n"
            "g_p1, g_p2 = run_pulse(0.0)\n"
            "d_p1, d_p2 = run_pulse(0.5)\n"
            "print(f'Gaussian (lam=0.0): P(|1>)={g_p1:.6f}, leakage P(|2>)={g_p2:.6e}')\n"
            "print(f'DRAG     (lam=0.5): P(|1>)={d_p1:.6f}, leakage P(|2>)={d_p2:.6e}')\n"
            "chart = {\n"
            "    'title': 'Transmon Pi-Pulse: Gaussian vs DRAG',\n"
            "    'labels': ['Gauss P(|1>)', 'DRAG P(|1>)', 'Gauss Leak', 'DRAG Leak'],\n"
            "    'values': [g_p1, d_p1, g_p2, d_p2],\n"
            "}\n"
        ),
    },
    "rb_decay_fit": {
        "id": "rb_decay_fit",
        "title": {"es": "QCVV: Randomized Benchmarking (RB) y Ajuste EPC", "en": "QCVV: Randomized Benchmarking (RB) & EPC Fit"},
        "code": (
            "import math\n"
            "import numpy as np\n\n"
            "H = np.array([[1, 1], [1, -1]], dtype=complex) / math.sqrt(2.0)\n"
            "S = np.array([[1, 0], [0, 1j]], dtype=complex)\n\n"
            "def norm_u(U: np.ndarray) -> np.ndarray:\n"
            "    for x in U.flat:\n"
            "        if abs(x) > 1e-6:\n"
            "            return U * (abs(x) / x)\n"
            "    return U\n\n"
            "cliffords = [np.eye(2, dtype=complex)]\n"
            "queue = [cliffords[0]]\n"
            "while queue:\n"
            "    cur = queue.pop(0)\n"
            "    for g in (H, S):\n"
            "        cand = norm_u(g @ cur)\n"
            "        if not any(np.allclose(cand, u, atol=1e-7) for u in cliffords):\n"
            "            cliffords.append(cand)\n"
            "            queue.append(cand)\n\n"
            "p_true = 0.985\n"
            "rng = np.random.default_rng(42)\n"
            "lengths = [1, 5, 10, 20, 40, 60]\n"
            "survivals = []\n"
            "for m in lengths:\n"
            "    f_vals = []\n"
            "    for _ in range(30):\n"
            "        rho = np.array([[1.0, 0.0], [0.0, 0.0]], dtype=complex)\n"
            "        u_tot = np.eye(2, dtype=complex)\n"
            "        for idx in rng.integers(0, len(cliffords), size=m):\n"
            "            u = cliffords[int(idx)]\n"
            "            u_tot = u @ u_tot\n"
            "            rho = p_true * (u @ rho @ u.conj().T) + (1.0 - p_true) * 0.5 * np.eye(2)\n"
            "        u_inv = u_tot.conj().T\n"
            "        rho = p_true * (u_inv @ rho @ u_inv.conj().T) + (1.0 - p_true) * 0.5 * np.eye(2)\n"
            "        f_vals.append(float(np.real(rho[0, 0])))\n"
            "    survivals.append(float(np.mean(f_vals)))\n\n"
            "slope, _ = np.polyfit(lengths, np.log(np.clip(np.array(survivals) - 0.5, 1e-6, 1.0)), 1)\n"
            "p_fit = math.exp(float(slope))\n"
            "epc_fit = (1.0 - p_fit) / 2.0\n"
            "print(f'1Q Clifford group size: {len(cliffords)}')\n"
            "print(f'True p={p_true:.4f} (EPC={(1-p_true)/2:.5f}) | Fitted p={p_fit:.4f} (EPC={epc_fit:.5f})')\n"
            "chart = {\n"
            "    'title': '1Q Clifford RB Survival F(m)',\n"
            "    'labels': [f'm={m}' for m in lengths],\n"
            "    'values': survivals,\n"
            "}\n"
        ),
    },
    "classical_shadows_pauli": {
        "id": "classical_shadows_pauli",
        "title": {"es": "QIT: Classical Shadows de Pauli sobre GHZ-3", "en": "QIT: Pauli Classical Shadows on 3-Qubit GHZ"},
        "code": (
            "import math\n"
            "import numpy as np\n"
            "from qiskit import QuantumCircuit\n"
            "from qiskit.quantum_info import SparsePauliOp, Statevector\n\n"
            "qc = QuantumCircuit(3)\n"
            "qc.h(0)\n"
            "qc.cx(0, 1)\n"
            "qc.cx(1, 2)\n"
            "sv = Statevector.from_instruction(qc)\n\n"
            "H = np.array([[1, 1], [1, -1]], dtype=complex) / math.sqrt(2.0)\n"
            "Sdg = np.array([[1, 0], [0, -1j]], dtype=complex)\n"
            "rot_1q = {'X': H, 'Y': H @ Sdg, 'Z': np.eye(2, dtype=complex)}\n\n"
            "rng = np.random.default_rng(7)\n"
            "n_shots, k_groups = 1500, 15\n"
            "bases_list = ['X', 'Y', 'Z']\n"
            "shots = []\n"
            "for _ in range(n_shots):\n"
            "    b_str = [bases_list[int(i)] for i in rng.integers(0, 3, size=3)]\n"
            "    u_rot = np.kron(np.kron(rot_1q[b_str[0]], rot_1q[b_str[1]]), rot_1q[b_str[2]])\n"
            "    probs = np.abs(u_rot @ sv.data) ** 2\n"
            "    probs /= np.sum(probs)\n"
            "    idx = int(rng.choice(8, p=probs))\n"
            "    bits = [(idx >> 2) & 1, (idx >> 1) & 1, idx & 1]\n"
            "    shots.append((b_str, bits))\n\n"
            "def shadow_expectation(pauli: str) -> float:\n"
            "    # Qiskit ordering q2 q1 q0 vs index q0 q1 q2: use same order here\n"
            "    vals = []\n"
            "    for b_str, bits in shots:\n"
            "        est = 1.0\n"
            "        for q, p_char in enumerate(pauli):\n"
            "            if p_char == 'I':\n"
            "                continue\n"
            "            if b_str[q] != p_char:\n"
            "                est = 0.0\n"
            "                break\n"
            "            est *= 3.0 * (1.0 if bits[q] == 0 else -1.0)\n"
            "        vals.append(est)\n"
            "    chunks = np.array_split(np.array(vals, dtype=float), k_groups)\n"
            "    return float(np.median([np.mean(c) for c in chunks]))\n\n"
            "targets = ['ZZI', 'IZZ', 'ZIZ', 'XXX', 'XYY']\n"
            "chart_labels, chart_vals = [], []\n"
            "for p in targets:\n"
            "    exact = float(np.real(sv.expectation_value(SparsePauliOp(p))))\n"
            "    est = shadow_expectation(p)\n"
            "    print(f'{p}: exact={exact:+.3f} | shadow={est:+.3f}')\n"
            "    chart_labels.append(f'|{p}|')\n"
            "    chart_vals.append(abs(est))\n"
            "chart = {'title': 'Classical Shadows |<P>| Estimates', 'labels': chart_labels, 'values': chart_vals}\n"
        ),
    },
    "mps_svd_truncation": {
        "id": "mps_svd_truncation",
        "title": {"es": "Tensor Networks: Compresión MPS y Truncamiento SVD", "en": "Tensor Networks: MPS Compression & SVD Truncation"},
        "code": (
            "import math\n"
            "import numpy as np\n"
            "from qiskit import QuantumCircuit\n"
            "from qiskit.quantum_info import Statevector\n\n"
            "def compress_mps_fidelity(psi: np.ndarray, n: int, max_chi: int) -> float:\n"
            "    rem = psi.reshape(1, 2 ** n)\n"
            "    bond_l = 1\n"
            "    tensors = []\n"
            "    for q in range(n - 1):\n"
            "        mat = rem.reshape(bond_l * 2, 2 ** (n - 1 - q))\n"
            "        u, s, vh = np.linalg.svd(mat, full_matrices=False)\n"
            "        k = min(max_chi, len(s))\n"
            "        u = u[:, :k]\n"
            "        rem = np.diag(s[:k]) @ vh[:k, :]\n"
            "        tensors.append(u.reshape(bond_l, 2, k))\n"
            "        bond_l = k\n"
            "    tensors.append(rem.reshape(bond_l, 2, 1))\n"
            "    rec = np.array([[1.0]], dtype=complex)\n"
            "    for t in tensors:\n"
            "        rec = np.tensordot(rec, t, axes=([-1], [0]))\n"
            "    rec_vec = rec.reshape(-1)\n"
            "    rec_vec /= np.linalg.norm(rec_vec)\n"
            "    return float(abs(np.vdot(psi, rec_vec)) ** 2)\n\n"
            "qc = QuantumCircuit(6)\n"
            "for i in range(6):\n"
            "    qc.ry(0.4 + 0.1 * i, i)\n"
            "for i in range(5):\n"
            "    qc.cx(i, i + 1)\n"
            "psi_area = Statevector.from_instruction(qc).data\n"
            "rng = np.random.default_rng(9)\n"
            "psi_vol = rng.normal(size=64) + 1j * rng.normal(size=64)\n"
            "psi_vol /= np.linalg.norm(psi_vol)\n\n"
            "labels, vals = [], []\n"
            "for chi in (1, 2, 4):\n"
            "    fa = compress_mps_fidelity(psi_area, 6, chi)\n"
            "    fv = compress_mps_fidelity(psi_vol, 6, chi)\n"
            "    print(f'chi={chi}: Area-Law Fid={fa:.4f} | Haar-Random Fid={fv:.4f}')\n"
            "    labels.extend([f'Area(X={chi})', f'Haar(X={chi})'])\n"
            "    vals.extend([fa, fv])\n"
            "chart = {'title': 'MPS Fidelity vs Bond Dimension chi', 'labels': labels, 'values': vals}\n"
        ),
    },
    "qre_ftqc_estimator": {
        "id": "qre_ftqc_estimator",
        "title": {"es": "FTQC: Estimador de Recursos QRE (Surface vs. qLDPC)", "en": "FTQC: Resource Estimator QRE (Surface vs. qLDPC)"},
        "code": (
            "import math\n\n"
            "def estimate_surface(logical_qubits: int, t_gates: float, p_phys: float = 1e-3, p_th: float = 1e-2) -> tuple[int, int, float]:\n"
            "    # Budget split: logical ops ~ 3 * t_gates\n"
            "    per_op_eps = 0.01 / max(1.0, 3.0 * t_gates * logical_qubits)\n"
            "    d = 3\n"
            "    while 0.1 * ((p_phys / p_th) ** ((d + 1) / 2.0)) > per_op_eps:\n"
            "        d += 2\n"
            "    algo_phys = int(logical_qubits * 2 * (d ** 2) * 1.5)\n"
            "    factory_phys = 12 * 2 * (d ** 2)  # stylized multi-factory T budget\n"
            "    runtime_hours = (t_gates * d * 1e-6) / 3600.0\n"
            "    return d, algo_phys + factory_phys, runtime_hours\n\n"
            "def estimate_qldpc_gross(logical_qubits: int, t_gates: float, d_surf: int) -> int:\n"
            "    # Gross code [[144,12,12]] uses 288 physical qubits per 12 logical (24 phys/logical)\n"
            "    blocks = math.ceil(logical_qubits / 12)\n"
            "    algo_phys = blocks * 288 * 2  # x2 routing/ancilla patches\n"
            "    cultivation_phys = 4 * 2 * (d_surf ** 2)\n"
            "    return algo_phys + cultivation_phys\n\n"
            "workloads = [('FeMoCo (100L, 1e10 T)', 100, 1e10), ('RSA-2048 (4096L, 3e9 T)', 4096, 3e9)]\n"
            "labels, vals = [], []\n"
            "for name, lq, tg in workloads:\n"
            "    d, surf_q, hrs = estimate_surface(lq, tg)\n"
            "    qldpc_q = estimate_qldpc_gross(lq, tg, d)\n"
            "    print(f'{name}: Surface d={d} -> {surf_q:,} phys ({hrs:.2f}h) | qLDPC+Cult -> {qldpc_q:,} phys')\n"
            "    short = name.split()[0]\n"
            "    labels.extend([f'{short} Surf (k)', f'{short} qLDPC (k)'])\n"
            "    vals.extend([surf_q / 1000.0, qldpc_q / 1000.0])\n"
            "chart = {'title': 'Physical Qubits (Thousands): Surface vs qLDPC', 'labels': labels, 'values': vals}\n"
        ),
    },
    "qae_finance_pricing": {
        "id": "qae_finance_pricing",
        "title": {"es": "FTQC Finanzas: Valoración de Opción Call con QAE", "en": "FTQC Finance: European Call Pricing via QAE"},
        "code": (
            "import math\n"
            "import numpy as np\n"
            "from qiskit import QuantumCircuit\n"
            "from qiskit.quantum_info import Statevector\n\n"
            "# Discretized 8-point asset prices S_T and lognormal-like probabilities\n"
            "prices = np.linspace(80.0, 120.0, 8)\n"
            "probs = np.array([0.05, 0.10, 0.16, 0.22, 0.20, 0.14, 0.08, 0.05])\n"
            "probs /= probs.sum()\n"
            "strike = 100.0\n"
            "payoffs = np.maximum(prices - strike, 0.0)\n"
            "max_pay = float(np.max(payoffs))\n"
            "norm_pay = payoffs / max_pay\n"
            "exact_exp = float(np.sum(probs * payoffs))\n\n"
            "# Build 4-qubit A operator preparing sum sqrt(p_i)|i>(sqrt(1-f_i)|0> + sqrt(f_i)|1>)\n"
            "target_vec = np.zeros(16, dtype=complex)\n"
            "for i in range(8):\n"
            "    target_vec[i] = math.sqrt(probs[i] * (1.0 - norm_pay[i]))      # anc=0\n"
            "    target_vec[8 + i] = math.sqrt(probs[i] * norm_pay[i])          # anc=1\n\n"
            "qc_a = QuantumCircuit(4)\n"
            "qc_a.prepare_state(target_vec, [0, 1, 2, 3])\n"
            "sv_a = Statevector.from_instruction(qc_a).data\n"
            "a_true = float(np.sum(probs * norm_pay))\n"
            "theta_a = math.asin(math.sqrt(a_true))\n"
            "print(f'Exact normalized payoff a={a_true:.5f}, Expected Call=${exact_exp:.4f}')\n\n"
            "def grover_step(psi: np.ndarray) -> np.ndarray:\n"
            "    # S_chi: phase flip on ancilla == 1 (indices 8..15)\n"
            "    s = psi.copy()\n"
            "    s[8:] *= -1.0\n"
            "    # S_0 reflection about |sv_a>: 2|sv_a><sv_a| - I\n"
            "    return 2.0 * np.vdot(sv_a, s) * sv_a - s\n\n"
            "psi = sv_a.copy()\n"
            "labels, vals = [], []\n"
            "for k in range(4):\n"
            "    p1 = float(np.sum(np.abs(psi[8:]) ** 2))\n"
            "    theory_p1 = math.sin((2 * k + 1) * theta_a) ** 2\n"
            "    print(f'k={k} Grover Q^k: P(anc=1)={p1:.5f} (theory {theory_p1:.5f})')\n"
            "    labels.append(f'k={k} P(1)')\n"
            "    vals.append(p1)\n"
            "    psi = grover_step(psi)\n"
            "chart = {'title': 'QAE Amplification P(anc=1) = sin^2((2k+1)theta)', 'labels': labels, 'values': vals}\n"
        ),
    },
    "qiskit2_primitives_v2": {
        "id": "qiskit2_primitives_v2",
        "title": {"es": "Qiskit 2.x: Primitivas StatevectorSampler y StatevectorEstimator", "en": "Qiskit 2.x: StatevectorSampler & StatevectorEstimator Primitives"},
        "code": (
            "from qiskit import QuantumCircuit, qasm3\n"
            "from qiskit.primitives import StatevectorSampler, StatevectorEstimator\n"
            "from qiskit.quantum_info import SparsePauliOp\n\n"
            "qc = QuantumCircuit(2)\n"
            "qc.h(0)\n"
            "qc.cx(0, 1)\n\n"
            "# 1) EstimatorV2 computes expectation values <psi|H|psi>\n"
            "hamiltonian = SparsePauliOp.from_list([('ZZ', 0.8), ('XX', 0.5)])\n"
            "estimator = StatevectorEstimator()\n"
            "exp_val = float(estimator.run([(qc, hamiltonian)]).result()[0].data.evs)\n"
            "print(f'Estimator <0.8 ZZ + 0.5 XX> on Bell = {exp_val:.4f}')\n\n"
            "# 2) SamplerV2 samples bitstring counts from measured circuits\n"
            "qc_meas = qc.copy()\n"
            "qc_meas.measure_all()\n"
            "sampler = StatevectorSampler(seed=42)\n"
            "counts = sampler.run([qc_meas], shots=1024).result()[0].data.meas.get_counts()\n"
            "print('Sampler counts:', counts)\n"
            "print('OpenQASM 3 snippet:\\n' + qasm3.dumps(qc_meas))\n"
        ),
    },
    "qsvt_1q_qsp": {
        "id": "qsvt_1q_qsp",
        "title": {"es": "QSVT/QSP: Polinomio de Chebyshev en 1 Qubit", "en": "QSVT/QSP: 1-Qubit Chebyshev Polynomial Signal Processing"},
        "code": (
            "import math\n"
            "import numpy as np\n"
            "from qiskit import QuantumCircuit\n"
            "from qiskit.quantum_info import Statevector\n\n"
            "def qsp_chebyshev_t3(a: float) -> float:\n"
            "    theta = -2.0 * math.acos(max(-1.0, min(1.0, a)))\n"
            "    qc = QuantumCircuit(1)\n"
            "    for _ in range(3):\n"
            "        qc.rx(theta, 0)\n"
            "    sv = Statevector.from_instruction(qc).data\n"
            "    return float(np.real(sv[0]))\n\n"
            "a_vals = np.linspace(-1.0, 1.0, 9)\n"
            "labels, vals = [], []\n"
            "for a in a_vals:\n"
            "    approx = qsp_chebyshev_t3(float(a))\n"
            "    exact = 4.0 * (a ** 3) - 3.0 * a\n"
            "    print(f'a={a:+.2f} -> QSP Re(<0|U|0>)={approx:+.4f} | T_3(a)={exact:+.4f}')\n"
            "    labels.append(f'{a:+.2f}')\n"
            "    vals.append(abs(approx))\n"
            "chart = {'title': '|T_3(a)| Polynomial Magnitude via 1-Qubit QSP', 'labels': labels, 'values': vals}\n"
        ),
    },
    "qldpc_parity_check": {
        "id": "qldpc_parity_check",
        "title": {"es": "Frontera qLDPC: Tasa k/n vs. Surface Code", "en": "qLDPC Frontier: Encoding Rate k/n vs. Surface Code"},
        "code": (
            "import math\n"
            "import numpy as np\n\n"
            "d_surf = 13\n"
            "surf_total_12L = 12 * 2 * (d_surf ** 2)\n"
            "gross_total_12L = 144 + 144\n\n"
            "n_half = 9\n"
            "S = np.roll(np.eye(n_half, dtype=int), 1, axis=1)\n"
            "A = (np.eye(n_half, dtype=int) + S + np.linalg.matrix_power(S, 3)) % 2\n"
            "print(f'Toy check row weight = {int(A[0].sum())} (low-density!)')\n"
            "print(f'Surface [[169,1,13]] x12: {surf_total_12L} physical qubits (rate k/n={1/169:.4f})')\n"
            "print(f'Gross qLDPC [[144,12,12]]: {gross_total_12L} physical qubits (rate k/n={12/144:.4f})')\n"
            "print(f'Compression factor = {surf_total_12L / gross_total_12L:.1f}x')\n"
            "chart = {\n"
            "    'title': 'Physical Qubits for 12 Logical Qubits (d~12-13)',\n"
            "    'labels': ['Surface x12', 'Gross qLDPC'],\n"
            "    'values': [surf_total_12L, gross_total_12L],\n"
            "}\n"
        ),
    },
    "trotter_vs_exact": {
        "id": "trotter_vs_exact",
        "title": {"es": "Química: Trotter 1er vs. 2do Orden (Strang) en XX+ZZ", "en": "Chemistry: 1st vs. 2nd-Order Trotter Error on XX+ZZ"},
        "code": (
            "import math\n"
            "import numpy as np\n"
            "from qiskit import QuantumCircuit\n"
            "from qiskit.quantum_info import Operator, SparsePauliOp\n\n"
            "H_op = SparsePauliOp.from_list([('XX', 1.0), ('ZZ', 0.7), ('ZI', 0.4)])\n"
            "H_mat = H_op.to_matrix()\n"
            "t_total = 1.2\n"
            "evals, vecs = np.linalg.eigh(H_mat)\n"
            "U_exact = vecs @ np.diag(np.exp(-1j * evals * t_total)) @ vecs.conj().T\n\n"
            "def trotter_order1(steps: int) -> np.ndarray:\n"
            "    dt = t_total / steps\n"
            "    qc = QuantumCircuit(2)\n"
            "    for _ in range(steps):\n"
            "        qc.rxx(2.0 * dt, 0, 1)\n"
            "        qc.rzz(2.0 * 0.7 * dt, 0, 1)\n"
            "        qc.rz(2.0 * 0.4 * dt, 1)\n"
            "    return Operator(qc).data\n\n"
            "def trotter_order2(steps: int) -> np.ndarray:\n"
            "    dt = t_total / steps\n"
            "    qc = QuantumCircuit(2)\n"
            "    for _ in range(steps):\n"
            "        qc.rxx(dt, 0, 1)\n"
            "        qc.rzz(0.7 * dt, 0, 1)\n"
            "        qc.rz(2.0 * 0.4 * dt, 1)\n"
            "        qc.rzz(0.7 * dt, 0, 1)\n"
            "        qc.rxx(dt, 0, 1)\n"
            "    return Operator(qc).data\n\n"
            "labels, vals = [], []\n"
            "for r in (2, 4, 8):\n"
            "    e1 = float(np.linalg.norm(U_exact - trotter_order1(r), ord=2))\n"
            "    e2 = float(np.linalg.norm(U_exact - trotter_order2(r), ord=2))\n"
            "    print(f'r={r}: 1st-order err={e1:.5f} | 2nd-order Strang err={e2:.5f}')\n"
            "    labels.extend([f'O1(r={r})', f'O2(r={r})'])\n"
            "    vals.extend([e1, e2])\n"
            "chart = {'title': 'Trotter Spectral Error ||U_exact - U_trot||', 'labels': labels, 'values': vals}\n"
        ),
    },
    "transpile_sabre_routing": {
        "id": "transpile_sabre_routing",
        "title": {"es": "Compilación: Transpilación ISA y Routing SABRE Lineal", "en": "Compilation: ISA Transpilation & Linear SABRE Routing"},
        "code": (
            "from qiskit import QuantumCircuit, transpile\n\n"
            "qc = QuantumCircuit(4)\n"
            "qc.h(0)\n"
            "qc.cx(0, 3)\n"
            "qc.cx(1, 3)\n"
            "qc.cx(0, 2)\n"
            "qc.t(2)\n"
            "qc.cx(2, 3)\n\n"
            "linear_coupling = [[0, 1], [1, 0], [1, 2], [2, 1], [2, 3], [3, 2]]\n"
            "basis = ['rz', 'sx', 'x', 'cz']\n\n"
            "t_opt0 = transpile(qc, basis_gates=basis, coupling_map=linear_coupling, optimization_level=0, seed_transpiler=42)\n"
            "t_opt3 = transpile(qc, basis_gates=basis, coupling_map=linear_coupling, optimization_level=3, seed_transpiler=42)\n\n"
            "c0 = t_opt0.count_ops().get('cz', 0)\n"
            "c3 = t_opt3.count_ops().get('cz', 0)\n"
            "print(f'Abstract depth={qc.depth()}, 2Q={qc.count_ops().get(\"cx\", 0)}')\n"
            "print(f'Opt-0 linear ISA: depth={t_opt0.depth()}, cz_count={c0}')\n"
            "print(f'Opt-3 SABRE ISA : depth={t_opt3.depth()}, cz_count={c3}')\n"
            "chart = {'title': '2Q Gate Count (cz) Across Opt Levels', 'labels': ['Opt 0', 'Opt 3 (SABRE)'], 'values': [c0, c3]}\n"
        ),
    },
    "pqc_parameter_shift": {
        "id": "pqc_parameter_shift",
        "title": {"es": "QML: Gradiente Exacto por Parameter-Shift vs. Shot Noise", "en": "QML: Exact Parameter-Shift Gradient vs. Shot Noise"},
        "code": (
            "import math\n"
            "import numpy as np\n"
            "from qiskit import QuantumCircuit\n"
            "from qiskit.quantum_info import Pauli, Statevector\n\n"
            "Z = Pauli('Z')\n"
            "def exp_z(theta: float) -> float:\n"
            "    qc = QuantumCircuit(1)\n"
            "    qc.ry(theta, 0)\n"
            "    return float(np.real(Statevector.from_instruction(qc).expectation_value(Z)))\n\n"
            "theta = 0.85\n"
            "exact_grad = -math.sin(theta)\n"
            "param_shift = 0.5 * (exp_z(theta + math.pi / 2.0) - exp_z(theta - math.pi / 2.0))\n\n"
            "rng = np.random.default_rng(11)\n"
            "shots = 500\n"
            "p_plus = 0.5 * (1.0 + exp_z(theta + 1e-4))\n"
            "p_minus = 0.5 * (1.0 + exp_z(theta))\n"
            "noisy_p = (2.0 * rng.binomial(shots, p_plus) / shots) - 1.0\n"
            "noisy_m = (2.0 * rng.binomial(shots, p_minus) / shots) - 1.0\n"
            "fd_noisy = (noisy_p - noisy_m) / 1e-4\n\n"
            "print(f'Exact d<Z>/dtheta      = {exact_grad:+.6f}')\n"
            "print(f'Parameter-Shift (±pi/2)= {param_shift:+.6f}')\n"
            "print(f'Finite diff (1e-4, 500 shots) = {fd_noisy:+.2f} (shot noise blow-up!)')\n"
        ),
    },
    "choi_channel_diamond": {
        "id": "choi_channel_diamond",
        "title": {"es": "QIT: Matriz de Choi J(E) y Cota de Helstrom", "en": "QIT: Choi Matrix J(E) & Helstrom Bound"},
        "code": (
            "import math\n"
            "import numpy as np\n\n"
            "gamma = 0.35\n"
            "K0 = np.array([[1.0, 0.0], [0.0, math.sqrt(1.0 - gamma)]], dtype=complex)\n"
            "K1 = np.array([[0.0, math.sqrt(gamma)], [0.0, 0.0]], dtype=complex)\n\n"
            "phi_plus = np.array([1.0, 0.0, 0.0, 1.0], dtype=complex) / math.sqrt(2.0)\n"
            "bell_dm = np.outer(phi_plus, phi_plus.conj())\n"
            "I2 = np.eye(2, dtype=complex)\n"
            "choi = np.zeros((4, 4), dtype=complex)\n"
            "for K in (K0, K1):\n"
            "    op = np.kron(I2, K)\n"
            "    choi += op @ bell_dm @ op.conj().T\n"
            "choi *= 2.0\n\n"
            "evals = np.linalg.eigvalsh(choi)\n"
            "print('Choi eigenvalues (must be >= 0 for CP):', np.round(evals, 5))\n\n"
            "rho0 = np.array([[1.0, 0.0], [0.0, 0.0]], dtype=complex)\n"
            "rho1 = np.array([[0.5, 0.5], [0.5, 0.5]], dtype=complex)\n"
            "trace_dist = 0.5 * float(np.sum(np.abs(np.linalg.eigvalsh(rho0 - rho1))))\n"
            "p_helstrom = 0.5 * (1.0 + trace_dist)\n"
            "print(f'Trace distance D(|0>,|+>) = {trace_dist:.4f} | Helstrom P_succ = {p_helstrom:.4f}')\n"
        ),
    },
    "entropies_holevo": {
        "id": "entropies_holevo",
        "title": {"es": "QIT: Entropía Condicional Negativa y Cota de Holevo", "en": "QIT: Negative Conditional Entropy & Holevo Bound"},
        "code": (
            "import math\n"
            "import numpy as np\n"
            "from qiskit import QuantumCircuit\n"
            "from qiskit.quantum_info import DensityMatrix, entropy, partial_trace\n\n"
            "qc = QuantumCircuit(2)\n"
            "qc.h(0)\n"
            "qc.cx(0, 1)\n"
            "rho_ab = DensityMatrix.from_instruction(qc)\n"
            "rho_a = partial_trace(rho_ab, [1])\n"
            "rho_b = partial_trace(rho_ab, [0])\n\n"
            "s_ab = float(entropy(rho_ab, base=2))\n"
            "s_a = float(entropy(rho_a, base=2))\n"
            "s_b = float(entropy(rho_b, base=2))\n"
            "cond_a_given_b = s_ab - s_b\n"
            "mutual_info = s_a + s_b - s_ab\n\n"
            "print(f'Bell S(AB)={s_ab:.3f} bits | S(A)={s_a:.3f} bits | S(B)={s_b:.3f} bits')\n"
            "print(f'Conditional S(A|B) = {cond_a_given_b:+.3f} bits (strictly negative -> entanglement!)')\n"
            "print(f'Quantum Mutual Information I(A:B) = {mutual_info:.3f} bits')\n\n"
            "rho_avg = 0.5 * np.array([[1, 0], [0, 0]], dtype=complex) + 0.5 * np.array([[0.5, 0.5], [0.5, 0.5]], dtype=complex)\n"
            "chi = float(entropy(DensityMatrix(rho_avg), base=2))\n"
            "print(f'Holevo chi({{|0>,|+>}}) = {chi:.4f} bits < 1.0 bit')\n"
        ),
    },
    "qpu_heavy_hex_transpile": {
        "id": "qpu_heavy_hex_transpile",
        "title": {
            "es": "QPU Real: Transpilación Heavy-Hex, SciPy expm y Ruido T1/T2",
            "en": "Realistic QPU: Heavy-Hex Transpilation, SciPy expm & T1/T2 Noise",
        },
        "code": (
            "import numpy as np\n"
            "from scipy.linalg import expm\n"
            "from qiskit import QuantumCircuit, transpile\n"
            "from qiskit_aer import AerSimulator\n"
            "from quanta_hw import build_qpu_coupling_map, build_qpu_noise_model, get_qpu_profile\n\n"
            "Y = np.array([[0.0, -1j], [1j, 0.0]], dtype=complex)\n"
            "U_ry = expm(-1j * (np.pi / 4.0) * Y)  # Exact exp(-i (pi/4) Y) = Ry(pi/2)\n"
            "print('SciPy expm matches Ry(pi/2)?:', np.allclose(U_ry @ [1, 0], [np.cos(np.pi / 4), np.sin(np.pi / 4)]))\n\n"
            "prof = get_qpu_profile('heron_heavy_hex_12q')\n"
            "cm = build_qpu_coupling_map('heron_heavy_hex_12q')\n"
            "nm = build_qpu_noise_model('heron_heavy_hex_12q')\n\n"
            "qc = QuantumCircuit(4, 4)\n"
            "qc.h(0)\n"
            "qc.cx(0, 3)\n"
            "qc.cx(3, 1)\n"
            "qc.cx(1, 2)\n"
            "qc.measure([0, 1, 2, 3], [0, 1, 2, 3])\n\n"
            "isa = transpile(qc, coupling_map=cm, basis_gates=prof['basis_gates'], optimization_level=3, seed_transpiler=42)\n"
            "ideal_counts = AerSimulator().run(qc, shots=1024, seed_simulator=42).result().get_counts()\n"
            "noisy_counts = AerSimulator(noise_model=nm).run(isa, shots=1024, seed_simulator=42).result().get_counts()\n"
            "p_ideal = (ideal_counts.get('0000', 0) + ideal_counts.get('1111', 0)) / 1024.0\n"
            "p_noisy = (noisy_counts.get('0000', 0) + noisy_counts.get('1111', 0)) / 1024.0\n"
            "print(f'ISA depth={isa.depth()} | cz_count={isa.count_ops().get(\"cz\", 0)}')\n"
            "print(f'GHZ-4 fidelity proxy (0000+1111): ideal={p_ideal:.3f} vs Heron Heavy-Hex={p_noisy:.3f}')\n"
            "chart = {'title': 'GHZ-4 Target Prob (Ideal vs Heron Heavy-Hex)', 'labels': ['Ideal', 'Heavy-Hex Noisy'], 'values': [p_ideal, p_noisy]}\n"
        ),
    },
}
