"""Wave 4A tests: interactive qmigrate API, sandbox verification, and zero em-dash checks."""

from __future__ import annotations

import json
import sys
from pathlib import Path

import pytest
import qmigrate
from httpx import AsyncClient

from app.config import BASE_DIR
from app.quantum.qmigrate_service import QmigrateUnavailableError


@pytest.mark.asyncio
async def test_qmigrate_presets_and_python_sandbox_verification(api_client: AsyncClient) -> None:
    presets_res = await api_client.get("/api/quantum/qmigrate/presets")
    assert presets_res.status_code == 200
    presets = {item["id"]: item for item in presets_res.json()["presets"]}
    assert {
        "legacy_grover",
        "legacy_teleportation",
        "legacy_vqe_primitives",
        "legacy_notebook_json",
    }.issubset(presets.keys())

    grover_res = await api_client.post(
        "/api/quantum/qmigrate/run",
        json={
            "code": presets["legacy_grover"]["code"],
            "mode": "python",
            "run_migrated_in_sandbox": True,
        },
    )
    assert grover_res.status_code == 200
    grover = grover_res.json()
    assert grover["changed"] is True
    assert grover["changes_count"] >= 3
    assert grover["manual_count"] == 0
    assert "from qiskit_aer import Aer" in grover["migrated"]
    assert "aer_simulator" in grover["migrated"]
    assert "transpile(" in grover["migrated"]
    assert ".cx(" in grover["migrated"]
    assert grover["sandbox_result"] is not None
    assert grover["sandbox_result"]["success"] is True, grover["sandbox_result"]["stderr"]
    assert "Grover 2Q counts:" in grover["sandbox_result"]["stdout"]


@pytest.mark.asyncio
async def test_qmigrate_manual_findings_and_notebook_mode(api_client: AsyncClient) -> None:
    presets_res = await api_client.get("/api/quantum/qmigrate/presets")
    assert presets_res.status_code == 200
    presets = {item["id"]: item for item in presets_res.json()["presets"]}

    vqe_res = await api_client.post(
        "/api/quantum/qmigrate/run",
        json={
            "code": presets["legacy_vqe_primitives"]["code"],
            "mode": "python",
            "run_migrated_in_sandbox": False,
        },
    )
    assert vqe_res.status_code == 200
    vqe = vqe_res.json()
    assert vqe["manual_count"] >= 1
    assert any(f["kind"] == "manual" for f in vqe["findings"])

    nb_res = await api_client.post(
        "/api/quantum/qmigrate/run",
        json={
            "code": presets["legacy_notebook_json"]["code"],
            "mode": "notebook",
            "run_migrated_in_sandbox": False,
        },
    )
    assert nb_res.status_code == 200
    nb_data = nb_res.json()
    assert nb_data["changed"] is True
    parsed_nb = json.loads(nb_data["migrated"])
    assert parsed_nb["nbformat"] == 4
    code_src = "".join(parsed_nb["cells"][1]["source"])
    assert "%qiskit_version_table" not in code_src
    assert ".p(" in code_src
    assert ".cx(" in code_src


def test_wave4a_files_contain_zero_em_dashes() -> None:
    targets = [
        BASE_DIR / "app" / "quantum" / "qmigrate_service.py",
        BASE_DIR.parent / "frontend" / "src" / "components" / "Visualizers" / "QmigrateLab.tsx",
        BASE_DIR.parent / "frontend" / "src" / "utils" / "notebookExport.ts",
    ]
    for path in targets:
        assert "\u2014" not in path.read_text(encoding="utf-8"), (
            f"Forbidden em-dash found in {path.name}"
        )


def test_qmigrate_loaded_from_installed_package() -> None:
    assert Path(qmigrate.__file__).resolve().is_relative_to(Path(sys.prefix).resolve()), (
        qmigrate.__file__
    )


@pytest.mark.asyncio
async def test_qmigrate_returns_503_when_engine_unavailable(
    api_client: AsyncClient, monkeypatch: pytest.MonkeyPatch
) -> None:
    def _raise_unavailable() -> tuple[object, object]:
        raise QmigrateUnavailableError("qmigrate package is not installed in the backend environment.")

    monkeypatch.setattr("app.quantum.qmigrate_service._load_qmigrate_engine", _raise_unavailable)
    res = await api_client.post(
        "/api/quantum/qmigrate/run",
        json={"code": "from qiskit import QuantumCircuit\n", "mode": "python"},
    )
    assert res.status_code == 503
    assert "qmigrate" in res.json()["detail"]
