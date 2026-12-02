"""Live Stage-1 source fetchers and pure XML/JSON parsers for arXiv, GitHub Releases, and RSS/Atom."""

from __future__ import annotations

import asyncio
import hashlib
import html
import re
import xml.etree.ElementTree as ET
from datetime import UTC, datetime
from email.utils import parsedate_to_datetime
from typing import Any

import httpx

ARXIV_API_URL = "https://export.arxiv.org/api/query"
GITHUB_REPOS = [
    ("Qiskit/qiskit", "Qiskit SDK"),
    ("quantumlib/Cirq", "Google Cirq"),
    ("PennyLaneAI/pennylane", "PennyLane"),
    ("quantumlib/Stim", "Stim QEC Simulator"),
]
OFFICIAL_FEEDS = [
    ("Quantum Computing Report", "https://quantumcomputingreport.com/feed/"),
]

USER_AGENT = "QuantaAtlas/0.1 (Quantum Computing Academy; local educational sync)"

ATOM_NS = {"atom": "http://www.w3.org/2005/Atom"}


def _make_id(prefix: str, raw_key: str) -> str:
    digest = hashlib.sha1(raw_key.encode("utf-8")).hexdigest()[:16]
    return f"{prefix}-{digest}"


def parse_arxiv_atom(xml_text: str) -> list[dict[str, Any]]:
    """Parse arXiv Atom XML response into normalized raw radar dictionaries."""
    root = ET.fromstring(xml_text)
    items: list[dict[str, Any]] = []
    for entry in root.findall("atom:entry", ATOM_NS):
        arxiv_id_url = (entry.findtext("atom:id", "", ATOM_NS) or "").strip()
        title = " ".join((entry.findtext("atom:title", "", ATOM_NS) or "").split())
        summary = " ".join((entry.findtext("atom:summary", "", ATOM_NS) or "").split())
        published = (entry.findtext("atom:published", "", ATOM_NS) or "")[:10]
        if not title or not arxiv_id_url:
            continue
        authors = [
            " ".join((a.findtext("atom:name", "", ATOM_NS) or "").split())
            for a in entry.findall("atom:author", ATOM_NS)
        ]
        authors = [a for a in authors if a][:6]
        cats = [
            c.attrib.get("term", "")
            for c in entry.findall("atom:category", ATOM_NS)
            if c.attrib.get("term")
        ]
        items.append(
            {
                "id": _make_id("arxiv", arxiv_id_url),
                "source": "arXiv quant-ph",
                "source_type": "paper",
                "title": title,
                "summary_en": summary,
                "url": arxiv_id_url,
                "published_at": published or "2026-01-01",
                "authors": authors,
                "tags": cats[:4] + ["arxiv"],
            }
        )
    return items


def parse_github_releases(repo_slug: str, label: str, releases: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Parse GitHub REST API releases payload into normalized raw radar items."""
    items: list[dict[str, Any]] = []
    for rel in releases:
        if rel.get("draft"):
            continue
        tag = str(rel.get("tag_name") or "").strip()
        name = str(rel.get("name") or tag).strip()
        html_url = str(rel.get("html_url") or f"https://github.com/{repo_slug}/releases").strip()
        published = str(rel.get("published_at") or rel.get("created_at") or "")[:10]
        body = " ".join(str(rel.get("body") or f"New release {tag} of {label}.").split())
        if len(body) > 900:
            body = body[:900] + "..."
        items.append(
            {
                "id": _make_id("gh", f"{repo_slug}:{tag or html_url}"),
                "source": f"GitHub · {label}",
                "source_type": "release",
                "title": f"{label} {name}",
                "summary_en": body or f"Official release {name} of {label}.",
                "url": html_url,
                "published_at": published or "2026-01-01",
                "authors": [repo_slug.split("/")[0]],
                "tags": [label.lower().replace(" ", "-"), "release", "sdk"],
            }
        )
    return items


_HTML_TAG_RE = re.compile(r"<[^>]+>")
_ISO_DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}")


def normalize_published_date(raw_date: str | None, fallback: str = "2026-01-01") -> str:
    """Normalize ISO-8601 or RFC-2822 (RSS pubDate) strings into 'YYYY-MM-DD'."""
    text = (raw_date or "").strip()
    if not text:
        return fallback
    if _ISO_DATE_RE.match(text):
        return text[:10]
    try:
        dt = parsedate_to_datetime(text)
        if dt.tzinfo is not None:
            dt = dt.astimezone(UTC)
        return dt.strftime("%Y-%m-%d")
    except Exception:
        pass
    for fmt in ("%a, %d %b %Y", "%d %b %Y", "%b %d, %Y"):
        try:
            return datetime.strptime(text[:16].strip(), fmt).strftime("%Y-%m-%d")
        except Exception:
            continue
    return fallback


def _clean_html_text(raw: str, max_len: int = 800) -> str:
    stripped = _HTML_TAG_RE.sub(" ", raw or "")
    unescaped = html.unescape(stripped)
    return " ".join(unescaped.split())[:max_len]


def _extract_atom_link(entry: ET.Element) -> str:
    links = entry.findall("atom:link", ATOM_NS)
    for link_el in links:
        rel = (link_el.attrib.get("rel") or "alternate").strip().lower()
        href = (link_el.attrib.get("href") or "").strip()
        if rel == "alternate" and href:
            return href
    for link_el in links:
        href = (link_el.attrib.get("href") or "").strip()
        if href:
            return href
    return ""


def parse_rss_or_atom(source_name: str, xml_text: str) -> list[dict[str, Any]]:
    """Parse generic RSS 2.0 or Atom feed into normalized raw radar items."""
    root = ET.fromstring(xml_text)
    items: list[dict[str, Any]] = []

    # Try Atom first
    atom_entries = root.findall("atom:entry", ATOM_NS)
    if atom_entries:
        for entry in atom_entries[:8]:
            title = _clean_html_text(entry.findtext("atom:title", "", ATOM_NS) or "", max_len=500)
            url = _extract_atom_link(entry)
            summary = _clean_html_text(entry.findtext("atom:summary", "", ATOM_NS) or "", max_len=800)
            pub_raw = (
                entry.findtext("atom:published", "", ATOM_NS)
                or entry.findtext("atom:updated", "", ATOM_NS)
                or ""
            )
            pub = normalize_published_date(pub_raw)
            if title and url:
                items.append(
                    {
                        "id": _make_id("feed", url),
                        "source": source_name,
                        "source_type": "blog",
                        "title": title,
                        "summary_en": summary or title,
                        "url": url,
                        "published_at": pub,
                        "authors": [source_name],
                        "tags": ["industry", "news"],
                    }
                )
        return items

    # RSS 2.0
    for item in root.findall(".//item")[:8]:
        title = _clean_html_text(item.findtext("title") or "", max_len=500)
        url = (item.findtext("link") or "").strip()
        desc = _clean_html_text(item.findtext("description") or "", max_len=800)
        pub = normalize_published_date(item.findtext("pubDate"))
        if title and url:
            items.append(
                {
                    "id": _make_id("feed", url),
                    "source": source_name,
                    "source_type": "blog",
                    "title": title,
                    "summary_en": desc or title,
                    "url": url,
                    "published_at": pub,
                    "authors": [source_name],
                    "tags": ["industry", "news"],
                }
            )
    return items


async def fetch_arxiv_live(client: httpx.AsyncClient) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Fetch recent quant-ph papers respecting arXiv 1 request per 3s Terms of Use."""
    queries = [
        ("latest_quant_ph", "cat:quant-ph", 12),
        (
            "frontier_qec_hw",
            'cat:quant-ph AND (abs:qLDPC OR abs:"surface code" OR abs:QSVT OR abs:"neutral atom")',
            8,
        ),
    ]
    collected: list[dict[str, Any]] = []
    errors: list[str] = []

    for idx, (label, query, max_results) in enumerate(queries):
        if idx > 0:
            # Respect arXiv Terms of Use: max 1 request every 3 seconds
            await asyncio.sleep(3.1)
        try:
            resp = await client.get(
                ARXIV_API_URL,
                params={
                    "search_query": query,
                    "start": 0,
                    "max_results": max_results,
                    "sortBy": "submittedDate",
                    "sortOrder": "descending",
                },
            )
            resp.raise_for_status()
            collected.extend(parse_arxiv_atom(resp.text))
        except Exception as exc:
            errors.append(f"{label}: {exc}")

    status = {
        "ok": len(collected) > 0,
        "count": len(collected),
        "error": "; ".join(errors) if errors else "",
    }
    return collected, status


async def fetch_github_live(
    client: httpx.AsyncClient, github_token: str = ""
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Fetch latest GitHub releases for core quantum SDKs concurrently."""
    headers = {"Accept": "application/vnd.github+json", "User-Agent": USER_AGENT}
    if github_token.strip():
        headers["Authorization"] = f"Bearer {github_token.strip()}"

    async def _fetch_repo(slug: str, label: str) -> tuple[list[dict[str, Any]], str | None]:
        try:
            resp = await client.get(
                f"https://api.github.com/repos/{slug}/releases",
                params={"per_page": 3},
                headers=headers,
            )
            resp.raise_for_status()
            data = resp.json()
            if isinstance(data, list):
                return parse_github_releases(slug, label, data), None
            return [], None
        except Exception as exc:
            return [], f"{slug}: {exc}"

    results = await asyncio.gather(*(_fetch_repo(slug, label) for slug, label in GITHUB_REPOS))
    collected: list[dict[str, Any]] = []
    errors: list[str] = []
    for repo_items, err in results:
        collected.extend(repo_items)
        if err:
            errors.append(err)

    return collected, {
        "ok": len(collected) > 0,
        "count": len(collected),
        "error": "; ".join(errors) if errors else "",
    }


async def fetch_rss_live(client: httpx.AsyncClient) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Best-effort fetch of official RSS/Atom news feeds."""
    collected: list[dict[str, Any]] = []
    errors: list[str] = []
    for name, url in OFFICIAL_FEEDS:
        try:
            resp = await client.get(url)
            resp.raise_for_status()
            collected.extend(parse_rss_or_atom(name, resp.text))
        except Exception as exc:
            errors.append(f"{name}: {exc}")

    return collected, {
        "ok": len(collected) > 0,
        "count": len(collected),
        "error": "; ".join(errors) if errors else "",
    }
