#!/usr/bin/env python3
"""Merge and deduplicate upstream records from recsys-kdd-research and data-mining-conferences-2026."""

from __future__ import annotations

import hashlib
import json
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RECSYS_REPO = Path("/home/antigravity/mehtama1234/recsys-kdd-research")
DM_REPO = Path("/home/antigravity/mehtama1234/data-mining-conferences-2026")

OUT_PATH = ROOT / "data" / "upstream_merged.jsonl"
AUDIT_PATH = ROOT / "audits" / "upstream_merge.json"

LAB_PATTERNS = {
    "Meta": [r"\bmeta\b", r"\bfacebook\b", r"\bhstu\b", r"\binstagram\b"],
    "Google": [r"\bgoogle\b", r"\byoutube\b", r"\bdeepmind\b"],
    "ByteDance": [r"\bbytedance\b", r"\btiktok\b", r"\bdouyin\b", r"\bmonolith\b"],
    "Kuaishou": [r"\bkuaishou\b", r"\bonerec\b", r"\bonesearch\b"],
    "Alibaba": [r"\balibaba\b", r"\btaobao\b", r"\balimama\b", r"\bant group\b", r"\bant research\b"],
    "Tencent": [r"\btencent\b", r"\bwechat\b"],
    "Netflix": [r"\bnetflix\b"],
    "Spotify": [r"\bspotify\b"],
    "Pinterest": [r"\bpinterest\b"],
    "Amazon": [r"\bamazon\b", r"\baws\b"],
    "LinkedIn": [r"\blinkedin\b"],
    "DoorDash": [r"\bdoordash\b"],
    "Uber": [r"\buber\b"],
    "Airbnb": [r"\bairbnb\b"],
    "Snap": [r"\bsnap\b", r"\bsnapchat\b"],
    "Microsoft": [r"\bmicrosoft\b", r"\bbing\b"],
    "Meituan": [r"\bmeituan\b"],
    "JD": [r"\bjd\.com\b", r"\bjd retail\b"],
    "Baidu": [r"\bbaidu\b"],
    "Huawei": [r"\bhuawei\b"],
    "NVIDIA": [r"\bnvidia\b"],
}

INDUSTRY_TRACK_HINTS = ("industry", "applied data science", "ads", "deployed", "industrial")

VENUE_NORMALIZE = {
    "recsys": "RecSys",
    "kdd": "KDD",
    "www": "WWW",
    "thewebconf": "WWW",
    "wsdm": "WSDM",
    "sigir": "SIGIR",
    "cikm": "CIKM",
    "icdm": "ICDM",
    "umap": "UMAP",
    "ecml pkdd": "ECML-PKDD",
    "ecml-pkdd": "ECML-PKDD",
    "ecmlpkdd": "ECML-PKDD",
    "ecir": "ECIR",
    "chi": "CHI",
    "sdm": "SDM",
    "facct": "FAccT",
    "icml": "ICML",
    "neurips": "NeurIPS",
    "iclr": "ICLR",
}

DEPTH_RANK = {
    "title": 1,
    "abstract": 2,
    "deep_essay": 3,
    "full_paper_review": 4,
    "deployed_system": 5,
}


def norm_title(title: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", (title or "").lower()).strip()


def make_record_id(title: str, year: int | None) -> str:
    key = f"{norm_title(title)}::{year or 0}"
    return hashlib.sha1(key.encode("utf-8")).hexdigest()[:16]


def norm_venue(venue: str) -> str:
    v = (venue or "").strip()
    return VENUE_NORMALIZE.get(v.lower(), v or "Unknown")


def detect_orgs(*texts: str) -> list[str]:
    blob = " ".join(t for t in texts if t).lower()
    if not blob:
        return []
    found = []
    for org, pats in LAB_PATTERNS.items():
        if any(re.search(p, blob) for p in pats):
            found.append(org)
    return sorted(set(found))


def infer_source_type(track: str, orgs: list[str], venue: str) -> str:
    t = (track or "").lower()
    if any(h in t for h in INDUSTRY_TRACK_HINTS):
        return "industry_track"
    if venue == "EngineeringBlog":
        return "engineering_blog"
    if venue == "arXiv" and orgs:
        return "industrial_lab"
    if orgs:
        return "industrial_lab"
    return "academia"


def merge_record(store: dict[str, dict], rec: dict) -> None:
    rid = rec["record_id"]
    if rid not in store:
        store[rid] = rec
        return
    cur = store[rid]
    # Upgrade evidence depth if stronger
    if DEPTH_RANK.get(rec["evidence_depth"], 0) > DEPTH_RANK.get(cur["evidence_depth"], 0):
        cur["evidence_depth"] = rec["evidence_depth"]
    # Prefer non-empty abstract / track / summary fields
    if len(rec.get("abstract") or "") > len(cur.get("abstract") or ""):
        cur["abstract"] = rec["abstract"]
    if not cur.get("track") and rec.get("track"):
        cur["track"] = rec["track"]
    # Merge orgs, methods, upstream_refs, hints
    cur["orgs"] = sorted(set(cur.get("orgs", [])) | set(rec.get("orgs", [])))
    cur["methods"] = sorted(set(cur.get("methods", [])) | set(rec.get("methods", [])))
    cur["upstream_refs"].update({k: v for k, v in rec["upstream_refs"].items() if v})
    cur["upstream_theme_hints"] = sorted(
        set(cur.get("upstream_theme_hints", [])) | set(rec.get("upstream_theme_hints", []))
    )
    for k, v in rec.get("summary", {}).items():
        if v and not cur["summary"].get(k):
            cur["summary"][k] = v
    # Upgrade source_type if industry_track or industrial_lab detected
    priority = {"academia": 1, "industrial_lab": 2, "industry_track": 3, "engineering_blog": 4}
    if priority.get(rec["source_type"], 0) > priority.get(cur["source_type"], 0):
        cur["source_type"] = rec["source_type"]


def load_recsys_kdd(store: dict[str, dict]) -> dict[str, int]:
    counts = Counter()
    reviews_by_id: dict[str, dict] = {}
    rev_path = RECSYS_REPO / "data" / "reviews.jsonl"
    if rev_path.exists():
        for line in rev_path.read_text(encoding="utf-8").splitlines():
            if not line.strip():
                continue
            r = json.loads(line)
            reviews_by_id[r["paper_id"]] = r

    cat_path = RECSYS_REPO / "data" / "paper-catalog.jsonl"
    if cat_path.exists():
        for line in cat_path.read_text(encoding="utf-8").splitlines():
            if not line.strip():
                continue
            row = json.loads(line)
            title = (row.get("title") or "").strip()
            if not title:
                continue
            year = int(row["year"]) if row.get("year") else None
            venue = norm_venue(row.get("venue") or "")
            track = (row.get("track") or "").strip()
            abstract = (row.get("abstract") or "").strip()
            pid = row.get("paper_id") or ""
            rev = reviews_by_id.get(pid)

            depth = "abstract" if abstract else "title"
            hints = []
            summary = {"problem": "", "approach": "", "deployed_outcome": "", "limits": ""}
            if row.get("primary_theme"):
                hints.append(f"recsys_kdd:{row['primary_theme']}")
            if rev:
                rev_ev = (rev.get("reviewed_evidence") or "").lower()
                depth = "full_paper_review" if "full" in rev_ev else "abstract"
                if rev.get("primary_theme"):
                    hints.append(f"recsys_kdd:{rev['primary_theme']}")
                if rev.get("analyst_note"):
                    summary["approach"] = rev["analyst_note"]

            authors_str = " ".join(row.get("authors") or []) if isinstance(row.get("authors"), list) else str(row.get("authors") or "")
            orgs = detect_orgs(title, abstract, authors_str, track)
            source_type = infer_source_type(track, orgs, venue)

            rec = {
                "record_id": make_record_id(title, year),
                "title": title,
                "year": year,
                "venue": venue,
                "track": track or "Main",
                "source_type": source_type,
                "orgs": orgs,
                "evidence_depth": depth,
                "abstract": abstract,
                "methods": [],
                "upstream_theme_hints": sorted(set(hints)),
                "upstream_refs": {
                    "recsys_kdd_id": pid,
                    "url": row.get("paper_url") or row.get("source_url") or "",
                },
                "summary": summary,
            }
            merge_record(store, rec)
            counts["recsys_kdd_canonical"] += 1

    # Load 6-conference expansion catalogs
    for exp_path in sorted((RECSYS_REPO / "data").glob("expansion-*-catalog.jsonl")):
        venue_guess = exp_path.name.replace("expansion-", "").replace("2026-catalog.jsonl", "")
        for line in exp_path.read_text(encoding="utf-8").splitlines():
            if not line.strip():
                continue
            row = json.loads(line)
            title = (row.get("title") or "").strip()
            if not title:
                continue
            year = int(row.get("year") or 2026)
            venue = norm_venue(row.get("venue") or venue_guess)
            track = (row.get("track") or row.get("section") or "Main").strip()
            abstract = (row.get("abstract") or "").strip()
            authors_str = " ".join(row.get("authors") or []) if isinstance(row.get("authors"), list) else str(row.get("authors") or "")
            orgs = detect_orgs(title, abstract, authors_str, track)
            rec = {
                "record_id": make_record_id(title, year),
                "title": title,
                "year": year,
                "venue": venue,
                "track": track,
                "source_type": infer_source_type(track, orgs, venue),
                "orgs": orgs,
                "evidence_depth": "abstract" if abstract else "title",
                "abstract": abstract,
                "methods": [],
                "upstream_theme_hints": [],
                "upstream_refs": {
                    "recsys_kdd_expansion": exp_path.name,
                    "doi": row.get("doi") or "",
                    "url": row.get("url") or row.get("paper_url") or "",
                },
                "summary": {"problem": "", "approach": "", "deployed_outcome": "", "limits": ""},
            }
            merge_record(store, rec)
            counts["recsys_kdd_expansion"] += 1

    return dict(counts)


def load_dm2026(store: dict[str, dict]) -> dict[str, int]:
    counts = Counter()
    # 1. Load raw venue papers (WWW, WSDM, SIGIR, KDD)
    venue_files = [
        ("WWW", DM_REPO / "data" / "www-2026-papers.json"),
        ("WSDM", DM_REPO / "data" / "wsdm-2026-papers.json"),
        ("SIGIR", DM_REPO / "data" / "sigir-2026-papers.json"),
        ("KDD", DM_REPO / "data" / "kdd-2026-papers.json"),
    ]
    for venue, path in venue_files:
        if not path.exists():
            continue
        raw = json.loads(path.read_text(encoding="utf-8"))
        items = raw if isinstance(raw, list) else raw.get("papers", [])
        for idx, row in enumerate(items):
            title = (row.get("title") or "").strip()
            if not title:
                continue
            abstract = (row.get("abstract") or "").strip()
            orgs = detect_orgs(title, abstract)
            rec = {
                "record_id": make_record_id(title, 2026),
                "title": title,
                "year": 2026,
                "venue": venue,
                "track": "Main",
                "source_type": infer_source_type("Main", orgs, venue),
                "orgs": orgs,
                "evidence_depth": "abstract" if abstract else "title",
                "abstract": abstract,
                "methods": [],
                "upstream_theme_hints": [],
                "upstream_refs": {
                    "dm2026_source": f"{path.name}#{idx}",
                    "doi": row.get("doi") or "",
                    "arxiv_id": row.get("arxiv") or "",
                    "url": row.get("url") or row.get("pdf") or "",
                },
                "summary": {"problem": "", "approach": "", "deployed_outcome": "", "limits": ""},
            }
            merge_record(store, rec)
            counts[f"dm2026_{venue.lower()}"] += 1

    # 2. Enrich with analysis.json + plain.json + rich.json
    analysis_path = DM_REPO / "data" / "analysis.json"
    plain_path = DM_REPO / "data" / "plain.json"
    rich_path = DM_REPO / "data" / "rich.json"
    if analysis_path.exists():
        analysis = json.loads(analysis_path.read_text(encoding="utf-8"))
        plain = json.loads(plain_path.read_text(encoding="utf-8")) if plain_path.exists() else {}
        rich = json.loads(rich_path.read_text(encoding="utf-8")) if rich_path.exists() else {}
        for row in analysis.get("papers", []):
            title = (row.get("title") or "").strip()
            if not title:
                continue
            gid = str(row.get("gid", ""))
            venue = norm_venue(row.get("venue") or "")
            p_entry = plain.get(gid, {}) if isinstance(plain, dict) else {}
            r_entry = rich.get(gid, {}) if isinstance(rich, dict) else {}
            hints = []
            if row.get("primary_theme"):
                hints.append(f"dm2026:{row['primary_theme']}")
            orgs = detect_orgs(title, row.get("problem", ""), row.get("approach", ""), r_entry.get("po", ""))
            rec = {
                "record_id": make_record_id(title, 2026),
                "title": title,
                "year": 2026,
                "venue": venue,
                "track": "Main",
                "source_type": infer_source_type("Main", orgs, venue),
                "orgs": orgs,
                "evidence_depth": "deep_essay" if r_entry else "abstract",
                "abstract": "",
                "methods": row.get("methods") or [],
                "upstream_theme_hints": hints,
                "upstream_refs": {
                    "dm2026_gid": gid,
                    "doi": row.get("doi") or "",
                    "url": row.get("url") or "",
                },
                "summary": {
                    "problem": p_entry.get("p") or row.get("problem") or "",
                    "approach": p_entry.get("a") or row.get("approach") or "",
                    "deployed_outcome": r_entry.get("po") or row.get("contribution") or "",
                    "limits": r_entry.get("limits") or "",
                },
            }
            merge_record(store, rec)
            counts["dm2026_analyzed"] += 1

    return dict(counts)


def main() -> None:
    store: dict[str, dict] = {}
    c1 = load_recsys_kdd(store)
    c2 = load_dm2026(store)

    records = sorted(store.values(), key=lambda r: (-(r["year"] or 0), r["venue"], r["title"].lower()))
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    with OUT_PATH.open("w", encoding="utf-8") as f:
        for r in records:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")

    audit = {
        "raw_counts": {**c1, **c2},
        "deduplicated_total": len(records),
        "by_venue": dict(Counter(r["venue"] for r in records).most_common()),
        "by_year": dict(sorted(Counter(str(r["year"]) for r in records).items())),
        "by_source_type": dict(Counter(r["source_type"] for r in records)),
        "by_evidence_depth": dict(Counter(r["evidence_depth"] for r in records)),
    }
    AUDIT_PATH.parent.mkdir(parents=True, exist_ok=True)
    AUDIT_PATH.write_text(json.dumps(audit, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(audit, indent=2))


if __name__ == "__main__":
    main()
