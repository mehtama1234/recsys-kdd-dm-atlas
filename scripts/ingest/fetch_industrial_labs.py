#!/usr/bin/env python3
"""Ingest curated industrial production systems and arXiv industrial-lab system papers (2024-2026)."""

from __future__ import annotations

import hashlib
import json
import re
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
REGISTRY_PATH = ROOT / "data" / "industrial_production_registry.json"
CACHE_DIR = ROOT / "data" / "cache" / "arxiv_labs"
OUT_PATH = ROOT / "data" / "industrial_labs.jsonl"

ATOM_NS = {"atom": "http://www.w3.org/2005/Atom", "arxiv": "http://arxiv.org/schemas/atom"}

LAB_QUERIES = [
    ("Meta", 'cat:cs.IR AND (all:"Meta" OR all:"HSTU" OR all:"Instagram" OR all:"Facebook") AND submittedDate:[202301010000 TO 202612312359]'),
    ("Google", 'cat:cs.IR AND (all:"YouTube" OR all:"Google Research" OR all:"Semantic ID") AND submittedDate:[202301010000 TO 202612312359]'),
    ("ByteDance", 'cat:cs.IR AND (all:"ByteDance" OR all:"TikTok" OR all:"Douyin") AND submittedDate:[202301010000 TO 202612312359]'),
    ("Kuaishou", 'cat:cs.IR AND (all:"Kuaishou" OR all:"OneRec" OR all:"OneSearch") AND submittedDate:[202301010000 TO 202612312359]'),
    ("Alibaba", 'cat:cs.IR AND (all:"Alibaba" OR all:"Taobao" OR all:"Alimama") AND submittedDate:[202301010000 TO 202612312359]'),
    ("Tencent", 'cat:cs.IR AND (all:"Tencent" OR all:"WeChat") AND submittedDate:[202301010000 TO 202612312359]'),
    ("Netflix", 'cat:cs.IR AND all:"Netflix" AND submittedDate:[202301010000 TO 202612312359]'),
    ("Spotify", 'cat:cs.IR AND all:"Spotify" AND submittedDate:[202301010000 TO 202612312359]'),
    ("Pinterest", 'cat:cs.IR AND all:"Pinterest" AND submittedDate:[202301010000 TO 202612312359]'),
    ("Amazon", 'cat:cs.IR AND (all:"Amazon" AND (all:"recommendation" OR all:"retrieval" OR all:"ranking")) AND submittedDate:[202301010000 TO 202612312359]'),
    ("LinkedIn", 'cat:cs.IR AND all:"LinkedIn" AND submittedDate:[202301010000 TO 202612312359]'),
    ("Meituan", 'cat:cs.IR AND all:"Meituan" AND submittedDate:[202301010000 TO 202612312359]'),
]


def norm_title(title: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", (title or "").lower()).strip()


def make_record_id(title: str, year: int | None) -> str:
    return hashlib.sha1(f"{norm_title(title)}::{year or 0}".encode("utf-8")).hexdigest()[:16]


def fetch_arxiv_query(org: str, query: str, max_results: int = 25) -> list[dict]:
    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    cache_file = CACHE_DIR / f"{org.lower()}.xml"
    if cache_file.exists():
        xml_text = cache_file.read_text(encoding="utf-8")
    else:
        url = (
            "https://export.arxiv.org/api/query?"
            + urllib.parse.urlencode(
                {
                    "search_query": query,
                    "start": 0,
                    "max_results": max_results,
                    "sortBy": "submittedDate",
                    "sortOrder": "descending",
                }
            )
        )
        req = urllib.request.Request(url, headers={"User-Agent": "recsys-kdd-dm-atlas/1.0"})
        try:
            with urllib.request.urlopen(req, timeout=15) as resp:
                xml_text = resp.read().decode("utf-8", errors="replace")
            cache_file.write_text(xml_text, encoding="utf-8")
            time.sleep(1.0)
        except Exception as exc:
            print(f"[warn] arXiv fetch failed for {org}: {exc}")
            return []

    records = []
    try:
        root = ET.fromstring(xml_text)
    except ET.ParseError:
        return []
    for entry in root.findall("atom:entry", ATOM_NS):
        title = re.sub(r"\s+", " ", (entry.findtext("atom:title", "", ATOM_NS) or "")).strip()
        summary = re.sub(r"\s+", " ", (entry.findtext("atom:summary", "", ATOM_NS) or "")).strip()
        published = entry.findtext("atom:published", "", ATOM_NS) or ""
        year = int(published[:4]) if published[:4].isdigit() else 2025
        link = entry.findtext("atom:id", "", ATOM_NS) or ""
        arxiv_id = link.rsplit("/", 1)[-1] if link else ""
        if not title:
            continue
        records.append(
            {
                "record_id": make_record_id(title, year),
                "title": title,
                "year": year,
                "venue": "arXiv",
                "track": "Industrial Lab Preprint",
                "source_type": "industrial_lab",
                "orgs": [org],
                "evidence_depth": "abstract",
                "abstract": summary,
                "methods": [],
                "upstream_theme_hints": [],
                "upstream_refs": {"arxiv_id": arxiv_id, "url": link},
                "summary": {"problem": "", "approach": "", "deployed_outcome": "", "limits": ""},
            }
        )
    return records


def main() -> None:
    store: dict[str, dict] = {}

    # 1. Load curated industrial production registry
    registry = json.loads(REGISTRY_PATH.read_text(encoding="utf-8"))
    for item in registry:
        rid = make_record_id(item["title"], item["year"])
        store[rid] = {
            "record_id": rid,
            "title": item["title"],
            "year": item["year"],
            "venue": item["venue"],
            "track": item["track"],
            "source_type": item["source_type"],
            "orgs": item["orgs"],
            "evidence_depth": item["evidence_depth"],
            "primary_pillar": item["primary_pillar"],
            "primary_subtheme": item["primary_subtheme"],
            "secondary_subthemes": item.get("secondary_subthemes", []),
            "abstract": item["summary"].get("problem", "") + " " + item["summary"].get("approach", ""),
            "methods": [],
            "upstream_theme_hints": [],
            "upstream_refs": {
                "arxiv_id": item.get("arxiv_id", ""),
                "url": item.get("url", ""),
                "registry": "industrial_production_registry.json",
            },
            "summary": item["summary"],
        }

    # 2. Fetch arXiv industrial-lab system papers
    arxiv_count = 0
    for org, query in LAB_QUERIES:
        recs = fetch_arxiv_query(org, query, max_results=20)
        for rec in recs:
            rid = rec["record_id"]
            if rid not in store:
                store[rid] = rec
                arxiv_count += 1
            else:
                store[rid]["orgs"] = sorted(set(store[rid]["orgs"]) | set(rec["orgs"]))

    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    with OUT_PATH.open("w", encoding="utf-8") as f:
        for rec in sorted(store.values(), key=lambda r: (-r["year"], r["title"].lower())):
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")

    print(json.dumps({"curated_deployed": len(registry), "arxiv_lab_added": arxiv_count, "total": len(store)}, indent=2))


if __name__ == "__main__":
    main()
