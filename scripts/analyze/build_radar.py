#!/usr/bin/env python3
"""Generate weekly Signal Radar digest (data/radar.json) summarizing recent engineering blogs, industrial-lab preprints, and top breakout subthemes."""

from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CORPUS_PATH = ROOT / "data" / "corpus.jsonl"
TRENDS_PATH = ROOT / "data" / "trends.json"
BLOG_AUDIT_PATH = ROOT / "audits" / "blog_feeds.json"
OUT_PATH = ROOT / "data" / "radar.json"


def main() -> None:
    records = [json.loads(line) for line in CORPUS_PATH.read_text(encoding="utf-8").splitlines() if line.strip()]
    trends = json.loads(TRENDS_PATH.read_text(encoding="utf-8"))
    blog_audit = json.loads(BLOG_AUDIT_PATH.read_text(encoding="utf-8")) if BLOG_AUDIT_PATH.exists() else {}

    recent_blogs = [r for r in records if r.get("source_type") == "engineering_blog"]
    recent_blogs.sort(key=lambda r: (-(r.get("year") or 0), r.get("title", "")))

    recent_labs = [
        r for r in records
        if r.get("source_type") == "industrial_lab" and r.get("venue") == "arXiv" and (r.get("year") or 0) >= 2025
    ]
    recent_labs.sort(key=lambda r: (-(r.get("year") or 0), r.get("title", "")))

    radar = {
        "generated_at_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "total_corpus": len(records),
        "blog_feeds": blog_audit,
        "recent_engineering_blogs": [
            {
                "title": r["title"],
                "year": r.get("year"),
                "orgs": r.get("orgs") or [],
                "pillar": r.get("primary_pillar"),
                "subtheme": r.get("primary_subtheme"),
                "url": (r.get("upstream_refs") or {}).get("url") or "",
                "summary": (r.get("summary") or {}).get("approach") or (r.get("abstract") or "")[:200],
            }
            for r in recent_blogs[:40]
        ],
        "recent_industrial_preprints": [
            {
                "title": r["title"],
                "year": r.get("year"),
                "orgs": r.get("orgs") or [],
                "pillar": r.get("primary_pillar"),
                "subtheme": r.get("primary_subtheme"),
                "url": (r.get("upstream_refs") or {}).get("url") or "",
            }
            for r in recent_labs[:40]
        ],
        "top_breakouts": [
            {
                "id": s["id"],
                "name": s["name"],
                "pillar_id": s["pillar_id"],
                "velocity": s["velocity"],
                "total": s["total"],
                "industry_share_pct": s["industry_share_pct"],
                "lead_signal": s["lead_signal"],
            }
            for s in trends["subthemes_ranked_velocity"][:10]
        ],
    }

    OUT_PATH.write_text(json.dumps(radar, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(
        json.dumps(
            {
                "generated_at_utc": radar["generated_at_utc"],
                "recent_engineering_blogs": len(radar["recent_engineering_blogs"]),
                "recent_industrial_preprints": len(radar["recent_industrial_preprints"]),
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
