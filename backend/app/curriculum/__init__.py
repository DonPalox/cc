"""Curriculum package exporting tracks, lessons, and hardware comparisons."""

from app.curriculum.service import (
    ALL_TRACKS,
    get_all_lessons,
    get_hardware_platforms,
    get_lesson,
    get_track,
    get_tracks,
    validate_curriculum_integrity,
)

__all__ = [
    "ALL_TRACKS",
    "get_all_lessons",
    "get_hardware_platforms",
    "get_lesson",
    "get_track",
    "get_tracks",
    "validate_curriculum_integrity",
]
