# RecSys, KDD & Data Mining Intelligence Atlas & Hands-On Workshop

A live, self-updating research-to-production **atlas and hands-on workshop** covering **recommendation systems, knowledge discovery (KDD), search, and data mining** across **academia**, **conference industry tracks**, **industrial research labs**, and **live engineering blogs** (2022–2026).

**Live Site:** https://mehtama1234.github.io/recsys-kdd-dm-atlas/

## What's Inside

- **Executive Landscape & 2022–2026 Trends** (`index.html`, `trends.html`, 9 pillar pages) — **7,867 deduplicated records** mapped across **9 Pillars / 48 Subthemes** (`0.0%` unclassified).
- **86 First-Principles Plain-Language Guides** (`mml.html`) — 5-Rung Why-Ladder + 3-Layer MML packets across all **48 subthemes**, **18 deployed industrial systems**, and **20 audited full-paper reviews** (enforced by the strict v2 `why_ladder.py` gate).
- **6 Live Toy Experiments** (`labs.html`) — interactive browser simulators (zero GPU) for all 6 fundamental limits: Semantic IDs & codebook drift, continuous retraining undoing diversity, shared-courier switchback vs. user A/B, Rogan–Gladen LLM-judge calibration, multi-stage funnel alignment, and coupon uplift vs. likely buyers.
- **Practice & Meaning-Review Studio** (`studio.html`) — try all 86 unfamiliar transfer puzzles, self-grade against `strong / partial / misconception` rubrics, or mark `Accept / Revise / Reject` and export a signed `meaning_review_ledger.json`.
- **"What Should I Build?" Picker** (`advisor.html`) — pick your catalog size, churn speed, latency budget, physical supply, and team size to get a tailored stack, big-tech tricks to skip, and first disproof tests.
- **Weekly Signal Radar** (`radar.html`) — automated Monday GitHub Actions cron pulling live RSS feeds from major engineering blogs (Netflix, Spotify, Pinterest, Airbnb, Meta, NVIDIA, Amazon Science, etc.) and recent industrial-lab arXiv preprints.

## Pipeline & Verification

All core scripts use **Python 3.12 standard library only**:

```bash
python3 scripts/ingest/merge_upstream.py
python3 scripts/ingest/fetch_industrial_labs.py
python3 scripts/ingest/fetch_engineering_blogs.py
python3 scripts/ingest/fetch_multiyear_baselines.py
python3 scripts/classify/assign_ontology.py
python3 scripts/analyze/compute_trends.py
python3 scripts/analyze/build_dossiers.py
python3 scripts/analyze/build_radar.py
python3 scripts/mml/build_all_mml.py
python3 scripts/site/build_site.py
python3 scripts/validate/check_all.py
python3 scripts/why_ladder.py audit packets/
```

Validation, weekly auto-refresh, and GitHub Pages deployment are automated in `.github/workflows/ci.yml`.
