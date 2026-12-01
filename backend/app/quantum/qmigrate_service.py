"""Interactive Qiskit 0.x/1.x -> 2.x code and notebook migration service powered by src/qmigrate."""

from __future__ import annotations

import difflib
import json
from typing import Any, Literal

from pydantic import BaseModel, Field

from app.quantum.sandbox import SandboxResponse


class QmigrateUnavailableError(RuntimeError):
    """Raised when the qmigrate package is unavailable in this runtime."""


def _load_qmigrate_engine() -> tuple[Any, Any]:
    try:
        from qmigrate.engine import migrate_notebook_text, migrate_source
    except ImportError as exc:
        raise QmigrateUnavailableError(
            "qmigrate package is not installed in the backend environment."
        ) from exc
    return migrate_notebook_text, migrate_source

QMIGRATE_PRESETS: dict[str, dict[str, Any]] = {
    "legacy_grover": {
        "id": "legacy_grover",
        "mode": "python",
        "title": {
            "es": "Grover 2-Qubits (Qiskit 0.x -> 2.x Ejecutable)",
            "en": "2-Qubit Grover (Qiskit 0.x -> Runnable 2.x)",
        },
        "description": {
            "es": "Migra Aer, .cnot(), qasm_simulator y execute() a qiskit_aer.AerSimulator y transpile(), listo para verificar en Sandbox.",
            "en": "Migrates Aer, .cnot(), qasm_simulator, and execute() to qiskit_aer.AerSimulator + transpile(), ready to verify in Sandbox.",
        },
        "tags": ["execute", "Aer", "cnot", "transpile"],
        "code": (
            'from qiskit import ClassicalRegister, QuantumCircuit, QuantumRegister, execute, Aer\n\n'
            'qr = QuantumRegister(2, "q")\n'
            'cr = ClassicalRegister(2, "c")\n'
            'qc = QuantumCircuit(qr, cr)\n\n'
            '# Uniform superposition + Oracle for |11> + Diffuser\n'
            'qc.h([0, 1])\n'
            'qc.h(1); qc.cnot(0, 1); qc.h(1)\n'
            'qc.h([0, 1]); qc.x([0, 1])\n'
            'qc.h(1); qc.cnot(0, 1); qc.h(1)\n'
            'qc.x([0, 1]); qc.h([0, 1])\n'
            'qc.measure(qr, cr)\n\n'
            'backend = Aer.get_backend("qasm_simulator")\n'
            'job = execute(qc, backend, shots=512, seed_simulator=42)\n'
            'counts = job.result().get_counts()\n'
            'print("Grover 2Q counts:", counts)\n'
        ),
    },
    "legacy_teleportation": {
        "id": "legacy_teleportation",
        "mode": "python",
        "title": {
            "es": "Teletransportación Dinámica (c_if -> if_test)",
            "en": "Dynamic Teleportation (c_if -> if_test)",
        },
        "description": {
            "es": "Reescribe bloques condicionales legacy .c_if(), .cnot(), qiskit.tools.visualization y execute() a control de flujo dinámico Qiskit 2.x.",
            "en": "Rewrites legacy .c_if() gates, .cnot(), qiskit.tools.visualization, and execute() into Qiskit 2.x dynamic if_test blocks.",
        },
        "tags": ["c_if", "if_test", "teleportation", "Aer"],
        "code": (
            'from qiskit import ClassicalRegister, QuantumCircuit, QuantumRegister, execute, Aer\n'
            'from qiskit.tools.visualization import plot_histogram\n\n'
            'qr = QuantumRegister(3, name="q")\n'
            'crz = ClassicalRegister(1, name="crz")\n'
            'crx = ClassicalRegister(1, name="crx")\n'
            'qc = QuantumCircuit(qr, crz, crx)\n\n'
            'qc.h(0)\n'
            'qc.h(1)\n'
            'qc.cnot(1, 2)\n'
            'qc.cnot(0, 1)\n'
            'qc.h(0)\n'
            'qc.measure(0, crz)\n'
            'qc.measure(1, crx)\n'
            'qc.x(2).c_if(crx, 1)\n'
            'qc.z(2).c_if(crz, 1)\n\n'
            'backend = Aer.get_backend("qasm_simulator")\n'
            'job = execute(qc, backend, shots=512, seed_simulator=42)\n'
            'print("Teleportation counts:", job.result().get_counts())\n'
        ),
    },
    "legacy_vqe_primitives": {
        "id": "legacy_vqe_primitives",
        "mode": "python",
        "title": {
            "es": "Primitivas V1, Opflow & IBMQ (Revisión Manual)",
            "en": "V1 Primitives, Opflow & IBMQ (Manual Review)",
        },
        "description": {
            "es": "Ilustra hallazgos mixtos: reglas automáticas junto con APIs retiradas (qiskit.opflow, Estimator V1, IBMQ) que exigen refactorización manual a V2 PUBs.",
            "en": "Demonstrates mixed findings: automatic rewrites plus retired APIs (qiskit.opflow, Estimator V1, IBMQ) requiring manual V2 PUB refactoring.",
        },
        "tags": ["opflow", "Estimator", "IBMQ", "manual-review"],
        "code": (
            'from qiskit import QuantumCircuit, IBMQ\n'
            'from qiskit.opflow import Z, I\n'
            'from qiskit.primitives import Estimator\n\n'
            'IBMQ.load_account()\n'
            'obs = (Z ^ Z) + 0.5 * (I ^ Z)\n'
            'qc = QuantumCircuit(2)\n'
            'qc.h(0); qc.cnot(0, 1)\n'
            'est = Estimator()\n'
            'res = est.run(qc, obs).result()\n'
            'print("V1 Estimator:", res.values)\n'
        ),
    },
    "legacy_notebook_json": {
        "id": "legacy_notebook_json",
        "mode": "notebook",
        "title": {
            "es": "Notebook Jupyter (.ipynb) con Magics Legacy",
            "en": "Jupyter Notebook (.ipynb) with Legacy Magics",
        },
        "description": {
            "es": "Migra celdas JSON preservando estructura .ipynb, limpiando %qiskit_version_table y reescribiendo .u1(), .cnot() y execute().",
            "en": "Migrates JSON code cells while preserving .ipynb layout, dropping %qiskit_version_table, and rewriting .u1(), .cnot(), and execute().",
        },
        "tags": ["notebook", "ipynb", "u1", "magic"],
        "code": json.dumps(
            {
                "cells": [
                    {
                        "cell_type": "markdown",
                        "metadata": {},
                        "source": ["# Legacy Qiskit 0.x Notebook\n", "Demo cell migration."],
                    },
                    {
                        "cell_type": "code",
                        "execution_count": None,
                        "metadata": {},
                        "outputs": [],
                        "source": [
                            "%qiskit_version_table\n",
                            "from qiskit import QuantumCircuit, execute, Aer\n",
                            "qc = QuantumCircuit(2, 2)\n",
                            "qc.h(0)\n",
                            "qc.u1(1.5708, 0)\n",
                            "qc.cnot(0, 1)\n",
                            "qc.measure([0, 1], [0, 1])\n",
                            'counts = execute(qc, Aer.get_backend("qasm_simulator"), shots=256).result().get_counts()\n',
                            "print(counts)\n",
                        ],
                    },
                ],
                "metadata": {
                    "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
                    "language_info": {"name": "python", "version": "3.12"},
                },
                "nbformat": 4,
                "nbformat_minor": 5,
            },
            indent=2,
        ),
    },
}


class QmigrateRequest(BaseModel):
    code: str = Field(..., min_length=1, max_length=100_000)
    mode: Literal["python", "notebook"] = "python"
    run_migrated_in_sandbox: bool = False


class QmigrateFindingOut(BaseModel):
    kind: str
    rule: str
    message: str
    line: int | None = None
    cell: int | None = None
    location: str = "-"


class QmigrateResponse(BaseModel):
    mode: Literal["python", "notebook"]
    changed: bool
    original: str
    migrated: str
    findings: list[QmigrateFindingOut]
    changes_count: int
    manual_count: int
    requires: list[str]
    unified_diff: str
    sandbox_result: SandboxResponse | None = None


def run_qmigrate(req: QmigrateRequest) -> QmigrateResponse:
    """Run AST/CST migration via qmigrate for Python scripts or Jupyter .ipynb text."""
    migrate_notebook_text, migrate_source = _load_qmigrate_engine()
    if req.mode == "notebook":
        try:
            raw_res = migrate_notebook_text(req.code, path="notebook.ipynb")
        except json.JSONDecodeError as exc:
            raise ValueError(f"Invalid notebook JSON: {exc}") from exc
    else:
        raw_res = migrate_source(req.code, path="snippet.py")

    diff_lines = difflib.unified_diff(
        raw_res.original.splitlines(),
        raw_res.migrated.splitlines(),
        fromfile="legacy",
        tofile="qiskit_2x",
        lineterm="",
    )
    findings_out = [
        QmigrateFindingOut(
            kind=f.kind,
            rule=f.rule,
            message=f.message,
            line=f.line,
            cell=f.cell,
            location=f.location(),
        )
        for f in raw_res.findings
    ]
    return QmigrateResponse(
        mode=req.mode,
        changed=raw_res.changed,
        original=raw_res.original,
        migrated=raw_res.migrated,
        findings=findings_out,
        changes_count=len(raw_res.changes),
        manual_count=len(raw_res.manual),
        requires=sorted(raw_res.requires),
        unified_diff="\n".join(diff_lines),
        sandbox_result=None,
    )
