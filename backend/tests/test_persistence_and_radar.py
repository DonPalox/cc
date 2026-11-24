"""Tests for SQLite persistence, Export/Import JSON roundtrip, Radar classifier, parsers, and micro-lessons."""

import json
from datetime import UTC, datetime, timedelta
from pathlib import Path

import pytest
from httpx import AsyncClient
from sqlalchemy.ext.asyncio import AsyncSession

from app.config import mask_secret, update_env_keys
from app.db.models import SyncLog
from app.radar.classifier import classify_radar_item
from app.radar.service import should_auto_sync
from app.radar.sources import parse_arxiv_atom, parse_github_releases, parse_rss_or_atom


def test_radar_deterministic_classifier() -> None:
    qec = classify_radar_item(
        "High-threshold Bivariate Bicycle qLDPC codes with BP+OSD decoding",
        "We analyze fault-tolerant logical memory overhead for surface code and qLDPC stabilizers.",
    )
    assert "spec-qec" in qec["specialization_ids"]

    crypto = classify_radar_item(
        "Implementing NIST FIPS 203 ML-KEM Post-Quantum Key Encapsulation in TLS",
        "Migration guide from RSA/ECC to lattice-based ML-KEM and ML-DSA.",
    )
    assert "spec-crypto" in crypto["specialization_ids"]

    hw = classify_radar_item(
        "Scaling Neutral Atom Arrays via Rydberg Blockade and Optical Tweezers",
        "High-fidelity two-qubit gate calibration on movable rubidium atoms.",
    )
    assert "spec-hardware" in hw["specialization_ids"]

    algo = classify_radar_item(
        "Optimal Polynomial Approximations in QSVT via Block-Encoding",
        "Quantum Singular Value Transformation for matrix inversion and phase estimation.",
    )
    assert "spec-algorithms" in algo["specialization_ids"]

    qcvv = classify_radar_item(
        "Interleaved Randomized Benchmarking and DRAG Pulse Calibration",
        "Layer Fidelity and EPLG with Pauli Twirling and Gate Set Tomography.",
    )
    assert "spec-qcvv" in qcvv["specialization_ids"]

    qit = classify_radar_item(
        "Derandomized Classical Shadows and Matrix Product State Contraction",
        "Median-of-Means estimation and Diamond Norm bounds for Tensor Network simulation.",
    )
    assert "spec-qit-tn" in qit["specialization_ids"]

    ftqc = classify_radar_item(
        "Fault-Tolerant Quantum Resource Estimation (QRE) with CUDA-Q and Adaptive QIR",
        "Evaluates Gidney adders, QROAM lookup T-count, and Quantum Fisher Information.",
    )
    assert "spec-ftqc-eng" in ftqc["specialization_ids"]

    neutral_text = classify_radar_item(
        "Important Component Choice in General QSVT Subroutines",
        "Discusses timestamps and amplitude amplification benchmarks.",
    )
    assert "spec-qit-tn" not in neutral_text["specialization_ids"]

    # Word-boundary regression: 'estimate'/'spectral'/'special' must not trigger 'stim' or 'pec'
    chem_est = classify_radar_item(
        "Spectral estimation of ground state energies in molecular Hamiltonians",
        "We estimate molecular ground states using variational circuits without special hardware.",
    )
    assert "stim" not in chem_est["tags"]
    assert "pec" not in chem_est["tags"]
    assert "spec-qec" not in chem_est["specialization_ids"]
    assert "spec-software" not in chem_est["specialization_ids"]
    assert "spec-chemistry" in chem_est["specialization_ids"]

    # Stem regression: full words transpiler/compiler/cryptography must match
    sw_stem = classify_radar_item(
        "Next-Generation Quantum Transpiler and Compiler Passes",
        "Automated routing optimization for modular devices.",
    )
    assert "spec-software" in sw_stem["specialization_ids"]

    crypto_stem = classify_radar_item(
        "Practical Post-Quantum Cryptography Migration Benchmarks",
        "Evaluates lattice-based cryptographic handshakes in production.",
    )
    assert "spec-crypto" in crypto_stem["specialization_ids"]


def test_arxiv_and_github_parsers() -> None:
    sample_xml = """<?xml version="1.0" encoding="UTF-8"?>
    <feed xmlns="http://www.w3.org/2005/Atom">
      <entry>
        <id>http://arxiv.org/abs/2601.12345v1</id>
        <published>2026-01-15T12:00:00Z</published>
        <title>Transversal Gates on qLDPC Codes</title>
        <summary>We demonstrate transversal fault-tolerant gates on qLDPC blocks.</summary>
        <author><name>Alice Quantum</name></author>
        <category term="quant-ph" />
      </entry>
    </feed>
    """
    parsed_arxiv = parse_arxiv_atom(sample_xml)
    assert len(parsed_arxiv) == 1
    assert parsed_arxiv[0]["title"] == "Transversal Gates on qLDPC Codes"
    assert parsed_arxiv[0]["authors"] == ["Alice Quantum"]

    sample_gh = [
        {
            "tag_name": "2.6.2",
            "name": "Qiskit 2.6.2",
            "html_url": "https://github.com/Qiskit/qiskit/releases/tag/2.6.2",
            "published_at": "2026-05-01T00:00:00Z",
            "body": "Transpiler optimizations and OpenQASM 3 improvements.",
            "draft": False,
        }
    ]
    parsed_gh = parse_github_releases("Qiskit/qiskit", "Qiskit SDK", sample_gh)
    assert len(parsed_gh) == 1
    assert parsed_gh[0]["source_type"] == "release"
    assert "Qiskit SDK" in parsed_gh[0]["title"]

    rss_xml = """<?xml version="1.0" encoding="UTF-8"?>
    <rss version="2.0"><channel><item>
      <title>QuEra &amp; Harvard Milestone</title>
      <link>https://example.com/qcr-1</link>
      <pubDate>Sat, 21 Nov 2026 14:30:00 +0000</pubDate>
      <description>&lt;p&gt;Neutral atom &amp;#8217;magic state&amp;#8217; results.&lt;/p&gt;</description>
    </item></channel></rss>
    """
    parsed_rss = parse_rss_or_atom("Quantum Computing Report", rss_xml)
    assert len(parsed_rss) == 1
    assert parsed_rss[0]["published_at"] == "2026-11-21"
    assert "QuEra & Harvard" in parsed_rss[0]["title"]
    assert "’magic state’" in parsed_rss[0]["summary_en"]


@pytest.mark.asyncio
async def test_api_progress_notes_circuits_export_import_and_radar(api_client: AsyncClient) -> None:
    # Health check
    health = await api_client.get("/api/health")
    assert health.status_code == 200
    assert health.json()["status"] == "ok"

    # Update progress + quiz (first-attempt passing score >= 70 auto-completes even without completed=True)
    r_prog = await api_client.put(
        "/api/progress/lessons/math-complex-braket",
        json={"quiz_score": 100},
    )
    assert r_prog.status_code == 200
    assert r_prog.json()["completed"] is True
    assert r_prog.json()["best_quiz_score"] == 100

    # Save personal note
    r_note = await api_client.put(
        "/api/progress/notes/math-complex-braket",
        json={"content": "Remember: <bra|ket> conjugates the left vector."},
    )
    assert r_note.status_code == 200

    # Save custom circuit
    r_circ = await api_client.post(
        "/api/progress/circuits",
        json={
            "name": "My Bell Pair",
            "description": "Test save",
            "num_qubits": 2,
            "gates": [{"name": "h", "targets": [0]}, {"name": "cx", "targets": [0, 1]}],
            "noise": {"enabled": False},
        },
    )
    assert r_circ.status_code == 200
    circ_id = r_circ.json()["id"]

    # Deterministic micro-lesson synthesis from seeded radar item
    radar_list = await api_client.get("/api/radar/items", params={"specialization_id": "spec-qec"})
    assert radar_list.status_code == 200
    items = radar_list.json()["items"]
    assert len(items) >= 1
    r_synth = await api_client.post(f"/api/radar/items/{items[0]['id']}/synthesize")
    assert r_synth.status_code == 200
    ml = r_synth.json()["micro_lesson"]
    assert ml["title_es"] and ml["title_en"]
    assert len(ml["quiz"]) >= 2

    # Export full snapshot
    exported = await api_client.get("/api/progress/export")
    assert exported.status_code == 200
    snap = exported.json()
    assert len(snap["progress"]) == 1
    assert len(snap["notes"]) == 1
    assert len(snap["circuits"]) == 1
    assert len(snap["micro_lessons"]) == 1

    # Delete circuit then restore via replace import
    del_res = await api_client.delete(f"/api/progress/circuits/{circ_id}")
    assert del_res.status_code == 200

    imp_res = await api_client.post(
        "/api/progress/import",
        json={"snapshot": snap, "mode": "replace"},
    )
    assert imp_res.status_code == 200
    assert imp_res.json()["imported"]["circuits"] == 1

    summary = await api_client.get("/api/progress/summary")
    assert summary.status_code == 200
    assert summary.json()["overall"]["completed"] == 1
    assert len(summary.json()["circuits"]) == 1

    # Block #3 endpoints: curriculum alerts, micro-lesson deletion, and masked AI config
    alerts = await api_client.get("/api/radar/alerts")
    assert alerts.status_code == 200
    alert_body = alerts.json()
    assert len(alert_body["highlights"]) >= 1
    assert len(alert_body["track_alert_counts"]) >= 1

    del_ml = await api_client.delete(f"/api/radar/micro-lessons/{ml['id']}")
    assert del_ml.status_code == 200
    assert del_ml.json()["deleted"] is True
    del_ml_again = await api_client.delete(f"/api/radar/micro-lessons/{ml['id']}")
    assert del_ml_again.status_code == 404

    ai_cfg = await api_client.get("/api/radar/ai-config")
    assert ai_cfg.status_code == 200
    assert "gemini_configured" in ai_cfg.json()
    assert "gemini_api_key" not in ai_cfg.json()


def test_env_key_helper_and_masking(tmp_path: Path) -> None:
    env_file = tmp_path / ".env"
    env_file.write_text("DATABASE_URL=sqlite+aiosqlite:///test.db\n", encoding="utf-8")

    update_env_keys({"GEMINI_API_KEY": "secret-gemini-9876"}, env_path=env_file)
    txt = env_file.read_text(encoding="utf-8")
    assert "GEMINI_API_KEY=secret-gemini-9876" in txt
    assert mask_secret("secret-gemini-9876") == "...9876"

    update_env_keys({"GEMINI_API_KEY": None}, env_path=env_file)
    txt_after = env_file.read_text(encoding="utf-8")
    assert "GEMINI_API_KEY" not in txt_after
    assert "DATABASE_URL=sqlite+aiosqlite:///test.db" in txt_after


@pytest.mark.asyncio
async def test_should_auto_sync_age_check(db_session: AsyncSession) -> None:
    assert await should_auto_sync(db_session, max_age_hours=24) is True

    now = datetime.now(UTC)
    db_session.add(
        SyncLog(
            id="sync-old",
            started_at=now - timedelta(hours=30),
            finished_at=now - timedelta(hours=29),
            items_added=1,
            items_updated=0,
            sources_json=json.dumps({}),
            status="ok",
            error_message="",
        )
    )
    await db_session.commit()
    assert await should_auto_sync(db_session, max_age_hours=24) is True

    db_session.add(
        SyncLog(
            id="sync-fresh",
            started_at=now - timedelta(minutes=5),
            finished_at=now - timedelta(minutes=4),
            items_added=0,
            items_updated=1,
            sources_json=json.dumps({}),
            status="ok",
            error_message="",
        )
    )
    await db_session.commit()
    assert await should_auto_sync(db_session, max_age_hours=24) is False


def test_radar_deterministic_micro_lesson_has_critical_checklist_and_varied_quiz() -> None:
    from app.db.models import RadarItem
    from app.radar.synthesizer import _deterministic_micro_lesson

    indices = set()
    for idx in range(8):
        item = RadarItem(
            id=f"radar-test-{idx}",
            source="arXiv",
            source_type="paper",
            title=f"Fault-Tolerant qLDPC Decoder Study #{idx}",
            summary_en="Study of below-threshold qLDPC syndrome decoding.",
            summary_es="Estudio de decodificación de síndromes qLDPC bajo umbral.",
            url="https://arxiv.org",
            published_at="2026-03-01",
            authors_json="[]",
            specialization_ids_json='["spec-qec"]',
            module_ids_json='["qec-surface-qldpc"]',
            impact_score=92,
            tags_json='["qLDPC", "QEC"]',
            fetched_at=datetime.now(UTC),
        )
        ml = _deterministic_micro_lesson(item)
        assert "Checklist de Lectura Crítica" in ml["body_es"]
        assert "Critical Reading Checklist" in ml["body_en"]
        assert len(ml["quiz"]) == 2
        for q in ml["quiz"]:
            assert len(q["options"]) == 4
            indices.add(q["correct_index"])
    assert len(indices) >= 3

