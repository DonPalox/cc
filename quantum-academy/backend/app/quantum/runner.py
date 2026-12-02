"""Non-blocking async CodeRunner seam and concurrency limiter for quantum compute workloads."""

from __future__ import annotations

import asyncio
import weakref
from functools import lru_cache
from typing import TYPE_CHECKING, Any, Protocol

from app.config import get_settings
from app.quantum.linear_algebra import LinearAlgebraRequest, analyze_linear_algebra
from app.quantum.qec_stim import (
    StimSampleRequest,
    StimThresholdRequest,
    run_stim_decode_sample,
    run_stim_threshold_sweep,
)
from app.quantum.sandbox import SandboxRequest, SandboxResponse, run_sandbox
from app.quantum.simulator import SimulationRequest, SimulationResponse, simulate_circuit

if TYPE_CHECKING:
    from app.practice.schema import CodingChallenge, GradeResponse


class CodeRunner(Protocol):
    """Execution boundary seam separating FastAPI routes from local or remote runtimes."""

    async def run_sandbox(self, req: SandboxRequest) -> SandboxResponse: ...

    async def grade_challenge(self, challenge: CodingChallenge, code: str) -> GradeResponse: ...

    async def simulate_circuit(self, req: SimulationRequest) -> SimulationResponse: ...

    async def analyze_linear_algebra(self, req: LinearAlgebraRequest) -> dict[str, Any]: ...

    async def run_stim_threshold(self, req: StimThresholdRequest) -> dict[str, Any]: ...

    async def run_stim_sample(self, req: StimSampleRequest) -> dict[str, Any]: ...


class LocalSubprocessRunner:
    """Runs synchronous Qiskit/Aer/Stim and subprocess workloads off the asyncio event loop."""

    def __init__(self, max_concurrent: int = 4) -> None:
        self._max_concurrent = max(1, int(max_concurrent))
        self._semaphores: weakref.WeakKeyDictionary[
            asyncio.AbstractEventLoop, asyncio.Semaphore
        ] = weakref.WeakKeyDictionary()

    def _semaphore(self) -> asyncio.Semaphore:
        loop = asyncio.get_running_loop()
        sem = self._semaphores.get(loop)
        if sem is None:
            sem = asyncio.Semaphore(self._max_concurrent)
            self._semaphores[loop] = sem
        return sem

    async def run_sandbox(self, req: SandboxRequest) -> SandboxResponse:
        async with self._semaphore():
            return await asyncio.to_thread(run_sandbox, req)

    async def grade_challenge(self, challenge: CodingChallenge, code: str) -> GradeResponse:
        from app.practice.grader import grade_submission

        async with self._semaphore():
            return await asyncio.to_thread(grade_submission, challenge, code)

    async def simulate_circuit(self, req: SimulationRequest) -> SimulationResponse:
        async with self._semaphore():
            return await asyncio.to_thread(simulate_circuit, req)

    async def analyze_linear_algebra(self, req: LinearAlgebraRequest) -> dict[str, Any]:
        async with self._semaphore():
            return await asyncio.to_thread(analyze_linear_algebra, req)

    async def run_stim_threshold(self, req: StimThresholdRequest) -> dict[str, Any]:
        async with self._semaphore():
            return await asyncio.to_thread(run_stim_threshold_sweep, req)

    async def run_stim_sample(self, req: StimSampleRequest) -> dict[str, Any]:
        async with self._semaphore():
            return await asyncio.to_thread(run_stim_decode_sample, req)


@lru_cache
def get_code_runner() -> LocalSubprocessRunner:
    """Return cached LocalSubprocessRunner bounded by MAX_CONCURRENT_RUNS."""
    settings = get_settings()
    return LocalSubprocessRunner(max_concurrent=settings.max_concurrent_runs)
