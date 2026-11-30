#!/usr/bin/env python3
"""Compute 2022-2026 trend curves, maturity tiers, venue over-indexing, and Academia-vs-Industry splits."""

from __future__ import annotations

import json
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TAXONOMY_PATH = ROOT / "ontology" / "taxonomy.json"
CORPUS_PATH = ROOT / "data" / "corpus.jsonl"
OUT_PATH = ROOT / "data" / "trends.json"

YEARS = [2022, 2023, 2024, 2025, 2026]


def classify_maturity(early_share: float, late_share: float, ind_share: float, total: int) -> str:
    if total < 10:
        return "Emerging Niche"
    ratio = (late_share + 0.05) / (early_share + 0.05)
    if ratio >= 1.45 and late_share >= 1.2:
        return "Breakout"
    if ind_share >= 20.0 or (ratio >= 1.1 and ind_share >= 14.0):
        return "Scaling / Productionizing"
    if ratio <= 0.78:
        return "Plateauing"
    return "Mature"


def classify_lead(ind_share: float, deployed_count: int) -> str:
    if ind_share >= 22.0 or deployed_count >= 2:
        return "Industry-Led"
    if ind_share >= 12.0 or deployed_count >= 1:
        return "Co-Evolving"
    return "Academia-Led"


def main() -> None:
    tax = json.loads(TAXONOMY_PATH.read_text(encoding="utf-8"))
    records = [json.loads(line) for line in CORPUS_PATH.read_text(encoding="utf-8").splitlines() if line.strip()]

    year_totals = Counter(r.get("year") for r in records if r.get("year") in YEARS)
    venue_totals = Counter(r.get("venue") for r in records)
    source_totals = Counter(r.get("source_type") for r in records)
    depth_totals = Counter(r.get("evidence_depth") for r in records)
    org_totals = Counter(org for r in records for org in (r.get("orgs") or []))

    # Group records by pillar and subtheme
    by_pillar: dict[str, list[dict]] = defaultdict(list)
    by_subtheme: dict[str, list[dict]] = defaultdict(list)
    by_org: dict[str, list[dict]] = defaultdict(list)
    for r in records:
        by_pillar[r["primary_pillar"]].append(r)
        by_subtheme[r["primary_subtheme"]].append(r)
        for org in r.get("orgs") or []:
            by_org[org].append(r)

    def summarize_group(recs: list[dict]) -> dict:
        total = len(recs)
        yc = Counter(r.get("year") for r in recs if r.get("year") in YEARS)
        y_counts = {str(y): yc[y] for y in YEARS}
        y_shares = {
            str(y): round(100.0 * yc[y] / max(1, year_totals[y]), 2)
            for y in YEARS
        }
        early_denom = max(1, year_totals[2022] + year_totals[2023])
        late_denom = max(1, year_totals[2025] + year_totals[2026])
        early_share = round(100.0 * (yc[2022] + yc[2023]) / early_denom, 2)
        late_share = round(100.0 * (yc[2025] + yc[2026]) / late_denom, 2)
        velocity = round((late_share + 0.05) / (early_share + 0.05), 2)

        st = Counter(r.get("source_type") for r in recs)
        ind_count = st["industry_track"] + st["industrial_lab"] + st["engineering_blog"]
        ind_share = round(100.0 * ind_count / max(1, total), 1)
        deployed_count = sum(1 for r in recs if r.get("evidence_depth") == "deployed_system")

        top_venues = Counter(r.get("venue") for r in recs).most_common(5)
        top_orgs = Counter(org for r in recs for org in (r.get("orgs") or [])).most_common(6)

        return {
            "total": total,
            "year_counts": y_counts,
            "year_shares_pct": y_shares,
            "early_share_pct": early_share,
            "late_share_pct": late_share,
            "velocity": velocity,
            "maturity": classify_maturity(early_share, late_share, ind_share, total),
            "lead_signal": classify_lead(ind_share, deployed_count),
            "source_split": {
                "academia": st["academia"],
                "industry_track": st["industry_track"],
                "industrial_lab": st["industrial_lab"],
                "engineering_blog": st["engineering_blog"],
            },
            "industry_share_pct": ind_share,
            "deployed_systems": deployed_count,
            "top_venues": [{"venue": v, "count": c} for v, c in top_venues],
            "top_orgs": [{"org": o, "count": c} for o, c in top_orgs],
        }

    pillars_out = []
    subthemes_out = []
    for p in tax["pillars"]:
        p_stats = summarize_group(by_pillar[p["id"]])
        p_subs = []
        for s in p["subthemes"]:
            s_stats = summarize_group(by_subtheme[s["id"]])
            entry = {
                "id": s["id"],
                "name": s["name"],
                "pillar_id": p["id"],
                "pillar_name": p["name"],
                "definition": s["definition"],
                **s_stats,
            }
            p_subs.append(entry)
            subthemes_out.append(entry)
        pillars_out.append(
            {
                "id": p["id"],
                "name": p["name"],
                "short": p["short"],
                "color": p["color"],
                "description": p["description"],
                **p_stats,
                "subthemes": p_subs,
            }
        )

    # Lab profiles
    lab_profiles = []
    for org, cnt in org_totals.most_common(20):
        orecs = by_org[org]
        top_pillars = Counter(r["primary_pillar"] for r in orecs).most_common(3)
        top_subs = Counter(r["primary_subtheme"] for r in orecs).most_common(4)
        deployed = [
            {"title": r["title"], "year": r["year"], "venue": r["venue"], "subtheme": r["primary_subtheme"]}
            for r in orecs
            if r.get("evidence_depth") == "deployed_system"
        ]
        lab_profiles.append(
            {
                "org": org,
                "total_records": cnt,
                "deployed_count": len(deployed),
                "top_pillars": [{"pillar": k, "count": v} for k, v in top_pillars],
                "top_subthemes": [{"subtheme": k, "count": v} for k, v in top_subs],
                "deployed_systems": deployed[:5],
            }
        )

    trends = {
        "total_records": len(records),
        "years": YEARS,
        "year_totals": {str(y): year_totals[y] for y in YEARS},
        "venue_totals": dict(venue_totals.most_common()),
        "source_totals": dict(source_totals),
        "depth_totals": dict(depth_totals),
        "pillars": pillars_out,
        "subthemes_ranked_velocity": sorted(subthemes_out, key=lambda x: (-x["velocity"], -x["total"]))[:15],
        "subthemes_ranked_volume": sorted(subthemes_out, key=lambda x: -x["total"])[:15],
        "subthemes_industry_led": sorted(
            [s for s in subthemes_out if s["lead_signal"] == "Industry-Led"],
            key=lambda x: (-x["industry_share_pct"], -x["total"]),
        ),
        "lab_profiles": lab_profiles,
    }

    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUT_PATH.write_text(json.dumps(trends, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(
        json.dumps(
            {
                "total_records": trends["total_records"],
                "year_totals": trends["year_totals"],
                "source_totals": trends["source_totals"],
                "top_breakout": [(s["name"], s["velocity"], s["total"]) for s in trends["subthemes_ranked_velocity"][:6]],
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
