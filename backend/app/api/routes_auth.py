"""Authentication and local B2B profile management endpoints."""

from __future__ import annotations

import asyncio
import hmac
import re
import time
import uuid
from typing import Any, Literal

from fastapi import APIRouter, Depends, HTTPException, Request, Response
from pydantic import BaseModel, Field
from sqlalchemy import func, select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession

from app.auth import (
    SESSION_COOKIE_NAME,
    create_session_token,
    get_current_user,
    get_optional_user,
    hash_password_async,
    verify_dummy_password_async,
    verify_password_async,
)
from app.config import get_effective_session_secret, get_settings
from app.db import DEFAULT_LOCAL_USER_ID, Cohort, UserProfile, get_session
from app.db.models import utcnow

router = APIRouter(prefix="/api/auth", tags=["auth"])

_USERNAME_RE = re.compile(r"^[a-z0-9._-]{2,64}$")
_COOKIE_MAX_AGE = 14 * 86400
_REGISTER_LOCK = asyncio.Lock()
_LOGIN_WINDOW_SECONDS = 60.0
_LOGIN_MAX_FAILURES = 10
_LOGIN_MAX_TRACKED_KEYS = 1000
_FAILED_LOGIN_ATTEMPTS: dict[str, list[float]] = {}


def _prune_login_attempts(now: float) -> None:
    stale_keys = []
    for k, timestamps in list(_FAILED_LOGIN_ATTEMPTS.items()):
        recent = [t for t in timestamps if now - t < _LOGIN_WINDOW_SECONDS]
        if recent:
            _FAILED_LOGIN_ATTEMPTS[k] = recent
        else:
            stale_keys.append(k)
    for k in stale_keys:
        _FAILED_LOGIN_ATTEMPTS.pop(k, None)
    if len(_FAILED_LOGIN_ATTEMPTS) >= _LOGIN_MAX_TRACKED_KEYS:
        overflow = len(_FAILED_LOGIN_ATTEMPTS) - _LOGIN_MAX_TRACKED_KEYS + 1
        oldest = sorted(
            _FAILED_LOGIN_ATTEMPTS.items(),
            key=lambda item: max(item[1]) if item[1] else 0.0,
        )[:overflow]
        for k, _ in oldest:
            _FAILED_LOGIN_ATTEMPTS.pop(k, None)


def _check_login_rate_limit(key: str) -> None:
    now = time.monotonic()
    recent = [t for t in _FAILED_LOGIN_ATTEMPTS.get(key, []) if now - t < _LOGIN_WINDOW_SECONDS]
    if recent:
        _FAILED_LOGIN_ATTEMPTS[key] = recent
    else:
        _FAILED_LOGIN_ATTEMPTS.pop(key, None)
    if len(recent) >= _LOGIN_MAX_FAILURES:
        raise HTTPException(
            status_code=429,
            detail="Too many failed login attempts. Please wait 60 seconds and try again.",
        )


def _record_login_failure(key: str) -> None:
    now = time.monotonic()
    _prune_login_attempts(now)
    recent = [t for t in _FAILED_LOGIN_ATTEMPTS.get(key, []) if now - t < _LOGIN_WINDOW_SECONDS]
    recent.append(now)
    _FAILED_LOGIN_ATTEMPTS[key] = recent


def _clear_login_failures(key: str) -> None:
    _FAILED_LOGIN_ATTEMPTS.pop(key, None)


def clear_login_failures_for_username(username: str) -> None:
    """Clear rate-limit lockouts across all client hosts for a given username."""
    suffix = f":{username.strip().lower()}"
    for key in [k for k in _FAILED_LOGIN_ATTEMPTS if k.endswith(suffix)]:
        _FAILED_LOGIN_ATTEMPTS.pop(key, None)


class RegisterRequest(BaseModel):
    username: str = Field(min_length=2, max_length=64)
    display_name: str = Field(min_length=1, max_length=120)
    password: str = Field(min_length=4, max_length=128)
    role: Literal["learner", "instructor"] = "learner"
    invite_code: str = ""
    cohort_code: str = ""


class LoginRequest(BaseModel):
    username: str = Field(min_length=1, max_length=64)
    password: str = Field(min_length=1, max_length=128)


class ChangePasswordRequest(BaseModel):
    current_password: str = Field(min_length=1, max_length=128)
    new_password: str = Field(min_length=4, max_length=128)


def _serialize_user(user: UserProfile | None) -> dict[str, Any] | None:
    if user is None:
        return None
    return {
        "id": user.id,
        "username": user.username,
        "display_name": user.display_name,
        "role": user.role,
        "cohort_id": user.cohort_id,
    }


def _set_session_cookie(response: Response, user_id: str) -> None:
    settings = get_settings()
    token = create_session_token(
        user_id, get_effective_session_secret(settings), ttl_seconds=_COOKIE_MAX_AGE
    )
    response.set_cookie(
        key=SESSION_COOKIE_NAME,
        value=token,
        max_age=_COOKIE_MAX_AGE,
        httponly=True,
        secure=settings.cookie_secure,
        samesite="lax",
        path="/",
    )


async def _count_non_default_profiles(session: AsyncSession) -> int:
    count = await session.scalar(
        select(func.count())
        .select_from(UserProfile)
        .where(UserProfile.id != DEFAULT_LOCAL_USER_ID)
    )
    return int(count or 0)


@router.get("/session")
async def get_auth_session(
    session: AsyncSession = Depends(get_session),
    user: UserProfile | None = Depends(get_optional_user),
) -> dict[str, Any]:
    """Return active auth_mode, authenticated status, and current profile if signed in."""
    settings = get_settings()
    non_default_count = await _count_non_default_profiles(session)
    instructor_registration_available = (
        non_default_count == 0 or bool(settings.instructor_invite_code.strip())
    )
    return {
        "auth_mode": settings.auth_mode,
        "authenticated": user is not None,
        "has_any_profiles": non_default_count > 0,
        "instructor_code_required": non_default_count > 0,
        "instructor_registration_available": instructor_registration_available,
        "user": _serialize_user(user),
    }


@router.post("/register")
async def register_profile(
    payload: RegisterRequest,
    response: Response,
    session: AsyncSession = Depends(get_session),
) -> dict[str, Any]:
    """Register a local B2B learner or instructor account and set signed HttpOnly cookie."""
    settings = get_settings()
    username = payload.username.strip().lower()
    if username == "local" or not _USERNAME_RE.match(username):
        raise HTTPException(
            status_code=400,
            detail="Username must be 2-64 lowercase chars (a-z, 0-9, '.', '_', '-') and cannot be 'local'.",
        )
    display_name = payload.display_name.strip()
    if not display_name:
        raise HTTPException(status_code=400, detail="Display name cannot be empty.")

    async with _REGISTER_LOCK:
        existing = (
            await session.scalars(select(UserProfile).where(UserProfile.username == username))
        ).first()
        if existing is not None:
            raise HTTPException(status_code=409, detail=f"Username '{username}' is already taken.")

        non_default_count = await _count_non_default_profiles(session)
        if non_default_count == 0:
            # First classroom/cohort profile bootstraps cleanly as instructor
            assigned_role = "instructor"
        elif payload.role == "instructor":
            configured_code = settings.instructor_invite_code.strip()
            if not configured_code or not hmac.compare_digest(
                payload.invite_code.strip(), configured_code
            ):
                raise HTTPException(
                    status_code=403,
                    detail="Valid INSTRUCTOR_INVITE_CODE is required to register additional instructors.",
                )
            assigned_role = "instructor"
        else:
            assigned_role = "learner"

        cohort_id: str | None = None
        clean_cohort_code = payload.cohort_code.strip().upper()
        if clean_cohort_code:
            cohort = (
                await session.scalars(
                    select(Cohort).where(func.upper(Cohort.code) == clean_cohort_code)
                )
            ).first()
            if cohort is None:
                raise HTTPException(
                    status_code=400,
                    detail=f"Cohort code '{clean_cohort_code}' was not found.",
                )
            cohort_id = cohort.id

        pw_hash = await hash_password_async(payload.password)
        now = utcnow()
        profile = UserProfile(
            id=f"usr-{uuid.uuid4().hex[:12]}",
            username=username,
            display_name=display_name,
            role=assigned_role,
            password_hash=pw_hash,
            cohort_id=cohort_id,
            created_at=now,
            last_active_at=now,
        )
        session.add(profile)
        try:
            await session.commit()
            await session.refresh(profile)
        except IntegrityError as exc:
            await session.rollback()
            raise HTTPException(
                status_code=409, detail=f"Username '{username}' is already taken."
            ) from exc

    _set_session_cookie(response, profile.id)
    return {"authenticated": True, "user": _serialize_user(profile)}


@router.post("/login")
async def login_profile(
    payload: LoginRequest,
    request: Request,
    response: Response,
    session: AsyncSession = Depends(get_session),
) -> dict[str, Any]:
    """Authenticate an existing B2B profile and issue a signed HttpOnly session cookie."""
    username = payload.username.strip().lower()
    client_host = request.client.host if request.client else "local"
    rate_key = f"{client_host}:{username}"
    _check_login_rate_limit(rate_key)

    profile = (
        await session.scalars(select(UserProfile).where(UserProfile.username == username))
    ).first()
    if profile is None or profile.id == DEFAULT_LOCAL_USER_ID:
        await verify_dummy_password_async(payload.password)
        _record_login_failure(rate_key)
        raise HTTPException(status_code=401, detail="Invalid username or password.")

    if not await verify_password_async(payload.password, profile.password_hash):
        _record_login_failure(rate_key)
        raise HTTPException(status_code=401, detail="Invalid username or password.")

    _clear_login_failures(rate_key)
    profile.last_active_at = utcnow()
    await session.commit()

    _set_session_cookie(response, profile.id)
    return {"authenticated": True, "user": _serialize_user(profile)}


@router.post("/change-password")
async def change_password(
    payload: ChangePasswordRequest,
    response: Response,
    session: AsyncSession = Depends(get_session),
    current_user: UserProfile = Depends(get_current_user),
) -> dict[str, Any]:
    """Allow an authenticated profile user to rotate their own password."""
    if current_user.id == DEFAULT_LOCAL_USER_ID or not current_user.password_hash:
        raise HTTPException(
            status_code=400,
            detail="Local default profile does not use password authentication.",
        )
    if not await verify_password_async(payload.current_password, current_user.password_hash):
        raise HTTPException(status_code=401, detail="Current password is incorrect.")

    current_user.password_hash = await hash_password_async(payload.new_password)
    current_user.last_active_at = utcnow()
    await session.commit()
    await session.refresh(current_user)
    clear_login_failures_for_username(current_user.username)
    _set_session_cookie(response, current_user.id)
    return {"updated": True, "user": _serialize_user(current_user)}


@router.post("/logout")
async def logout_profile(response: Response) -> dict[str, Any]:
    """Clear the signed session cookie."""
    response.delete_cookie(key=SESSION_COOKIE_NAME, path="/")
    return {"authenticated": False, "user": None}
