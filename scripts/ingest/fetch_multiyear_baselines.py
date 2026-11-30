#!/usr/bin/env python3
"""Fetch 2022-2026 multi-year arXiv baselines for RecSys, KDD, WWW, WSDM, SIGIR, CIKM, and ICDM."""

from __future__ import annotations

import hashlib
import json
import re
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CACHE_DIR = ROOT / "data" / "cache" / "arxiv_multiyear"
OUT_PATH = ROOT / "data" / "multiyear_baselines.jsonl"
COVERAGE_PATH = ROOT / "audits" / "coverage.json"

ATOM_NS = {"atom": "http://www.w3.org/2005/Atom", "arxiv": "http://arxiv.org/schemas/atom"}

VENUES = [
    ("RecSys", 'all:"RecSys"'),
    ("KDD", 'all:"KDD"'),
    ("WWW", '(all:"TheWebConf" OR all:"WWW 202")'),
    ("WSDM", 'all:"WSDM"'),
    ("SIGIR", 'all:"SIGIR"'),
    ("CIKM", 'all:"CIKM"'),
    ("ICDM", 'all:"ICDM"'),
]

YEARS = [2022, 2023, 2024, 2025]
MAX_PER_BUCKET = 60


def norm_title(title: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", (title or "").lower()).strip()


def make_record_id(title: str, year: int) -> str:
    return hashlib.sha1(f"{norm_title(title)}::{year}".encode("utf-8")).hexdigest()[:16]


def fetch_bucket(venue: str, venue_query: str, year: int) -> list[dict]:
    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    cache_file = CACHE_DIR / f"{venue.lower()}_{year}.xml"
    if cache_file.exists():
        xml_text = cache_file.read_text(encoding="utf-8")
    else:
        q = f"({venue_query}) AND (cat:cs.IR OR cat:cs.LG OR cat:cs.SI OR cat:cs.DB) AND submittedDate:[{year}01010000 TO {year}12312359]"
        url = "https://export.arxiv.org/api/query?" + urllib.parse.urlencode(
            {
                "search_query": q,
                "start": 0,
                "max_results": MAX_PER_BUCKET,
                "sortBy": "relevance",
            }
        )
        req = urllib.request.Request(url, headers={"User-Agent": "recsys-kdd-dm-atlas/1.0"})
        try:
            with urllib.request.urlopen(req, timeout=20) as resp:
                xml_text = resp.read().decode("utf-8", errors="replace")
            cache_file.write_text(xml_text, encoding="utf-8")
            time.sleep(0.8)
        except Exception as exc:
            print(f"[warn] arXiv baseline fetch failed for {venue} {year}: {exc}")
            return []

    records = []
    try:
        root = ET.fromstring(xml_text)
    except ET.ParseError:
        return []
    for entry in root.findall("atom:entry", ATOM_NS):
        title = re.sub(r"\s+", " ", (entry.findtext("atom:title", "", ATOM_NS) or "")).strip()
        summary = re.sub(r"\s+", " ", (entry.findtext("atom:summary", "", ATOM_NS) or "")).strip()
        comment = (entry.findtext("arxiv:comment", "", ATOM_NS) or "").strip()
        link = entry.findtext("atom:id", "", ATOM_NS) or ""
        arxiv_id = link.rsplit("/", 1)[-1] if link else ""
        if not title:
            continue
        track = "ADS / Industry" if re.search(r"\b(ads|applied data science|industry)\b", comment, re.I) else "Baseline (arXiv)"
        source_type = "industry_track" if track == "ADS / Industry" else "academia"
        records.append(
            {
                "record_id": make_record_id(title, year),
                "title": title,
                "year": year,
                "venue": venue,
                "track": track,
                "source_type": source_type,
                "orgs": [],
                "evidence_depth": "abstract",
                "abstract": summary,
                "methods": [],
                "upstream_theme_hints": [],
                "upstream_refs": {"arxiv_id": arxiv_id, "url": link, "baseline_source": "export.arxiv.org"},
                "summary": {"problem": "", "approach": "", "deployed_outcome": "", "limits": ""},
            }
        )
    return records


def main() -> None:
    store: dict[str, dict] = {}
    bucket_counts: dict[str, int] = {}
    for venue, vq in VENUES:
        for year in YEARS:
            recs = fetch_bucket(venue, vq, year)
            bucket_counts[f"{venue}-{year}"] = len(recs)
            for rec in recs:
                store.setdefault(rec["record_id"], rec)

    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    with OUT_PATH.open("w", encoding="utf-8") as f:
        for rec in sorted(store.values(), key=lambda r: (-r["year"], r["venue"], r["title"].lower())):
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")

    coverage = {
        "baseline_source": "export.arxiv.org (cs.IR, cs.LG, cs.SI, cs.DB)",
        "years_fetched": YEARS,
        "venues_fetched": [v for v, _ in VENUES],
        "max_per_venue_year": MAX_PER_BUCKET,
        "deduplicated_baseline_records": len(store),
        "by_year": dict(sorted(Counter(str(r["year"]) for r in store.values()).items())),
        "by_venue": dict(Counter(r["venue"] for r in store.values()).most_common()),
        "buckets": bucket_counts,
        "notes": [
            "DBLP (HTTP 202) and OpenAlex/Crossref/Semantic Scholar (HTTP 429) were rate-limited from the build environment; export.arxiv.org provided clean open 2022-2025 baselines.",
            "2022-2025 records represent arXiv-indexed venue baselines (capped at 60/venue/year) used for share-of-corpus trend trajectories rather than exhaustive proceedings censuses.",
        ],
    }
    COVERAGE_PATH.parent.mkdir(parents=True, exist_ok=True)
    COVERAGE_PATH.write_text(json.dumps(coverage, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"total_baselines": len(store), "by_year": coverage["by_year"]}, indent=2))


if __name__ == "__main__":
    main()
