#!/usr/bin/env python3
"""Build, validate (exit 0), and render all 48 subtheme Why-Ladder + MML packets and briefs."""

from __future__ import annotations

import hashlib
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))

import batch1_pillars_1_3 as b1
import batch2_pillars_4_6 as b2
import batch3_pillars_7_9 as b3

DOSSIERS_PATH = ROOT / "data" / "dossiers.json"
PACKETS_DIR = ROOT / "packets"
BRIEFS_DIR = ROOT / "reports" / "mml-briefs"
WHY_LADDER = ROOT / "scripts" / "why_ladder.py"


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def build_evidence(sub: dict) -> tuple[list[str], list[str]]:
    ss = sub["source_split"]
    claims = [
        (
            f"Unified 2022–2026 atlas counts for {sub['name']}: {sub['total']} records "
            f"({ss['academia']} academia, {ss['industry_track']} industry track, "
            f"{ss['industrial_lab']} industrial lab, {ss['engineering_blog']} engineering blog); "
            f"share shifted from {sub['early_share_pct']}% (2022–23) to {sub['late_share_pct']}% (2025–26) "
            f"({sub['velocity']}x velocity, {sub['industry_share_pct']}% industry share, {sub['maturity']}, {sub['lead_signal']})."
        )
    ]
    ind_ex = sub.get("deployed_and_industry") or []
    if ind_ex:
        names = "; ".join(
            f"{e['title']} ({e['venue']} {e['year']}, {e['evidence_depth']})"
            for e in ind_ex[:3]
        )
        claims.append(f"Industrial-lab & industry-track exemplars in source dossier: {names}.")
    acad_ex = sub.get("academic_frontier") or []
    if acad_ex:
        names = "; ".join(
            f"{e['title']} ({e['venue']} {e['year']}, {e['evidence_depth']})"
            for e in acad_ex[:3]
        )
        claims.append(f"Academic frontier exemplars in source dossier: {names}.")

    limits = [
        "All counts reflect the unified atlas corpus (upstream 2024–2026 conference catalogs + 2022–2025 arXiv-indexed baselines + curated industrial registry) rather than an exhaustive proceedings census.",
        "Author-reported online or benchmark gains in linked papers were not independently reproduced.",
    ]
    for e in ind_ex[:2]:
        if e.get("limits"):
            limits.append(f"Recorded exemplar limit ({e['title'][:60]}): {e['limits'][:220]}")
    return claims, limits


def main() -> None:
    dossiers = json.loads(DOSSIERS_PATH.read_text(encoding="utf-8"))
    authored = {**b1.DATA, **b2.DATA, **b3.DATA}

    PACKETS_DIR.mkdir(parents=True, exist_ok=True)
    BRIEFS_DIR.mkdir(parents=True, exist_ok=True)

    all_subthemes: list[tuple[dict, dict]] = []
    for p in dossiers["pillars"]:
        for s in p["subthemes"]:
            all_subthemes.append((p, s))

    assert len(all_subthemes) == 48, f"Expected 48 subthemes, found {len(all_subthemes)}"

    for pillar, sub in all_subthemes:
        sid = sub["id"]
        pkt_path = PACKETS_DIR / f"{sid}.json"
        # Preserve hand-authored generative-recommendation-semantic-ids.json
        if sid == "generative-recommendation-semantic-ids" and pkt_path.exists():
            continue
        if sid not in authored:
            raise KeyError(f"Missing authored MML entry for subtheme: {sid}")
        entry = authored[sid]
        src_rel = f"reports/pillars/{pillar['id']}.md"
        src_abs = ROOT / src_rel
        claims, limits = build_evidence(sub)

        packet = {
            "id": f"conference_topic:{sid}",
            "title": sub["name"],
            "kind": "conference_topic",
            "review_status": "draft_awaiting_meaning_review",
            "claims_allowed": False,
            "provenance": {
                "source": src_rel,
                "sha256": sha256_file(src_abs),
                "inspection_scope": "selected_sections_read",
                "sections_inspected": f"Pillar overview and '{sub['name']}' section in {src_rel} ({sub['total']} records, {sub['maturity']}, {sub['lead_signal']}).",
            },
            "why_ladder": {
                "what_changed": entry["what_changed"],
                "why_it_helps": entry["why_it_helps"],
                "why_that_matters": entry["why_that_matters"],
                "fundamental_limit": entry["fundamental_limit"],
                "simple_picture": entry["simple_picture"],
                "disproof_test": entry["disproof_test"],
            },
            "mml": {
                "layer_1": {
                    "everyday_words": entry["everyday_words"],
                    "question_and_purpose": entry["question_and_purpose"],
                    "layer_1_plain_answer": entry["layer_1_plain_answer"],
                    "answer_changing_condition": entry["answer_changing_condition"],
                },
                "layer_2": {
                    "familiar_situation": entry["familiar_situation"],
                    "what_analogy_does_not_preserve": entry["what_analogy_does_not_preserve"],
                    "transfer": {
                        "puzzle": entry["transfer_puzzle"],
                        "rubric": {
                            "strong": entry["rubric_strong"],
                            "partial": entry["rubric_partial"],
                            "misconception": entry["rubric_misconception"],
                        },
                    },
                },
                "layer_3": {
                    "precise_terms": [
                        {"term": t, "plain_anchor": a, "definition": d}
                        for t, a, d in entry["precise_terms"]
                    ],
                    "evidence": {
                        "supported_claims": claims,
                        "boundaries_and_limits": limits,
                    },
                },
            },
        }
        pkt_path.write_text(json.dumps(packet, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    # Validate and render all 48 packets via why_ladder.py
    failures = []
    validated = 0
    for _, sub in all_subthemes:
        sid = sub["id"]
        pkt_path = PACKETS_DIR / f"{sid}.json"
        brief_path = BRIEFS_DIR / f"{sid}.md"
        res = subprocess.run(
            [sys.executable, str(WHY_LADDER), "validate", str(pkt_path)],
            capture_output=True,
            text=True,
        )
        if res.returncode != 0:
            failures.append((sid, res.stdout.strip() or res.stderr.strip()))
            continue
        validated += 1
        res_r = subprocess.run(
            [sys.executable, str(WHY_LADDER), "render", str(pkt_path), "--out", str(brief_path)],
            capture_output=True,
            text=True,
        )
        if res_r.returncode != 0:
            failures.append((sid, res_r.stderr.strip()))

    print(json.dumps({"total_subthemes": len(all_subthemes), "validated": validated, "failures": len(failures)}, indent=2))
    if failures:
        for sid, msg in failures:
            print(f"FAIL {sid}: {msg}")
        sys.exit(1)


if __name__ == "__main__":
    main()
