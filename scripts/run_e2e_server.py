"""Isolated single-process E2E server runner for Playwright verification.

Boots the compiled frontend SPA (`frontend/dist`) + FastAPI backend on port 8017
against a fresh SQLite database (`backend/data/e2e_test.db`) in `profiles` auth mode
with auto background radar network sync disabled.
"""

from __future__ import annotations

import os
import sys
from contextlib import suppress
from pathlib import Path

import uvicorn

ROOT_DIR = Path(__file__).resolve().parent.parent
BACKEND_DIR = ROOT_DIR / "backend"
FRONTEND_DIST = ROOT_DIR / "frontend" / "dist"
E2E_DB_PATH = BACKEND_DIR / "data" / "e2e_test.db"


def _reset_e2e_db() -> None:
    E2E_DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    for suffix in ("", "-wal", "-shm", "-journal"):
        candidate = Path(f"{E2E_DB_PATH}{suffix}")
        if candidate.exists():
            with suppress(OSError):
                candidate.unlink()


def main() -> None:
    index_html = FRONTEND_DIST / "index.html"
    if not index_html.is_file():
        print(
            f"ERROR: Compiled frontend not found at {index_html}. Run 'npm run build' in frontend/ first.",
            file=sys.stderr,
        )
        sys.exit(1)

    _reset_e2e_db()

    os.environ["DATABASE_URL"] = f"sqlite+aiosqlite:///{E2E_DB_PATH.as_posix()}"
    os.environ["AUTH_MODE"] = "profiles"
    os.environ["INSTRUCTOR_INVITE_CODE"] = "e2e-invite-2026"
    os.environ["SESSION_SECRET"] = "e2e-test-session-secret-0123456789"
    os.environ["RADAR_AUTO_SYNC_ENABLED"] = "false"
    os.environ["CORS_ORIGINS"] = '["http://127.0.0.1:8017"]'

    if str(BACKEND_DIR) not in sys.path:
        sys.path.insert(0, str(BACKEND_DIR))

    uvicorn.run(
        "app.main:app",
        host="127.0.0.1",
        port=8017,
        log_level="warning",
    )


if __name__ == "__main__":
    main()
