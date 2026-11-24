"""Declarative Content Pack loader for modular local tracks, challenges, and flashcards."""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import TYPE_CHECKING, Any

import yaml

from app.config import BASE_DIR, Settings, get_enabled_pack_set, get_settings
from app.curriculum.schema import Track

if TYPE_CHECKING:
    from app.practice.schema import CodingChallenge, FlashcardItem


@dataclass
class LoadedPacks:
    """Validated curriculum tracks, challenges, and flashcards loaded from content packs."""

    tracks: list[Track] = field(default_factory=list)
    challenges: list[CodingChallenge] = field(default_factory=list)
    flashcards: list[FlashcardItem] = field(default_factory=list)
    pack_ids: list[str] = field(default_factory=list)


def _safe_read_pack_text(root: Path, base_dir: Path, rel_path: str) -> str:
    target = (base_dir / rel_path).resolve()
    root_resolved = root.resolve()
    if not target.is_relative_to(root_resolved):
        raise ValueError(f"Pack asset path '{rel_path}' escapes pack directory '{root_resolved}'")
    if not target.is_file():
        raise FileNotFoundError(f"Missing pack asset file: {target}")
    return target.read_text(encoding="utf-8").strip()


def _resolve_track_assets(raw: dict[str, Any], track_file: Path, pack_root: Path) -> Track:
    data = dict(raw)
    base_dir = track_file.parent
    resolved_lessons: list[dict[str, Any]] = []
    for lesson in data.get("lessons", []):
        lcopy = dict(lesson)
        resolved_sections: list[dict[str, Any]] = []
        for sec in lcopy.get("sections", []):
            scopy = dict(sec)
            body = dict(scopy.get("body") or {})
            if "body_es_file" in scopy:
                body["es"] = _safe_read_pack_text(pack_root, base_dir, str(scopy.pop("body_es_file")))
            if "body_en_file" in scopy:
                body["en"] = _safe_read_pack_text(pack_root, base_dir, str(scopy.pop("body_en_file")))
            if body:
                scopy["body"] = body
            if "code_example_file" in scopy:
                scopy["code_example"] = _safe_read_pack_text(
                    pack_root, base_dir, str(scopy.pop("code_example_file"))
                )
            if isinstance(scopy.get("worked_example"), dict):
                we = dict(scopy["worked_example"])
                if "verification_code_file" in we:
                    we["verification_code"] = _safe_read_pack_text(
                        pack_root, base_dir, str(we.pop("verification_code_file"))
                    )
                scopy["worked_example"] = we
            resolved_sections.append(scopy)
        lcopy["sections"] = resolved_sections
        resolved_lessons.append(lcopy)
    data["lessons"] = resolved_lessons
    return Track.model_validate(data)


def _resolve_challenge_assets(meta_file: Path, pack_root: Path) -> CodingChallenge:
    from app.practice.schema import CodingChallenge

    raw = yaml.safe_load(meta_file.read_text(encoding="utf-8")) or {}
    if not isinstance(raw, dict):
        raise ValueError(f"Challenge metadata in '{meta_file}' must be a mapping")
    data = dict(raw)
    cdir = meta_file.parent

    if "starter_code" not in data:
        rel = str(data.pop("starter_file", "starter.py"))
        data["starter_code"] = _safe_read_pack_text(pack_root, cdir, rel)
    else:
        data.pop("starter_file", None)

    if "reference_solution" not in data:
        rel = str(data.pop("solution_file", "solution.py"))
        data["reference_solution"] = _safe_read_pack_text(pack_root, cdir, rel)
    else:
        data.pop("solution_file", None)

    if "grader_script" not in data:
        rel = str(data.pop("grader_file", "grader.py"))
        data["grader_script"] = _safe_read_pack_text(pack_root, cdir, rel)
    else:
        data.pop("grader_file", None)

    return CodingChallenge.model_validate(data)


def load_content_packs(
    packs_dir: Path | None = None,
    enabled_packs: str | None = None,
    include_practice: bool = True,
    include_tracks: bool = True,
) -> LoadedPacks:
    """Load declarative curriculum tracks, challenges, and flashcards from content packs."""
    root = packs_dir if packs_dir is not None else (BASE_DIR.parent / "content" / "packs")
    if not root.is_dir():
        return LoadedPacks()

    if include_practice:
        from app.practice.schema import FlashcardItem

    if enabled_packs is None:
        settings = get_settings()
        allowed_set = get_enabled_pack_set(settings)
    else:
        allowed_set = get_enabled_pack_set(Settings(enabled_packs=enabled_packs))

    loaded = LoadedPacks()

    for pack_dir in sorted(p for p in root.iterdir() if p.is_dir()):
        manifest_path = pack_dir / "pack.yaml"
        if not manifest_path.is_file():
            continue

        manifest = yaml.safe_load(manifest_path.read_text(encoding="utf-8")) or {}
        pack_id = str(manifest.get("id") or pack_dir.name).strip()
        if not pack_id:
            continue
        if allowed_set is not None and pack_id.lower() not in allowed_set:
            continue

        loaded.pack_ids.append(pack_id)

        tracks_dir = pack_dir / "tracks"
        if include_tracks and tracks_dir.is_dir():
            for tf in sorted(tracks_dir.glob("*.yaml")):
                raw_track = yaml.safe_load(tf.read_text(encoding="utf-8")) or {}
                loaded.tracks.append(_resolve_track_assets(raw_track, tf, pack_dir))

        challenges_dir = pack_dir / "challenges"
        if include_practice and challenges_dir.is_dir():
            for meta_file in sorted(challenges_dir.glob("*/meta.yaml")):
                loaded.challenges.append(_resolve_challenge_assets(meta_file, pack_dir))

        flashcards_dir = pack_dir / "flashcards"
        if include_practice and flashcards_dir.is_dir():
            for ff in sorted(flashcards_dir.glob("*.yaml")):
                raw_fc = yaml.safe_load(ff.read_text(encoding="utf-8"))
                items = (
                    raw_fc.get("flashcards", [])
                    if isinstance(raw_fc, dict)
                    else (raw_fc or [])
                )
                for item in items:
                    loaded.flashcards.append(FlashcardItem.model_validate(item))

    return loaded
