"""Radar orchestration service: baseline seeding, live sync, filtering, and micro-lesson synthesis."""

from __future__ import annotations

import asyncio
import json
import uuid
from datetime import UTC, datetime, timedelta
from typing import Any

import httpx
from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.config import Settings
from app.db.models import MicroLesson, RadarItem, SyncLog
from app.radar.classifier import classify_radar_item
from app.radar.seed_data import BASELINE_RADAR_ITEMS
from app.radar.sources import (
    USER_AGENT,
    fetch_arxiv_live,
    fetch_github_live,
    fetch_rss_live,
    normalize_published_date,
)
from app.radar.synthesizer import synthesize_micro_lesson

_SYNC_LOCK = asyncio.Lock()
_BASELINE_IDS = {item["id"] for item in BASELINE_RADAR_ITEMS}


def _utcnow() -> datetime:
    return datetime.now(UTC)


def _loads_json_field(raw: Any, default: Any) -> Any:
    if raw is None:
        return default
    if isinstance(raw, (list, dict)):
        return raw
    if isinstance(raw, str):
        text = raw.strip()
        if not text:
            return default
        try:
            return json.loads(text)
        except Exception:
            return default
    return default


def serialize_radar_item(row: RadarItem) -> dict[str, Any]:
    return {
        "id": row.id,
        "source": row.source,
        "source_type": row.source_type,
        "title": row.title,
        "summary_en": row.summary_en,
        "summary_es": row.summary_es,
        "url": row.url,
        "published_at": row.published_at,
        "authors": _loads_json_field(row.authors_json, []),
        "specialization_ids": _loads_json_field(row.specialization_ids_json, []),
        "module_ids": _loads_json_field(row.module_ids_json, []),
        "impact_score": row.impact_score,
        "tags": _loads_json_field(row.tags_json, []),
        "fetched_at": row.fetched_at.isoformat(),
    }


def serialize_micro_lesson(row: MicroLesson) -> dict[str, Any]:
    return {
        "id": row.id,
        "radar_item_id": row.radar_item_id,
        "specialization_id": row.specialization_id,
        "title_es": row.title_es,
        "title_en": row.title_en,
        "summary_es": row.summary_es,
        "summary_en": row.summary_en,
        "body_es": row.body_es,
        "body_en": row.body_en,
        "key_equations": _loads_json_field(row.key_equations_json, []),
        "quiz": _loads_json_field(row.quiz_json, []),
        "generated_by": row.generated_by,
        "created_at": row.created_at.isoformat(),
    }


async def repair_live_radar_items(session: AsyncSession) -> int:
    """Normalize non-ISO RSS dates and re-classify non-baseline radar rows with word-boundary rules."""
    rows = (await session.scalars(select(RadarItem))).all()
    changed = 0
    for row in rows:
        row_dirty = False
        norm_date = normalize_published_date(row.published_at, fallback=row.published_at[:10] or "2026-01-01")
        if norm_date != row.published_at:
            row.published_at = norm_date
            row_dirty = True

        if row.id not in _BASELINE_IDS:
            base_tags: list[str] = []
            if row.source_type == "paper":
                old_tags = _loads_json_field(row.tags_json, [])
                base_tags = [t for t in old_tags if "." in t or t in {"quant-ph", "arxiv"}][:5]
            elif row.source_type == "release":
                old_tags = _loads_json_field(row.tags_json, [])
                base_tags = [t for t in old_tags if t in {"release", "sdk"} or t.endswith("-sdk") or "simulator" in t][:3]
            elif row.source_type == "blog":
                base_tags = ["industry", "news"]

            reclassified = classify_radar_item(
                title=row.title,
                summary_en=row.summary_en,
                source_type=row.source_type,
                existing_tags=base_tags,
            )
            new_specs = json.dumps(reclassified["specialization_ids"])
            new_mods = json.dumps(reclassified["module_ids"])
            new_tags = json.dumps(reclassified["tags"])
            if (
                row.specialization_ids_json != new_specs
                or row.module_ids_json != new_mods
                or row.tags_json != new_tags
                or row.summary_es != reclassified["summary_es"]
            ):
                row.specialization_ids_json = new_specs
                row.module_ids_json = new_mods
                row.tags_json = new_tags
                row.impact_score = reclassified["impact_score"]
                row.summary_es = reclassified["summary_es"]
                row_dirty = True

        if row_dirty:
            changed += 1

    if changed > 0:
        await session.commit()
    return changed


async def seed_radar_if_empty(session: AsyncSession) -> int:
    """Populate baseline 2024–2026 frontier entries if radar_items table is empty."""
    total = await session.scalar(select(func.count()).select_from(RadarItem))
    if total and total > 0:
        await repair_live_radar_items(session)
        return 0

    now = _utcnow()
    for item in BASELINE_RADAR_ITEMS:
        session.add(
            RadarItem(
                id=item["id"],
                source=item["source"],
                source_type=item["source_type"],
                title=item["title"],
                summary_en=item["summary_en"],
                summary_es=item["summary_es"],
                url=item["url"],
                published_at=item["published_at"],
                authors_json=json.dumps(item.get("authors", [])),
                specialization_ids_json=json.dumps(item.get("specialization_ids", [])),
                module_ids_json=json.dumps(item.get("module_ids", [])),
                impact_score=int(item.get("impact_score", 80)),
                tags_json=json.dumps(item.get("tags", [])),
                fetched_at=now,
            )
        )
    await session.commit()
    return len(BASELINE_RADAR_ITEMS)


async def list_radar_items(
    session: AsyncSession,
    specialization_id: str | None = None,
    source_type: str | None = None,
    search: str | None = None,
    limit: int = 80,
) -> list[dict[str, Any]]:
    rows = (
        await session.scalars(
            select(RadarItem).order_by(RadarItem.published_at.desc(), RadarItem.impact_score.desc())
        )
    ).all()

    results: list[dict[str, Any]] = []
    q = (search or "").strip().lower()
    for row in rows:
        item = serialize_radar_item(row)
        if specialization_id and specialization_id not in item["specialization_ids"]:
            continue
        if source_type and item["source_type"] != source_type:
            continue
        if q:
            blob = f"{item['title']} {item['summary_en']} {item['summary_es']} {' '.join(item['tags'])}".lower()
            if q not in blob:
                continue
        results.append(item)
        if len(results) >= limit:
            break
    return results


async def sync_live_sources(session: AsyncSession, settings: Settings) -> dict[str, Any]:
    """Fetch arXiv, GitHub Releases, and RSS feeds, classify deterministically, and upsert into DB."""
    async with _SYNC_LOCK:
        await seed_radar_if_empty(session)
        started = _utcnow()

        raw_items: list[dict[str, Any]] = []
        sources_status: dict[str, Any] = {}

        async with httpx.AsyncClient(
            timeout=15.0,
            follow_redirects=True,
            headers={"User-Agent": USER_AGENT},
        ) as client:
            (arxiv_items, arxiv_stat), (gh_items, gh_stat), (rss_items, rss_stat) = await asyncio.gather(
                fetch_arxiv_live(client),
                fetch_github_live(client, settings.github_token),
                fetch_rss_live(client),
            )
            sources_status["arxiv_quant_ph"] = arxiv_stat
            sources_status["github_releases"] = gh_stat
            sources_status["official_feeds"] = rss_stat
            raw_items.extend(arxiv_items)
            raw_items.extend(gh_items)
            raw_items.extend(rss_items)

        deduped_items: dict[str, dict[str, Any]] = {}
        for raw in raw_items:
            rid = str(raw.get("id") or "").strip()
            if rid and rid not in deduped_items:
                deduped_items[rid] = raw

        added = 0
        updated = 0
        now = _utcnow()

        for raw in deduped_items.values():
            classified = classify_radar_item(
                title=raw["title"],
                summary_en=raw["summary_en"],
                source_type=raw.get("source_type", "paper"),
                existing_tags=raw.get("tags", []),
            )
            pub_date = normalize_published_date(raw.get("published_at"))[:64]
            existing = await session.get(RadarItem, raw["id"])
            if existing is None:
                session.add(
                    RadarItem(
                        id=raw["id"],
                        source=raw["source"],
                        source_type=raw.get("source_type", "paper"),
                        title=raw["title"][:500],
                        summary_en=classified["summary_en"],
                        summary_es=classified["summary_es"],
                        url=raw["url"][:600],
                        published_at=pub_date,
                        authors_json=json.dumps(raw.get("authors", [])),
                        specialization_ids_json=json.dumps(classified["specialization_ids"]),
                        module_ids_json=json.dumps(classified["module_ids"]),
                        impact_score=classified["impact_score"],
                        tags_json=json.dumps(classified["tags"]),
                        fetched_at=now,
                    )
                )
                added += 1
            else:
                existing.title = raw["title"][:500]
                existing.published_at = pub_date
                existing.summary_en = classified["summary_en"]
                existing.summary_es = classified["summary_es"]
                existing.specialization_ids_json = json.dumps(classified["specialization_ids"])
                existing.module_ids_json = json.dumps(classified["module_ids"])
                existing.impact_score = classified["impact_score"]
                existing.tags_json = json.dumps(classified["tags"])
                existing.fetched_at = now
                updated += 1

        finished = _utcnow()
        any_ok = any(v.get("ok") for v in sources_status.values())
        status_str = "ok" if any_ok else "partial_or_offline"

        log = SyncLog(
            id=f"sync-{uuid.uuid4().hex[:12]}",
            started_at=started,
            finished_at=finished,
            items_added=added,
            items_updated=updated,
            sources_json=json.dumps(sources_status),
            status=status_str,
            error_message="; ".join(
                f"{k}: {v['error']}" for k, v in sources_status.items() if v.get("error")
            )[:1000],
        )
        session.add(log)
        await session.commit()

        return {
            "status": status_str,
            "items_added": added,
            "items_updated": updated,
            "sources": sources_status,
            "finished_at": finished.isoformat(),
        }


async def generate_and_save_micro_lesson(
    session: AsyncSession, item_id: str, settings: Settings
) -> dict[str, Any]:
    item = await session.get(RadarItem, item_id)
    if item is None:
        raise ValueError(f"Radar item '{item_id}' not found")

    existing = (
        await session.scalars(
            select(MicroLesson).where(MicroLesson.radar_item_id == item_id).limit(1)
        )
    ).first()
    # Regenerate if user configured an AI provider and existing was deterministic
    if existing is not None:
        if settings.ai_provider is None or existing.generated_by != "deterministic":
            return serialize_micro_lesson(existing)
        await session.delete(existing)
        await session.flush()

    micro = await synthesize_micro_lesson(item, settings)
    session.add(micro)
    await session.commit()
    await session.refresh(micro)
    return serialize_micro_lesson(micro)


async def delete_micro_lesson(session: AsyncSession, micro_id: str) -> bool:
    """Delete a synthesized micro-lesson by ID."""
    row = await session.get(MicroLesson, micro_id)
    if row is None:
        return False
    await session.delete(row)
    await session.commit()
    return True


async def should_auto_sync(session: AsyncSession, max_age_hours: int = 24) -> bool:
    """Return True if no sync log exists or latest sync finished >= max_age_hours ago."""
    latest = (
        await session.scalars(select(SyncLog).order_by(SyncLog.finished_at.desc()).limit(1))
    ).first()
    if latest is None:
        return True
    finished = latest.finished_at
    if finished.tzinfo is None:
        finished = finished.replace(tzinfo=UTC)
    else:
        finished = finished.astimezone(UTC)
    return (_utcnow() - finished) >= timedelta(hours=max_age_hours)


async def get_curriculum_alerts(session: AsyncSession) -> dict[str, Any]:
    """Summarize high-impact Radar releases/milestones mapped to tracks and lessons."""
    rows = (
        await session.scalars(
            select(RadarItem).order_by(RadarItem.published_at.desc(), RadarItem.impact_score.desc())
        )
    ).all()

    track_counts: dict[str, int] = {}
    lesson_counts: dict[str, int] = {}
    highlights: list[dict[str, Any]] = []

    for row in rows:
        is_alert = row.source_type == "release" or row.impact_score >= 88
        if not is_alert:
            continue
        specs = json.loads(row.specialization_ids_json or "[]")
        mods = json.loads(row.module_ids_json or "[]")
        for sid in specs:
            track_counts[sid] = track_counts.get(sid, 0) + 1
        for mid in mods:
            lesson_counts[mid] = lesson_counts.get(mid, 0) + 1
        if len(highlights) < 5:
            highlights.append(serialize_radar_item(row))

    return {
        "track_alert_counts": track_counts,
        "lesson_alert_counts": lesson_counts,
        "highlights": highlights,
    }
