"""Application configuration loaded from environment / .env file."""

import os
import secrets
from contextlib import suppress
from functools import lru_cache
from pathlib import Path
from typing import Literal

from pydantic_settings import BaseSettings, SettingsConfigDict

BASE_DIR = Path(__file__).resolve().parent.parent
_EPHEMERAL_SESSION_SECRET: str | None = None
_CACHED_FILE_SESSION_SECRET: str | None = None


class Settings(BaseSettings):
    """Runtime settings for QuantaAtlas backend."""

    model_config = SettingsConfigDict(
        env_file=str(BASE_DIR / ".env"),
        env_file_encoding="utf-8",
        extra="ignore",
    )

    app_name: str = "QuantaAtlas Quantum Computing Academy"
    database_url: str = f"sqlite+aiosqlite:///{(BASE_DIR / 'data' / 'academy.db').as_posix()}"
    cors_origins: list[str] = [
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ]
    gemini_api_key: str = ""
    openai_api_key: str = ""
    github_token: str = ""
    radar_auto_sync_enabled: bool = True
    radar_auto_sync_hours: int = 24
    max_concurrent_runs: int = 4
    enabled_packs: str = "*"
    auth_mode: Literal["local", "profiles"] = "local"
    session_secret: str = ""
    instructor_invite_code: str = ""
    cookie_secure: bool = False

    @property
    def ai_provider(self) -> str | None:
        if self.gemini_api_key.strip():
            return "gemini"
        if self.openai_api_key.strip():
            return "openai"
        return None


def get_effective_session_secret(settings: Settings) -> str:
    """Return configured HMAC session secret, or persist/reuse a cached local random secret."""
    global _EPHEMERAL_SESSION_SECRET, _CACHED_FILE_SESSION_SECRET
    configured = settings.session_secret.strip()
    if configured:
        return configured
    if "PYTEST_CURRENT_TEST" in os.environ:
        if _EPHEMERAL_SESSION_SECRET is None:
            _EPHEMERAL_SESSION_SECRET = secrets.token_hex(32)
        return _EPHEMERAL_SESSION_SECRET
    if _CACHED_FILE_SESSION_SECRET is not None:
        return _CACHED_FILE_SESSION_SECRET
    secret_file = BASE_DIR / "data" / ".session_secret"
    secret_file.parent.mkdir(parents=True, exist_ok=True)
    if secret_file.is_file():
        existing = secret_file.read_text(encoding="utf-8").strip()
        if len(existing) >= 32:
            with suppress(OSError):
                os.chmod(secret_file, 0o600)
            _CACHED_FILE_SESSION_SECRET = existing
            return existing
    generated = secrets.token_hex(32)
    secret_file.write_text(generated, encoding="utf-8")
    with suppress(OSError):
        os.chmod(secret_file, 0o600)
    _CACHED_FILE_SESSION_SECRET = generated
    return generated


def get_enabled_pack_set(settings: Settings) -> set[str] | None:
    """Return allowed content pack IDs, or None when wildcard '*' enables all packs."""
    raw = settings.enabled_packs.strip()
    if not raw or raw == "*":
        return None
    if raw.lower() == "none":
        return set()
    return {p.strip().lower() for p in raw.split(",") if p.strip()}


def mask_secret(value: str) -> str:
    """Return a masked preview of an API key without exposing the secret."""
    clean = value.strip()
    if not clean:
        return ""
    if len(clean) <= 6:
        return "***"
    return f"...{clean[-4:]}"


def update_env_keys(
    updates: dict[str, str | None],
    env_path: Path | None = None,
) -> None:
    """Safely update or remove key=value pairs in .env and clear Settings cache."""
    target = env_path or (BASE_DIR / ".env")
    existing_lines = (
        target.read_text(encoding="utf-8").splitlines() if target.exists() else []
    )

    pending = {k: v for k, v in updates.items()}
    new_lines: list[str] = []
    seen: set[str] = set()

    for line in existing_lines:
        stripped = line.strip()
        if not stripped or stripped.startswith("#") or "=" not in stripped:
            new_lines.append(line)
            continue
        key = stripped.split("=", 1)[0].strip()
        if key in pending:
            seen.add(key)
            val = pending[key]
            if val is not None and val.strip():
                safe_val = val.strip().replace("\r", "").replace("\n", "")
                new_lines.append(f"{key}={safe_val}")
            continue
        new_lines.append(line)

    for key, val in pending.items():
        if key not in seen and val is not None and val.strip():
            safe_val = val.strip().replace("\r", "").replace("\n", "")
            new_lines.append(f"{key}={safe_val}")

    target.parent.mkdir(parents=True, exist_ok=True)
    content = "\n".join(new_lines) + ("\n" if new_lines else "")
    target.write_text(content, encoding="utf-8")
    if env_path is None:
        for key, val in pending.items():
            if val is not None and val.strip():
                os.environ[key] = val.strip().replace("\r", "").replace("\n", "")
            else:
                os.environ.pop(key, None)
    get_settings.cache_clear()


@lru_cache
def get_settings() -> Settings:
    """Return cached settings singleton."""
    return Settings()
