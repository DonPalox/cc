"""Async SQLAlchemy engine and session management (SQLite locally, PostgreSQL-ready)."""

import weakref
from collections.abc import AsyncIterator
from pathlib import Path
from typing import Any

from sqlalchemy import event
from sqlalchemy.engine import make_url
from sqlalchemy.ext.asyncio import (
    AsyncEngine,
    AsyncSession,
    async_sessionmaker,
    create_async_engine,
)

from app.config import get_settings
from app.db.migrations_v2 import upgrade_user_scoping_sync
from app.db.migrations_v3 import upgrade_pedagogy_and_cohorts_sync
from app.db.models import Base

_CONFIGURED_ENGINES: weakref.WeakSet[Any] = weakref.WeakSet()


def _ensure_sqlite_dir(database_url: str) -> None:
    url = make_url(database_url)
    if url.drivername.startswith("sqlite") and url.database and url.database != ":memory:":
        db_path = Path(url.database)
        db_path.parent.mkdir(parents=True, exist_ok=True)


def _configure_sqlite_pragmas(engine: AsyncEngine, database_url: str) -> None:
    url = make_url(database_url)
    if not url.drivername.startswith("sqlite"):
        return
    if engine.sync_engine in _CONFIGURED_ENGINES:
        return
    _CONFIGURED_ENGINES.add(engine.sync_engine)
    is_memory = not url.database or url.database == ":memory:"

    @event.listens_for(engine.sync_engine, "connect")
    def _set_sqlite_pragma(dbapi_connection: Any, _connection_record: Any) -> None:
        cursor = dbapi_connection.cursor()
        cursor.execute("PRAGMA foreign_keys=ON")
        cursor.execute("PRAGMA busy_timeout=5000")
        if not is_memory:
            cursor.execute("PRAGMA journal_mode=WAL")
        cursor.close()


def create_engine_and_sessionmaker(
    database_url: str | None = None,
) -> tuple[AsyncEngine, async_sessionmaker[AsyncSession]]:
    url = database_url or get_settings().database_url
    _ensure_sqlite_dir(url)
    engine = create_async_engine(url, echo=False, future=True)
    _configure_sqlite_pragmas(engine, url)
    session_factory = async_sessionmaker(engine, expire_on_commit=False)
    return engine, session_factory


engine, AsyncSessionLocal = create_engine_and_sessionmaker()


async def init_db(target_engine: AsyncEngine | None = None) -> None:
    """Create all database tables and upgrade legacy pre-0002/0003 SQLite DBs losslessly."""
    active_engine = target_engine or engine
    _configure_sqlite_pragmas(active_engine, str(active_engine.url))
    async with active_engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
        await conn.run_sync(upgrade_user_scoping_sync)
        await conn.run_sync(upgrade_pedagogy_and_cohorts_sync)


async def get_session() -> AsyncIterator[AsyncSession]:
    """FastAPI dependency yielding an async database session."""
    async with AsyncSessionLocal() as session:
        yield session
