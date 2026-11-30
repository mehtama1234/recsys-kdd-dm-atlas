#!/usr/bin/env python3
"""Classify all unified corpus records into the canonical 9-pillar / 48-subtheme ontology."""

from __future__ import annotations

import json
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TAXONOMY_PATH = ROOT / "ontology" / "taxonomy.json"
INPUT_PATHS = [
    ROOT / "data" / "upstream_merged.jsonl",
    ROOT / "data" / "multiyear_baselines.jsonl",
    ROOT / "data" / "industrial_labs.jsonl",
    ROOT / "data" / "engineering_blogs.jsonl",
]
CORPUS_PATH = ROOT / "data" / "corpus.jsonl"
AUDIT_PATH = ROOT / "audits" / "ontology_coverage.json"

DEPTH_RANK = {
    "title": 1,
    "abstract": 2,
    "deep_essay": 3,
    "full_paper_review": 4,
    "deployed_system": 5,
}
SOURCE_PRIORITY = {
    "academia": 1,
    "industrial_lab": 2,
    "industry_track": 3,
    "engineering_blog": 4,
}


def load_taxonomy() -> dict:
    return json.loads(TAXONOMY_PATH.read_text(encoding="utf-8"))


def merge_into(store: dict[str, dict], rec: dict) -> None:
    rid = rec["record_id"]
    if rid not in store:
        store[rid] = rec
        return
    cur = store[rid]
    if DEPTH_RANK.get(rec.get("evidence_depth", "title"), 0) > DEPTH_RANK.get(cur.get("evidence_depth", "title"), 0):
        cur["evidence_depth"] = rec["evidence_depth"]
    if SOURCE_PRIORITY.get(rec.get("source_type", "academia"), 0) > SOURCE_PRIORITY.get(cur.get("source_type", "academia"), 0):
        cur["source_type"] = rec["source_type"]
    if len(rec.get("abstract") or "") > len(cur.get("abstract") or ""):
        cur["abstract"] = rec["abstract"]
    cur["orgs"] = sorted(set(cur.get("orgs", [])) | set(rec.get("orgs", [])))
    cur["methods"] = sorted(set(cur.get("methods", [])) | set(rec.get("methods", [])))
    cur["upstream_theme_hints"] = sorted(
        set(cur.get("upstream_theme_hints", [])) | set(rec.get("upstream_theme_hints", []))
    )
    cur["upstream_refs"].update({k: v for k, v in (rec.get("upstream_refs") or {}).items() if v})
    for k, v in (rec.get("summary") or {}).items():
        if v and not cur.setdefault("summary", {}).get(k):
            cur["summary"][k] = v


def classify_record(rec: dict, tax: dict, subtheme_index: list[tuple[str, str, list[str]]]) -> tuple[str, str, list[str], float]:
    # Pre-assigned explicit ontology (e.g., curated industrial production registry)
    if rec.get("primary_pillar") and rec.get("primary_subtheme"):
        return (
            rec["primary_pillar"],
            rec["primary_subtheme"],
            rec.get("secondary_subthemes") or [],
            10.0,
        )

    title_l = f" {(rec.get('title') or '').lower()} "
    abs_l = f" {(rec.get('abstract') or '').lower()} {(rec.get('summary', {}).get('problem') or '').lower()} {(rec.get('summary', {}).get('approach') or '').lower()} "
    methods_l = f" {' '.join(rec.get('methods') or []).lower()} "

    scores: Counter[tuple[str, str]] = Counter()

    # 1. Keyword / phrase matching (title weighted 3x, methods 2x, abstract/summary 1x)
    for pillar_id, sub_id, keywords in subtheme_index:
        sc = 0.0
        for kw in keywords:
            if kw in title_l:
                sc += 3.0
            if kw in methods_l:
                sc += 2.0
            if kw in abs_l:
                sc += 1.0
        if sc > 0:
            scores[(pillar_id, sub_id)] += sc

    # 2. Upstream crosswalk bonus
    cw_rk = tax.get("crosswalk_recsys_kdd_themes", {})
    cw_dm = tax.get("crosswalk_dm2026_families", {})
    for hint in rec.get("upstream_theme_hints") or []:
        if hint.startswith("recsys_kdd:"):
            tname = hint.split(":", 1)[1]
            if tname in cw_rk:
                p_id, s_id = cw_rk[tname]
                scores[(p_id, s_id)] += 4.5
        elif hint.startswith("dm2026:"):
            fname = hint.split(":", 1)[1].lower().strip()
            # Map readable family names or slugs
            slug = re.sub(r"[^a-z0-9]+", "-", fname).strip("-")
            if slug in cw_dm:
                p_id, s_id = cw_dm[slug]
                scores[(p_id, s_id)] += 3.0

    # 3. Venue-informed soft prior when text is short (title-only records)
    if not scores:
        venue = rec.get("venue") or ""
        if venue == "RecSys":
            scores[("recommender-systems-personalization", "session-context-collaborative-filtering")] += 1.0
        elif venue in ("SIGIR", "ECIR"):
            scores[("retrieval-search-ranking", "dense-hybrid-retrieval")] += 1.0
        elif venue == "FAccT":
            scores[("trust-safety-privacy-fairness", "fairness-multi-stakeholder-accountability")] += 1.0
        elif venue == "CHI":
            scores[("trust-safety-privacy-fairness", "fairness-multi-stakeholder-accountability")] += 1.0
        elif venue == "UMAP":
            scores[("recommender-systems-personalization", "conversational-agentic-recsys")] += 1.0
        elif venue in ("WWW", "WSDM"):
            scores[("retrieval-search-ranking", "query-understanding-intent")] += 0.5
        elif venue in ("KDD", "SDM", "ECML-PKDD", "CIKM", "ICDM"):
            scores[("data-graphs-representations", "heterogeneous-dynamic-graphs")] += 0.5
        elif venue == "EngineeringBlog":
            scores[("systems-scaling-production-infra", "low-latency-gpu-edge-serving")] += 0.5

    if not scores:
        return ("unclassified", "unclassified", [], 0.0)

    ranked = scores.most_common(4)
    (best_pillar, best_sub), best_score = ranked[0]
    secondary = [s_id for (_, s_id), sc in ranked[1:] if s_id != best_sub and sc >= max(2.0, best_score * 0.45)]
    return (best_pillar, best_sub, secondary[:3], round(best_score, 2))


def main() -> None:
    tax = load_taxonomy()
    subtheme_index: list[tuple[str, str, list[str]]] = []
    for p in tax["pillars"]:
        for s in p["subthemes"]:
            subtheme_index.append((p["id"], s["id"], [kw.lower() for kw in s["keywords"]]))

    store: dict[str, dict] = {}
    loaded_sources: dict[str, int] = {}
    for path in INPUT_PATHS:
        if not path.exists():
            continue
        cnt = 0
        for line in path.read_text(encoding="utf-8").splitlines():
            if not line.strip():
                continue
            merge_into(store, json.loads(line))
            cnt += 1
        loaded_sources[path.name] = cnt

    records = sorted(store.values(), key=lambda r: (-(r.get("year") or 0), r.get("venue", ""), r.get("title", "").lower()))

    pillar_counts = Counter()
    subtheme_counts = Counter()
    unclassified = 0

    for rec in records:
        p_id, s_id, sec, conf = classify_record(rec, tax, subtheme_index)
        rec["primary_pillar"] = p_id
        rec["primary_subtheme"] = s_id
        rec["secondary_subthemes"] = sec
        rec["classification_score"] = conf
        pillar_counts[p_id] += 1
        subtheme_counts[s_id] += 1
        if p_id == "unclassified":
            unclassified += 1

    CORPUS_PATH.parent.mkdir(parents=True, exist_ok=True)
    with CORPUS_PATH.open("w", encoding="utf-8") as f:
        for rec in records:
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")

    unclassified_pct = round(100.0 * unclassified / max(1, len(records)), 2)
    audit = {
        "loaded_sources": loaded_sources,
        "total_records": len(records),
        "unclassified_count": unclassified,
        "unclassified_pct": unclassified_pct,
        "pillar_counts": dict(pillar_counts.most_common()),
        "subthemes_populated": len([k for k, v in subtheme_counts.items() if k != "unclassified" and v > 0]),
        "total_defined_subthemes": len(subtheme_index),
    }
    AUDIT_PATH.parent.mkdir(parents=True, exist_ok=True)
    AUDIT_PATH.write_text(json.dumps(audit, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(audit, indent=2))


if __name__ == "__main__":
    main()
