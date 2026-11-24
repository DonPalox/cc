"""Standalone CLI script to synchronize QuantaAtlas live Quantum Radar sources.

Run from quantum-academy/backend:
    uv run python ../scripts/sync_radar.py
    uv run python ../scripts/sync_radar.py --export-json ../backend/data/radar-snapshot.json
"""

from __future__ import annotations

import argparse
import asyncio
import json
import sys
from datetime import UTC, datetime
from pathlib import Path

BACKEND_DIR = Path(__file__).resolve().parent.parent / "backend"
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

from app.config import get_settings  # noqa: E402
from app.db import AsyncSessionLocal, init_db  # noqa: E402
from app.radar import list_radar_items, sync_live_sources  # noqa: E402


async def _run(export_json: Path | None = None) -> dict:
    await init_db()
    settings = get_settings()
    async with AsyncSessionLocal() as session:
        result = await sync_live_sources(session=session, settings=settings)
        if export_json is not None:
            items = await list_radar_items(session=session, limit=200)
            export_json.parent.mkdir(parents=True, exist_ok=True)
            snapshot = {
                "synced_at": datetime.now(UTC).isoformat(),
                "sync_result": result,
                "items_count": len(items),
                "items": items,
            }
            export_json.write_text(
                json.dumps(snapshot, indent=2, ensure_ascii=False),
                encoding="utf-8",
            )
        return result


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Synchronize QuantaAtlas live Quantum Radar sources.",
    )
    parser.add_argument(
        "--export-json",
        type=Path,
        default=None,
        help="Optional path to write the post-sync Radar snapshot JSON artifact.",
    )
    args = parser.parse_args()
    result = asyncio.run(_run(export_json=args.export_json))
    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
