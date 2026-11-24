"""Quantum Frontier Radar routes: live sync, filtering, status, and micro-lesson synthesis."""

from __future__ import annotations

from typing import Any, Literal

import httpx
from fastapi import APIRouter, Depends, HTTPException, Query
from pydantic import BaseModel
from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.auth import get_current_user, require_instructor
from app.config import Settings, get_settings, mask_secret, update_env_keys
from app.db import MicroLesson, RadarItem, UserProfile, get_session
from app.db.repository import AcademyRepository
from app.radar import (
    delete_micro_lesson,
    generate_and_save_micro_lesson,
    get_curriculum_alerts,
    list_radar_items,
    serialize_micro_lesson,
    sync_live_sources,
)

router = APIRouter(prefix="/api/radar", tags=["radar"])


class AiConfigUpdate(BaseModel):
    gemini_api_key: str | None = None
    openai_api_key: str | None = None
    clear_gemini: bool = False
    clear_openai: bool = False


class AiTestRequest(BaseModel):
    provider: Literal["gemini", "openai"] | None = None
    api_key: str | None = None


def _serialize_ai_config(settings: Settings) -> dict[str, Any]:
    return {
        "ai_provider": settings.ai_provider,
        "gemini_configured": bool(settings.gemini_api_key.strip()),
        "openai_configured": bool(settings.openai_api_key.strip()),
        "gemini_preview": mask_secret(settings.gemini_api_key),
        "openai_preview": mask_secret(settings.openai_api_key),
    }


@router.get("/items")
async def get_radar_items(
    specialization_id: str | None = Query(default=None),
    source_type: str | None = Query(default=None),
    search: str | None = Query(default=None),
    limit: int = Query(default=80, ge=1, le=200),
    session: AsyncSession = Depends(get_session),
) -> dict[str, Any]:
    items = await list_radar_items(
        session=session,
        specialization_id=specialization_id,
        source_type=source_type,
        search=search,
        limit=limit,
    )
    return {"items": items, "count": len(items)}


@router.get("/status")
async def get_radar_status(
    session: AsyncSession = Depends(get_session),
    settings: Settings = Depends(get_settings),
) -> dict[str, Any]:
    repo = AcademyRepository(session)
    total_items = await session.scalar(select(func.count()).select_from(RadarItem)) or 0
    total_micro = await session.scalar(select(func.count()).select_from(MicroLesson)) or 0
    latest_sync = await repo.get_latest_sync_log()
    return {
        "total_items": int(total_items),
        "total_micro_lessons": int(total_micro),
        "ai_provider": settings.ai_provider,
        "ai_enabled": settings.ai_provider is not None,
        "latest_sync": latest_sync,
    }


@router.post("/sync")
async def trigger_radar_sync(
    session: AsyncSession = Depends(get_session),
    settings: Settings = Depends(get_settings),
    _instructor: UserProfile = Depends(require_instructor),
) -> dict[str, Any]:
    return await sync_live_sources(session=session, settings=settings)


@router.post("/items/{item_id}/synthesize")
async def synthesize_radar_item(
    item_id: str,
    session: AsyncSession = Depends(get_session),
    settings: Settings = Depends(get_settings),
    _current_user: UserProfile = Depends(get_current_user),
) -> dict[str, Any]:
    try:
        micro = await generate_and_save_micro_lesson(session, item_id, settings)
        return {"micro_lesson": micro}
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc


@router.get("/micro-lessons")
async def list_micro_lessons(
    session: AsyncSession = Depends(get_session),
) -> dict[str, Any]:
    rows = (
        await session.scalars(select(MicroLesson).order_by(MicroLesson.created_at.desc()))
    ).all()
    return {"micro_lessons": [serialize_micro_lesson(r) for r in rows]}


@router.delete("/micro-lessons/{micro_id}")
async def remove_micro_lesson(
    micro_id: str,
    session: AsyncSession = Depends(get_session),
    _instructor: UserProfile = Depends(require_instructor),
) -> dict[str, Any]:
    deleted = await delete_micro_lesson(session, micro_id)
    if not deleted:
        raise HTTPException(status_code=404, detail=f"Micro-lesson '{micro_id}' not found")
    return {"deleted": True, "id": micro_id}


@router.get("/alerts")
async def radar_curriculum_alerts(
    session: AsyncSession = Depends(get_session),
) -> dict[str, Any]:
    return await get_curriculum_alerts(session)


@router.get("/ai-config")
async def get_ai_config(
    settings: Settings = Depends(get_settings),
    _instructor: UserProfile = Depends(require_instructor),
) -> dict[str, Any]:
    return _serialize_ai_config(settings)


@router.put("/ai-config")
async def put_ai_config(
    payload: AiConfigUpdate,
    _instructor: UserProfile = Depends(require_instructor),
) -> dict[str, Any]:
    updates: dict[str, str | None] = {}
    if payload.clear_gemini:
        updates["GEMINI_API_KEY"] = None
    elif payload.gemini_api_key is not None and payload.gemini_api_key.strip():
        updates["GEMINI_API_KEY"] = payload.gemini_api_key.strip()

    if payload.clear_openai:
        updates["OPENAI_API_KEY"] = None
    elif payload.openai_api_key is not None and payload.openai_api_key.strip():
        updates["OPENAI_API_KEY"] = payload.openai_api_key.strip()

    if updates:
        update_env_keys(updates)
    return _serialize_ai_config(get_settings())


@router.post("/ai-test")
async def test_ai_connection(
    payload: AiTestRequest,
    settings: Settings = Depends(get_settings),
    _instructor: UserProfile = Depends(require_instructor),
) -> dict[str, Any]:
    provider = payload.provider or settings.ai_provider
    if provider is None:
        return {
            "ok": False,
            "provider": "none",
            "message": "No AI provider configured (running deterministic local $0 mode).",
        }

    key = (payload.api_key or "").strip()
    if not key:
        key = (
            settings.gemini_api_key.strip()
            if provider == "gemini"
            else settings.openai_api_key.strip()
        )
    if not key:
        return {
            "ok": False,
            "provider": provider,
            "message": f"Missing API key for provider '{provider}'.",
        }

    try:
        async with httpx.AsyncClient(timeout=10.0) as client:
            if provider == "gemini":
                resp = await client.get(
                    "https://generativelanguage.googleapis.com/v1beta/models",
                    headers={"x-goog-api-key": key},
                )
            else:
                resp = await client.get(
                    "https://api.openai.com/v1/models",
                    headers={"Authorization": f"Bearer {key}"},
                )
        if resp.status_code == 200:
            return {"ok": True, "provider": provider, "message": f"{provider.upper()} API key verified (HTTP 200)."}
        return {
            "ok": False,
            "provider": provider,
            "message": f"{provider.upper()} returned HTTP {resp.status_code}. Verify key permissions.",
        }
    except Exception as exc:
        return {
            "ok": False,
            "provider": provider,
            "message": f"Connection failed ({type(exc).__name__}).",
        }
