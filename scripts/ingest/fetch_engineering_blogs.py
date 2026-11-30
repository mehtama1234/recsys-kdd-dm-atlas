#!/usr/bin/env python3
"""Fetch live RSS/Atom posts from major industrial engineering blogs and filter for RecSys/Search/DM/ML-systems posts."""

from __future__ import annotations

import hashlib
import json
import re
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CACHE_DIR = ROOT / "data" / "cache" / "blogs"
OUT_PATH = ROOT / "data" / "engineering_blogs.jsonl"
AUDIT_PATH = ROOT / "audits" / "blog_feeds.json"

FEEDS = [
    ("Netflix", "https://netflixtechblog.com/feed"),
    ("Spotify", "https://engineering.atspotify.com/feed/"),
    ("Pinterest", "https://medium.com/feed/pinterest-engineering"),
    ("Airbnb", "https://medium.com/feed/airbnb-engineering"),
    ("DoorDash", "https://careersatdoordash.com/blog/feed/"),
    ("Meta", "https://engineering.fb.com/feed/"),
    ("NVIDIA", "https://developer.nvidia.com/blog/feed/"),
    ("Uber", "https://www.uber.com/blog/engineering/rss/"),
    ("LinkedIn", "https://www.linkedin.com/blog/engineering/rss"),
    ("Amazon", "https://www.amazon.science/index.rss"),
]

RELEVANCE_KEYWORDS = (
    "recommend", "ranking", "ranker", "search", "retrieval", "rag", "embedding",
    "personaliz", "feed", "experiment", "a/b test", "causal", "auction", "bidding",
    "ads", "marketplace", "dispatch", "pricing", "fraud", "anomaly", "graph",
    "forecast", "time series", "llm", "agent", "evaluation", "judge", "feature store",
    "vector", "gpu", "serving", "latency", "distillation", "quantization", "machine learning",
    "ml ", "data mining", "catalog", "discovery", "cold start", "slate", "bandit",
)


def norm_title(title: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", (title or "").lower()).strip()


def make_record_id(title: str, year: int) -> str:
    return hashlib.sha1(f"{norm_title(title)}::{year}".encode("utf-8")).hexdigest()[:16]


def strip_html(text: str) -> str:
    clean = re.sub(r"<[^>]+>", " ", text or "")
    return re.sub(r"\s+", " ", clean).strip()


def parse_year(date_str: str) -> int:
    if not date_str:
        return datetime.now(timezone.utc).year
    m = re.search(r"\b(202[0-9])\b", date_str)
    if m:
        return int(m.group(1))
    try:
        return parsedate_to_datetime(date_str).year
    except Exception:
        return datetime.now(timezone.utc).year


def parse_feed_xml(org: str, xml_text: str) -> list[dict]:
    records = []
    try:
        root = ET.fromstring(xml_text)
    except ET.ParseError:
        return []

    items = root.findall(".//item")
    is_atom = False
    if not items:
        ns = {"a": "http://www.w3.org/2005/Atom"}
        items = root.findall(".//a:entry", ns)
        is_atom = True

    for el in items[:40]:
        if is_atom:
            ns = {"a": "http://www.w3.org/2005/Atom"}
            title = strip_html(el.findtext("a:title", "", ns))
            desc = strip_html(el.findtext("a:summary", "", ns) or el.findtext("a:content", "", ns))
            pub = el.findtext("a:published", "", ns) or el.findtext("a:updated", "", ns)
            link_el = el.find("a:link", ns)
            link = link_el.attrib.get("href", "") if link_el is not None else ""
        else:
            title = strip_html(el.findtext("title", ""))
            desc = strip_html(el.findtext("description", ""))
            pub = el.findtext("pubDate", "") or el.findtext("{http://purl.org/dc/elements/1.1/}date", "")
            link = (el.findtext("link", "") or "").strip()

        if not title:
            continue
        blob = f"{title} {desc[:600]}".lower()
        if not any(kw in blob for kw in RELEVANCE_KEYWORDS):
            continue
        year = parse_year(pub)
        if year < 2022:
            continue
        records.append(
            {
                "record_id": make_record_id(title, year),
                "title": title,
                "year": year,
                "venue": "EngineeringBlog",
                "track": "Blog",
                "source_type": "engineering_blog",
                "orgs": [org],
                "evidence_depth": "abstract" if desc else "title",
                "abstract": desc[:1000],
                "methods": [],
                "upstream_theme_hints": [],
                "upstream_refs": {
                    "url": link,
                    "published": pub,
                    "feed_org": org,
                },
                "summary": {
                    "problem": "",
                    "approach": desc[:260],
                    "deployed_outcome": "",
                    "limits": "Engineering blog post; metrics and architectures are company-reported without independent replication.",
                },
            }
        )
    return records


def main() -> None:
    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    store: dict[str, dict] = {}
    feed_status: list[dict] = []

    for org, url in FEEDS:
        cache_file = CACHE_DIR / f"{org.lower()}.xml"
        status = "ok"
        err = ""
        xml_text = ""
        req = urllib.request.Request(
            url,
            headers={
                "User-Agent": "Mozilla/5.0 (compatible; recsys-kdd-dm-atlas/1.0; +https://github.com/mehtama1234/recsys-kdd-dm-atlas)",
                "Accept": "application/rss+xml, application/atom+xml, application/xml, text/xml, */*",
            },
        )
        try:
            with urllib.request.urlopen(req, timeout=12) as resp:
                xml_text = resp.read().decode("utf-8", errors="replace")
            cache_file.write_text(xml_text, encoding="utf-8")
        except Exception as exc:
            err = str(exc)[:140]
            if cache_file.exists():
                xml_text = cache_file.read_text(encoding="utf-8")
                status = "cached_fallback"
            else:
                status = "unreachable"

        recs = parse_feed_xml(org, xml_text) if xml_text else []
        for r in recs:
            store.setdefault(r["record_id"], r)
        feed_status.append({"org": org, "url": url, "status": status, "matched_posts": len(recs), "error": err})

    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    with OUT_PATH.open("w", encoding="utf-8") as f:
        for r in sorted(store.values(), key=lambda x: (-x["year"], x["orgs"][0], x["title"].lower())):
            f.write(json.dumps(r, ensure_ascii=False) + "\n")

    audit = {
        "fetched_at_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "feeds_attempted": len(FEEDS),
        "feeds_succeeded": sum(1 for s in feed_status if s["status"] == "ok"),
        "total_matched_posts": len(store),
        "feeds": feed_status,
    }
    AUDIT_PATH.parent.mkdir(parents=True, exist_ok=True)
    AUDIT_PATH.write_text(json.dumps(audit, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"feeds_succeeded": audit["feeds_succeeded"], "total_matched_posts": audit["total_matched_posts"]}, indent=2))


if __name__ == "__main__":
    main()
