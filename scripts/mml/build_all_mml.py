#!/usr/bin/env python3
"""Build, validate (exit 0), and render all 86 Why-Ladder + MML packets and briefs (48 subthemes + 18 deployed systems + 20 full-paper reviews)."""

from __future__ import annotations

import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))

import batch1_pillars_1_3 as b1
import batch2_pillars_4_6 as b2
import batch3_pillars_7_9 as b3
import batch4_industrial_18 as b4
import batch5_fullpapers_20 as b5

DOSSIERS_PATH = ROOT / "data" / "dossiers.json"
REGISTRY_PATH = ROOT / "data" / "industrial_production_registry.json"
# The 20 full-paper review cards live in the sibling repo recsys-kdd-research, checked out next to this one
# (the packets record them as ../recsys-kdd-research/papers/...). Set RECSYS_PAPERS_DIR to use another checkout.
RECSYS_PAPERS_DIR = Path(os.environ.get("RECSYS_PAPERS_DIR") or ROOT.parent / "recsys-kdd-research" / "papers")
PACKETS_DIR = ROOT / "packets"
BRIEFS_DIR = ROOT / "reports" / "mml-briefs"
WHY_LADDER = ROOT / "scripts" / "why_ladder.py"


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def build_subtheme_evidence(sub: dict) -> tuple[list[str], list[str]]:
    ss = sub["source_split"]
    claims = [
        (
            f"The unified 2022–2026 atlas counts {sub['total']} records for {sub['name']}. "
            f"Of these, {ss['academia']} are from academia, {ss['industry_track']} from industry tracks, "
            f"{ss['industrial_lab']} from industrial labs and {ss['engineering_blog']} from engineering blogs. "
            f"The topic's share moved from {sub['early_share_pct']}% (2022–23) to {sub['late_share_pct']}% (2025–26). "
            f"Velocity is {sub['velocity']}x and the industry share is {sub['industry_share_pct']}% "
            f"(stage: {sub['maturity']}; lead: {sub['lead_signal']})."
        )
    ]
    ind_ex = sub.get("deployed_and_industry") or []
    if ind_ex:
        names = "; ".join(f"{e['title']} ({e['venue']} {e['year']}, {e['evidence_depth']})" for e in ind_ex[:3])
        claims.append(f"Industrial-lab & industry-track exemplars in source dossier: {names}.")
    acad_ex = sub.get("academic_frontier") or []
    if acad_ex:
        names = "; ".join(f"{e['title']} ({e['venue']} {e['year']}, {e['evidence_depth']})" for e in acad_ex[:3])
        claims.append(f"Academic frontier exemplars in source dossier: {names}.")

    limits = [
        "All counts come from the unified atlas corpus, not from a complete count of every proceedings paper. The corpus joins upstream 2024–2026 conference catalogs, 2022–2025 arXiv-indexed baselines and a curated industrial registry.",
        "Author-reported online or benchmark gains in linked papers were not independently reproduced.",
    ]
    for e in ind_ex[:2]:
        if e.get("limits"):
            limits.append(f"Recorded exemplar limit ({e['title'][:60]}): {e['limits'][:220]}")
    return claims, limits


def make_packet(
    pid: str,
    title: str,
    kind: str,
    source: str,
    sha256: str,
    sections_inspected: str,
    entry: dict,
    claims: list[str],
    limits: list[str],
) -> dict:
    return {
        "id": pid,
        "title": title,
        "kind": kind,
        "review_status": "draft_awaiting_meaning_review",
        "claims_allowed": False,
        "provenance": {
            "source": source,
            "sha256": sha256,
            "inspection_scope": "selected_sections_read",
            "sections_inspected": sections_inspected,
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


def main() -> None:
    dossiers = json.loads(DOSSIERS_PATH.read_text(encoding="utf-8"))
    registry = json.loads(REGISTRY_PATH.read_text(encoding="utf-8"))
    authored_subs = {**b1.DATA, **b2.DATA, **b3.DATA}

    (PACKETS_DIR / "systems").mkdir(parents=True, exist_ok=True)
    (PACKETS_DIR / "papers").mkdir(parents=True, exist_ok=True)
    (BRIEFS_DIR / "systems").mkdir(parents=True, exist_ok=True)
    (BRIEFS_DIR / "papers").mkdir(parents=True, exist_ok=True)

    targets: list[tuple[Path, Path]] = []

    # 1. All 48 subthemes
    for pillar in dossiers["pillars"]:
        for sub in pillar["subthemes"]:
            sid = sub["id"]
            pkt_path = PACKETS_DIR / f"{sid}.json"
            brief_path = BRIEFS_DIR / f"{sid}.md"
            targets.append((pkt_path, brief_path))
            if sid == "generative-recommendation-semantic-ids" and pkt_path.exists():
                existing = json.loads(pkt_path.read_text(encoding="utf-8"))
                existing["provenance"]["sha256"] = sha256_file(ROOT / f"reports/pillars/{pillar['id']}.md")
                pkt_path.write_text(json.dumps(existing, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
                continue
            entry = authored_subs[sid]
            src_rel = f"reports/pillars/{pillar['id']}.md"
            claims, limits = build_subtheme_evidence(sub)
            pkt = make_packet(
                pid=f"conference_topic:{sid}",
                title=sub["name"],
                kind="conference_topic",
                source=src_rel,
                sha256=sha256_file(ROOT / src_rel),
                sections_inspected=f"Pillar overview and '{sub['name']}' section in {src_rel} ({sub['total']} records, {sub['maturity']}, {sub['lead_signal']}).",
                entry=entry,
                claims=claims,
                limits=limits,
            )
            pkt_path.write_text(json.dumps(pkt, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    # 2. All 18 deployed industrial systems
    reg_sha = sha256_file(REGISTRY_PATH)
    for entry in b4.SYSTEMS:
        slug = entry["slug"]
        reg_item = registry[entry["registry_index"]]
        pkt_path = PACKETS_DIR / "systems" / f"{slug}.json"
        brief_path = BRIEFS_DIR / "systems" / f"{slug}.md"
        targets.append((pkt_path, brief_path))
        s = reg_item["summary"]
        claims = [
            f"System: {reg_item['title']} ({', '.join(reg_item['orgs'])} · {reg_item['venue']} {reg_item['year']} · {reg_item['track']}).",
            f"Author-reported outcome: {s['deployed_outcome']}",
            f"Mapped canonical subtheme: {reg_item['primary_pillar']} / {reg_item['primary_subtheme']}.",
        ]
        limits = [
            s["limits"],
            "Production metrics are author-reported; no independent deployment reproduction was performed.",
        ]
        pkt = make_packet(
            pid=f"deployed_system:{slug}",
            title=entry["title"],
            kind="deployed_system",
            source="data/industrial_production_registry.json",
            sha256=reg_sha,
            sections_inspected=f"Registry entry #{entry['registry_index']}: {reg_item['title']} ({reg_item.get('url', '')}).",
            entry=entry,
            claims=claims,
            limits=limits,
        )
        pkt_path.write_text(json.dumps(pkt, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    # 3. All 20 canonical full-paper reviews
    missing_reviews: list[str] = []
    for entry in b5.PAPERS:
        slug = entry["slug"]
        rev_path = RECSYS_PAPERS_DIR / entry["review_file"]
        pkt_path = PACKETS_DIR / "papers" / f"{slug}.json"
        brief_path = BRIEFS_DIR / "papers" / f"{slug}.md"
        targets.append((pkt_path, brief_path))
        if rev_path.exists():
            rev_sha = sha256_file(rev_path)
            rev_lines = [ln.strip() for ln in rev_path.read_text(encoding="utf-8").splitlines() if ln.strip()]
            header_line = rev_lines[0].lstrip("# ") if rev_lines else entry["title"]
            sections = f"Full-paper review card recsys-kdd-research/papers/{entry['review_file']} ({len(rev_lines)} non-empty lines)."
            first_claim = f"Audited full-paper review card: {header_line} ({entry['venue']})."
        elif pkt_path.exists():
            # Review repo not checked out (for example in CI): keep the provenance pinned when the card was read,
            # instead of hashing the file name and reporting 0 lines.
            old = json.loads(pkt_path.read_text(encoding="utf-8"))
            rev_sha = old["provenance"]["sha256"]
            sections = old["provenance"]["sections_inspected"]
            first_claim = old["mml"]["layer_3"]["evidence"]["supported_claims"][0]
            missing_reviews.append(entry["review_file"])
        else:
            raise SystemExit(f"Review card not found and no pinned packet to keep: {rev_path}")
        claims = [
            first_claim,
            f"Pinned review source: recsys-kdd-research/papers/{entry['review_file']}.",
        ]
        limits = [
            "Findings and qualifications come from the audited full-paper inspection in recsys-kdd-research; no experiments or code were re-executed.",
            "Keep review_status='draft_awaiting_meaning_review' and claims_allowed=false until human meaning review.",
        ]
        pkt = make_packet(
            pid=f"research_paper:{slug}",
            title=entry["title"],
            kind="research_paper",
            source=f"../recsys-kdd-research/papers/{entry['review_file']}",
            sha256=rev_sha,
            sections_inspected=sections,
            entry=entry,
            claims=claims,
            limits=limits,
        )
        pkt_path.write_text(json.dumps(pkt, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    # Validate & render all 86 packets via why_ladder.py
    failures = []
    validated = 0
    for pkt_path, brief_path in targets:
        res = subprocess.run([sys.executable, str(WHY_LADDER), "validate", str(pkt_path)], capture_output=True, text=True)
        if res.returncode != 0:
            failures.append((str(pkt_path.relative_to(ROOT)), res.stdout.strip() or res.stderr.strip()))
            continue
        validated += 1
        res_r = subprocess.run([sys.executable, str(WHY_LADDER), "render", str(pkt_path), "--out", str(brief_path)], capture_output=True, text=True)
        if res_r.returncode != 0:
            failures.append((str(pkt_path.relative_to(ROOT)), res_r.stderr.strip()))

    print(
        json.dumps(
            {
                "total_packets": len(targets),
                "subthemes": 48,
                "deployed_systems": len(b4.SYSTEMS),
                "full_paper_reviews": len(b5.PAPERS),
                "validated": validated,
                "failures": len(failures),
                "paper_reviews_read": len(b5.PAPERS) - len(missing_reviews),
                "paper_reviews_kept_pinned": len(missing_reviews),
                "papers_dir": str(RECSYS_PAPERS_DIR),
            },
            indent=2,
        )
    )
    if failures:
        for p, msg in failures:
            print(f"FAIL {p}: {msg}")
        sys.exit(1)


if __name__ == "__main__":
    main()
