"""Quantum compute endpoints: circuit simulator, linear algebra lab, and Qiskit 2.x sandbox."""

from __future__ import annotations

import asyncio
from typing import Any

from fastapi import APIRouter, Depends, HTTPException

from app.auth import get_current_user
from app.db import UserProfile
from app.quantum import (
    CIRCUIT_PRESETS,
    LINEAR_ALGEBRA_PRESETS,
    QMIGRATE_PRESETS,
    SANDBOX_TEMPLATES,
    LinearAlgebraRequest,
    QaoaPointRequest,
    QmigrateRequest,
    QmigrateUnavailableError,
    SandboxRequest,
    SimulationRequest,
    StimSampleRequest,
    StimThresholdRequest,
    VqeStepRequest,
    evaluate_qaoa_k3_point,
    get_code_runner,
    get_qaoa_k3_landscape,
    get_vqe_h2_landscape,
    run_qmigrate,
    step_vqe_h2,
)

router = APIRouter(prefix="/api/quantum", tags=["quantum"])


@router.get("/presets")
async def get_quantum_presets() -> dict[str, Any]:
    """Return curated presets for Circuit Studio, Linear Algebra Lab, and Sandbox."""
    return {
        "circuits": list(CIRCUIT_PRESETS.values()),
        "linear_algebra": list(LINEAR_ALGEBRA_PRESETS.values()),
        "sandbox": list(SANDBOX_TEMPLATES.values()),
    }


@router.post("/simulate")
async def post_simulate_circuit(
    req: SimulationRequest,
    _current_user: UserProfile = Depends(get_current_user),
) -> dict[str, Any]:
    """Execute circuit via Qiskit 2.x Statevector & AerSimulator (ideal + optional noise)."""
    try:
        res = await get_code_runner().simulate_circuit(req)
        return res.model_dump()
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    except Exception as exc:
        raise HTTPException(status_code=500, detail=f"Simulation failed: {exc}") from exc


@router.post("/linear-algebra")
async def post_linear_algebra(
    req: LinearAlgebraRequest,
    _current_user: UserProfile = Depends(get_current_user),
) -> dict[str, Any]:
    """Analyze vectors, Dirac inner products, tensor products, and operator matrices."""
    try:
        return await get_code_runner().analyze_linear_algebra(req)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@router.post("/sandbox")
async def post_sandbox(
    req: SandboxRequest,
    _current_user: UserProfile = Depends(get_current_user),
) -> dict[str, Any]:
    """Run user Qiskit 2.x / Stim code inside a non-blocking AST-validated subprocess."""
    res = await get_code_runner().run_sandbox(req)
    return res.model_dump()


@router.get("/landscapes/vqe-h2")
async def get_vqe_h2() -> dict[str, Any]:
    """Return exact 1D H2 VQE energy curve and chemical accuracy reference."""
    return await asyncio.to_thread(get_vqe_h2_landscape)


@router.post("/landscapes/vqe-step")
async def post_vqe_h2_step(
    req: VqeStepRequest,
    _current_user: UserProfile = Depends(get_current_user),
) -> dict[str, Any]:
    """Take one Parameter-Shift gradient descent step on H2 VQE."""
    return await asyncio.to_thread(step_vqe_h2, req)


@router.get("/landscapes/qaoa-k3")
async def get_qaoa_k3() -> dict[str, Any]:
    """Return exact 2D p=1 QAOA MaxCut probability heatmap on triangle K3."""
    return await asyncio.to_thread(get_qaoa_k3_landscape)


@router.post("/landscapes/qaoa-point")
async def post_qaoa_k3_point(
    req: QaoaPointRequest,
    _current_user: UserProfile = Depends(get_current_user),
) -> dict[str, Any]:
    """Evaluate QAOA K3 bitstring probabilities at a chosen (gamma, beta)."""
    return await asyncio.to_thread(evaluate_qaoa_k3_point, req)


@router.post("/qec/stim-threshold")
async def post_stim_threshold(
    req: StimThresholdRequest,
    _current_user: UserProfile = Depends(get_current_user),
) -> dict[str, Any]:
    """Run Stim + PyMatching threshold sweep across surface code distances off the event loop."""
    try:
        return await get_code_runner().run_stim_threshold(req)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@router.post("/qec/stim-sample")
async def post_stim_sample(
    req: StimSampleRequest,
    _current_user: UserProfile = Depends(get_current_user),
) -> dict[str, Any]:
    """Sample detector events under circuit-level noise and decode with PyMatching MWPM."""
    try:
        return await get_code_runner().run_stim_sample(req)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@router.get("/qmigrate/presets")
async def get_qmigrate_presets() -> dict[str, Any]:
    """Return curated legacy Qiskit 0.x/1.x -> 2.x migration examples."""
    return {"presets": list(QMIGRATE_PRESETS.values())}


@router.post("/qmigrate/run")
async def post_qmigrate_run(
    req: QmigrateRequest,
    _current_user: UserProfile = Depends(get_current_user),
) -> dict[str, Any]:
    """Migrate legacy Qiskit Python or .ipynb code to Qiskit 2.x and optionally run in Sandbox."""
    try:
        res = await asyncio.to_thread(run_qmigrate, req)
    except QmigrateUnavailableError as exc:
        raise HTTPException(status_code=503, detail=str(exc)) from exc
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

    if req.run_migrated_in_sandbox and req.mode == "python":
        res.sandbox_result = await get_code_runner().run_sandbox(SandboxRequest(code=res.migrated))
    return res.model_dump()
