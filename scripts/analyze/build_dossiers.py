#!/usr/bin/env python3
"""Generate structured Pillar & Subtheme dossiers (JSON + Markdown) with Academia vs Industrial Lab vs Production views."""

from __future__ import annotations

import json
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CORPUS_PATH = ROOT / "data" / "corpus.jsonl"
TRENDS_PATH = ROOT / "data" / "trends.json"
DOSSIERS_JSON = ROOT / "data" / "dossiers.json"
REPORTS_DIR = ROOT / "reports" / "pillars"

DEPTH_PRIORITY = {
    "deployed_system": 5,
    "full_paper_review": 4,
    "deep_essay": 3,
    "abstract": 2,
    "title": 1,
}


def pick_exemplars(recs: list[dict], source_filter: set[str], limit: int = 4) -> list[dict]:
    pool = [r for r in recs if r.get("source_type") in source_filter]
    pool.sort(
        key=lambda r: (
            -DEPTH_PRIORITY.get(r.get("evidence_depth", "title"), 0),
            -(r.get("year") or 0),
            -float(r.get("classification_score") or 0),
            r.get("title", ""),
        )
    )
    out = []
    for r in pool[:limit]:
        out.append(
            {
                "record_id": r["record_id"],
                "title": r["title"],
                "year": r.get("year"),
                "venue": r.get("venue"),
                "track": r.get("track"),
                "source_type": r.get("source_type"),
                "orgs": r.get("orgs") or [],
                "evidence_depth": r.get("evidence_depth"),
                "url": (r.get("upstream_refs") or {}).get("url") or "",
                "problem": (r.get("summary") or {}).get("problem") or "",
                "approach": (r.get("summary") or {}).get("approach") or "",
                "deployed_outcome": (r.get("summary") or {}).get("deployed_outcome") or "",
                "limits": (r.get("summary") or {}).get("limits") or "",
            }
        )
    return out


def render_pillar_md(pillar: dict, sub_dossiers: list[dict]) -> str:
    top_venues_str = ", ".join(f"{v['venue']} ({v['count']})" for v in pillar["top_venues"])
    top_orgs_str = ", ".join(f"{o['org']} ({o['count']})" for o in pillar["top_orgs"]) or "—"
    lines = [
        f"# {pillar['name']}",
        "",
        f"> {pillar['description']}",
        "",
        f"- **Total records:** {pillar['total']} · **Maturity:** {pillar['maturity']} · **Lead signal:** {pillar['lead_signal']} · **Industry share:** {pillar['industry_share_pct']}% · **Velocity (2025–26 vs 2022–23):** {pillar['velocity']}x",
        f"- **Top venues:** {top_venues_str}",
        f"- **Top industrial labs:** {top_orgs_str}",
        "",
        "## Subtheme Overview",
        "",
        "| Subtheme | Records | 2022–23 Share | 2025–26 Share | Velocity | Industry % | Maturity | Lead |",
        "|---|---:|---:|---:|---:|---:|---|---|",
    ]
    for sd in sub_dossiers:
        lines.append(
            f"| {sd['name']} | {sd['total']} | {sd['early_share_pct']}% | {sd['late_share_pct']}% | {sd['velocity']}x | {sd['industry_share_pct']}% | {sd['maturity']} | {sd['lead_signal']} |"
        )
    lines.append("")

    for sd in sub_dossiers:
        lines.extend(
            [
                f"## {sd['name']}",
                "",
                sd["definition"],
                "",
                f"- **Counts:** {sd['total']} total ({sd['source_split']['academia']} academia, {sd['source_split']['industry_track']} industry track, {sd['source_split']['industrial_lab']} industrial lab, {sd['source_split']['engineering_blog']} engineering blog)",
                f"- **Trajectory:** {sd['early_share_pct']}% (2022–23) → {sd['late_share_pct']}% (2025–26) · **{sd['maturity']}** · **{sd['lead_signal']}**",
                "",
            ]
        )
        if sd["deployed_and_industry"]:
            lines.append("### Industrial Lab & Deployed Production Evidence")
            for ex in sd["deployed_and_industry"]:
                org_txt = f" [{', '.join(ex['orgs'])}]" if ex["orgs"] else ""
                lines.append(f"- **{ex['title']}** ({ex['venue']} {ex['year']}{org_txt}, `{ex['evidence_depth']}`)")
                if ex["deployed_outcome"]:
                    lines.append(f"  - *Outcome:* {ex['deployed_outcome'][:240]}")
                if ex["limits"]:
                    lines.append(f"  - *Limits:* {ex['limits'][:220]}")
            lines.append("")
        if sd["academic_frontier"]:
            lines.append("### Academic Frontier Exemplars")
            for ex in sd["academic_frontier"]:
                lines.append(f"- **{ex['title']}** ({ex['venue']} {ex['year']}, `{ex['evidence_depth']}`)")
                if ex["approach"]:
                    lines.append(f"  - *Approach:* {ex['approach'][:220]}")
            lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def main() -> None:
    trends = json.loads(TRENDS_PATH.read_text(encoding="utf-8"))
    records = [json.loads(line) for line in CORPUS_PATH.read_text(encoding="utf-8").splitlines() if line.strip()]

    by_sub: dict[str, list[dict]] = defaultdict(list)
    for r in records:
        by_sub[r["primary_subtheme"]].append(r)

    REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    dossiers_out = []

    for p in trends["pillars"]:
        sub_dossiers = []
        for s in p["subthemes"]:
            srecs = by_sub[s["id"]]
            sd = {
                **s,
                "deployed_and_industry": pick_exemplars(
                    srecs, {"industry_track", "industrial_lab", "engineering_blog"}, limit=4
                ),
                "academic_frontier": pick_exemplars(srecs, {"academia"}, limit=4),
            }
            sub_dossiers.append(sd)

        md = render_pillar_md(p, sub_dossiers)
        (REPORTS_DIR / f"{p['id']}.md").write_text(md, encoding="utf-8")
        dossiers_out.append({**p, "subthemes": sub_dossiers})

    DOSSIERS_JSON.write_text(json.dumps({"pillars": dossiers_out}, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({"pillar_dossiers": len(dossiers_out), "subtheme_dossiers": sum(len(p["subthemes"]) for p in dossiers_out)}, indent=2))


if __name__ == "__main__":
    main()
