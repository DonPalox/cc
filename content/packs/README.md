# QuantaAtlas Content Packs (Declarative Format)

New curriculum tracks, challenges, and SM-2 flashcards can be added declaratively under `content/packs/<pack_id>/` without modifying Python curriculum arrays.

## Bundled Bloque Pro 2 Packs (Graduate / Industry Tracks)

- `pro-qcvv-control` (`spec-qcvv`): Quantum Control, Pulses & Benchmarking (QCVV) — 4 lessons, 4 exercises, 2 capstones, 8 flashcards.
- `pro-qit-shadows-tn` (`spec-qit-tn`): Quantum Information Theory, Classical Shadows & Tensor Networks — 4 lessons, 4 exercises, 2 capstones, 8 flashcards.
- `pro-ftqc-engineering` (`spec-ftqc-eng`): FTQC Engineering (QRE, Arithmetic, CUDA-Q/QIR, Metrology & Finance) — 4 lessons, 4 exercises, 2 capstones, 8 flashcards.

## Directory Layout

```text
content/packs/<pack_id>/
  pack.yaml
  tracks/
    <track_id>.yaml
    sections/
      lesson_s1_es.md
      lesson_s1_en.md
  challenges/
    <challenge_id>/
      meta.yaml
      starter.py
      solution.py
      grader.py
  flashcards/
    cards.yaml
```

Controlled at runtime via `ENABLED_PACKS=*` (all), `ENABLED_PACKS=none`, or a comma-separated list of pack IDs (`ENABLED_PACKS=pro-qcvv-control,pro-ftqc-engineering`).
