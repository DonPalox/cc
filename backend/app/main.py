"""FastAPI application entrypoint for QuantaAtlas."""

from __future__ import annotations

import asyncio
import os
from contextlib import asynccontextmanager, suppress
from typing import Any

import qiskit
import qiskit_aer
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from sqlalchemy.engine import make_url

from app.api.routes_auth import router as auth_router
from app.api.routes_curriculum import router as curriculum_router
from app.api.routes_instructor import router as instructor_router
from app.api.routes_practice import router as practice_router
from app.api.routes_progress import router as progress_router
from app.api.routes_quantum import router as quantum_router
from app.api.routes_radar import router as radar_router
from app.config import BASE_DIR, get_settings
from app.db import AsyncSessionLocal, init_db
from app.radar import seed_radar_if_empty, should_auto_sync, sync_live_sources


async def _background_auto_sync() -> None:
    try:
        settings = get_settings()
        async with AsyncSessionLocal() as session:
            await sync_live_sources(session=session, settings=settings)
    except Exception:
        # Never interrupt startup if offline or rate-limited
        return


@asynccontextmanager
async def lifespan(_app: FastAPI):
    await init_db()
    settings = get_settings()
    needs_sync = False
    async with AsyncSessionLocal() as session:
        await seed_radar_if_empty(session)
        if settings.radar_auto_sync_enabled and "PYTEST_CURRENT_TEST" not in os.environ:
            needs_sync = await should_auto_sync(session, settings.radar_auto_sync_hours)

    sync_task: asyncio.Task[None] | None = None
    if needs_sync:
        sync_task = asyncio.create_task(_background_auto_sync())

    try:
        yield
    finally:
        if sync_task is not None and not sync_task.done():
            sync_task.cancel()
            with suppress(asyncio.CancelledError):
                await sync_task


def create_app() -> FastAPI:
    settings = get_settings()
    app = FastAPI(
        title=settings.app_name,
        version="0.1.0",
        lifespan=lifespan,
    )

    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_origins,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    app.include_router(auth_router)
    app.include_router(instructor_router)
    app.include_router(curriculum_router)
    app.include_router(practice_router)
    app.include_router(quantum_router)
    app.include_router(progress_router)
    app.include_router(radar_router)

    @app.get("/api/health", tags=["health"])
    async def health() -> dict[str, Any]:
        current = get_settings()
        url = make_url(current.database_url)
        return {
            "status": "ok",
            "qiskit_version": qiskit.__version__,
            "aer_version": qiskit_aer.__version__,
            "db_backend": url.drivername,
            "ai_provider": current.ai_provider,
            "auth_mode": current.auth_mode,
        }

    # Block #5: Unified SPA serving when frontend/dist has been built
    frontend_dist = (BASE_DIR.parent / "frontend" / "dist").resolve()
    index_html = frontend_dist / "index.html"
    if index_html.is_file():
        assets_dir = frontend_dist / "assets"
        if assets_dir.is_dir():
            app.mount("/assets", StaticFiles(directory=str(assets_dir)), name="frontend-assets")

        @app.get("/{full_path:path}", include_in_schema=False)
        async def serve_spa(full_path: str) -> FileResponse:
            clean = full_path.lstrip("/")
            if clean == "api" or clean.startswith("api/"):
                raise HTTPException(status_code=404, detail="API endpoint not found")
            if clean:
                candidate = (frontend_dist / clean).resolve()
                if candidate.is_relative_to(frontend_dist) and candidate.is_file():
                    return FileResponse(candidate)
            return FileResponse(index_html)

    return app


app = create_app()
