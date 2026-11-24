"""Self-contained authentication helpers for local single-user and B2B multi-profile modes."""

from __future__ import annotations

import asyncio
import base64
import hashlib
import hmac
import json
import secrets
import time
from typing import Any

from fastapi import Depends, HTTPException, Request
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession

from app.config import get_effective_session_secret, get_settings
from app.db import DEFAULT_LOCAL_USER_ID, UserProfile, get_session
from app.db.models import utcnow

SESSION_COOKIE_NAME = "quanta_session"
_PBKDF2_ITERATIONS = 260_000


def _b64u_encode(raw: bytes) -> str:
    return base64.urlsafe_b64encode(raw).rstrip(b"=").decode("ascii")


def _b64u_decode(text: str) -> bytes:
    pad = "=" * ((4 - len(text) % 4) % 4)
    return base64.urlsafe_b64decode(text + pad)


def hash_password(password: str) -> str:
    """Hash a password/PIN using PBKDF2-HMAC-SHA256 with random 16-byte salt."""
    salt = secrets.token_bytes(16)
    dk = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, _PBKDF2_ITERATIONS)
    return f"pbkdf2_sha256${_PBKDF2_ITERATIONS}${salt.hex()}${dk.hex()}"


def verify_password(password: str, stored: str) -> bool:
    """Verify a password/PIN in constant time against a stored PBKDF2 hash."""
    try:
        algo, iters_s, salt_hex, hash_hex = stored.split("$", 3)
        if algo != "pbkdf2_sha256":
            return False
        dk = hashlib.pbkdf2_hmac(
            "sha256",
            password.encode("utf-8"),
            bytes.fromhex(salt_hex),
            int(iters_s),
        )
        return hmac.compare_digest(dk.hex(), hash_hex)
    except Exception:
        return False


_DUMMY_PASSWORD_HASH = hash_password("quanta-atlas-dummy-timing-guard")


async def hash_password_async(password: str) -> str:
    """Hash a password off the asyncio event loop."""
    return await asyncio.to_thread(hash_password, password)


async def verify_password_async(password: str, stored: str) -> bool:
    """Verify a password off the asyncio event loop."""
    return await asyncio.to_thread(verify_password, password, stored)


async def verify_dummy_password_async(password: str) -> bool:
    """Run constant-time dummy PBKDF2 verification when username does not exist."""
    return await asyncio.to_thread(verify_password, password, _DUMMY_PASSWORD_HASH)


def create_session_token(
    user_id: str, secret: str, ttl_seconds: int = 14 * 86400
) -> str:
    """Create a signed stateless session token containing user ID and expiry."""
    payload = {"uid": user_id, "exp": int(time.time()) + ttl_seconds}
    body = _b64u_encode(json.dumps(payload, separators=(",", ":")).encode("utf-8"))
    sig = _b64u_encode(hmac.new(secret.encode("utf-8"), body.encode("ascii"), hashlib.sha256).digest())
    return f"{body}.{sig}"


def verify_session_token(token: str, secret: str) -> str | None:
    """Validate token signature and expiration; return user_id or None."""
    if not token or "." not in token:
        return None
    try:
        body, sig = token.split(".", 1)
        expected = _b64u_encode(
            hmac.new(secret.encode("utf-8"), body.encode("ascii"), hashlib.sha256).digest()
        )
        if not hmac.compare_digest(sig, expected):
            return None
        data: dict[str, Any] = json.loads(_b64u_decode(body).decode("utf-8"))
        if int(data.get("exp", 0)) < int(time.time()):
            return None
        uid = data.get("uid")
        return str(uid) if isinstance(uid, str) and uid else None
    except Exception:
        return None


async def ensure_local_default_profile(session: AsyncSession) -> UserProfile:
    """Return the default single-user profile, creating it on demand safely under concurrency."""
    profile = await session.get(UserProfile, DEFAULT_LOCAL_USER_ID)
    if profile is not None:
        return profile
    now = utcnow()
    profile = UserProfile(
        id=DEFAULT_LOCAL_USER_ID,
        username="local",
        display_name="Local Learner",
        role="instructor",
        password_hash="",
        created_at=now,
        last_active_at=now,
    )
    session.add(profile)
    try:
        await session.commit()
        await session.refresh(profile)
        return profile
    except IntegrityError:
        await session.rollback()
        existing = await session.get(UserProfile, DEFAULT_LOCAL_USER_ID)
        if existing is not None:
            return existing
        raise


async def get_optional_user(
    request: Request,
    session: AsyncSession = Depends(get_session),
) -> UserProfile | None:
    """Resolve current UserProfile without raising 401 in unauthenticated profiles mode."""
    settings = get_settings()
    if settings.auth_mode == "local":
        return await ensure_local_default_profile(session)

    token = request.cookies.get(SESSION_COOKIE_NAME, "")
    secret = get_effective_session_secret(settings)
    user_id = verify_session_token(token, secret)
    if not user_id:
        return None
    profile = (
        await session.scalars(select(UserProfile).where(UserProfile.id == user_id))
    ).first()
    if profile is not None:
        now = utcnow()
        last_act = profile.last_active_at
        if last_act.tzinfo is None:
            last_act = last_act.replace(tzinfo=now.tzinfo)
        if (now - last_act).total_seconds() >= 60:
            profile.last_active_at = now
            await session.commit()
    return profile


async def get_current_user(
    request: Request,
    session: AsyncSession = Depends(get_session),
) -> UserProfile:
    """Require an active local or authenticated B2B profile."""
    user = await get_optional_user(request, session)
    if user is None:
        raise HTTPException(status_code=401, detail="Authentication required")
    return user


async def require_instructor(
    user: UserProfile = Depends(get_current_user),
) -> UserProfile:
    """Restrict access to instructors (always granted in local solo mode)."""
    if user.id != DEFAULT_LOCAL_USER_ID and user.role != "instructor":
        raise HTTPException(status_code=403, detail="Instructor role required")
    return user
