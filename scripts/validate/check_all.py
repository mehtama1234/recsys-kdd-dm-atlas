#!/usr/bin/env python3
"""Validate corpus schema, ontology coverage, trend reconciliation, and publish/ site links."""

from __future__ import annotations

import json
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[2]
CORPUS_PATH = ROOT / "data" / "corpus.jsonl"
TRENDS_PATH = ROOT / "data" / "trends.json"
DOSSIERS_PATH = ROOT / "data" / "dossiers.json"
TAXONOMY_PATH = ROOT / "ontology" / "taxonomy.json"
PUBLISH_DIR = ROOT / "publish"


class LinkParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.links: list[str] = []
        self.assets: list[str] = []
        self.ids: set[str] = set()

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        amap = dict(attrs)
        if amap.get("id"):
            self.ids.add(amap["id"])
        if tag == "a" and amap.get("href"):
            self.links.append(amap["href"])
        if tag == "link" and amap.get("href"):
            self.assets.append(amap["href"])
        if tag in ("script", "img") and amap.get("src"):
            self.assets.append(amap["src"])


def main() -> None:
    errors: list[str] = []

    tax = json.loads(TAXONOMY_PATH.read_text(encoding="utf-8"))
    valid_pillars = {p["id"] for p in tax["pillars"]}
    valid_subthemes = {s["id"] for p in tax["pillars"] for s in p["subthemes"]}

    # 1. Validate corpus.jsonl
    records = [json.loads(line) for line in CORPUS_PATH.read_text(encoding="utf-8").splitlines() if line.strip()]
    seen_ids: set[str] = set()
    unclassified = 0
    for i, r in enumerate(records):
        rid = r.get("record_id")
        if not rid or rid in seen_ids:
            errors.append(f"Duplicate or missing record_id at line {i+1}: {rid}")
        seen_ids.add(rid)
        if not r.get("title"):
            errors.append(f"Missing title for {rid}")
        p_id = r.get("primary_pillar")
        s_id = r.get("primary_subtheme")
        if p_id == "unclassified":
            unclassified += 1
        else:
            if p_id not in valid_pillars:
                errors.append(f"Invalid pillar {p_id} for {rid}")
            if s_id not in valid_subthemes:
                errors.append(f"Invalid subtheme {s_id} for {rid}")

    unclassified_pct = 100.0 * unclassified / max(1, len(records))
    if unclassified_pct >= 5.0:
        errors.append(f"Unclassified rate {unclassified_pct:.2f}% >= 5.0% threshold")

    # 2. Reconcile trends.json and dossiers.json
    trends = json.loads(TRENDS_PATH.read_text(encoding="utf-8"))
    dossiers = json.loads(DOSSIERS_PATH.read_text(encoding="utf-8"))
    if trends["total_records"] != len(records):
        errors.append(f"trends.json total_records ({trends['total_records']}) != corpus ({len(records)})")
    pillar_sum = sum(p["total"] for p in trends["pillars"])
    if pillar_sum + unclassified != len(records):
        errors.append(f"Pillar sum ({pillar_sum}) + unclassified ({unclassified}) != corpus ({len(records)})")
    if len(dossiers["pillars"]) != len(valid_pillars):
        errors.append(f"dossiers.json pillar count ({len(dossiers['pillars'])}) != {len(valid_pillars)}")

    # 3. Validate publish/ HTML pages, internal links, anchors, and zero external assets
    html_files = sorted(PUBLISH_DIR.rglob("*.html"))
    if len(html_files) < 22:
        errors.append(f"Expected >=22 HTML pages in publish/, found {len(html_files)}")
    for req_page in ("labs.html", "compare.html", "tracks.html", "studio.html", "advisor.html", "radar.html", "hub.html", "mml.html", "mml-packets.json"):
        if not (PUBLISH_DIR / req_page).exists():
            errors.append(f"Missing required deliverable: publish/{req_page}")
    proofs_path = ROOT / "data" / "proofs.json"
    if not proofs_path.exists() or len(json.loads(proofs_path.read_text(encoding="utf-8")).get("proofs", [])) != 6:
        errors.append("Expected 6 runnable proofs in data/proofs.json")
    mml_bundle_path = PUBLISH_DIR / "mml-packets.json"
    if mml_bundle_path.exists():
        bundle = json.loads(mml_bundle_path.read_text(encoding="utf-8"))
        if len(bundle) < 86:
            errors.append(f"publish/mml-packets.json has {len(bundle)} packets < 86")

    ids_by_file: dict[Path, set[str]] = {}
    parsed_links: list[tuple[Path, str]] = []
    for hf in html_files:
        parser = LinkParser()
        parser.feed(hf.read_text(encoding="utf-8"))
        ids_by_file[hf.resolve()] = parser.ids
        for asset in parser.assets:
            if asset.startswith(("http://", "https://", "//")):
                errors.append(f"External asset in {hf.relative_to(ROOT)}: {asset}")
        for href in parser.links:
            parsed_links.append((hf, href))

    local_links = 0
    for hf, href in parsed_links:
        if href.startswith(("http://", "https://", "mailto:")):
            continue
        local_links += 1
        parts = urlsplit(href)
        target = (hf.parent / parts.path).resolve() if parts.path else hf.resolve()
        if not target.exists():
            errors.append(f"Broken local link in {hf.relative_to(ROOT)}: {href}")
        elif parts.fragment and target in ids_by_file and parts.fragment not in ids_by_file[target]:
            errors.append(f"Broken anchor in {hf.relative_to(ROOT)}: {href}")

    # 4. Validate all Why-Ladder + MML packets (48 subthemes + 18 deployed systems + 20 full-paper reviews = 86)
    import subprocess
    packets_dir = ROOT / "packets"
    why_ladder = ROOT / "scripts" / "why_ladder.py"
    packet_files = sorted(packets_dir.rglob("*.json")) if packets_dir.exists() else []
    if len(packet_files) < len(valid_subthemes) + 38:
        errors.append(f"Expected >= {len(valid_subthemes) + 38} MML packets, found {len(packet_files)}")
    for pf in packet_files:
        res = subprocess.run([sys.executable, str(why_ladder), "validate", str(pf)], capture_output=True, text=True)
        if res.returncode != 0:
            errors.append(f"MML validation failed for {pf.relative_to(ROOT)}: {res.stdout.strip() or res.stderr.strip()}")

    result = {
        "corpus_records": len(records),
        "unclassified_pct": round(unclassified_pct, 2),
        "pillars": len(valid_pillars),
        "subthemes": len(valid_subthemes),
        "mml_packets_validated": len(packet_files),
        "html_pages_checked": len(html_files),
        "local_links_checked": local_links,
        "errors": errors,
    }
    print(json.dumps(result, indent=2))
    if errors:
        sys.exit(1)


if __name__ == "__main__":
    main()
