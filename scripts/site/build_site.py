#!/usr/bin/env python3
"""Build self-contained editorial static site in publish/ for recsys-kdd-dm-atlas."""

from __future__ import annotations

import html
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import workshop_pages as WP
import extra_pages as EP
import house as H
import md_pages as MD
import shutil

ROOT = Path(__file__).resolve().parents[2]
CORPUS_PATH = ROOT / "data" / "corpus.jsonl"
TRENDS_PATH = ROOT / "data" / "trends.json"
DOSSIERS_PATH = ROOT / "data" / "dossiers.json"
RADAR_PATH = ROOT / "data" / "radar.json"
PROOFS_PATH = ROOT / "data" / "proofs.json"
CROSS_FIELD_PATH = ROOT / "data" / "cross_field.json"
COVERAGE_PATH = ROOT / "audits" / "coverage.json"
ONT_AUDIT_PATH = ROOT / "audits" / "ontology_coverage.json"
PACKETS_DIR = ROOT / "packets"
PUBLISH_DIR = ROOT / "publish"

CSS = H.CSS


LIMIT_PLAIN = {
    "information": "missing information",
    "waiting_or_movement": "waiting or movement",
    "feedback_or_delay": "feedback or delay",
    "sample_support": "too few examples",
    "boundary_constraint": "a fixed constraint",
    "incentive_or_proxy_gap": "a gap between the measure and the goal",
}


def esc(s: object) -> str:
    return html.escape("" if s is None else str(s), quote=True)


# The trend words in data/trends.json are the classifier's own names; the pages show them in plain words.
WORDS = {
    "Breakout": "Growing fast",
    "Scaling / Productionizing": "Moving into products",
    "Plateauing": "Losing share",
    "Mature": "Steady",
    "Emerging Niche": "Too few to judge",
    "Industry-Led": "Led by industry",
    "Co-Evolving": "Shared lead",
    "Academia-Led": "Led by academia",
}


def word(label: str) -> str:
    return WORDS.get(label, label)


def badge_cls(label: str) -> str:
    low = label.lower()
    if "breakout" in low:
        return "badge breakout"
    if "scaling" in low:
        return "badge scaling"
    if "industry" in low:
        return "badge industry"
    if "plateau" in low:
        return "badge plateau"
    return "badge"


def sparkline_svg(year_shares: dict[str, float], color: str = "var(--ink)", w: int = 110, h: int = 28) -> str:
    years = ["2022", "2023", "2024", "2025", "2026"]
    vals = [float(year_shares.get(y, 0.0)) for y in years]
    vmax = max(vals) if max(vals) > 0 else 1.0
    pts = []
    for i, v in enumerate(vals):
        x = round(4 + i * (w - 8) / (len(vals) - 1), 1)
        y = round(h - 4 - (v / vmax) * (h - 8), 1)
        pts.append(f"{x},{y}")
    last_x, last_y = pts[-1].split(",")
    return (
        f'<svg class="spark" width="{w}" height="{h}" viewBox="0 0 {w} {h}" aria-label="2022-2026 share trend" role="img">'
        f'<polyline fill="none" stroke-width="2" points="{" ".join(pts)}"/>'
        f'<circle cx="{last_x}" cy="{last_y}" r="2.6"/>'
        f"</svg>"
    )


NEXT_STEP = {
    "trends": [("mml.html", "Read the plain-words guide to each topic"), ("explorer.html", "Search every record")],
    "industry": [("explorer.html", "Search every record"), ("compare.html", "Compare two systems side by side")],
    "explorer": [("methodology.html", "See how the records were collected and where they stop")],
    "methodology": [("library/index.html", "Open the library of reports")],
    "compare": [("tracks.html", "Follow a guided learning track")],
    "tracks": [("studio.html", "Practise with the check questions")],
    "hub": [("mml.html", "Read the plain-words guides")],
    "studio": [("advisor.html", "Pick what to build for your own system")],
    "advisor": [("labs.html", "Try the six experiments")],
    "radar": [("industry.html", "See the industry and company-lab records")],
    "index": [("index.html", "Back to all nine pillars"), ("mml.html", "Read the plain-words guides")],
}


def page_shell(title: str, active: str, body: str, depth: int = 0) -> str:
    prefix = "../" * depth
    if 'class="next-step"' not in body and active in NEXT_STEP:
        links = "".join(
            f'<a class="hk-btn{"" if k == 0 else " hk-btn--line"}" href="{prefix}{href}">{esc(label)}</a>'
            for k, (href, label) in enumerate(NEXT_STEP[active])
        )
        body += f'\n<nav class="next-step" aria-label="Where to go next">{links}</nav>\n'
    nav_items = [
        ("index.html", "Landscape", "index"),
        ("trends.html", "Trends", "trends"),
        ("mml.html", "86 Guides", "mml"),
        ("labs.html", "6 Labs", "labs"),
        ("compare.html", "Compare", "compare"),
        ("tracks.html", "Tracks", "tracks"),
        ("studio.html", "Practice", "studio"),
        ("advisor.html", "Build Picker", "advisor"),
        ("radar.html", "Radar", "radar"),
        ("hub.html", "AI Hub", "hub"),
        ("industry.html", "Industry", "industry"),
        ("explorer.html", "Explorer", "explorer"),
        ("methodology.html", "Bounds", "methodology"),
        ("library/index.html", "Library", "library"),
    ]
    nav_html = "".join(
        f'<li><a href="{prefix}{href}"{' aria-current="page"' if key == active else ''}>{esc(label)}</a></li>'
        for href, label, key in nav_items
    )
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)} — RecSys, KDD &amp; Data Mining Atlas</title>
{H.head_links(prefix)}
</head>
<body>
{H.svg_defs()}
<a class="hk-skip" href="#main">Skip to the content</a>
<header class="hk-appbar">
  <a class="hk-appbar__brand" href="{prefix}index.html"><b>RecSys · KDD · Data Mining Atlas</b></a>
</header>
<nav class="site-nav" aria-label="Pages"><ul>{nav_html}</ul></nav>
<main id="main">
{body}
</main>
<footer>
  Unified intelligence atlas merging <strong>recsys-kdd-research</strong>, <strong>data-mining-conferences-2026</strong>, 2022–2025 arXiv baselines, and curated industrial-lab production systems. Zero external runtime dependencies.
</footer>
</body>
</html>
"""


def build_index(trends: dict, ont: dict) -> str:
    st = trends["source_totals"]
    ind_total = st.get("industry_track", 0) + st.get("industrial_lab", 0) + st.get("engineering_blog", 0)
    deployed = trends["depth_totals"].get("deployed_system", 0)

    kpis = f"""
    <div class="kpi-grid">
      <div class="kpi"><div class="kpi-val">{trends['total_records']:,}</div><div class="kpi-lbl">Records from 2022 to 2026, after removing duplicates</div></div>
      <div class="kpi"><div class="kpi-val">9 / 48</div><div class="kpi-lbl">Pillars (large areas) and subthemes (narrow topics)</div></div>
      <div class="kpi"><div class="kpi-val">{ind_total:,}</div><div class="kpi-lbl">Records from industry: conference industry tracks, company labs and engineering blogs</div></div>
      <div class="kpi"><div class="kpi-val">{deployed}</div><div class="kpi-lbl">Systems that companies run in production, chosen by hand</div></div>
      <div class="kpi"><div class="kpi-val">{ont['unclassified_pct']}%</div><div class="kpi-lbl">Records that fit no subtheme</div></div>
    </div>
    <p class="fig-note">All five counts are Measured. The repo's pipeline counted them from data/trends.json and audits/ontology_coverage.json.</p>
    """

    pillar_cards = []
    for p in trends["pillars"]:
        spark = sparkline_svg(p["year_shares_pct"], color=p["color"])
        top_v = ", ".join(f"{v['venue']} ({v['count']})" for v in p["top_venues"][:3])
        pillar_cards.append(
            f"""
            <article class="card">
              <div style="display:flex;justify-content:space-between;align-items:flex-start;gap:0.6rem;">
                <a class="card-title pillar-link" href="pillars/{esc(p['id'])}.html">{H.icon(PILLAR_ICONS[p['id']])}<span>{esc(p['name'])}</span></a>
                {spark}
              </div>
              <div class="meta">{esc(p['description'])}</div>
              <div class="badge-row">
                <span class="badge">{p['total']:,} records</span>
                <span class="{badge_cls(p['maturity'])}">{esc(word(p['maturity']))}</span>
                <span class="{badge_cls(p['lead_signal'])}">{esc(word(p['lead_signal']))}</span>
                <span class="badge">{p['industry_share_pct']}% from industry</span>
              </div>
              <div class="bar-track" title="Industry share: {p['industry_share_pct']}%">
                <div class="bar-fill" style="width:{min(100, p['industry_share_pct'])}%;background:var(--ink);"></div>
              </div>
              <div class="meta">Venues with the most records: {esc(top_v)} · {len(p['subthemes'])} subthemes</div>
            </article>
            """
        )

    breakout_rows = []
    for s in trends["subthemes_ranked_velocity"][:10]:
        breakout_rows.append(
            f"""
            <tr>
              <td><a href="pillars/{esc(s['pillar_id'])}.html#{esc(s['id'])}">{esc(s['name'])}</a><div class="meta">{esc(s['pillar_name'])}</div></td>
              <td class="num">{s['total']:,}</td>
              <td class="num">{s['early_share_pct']}% → {s['late_share_pct']}%</td>
              <td class="num"><strong>{s['velocity']}x</strong></td>
              <td>{sparkline_svg(s['year_shares_pct'])}</td>
              <td class="num">{s['industry_share_pct']}%</td>
              <td><span class="{badge_cls(s['lead_signal'])}">{esc(word(s['lead_signal']))}</span></td>
            </tr>
            """
        )

    by_size = sorted(trends["pillars"], key=lambda p: -p["total"])
    pillar_chart = H.chart_figure(
        "Records in each pillar",
        H.bar_chart([(p["name"], p["total"], f"{p['total']:,}") for p in by_size], max(p["total"] for p in by_size),
                    "Records in each pillar, largest first"),
        "Measured", 2, "Records per pillar, to scale",
        "Counted from data/trends.json: each record sits in one pillar, as the repo's own classifier placed it.",
    )
    acad = st.get("academia", 0)
    body = f"""
    <p class="hk-kicker"><span>RecSys, KDD &amp; Data Mining Atlas</span><span>2022–2026</span></p>
    <h1>A guide to research on recommendation, search and data mining, <em>2022 to 2026</em></h1>
    <div class="opening">
      <p class="lead">This site sorts {trends['total_records']:,} research records into nine large areas of the field. Of these, {acad:,} come from academic papers and {ind_total:,} come from industry. It is for engineers, students and researchers who want to see the whole field in one place.</p>
      <p class="lead">You will see which topics grew fastest, which topics industry leads, and where to read a plain-words guide to each one.</p>
    </div>
    <div class="fig-row">{H.atlas_drawing()}{pillar_chart}</div>
    <h2>The atlas in five numbers</h2>
    {kpis}
    <h2>The nine pillars: how big each one is and who leads it</h2>
    <p class="lead">A pillar is one large area of the field. Each card shows the pillar's record count, its stage, who leads it and the share of its records that come from industry. The small line shows the pillar's share of all records in each year from 2022 to 2026.</p>
    <details class="hk-fold"><summary><span>How the stage and lead words are worked out</span></summary><div class="hk-fold__body">
      <p><strong>Growth</strong> is a topic's share of all records in 2025–26 divided by its share in 2022–23. A small 0.05 is added to both shares first, so the division still works when a share is zero.</p>
      <p><strong>Growing fast</strong> means growth of at least 1.45 and a 2025–26 share of at least 1.2%. <strong>Moving into products</strong> means at least 20% of the records come from industry. It also covers growth of at least 1.1 with at least 14% from industry. <strong>Losing share</strong> means growth of 0.78 or less. <strong>Steady</strong> means none of these. A topic with fewer than 10 records is marked <strong>Too few to judge</strong>.</p>
      <p><strong>Led by industry</strong> means at least 22% of the records come from industry, or the topic has two or more systems in production. <strong>Shared lead</strong> means at least 12% from industry, or one system in production. <strong>Led by academia</strong> means neither.</p>
      <p>The data files and the library use the classifier's own names for these words. In the same order they are Breakout, Scaling / Productionizing, Plateauing, Mature, Emerging Niche, Industry-Led, Co-Evolving and Academia-Led.</p>
      <p>These rules are in scripts/analyze/compute_trends.py.</p>
    </div></details>
    <div class="grid-3">{''.join(pillar_cards)}</div>
    <h2>The ten subthemes that grew fastest</h2>
    <p class="lead">A subtheme is one narrow topic inside a pillar. This table ranks subthemes by growth, as defined above.</p>
    <div class="table-wrap">
      <table>
        <thead>
          <tr><th>Subtheme</th><th class="num">Records</th><th class="num">Share of all records, 2022–23 → 2025–26</th><th class="num">Growth</th><th>Share by year, 2022–2026</th><th class="num">Share from industry</th><th>Who leads</th></tr>
        </thead>
        <tbody>{''.join(breakout_rows)}</tbody>
      </table>
    </div>
    <p class="fig-note">All counts and shares in this table are Measured, from data/trends.json.</p>
    <nav class="next-step" aria-label="Where to go next">
      <a class="hk-btn" href="mml.html">Read the plain-words guides</a>
      <a class="hk-btn hk-btn--line" href="labs.html">Try the six experiments</a>
      <a class="hk-btn hk-btn--line" href="library/index.html">Open the library of reports</a>
    </nav>
    """
    return page_shell("Executive Landscape", "index", body)


def build_trends(trends: dict) -> str:
    all_subs = [s for p in trends["pillars"] for s in p["subthemes"]]
    all_subs.sort(key=lambda x: (-x["velocity"], -x["total"]))
    rows = []
    for s in all_subs:
        rows.append(
            f"""
            <tr data-pillar="{esc(s['pillar_id'])}" data-maturity="{esc(s['maturity'])}" data-lead="{esc(s['lead_signal'])}">
              <td><a href="pillars/{esc(s['pillar_id'])}.html#{esc(s['id'])}"><strong>{esc(s['name'])}</strong></a><div class="meta">{esc(s['pillar_name'])}</div></td>
              <td class="num">{s['total']:,}</td>
              <td class="num">{s['year_counts']['2022']}</td>
              <td class="num">{s['year_counts']['2023']}</td>
              <td class="num">{s['year_counts']['2024']}</td>
              <td class="num">{s['year_counts']['2025']}</td>
              <td class="num">{s['year_counts']['2026']}</td>
              <td>{sparkline_svg(s['year_shares_pct'])}</td>
              <td class="num">{s['velocity']}x</td>
              <td class="num">{s['industry_share_pct']}%</td>
              <td><span class="{badge_cls(s['maturity'])}">{esc(word(s['maturity']))}</span></td>
              <td><span class="{badge_cls(s['lead_signal'])}">{esc(word(s['lead_signal']))}</span></td>
            </tr>
            """
        )

    pillar_opts = "".join(f'<option value="{esc(p["id"])}">{esc(p["name"])}</option>' for p in trends["pillars"])
    body = f"""
    <h1>How each topic changed, <em>2022–2026</em></h1>
    <p class="lead">This table ranks all 48 subthemes by growth, from 2022–2023 to 2025–2026. <span class="badge">Measured</span> Growth compares a subtheme's share of all records in the two periods. Each row also shows the share from industry and who leads.</p>
    <div class="controls">
      <input id="q" type="search" placeholder="Filter subthemes...">
      <select id="fp"><option value="">All 9 Pillars</option>{pillar_opts}</select>
      <select id="fm">
        <option value="">Every stage</option>
        {''.join(f'<option value="{esc(k)}">{esc(word(k))}</option>' for k in ("Breakout", "Scaling / Productionizing", "Mature", "Plateauing"))}
      </select>
      <select id="fl">
        <option value="">Any lead</option>
        {''.join(f'<option value="{esc(k)}">{esc(word(k))}</option>' for k in ("Industry-Led", "Co-Evolving", "Academia-Led"))}
      </select>
    </div>
    <div class="table-wrap">
      <table id="trend-table">
        <thead>
          <tr>
            <th>Subtheme</th><th class="num">Total</th>
            <th class="num">2022</th><th class="num">2023</th><th class="num">2024</th><th class="num">2025</th><th class="num">2026</th>
            <th>Share Curve</th><th class="num">Velocity</th><th class="num">Industry %</th><th>Maturity</th><th>Lead</th>
          </tr>
        </thead>
        <tbody>{''.join(rows)}</tbody>
      </table>
    </div>
    <script>
    (function(){{
      const q=document.getElementById('q'), fp=document.getElementById('fp'), fm=document.getElementById('fm'), fl=document.getElementById('fl');
      const rows=[...document.querySelectorAll('#trend-table tbody tr')];
      function apply(){{
        const t=q.value.toLowerCase();
        rows.forEach(r=>{{
          const ok = (!t || r.textContent.toLowerCase().includes(t))
            && (!fp.value || r.dataset.pillar===fp.value)
            && (!fm.value || r.dataset.maturity===fm.value)
            && (!fl.value || r.dataset.lead===fl.value);
          r.style.display = ok ? '' : 'none';
        }});
      }}
      [q,fp,fm,fl].forEach(el=>el.addEventListener('input',apply));
    }})();
    </script>
    """
    return page_shell("Multi-Year Trends", "trends", body)


def build_industry(trends: dict, records: list[dict]) -> str:
    lab_cards = []
    for lp in trends["lab_profiles"]:
        subs = ", ".join(f"{x['subtheme']} ({x['count']})" for x in lp["top_subthemes"][:3])
        dep_html = "".join(
            f'<div class="meta">• <strong>{esc(d["title"])}</strong> ({esc(d["venue"])} {d["year"]})</div>'
            for d in lp["deployed_systems"]
        )
        lab_cards.append(
            f"""
            <article class="card">
              <div style="display:flex;justify-content:space-between;align-items:center;">
                <span class="card-title">{esc(lp['org'])}</span>
                <span class="badge industry">{lp['total_records']} records · {lp['deployed_count']} deployed</span>
              </div>
              <div class="meta">Focus subthemes: {esc(subs)}</div>
              {dep_html}
            </article>
            """
        )

    deployed_recs = [r for r in records if r.get("evidence_depth") == "deployed_system"]
    deployed_recs.sort(key=lambda r: (-(r.get("year") or 0), r["title"]))
    dep_rows = []
    for r in deployed_recs:
        s = r.get("summary") or {}
        url = (r.get("upstream_refs") or {}).get("url") or ""
        t_html = f'<a href="{esc(url)}" target="_blank" rel="noopener">{esc(r["title"])}</a>' if url else esc(r["title"])
        dep_rows.append(
            f"""
            <tr>
              <td><strong>{t_html}</strong><div class="meta">{esc(', '.join(r.get('orgs') or []))} · {esc(r.get('venue'))} {r.get('year')}</div></td>
              <td><a href="pillars/{esc(r['primary_pillar'])}.html#{esc(r['primary_subtheme'])}">{esc(r['primary_subtheme'])}</a></td>
              <td>{esc(s.get('deployed_outcome', ''))}</td>
              <td>{esc(s.get('limits', ''))}</td>
            </tr>
            """
        )

    body = f"""
    <h1>Where industry labs <em>lead or share the lead</em></h1>
    <p class="lead">This page shows where company research labs and production teams lead academia, or work alongside it. It lists the results they report from systems in use, and the limits those systems hit.</p>
    <h2>Industrial Lab Profiles</h2>
    <div class="grid-3">{''.join(lab_cards)}</div>
    <h2>Curated Deployed Production Systems ({len(deployed_recs)})</h2>
    <div class="table-wrap">
      <table>
        <thead><tr><th>System / Paper</th><th>Subtheme</th><th>Reported Production Outcome</th><th>Stated Limits</th></tr></thead>
        <tbody>{''.join(dep_rows)}</tbody>
      </table>
    </div>
    """
    return page_shell("Industry & Industrial Labs", "industry", body)


def render_mml_box(pkt: dict) -> str:
    wl = pkt["why_ladder"]
    l1 = pkt["mml"]["layer_1"]
    l2 = pkt["mml"]["layer_2"]
    l3 = pkt["mml"]["layer_3"]
    ew = ", ".join(f"<code>{esc(w)}</code>" for w in l1["everyday_words"])
    terms_html = "".join(
        f"<li><strong>{esc(t['term'])}</strong> (<em>{esc(t['plain_anchor'])}</em>)<br>{esc(t['definition'])}</li>"
        for t in l3["precise_terms"]
    )
    return f"""
    <div style="background:var(--surface-alt);border:1px solid var(--line);border-radius:8px;padding:0.9rem 1rem;margin:0.8rem 0;">
      <div class="badge-row" style="margin-bottom:0.45rem;">
        <span class="badge scaling">Limit: {esc(LIMIT_PLAIN.get(wl['fundamental_limit'], wl['fundamental_limit']))}</span>
        <span class="badge plateau">{esc(pkt['review_status'])}</span>
      </div>
      <div class="meta" style="margin-bottom:0.35rem;">Everyday words used: {ew}</div>
      <div><strong>{esc(l1['question_and_purpose'])}</strong></div>
      <div style="margin-top:0.3rem;">{esc(l1['layer_1_plain_answer'])}</div>
      <div class="meta" style="margin-top:0.35rem;"><strong>When the answer changes:</strong> {esc(l1['answer_changing_condition'])}</div>
      <details style="margin-top:0.65rem;">
        <summary style="cursor:pointer;font-weight:600;font-size:var(--t-label);color:var(--ink);">Show the five steps, the check question and the technical terms</summary>
        <div style="margin-top:0.65rem;font-size:var(--t-label);">
          <p><strong>1. What changed</strong><br>{esc(wl['what_changed'])}</p>
          <p><strong>2. Why it helps</strong><br>{esc(wl['why_it_helps'])}</p>
          <p><strong>3. Why that matters ({esc(LIMIT_PLAIN.get(wl['fundamental_limit'], wl['fundamental_limit']))})</strong><br>{esc(wl['why_that_matters'])}</p>
          <p><strong>4. Where you see it</strong><br>{esc(wl['simple_picture'])}</p>
          <p><strong>5. Test that would prove this wrong</strong><br>{esc(wl['disproof_test'])}</p>
          <p><strong>Where you see it</strong><br>{esc(l2['familiar_situation'])}</p>
          <p><strong>What this example does not show</strong><br>{esc(l2['what_analogy_does_not_preserve'])}</p>
          <p><strong>Check question</strong><br>{esc(l2['transfer']['puzzle'])}</p>
          <ul style="margin:0.4rem 0 0.6rem 1.2rem;">{terms_html}</ul>
          <div class="meta">Provenance: <code>{esc(pkt['provenance']['source'])}</code> · SHA-256 <code>{esc(pkt['provenance']['sha256'][:12])}</code> · <code>claims_allowed: false</code></div>
        </div>
      </details>
    </div>
    """


def build_mml_index(
    trends: dict,
    packets: dict[str, dict],
    system_packets: list[dict],
    paper_packets: list[dict],
    guide_href: dict[str, str],
) -> str:
    limit_names = [
        ("information", "Missing information"),
        ("waiting_or_movement", "Waiting or movement"),
        ("feedback_or_delay", "Feedback or delay"),
        ("sample_support", "Too few examples"),
        ("boundary_constraint", "A fixed constraint"),
        ("incentive_or_proxy_gap", "A gap between the measure and the goal"),
    ]
    limit_opts = "".join(f'<option value="{k}">{v}</option>' for k, v in limit_names)
    pillar_opts = "".join(f'<option value="{esc(p["id"])}">{esc(p["name"])}</option>' for p in trends["pillars"])

    def expandable_details(pkt: dict) -> str:
        href = guide_href.get(pkt["id"])
        if not href:
            return ""
        return f'<a class="guide-more" href="{esc(href)}">Read the full guide<span class="sr-only">: {esc(pkt.get("title") or pkt["id"])}</span></a>'

    cards = []
    for p in trends["pillars"]:
        for s in p["subthemes"]:
            pkt = packets.get(s["id"])
            if not pkt:
                continue
            wl = pkt["why_ladder"]
            l1 = pkt["mml"]["layer_1"]
            cards.append(
                f"""
                <article class="card mml-card" data-kind="conference_topic" data-limit="{esc(wl['fundamental_limit'])}" data-pillar="{esc(p['id'])}">
                  <div class="badge-row">
                    <span class="badge">Subtheme</span>
                    <span class="badge scaling">Limit: {esc(LIMIT_PLAIN.get(wl['fundamental_limit'], wl['fundamental_limit']))}</span>
                    <span class="{badge_cls(s['maturity'])}">{esc(word(s['maturity']))}</span>
                    <span class="{badge_cls(s['lead_signal'])}">{esc(word(s['lead_signal']))}</span>
                  </div>
                  <a class="card-title" href="pillars/{esc(p['id'])}.html#{esc(s['id'])}">{esc(s['name'])}</a>
                  <div class="meta"><strong>{esc(l1['question_and_purpose'])}</strong></div>
                  <div style="font-size:var(--t-label);">{esc(l1['layer_1_plain_answer'])}</div>
                  {expandable_details(pkt)}
                </article>
                """
            )

    for pkt in system_packets:
        wl = pkt["why_ladder"]
        l1 = pkt["mml"]["layer_1"]
        cards.append(
            f"""
            <article class="card mml-card" data-record="deployed_system" data-kind="deployed_system" data-limit="{esc(wl['fundamental_limit'])}" data-pillar="">
              <div class="badge-row">
                <span class="badge industry">Deployed Industrial System</span>
                <span class="badge scaling">Limit: {esc(LIMIT_PLAIN.get(wl['fundamental_limit'], wl['fundamental_limit']))}</span>
                <span class="badge plateau">{esc(pkt['review_status'])}</span>
              </div>
              <p class="hs-record">System summary, as recorded</p>
              <a class="card-title" href="industry.html">{esc(pkt['title'])}</a>
              <div class="meta"><strong>{esc(l1['question_and_purpose'])}</strong></div>
              <div style="font-size:var(--t-label);">{esc(l1['layer_1_plain_answer'])}</div>
              {expandable_details(pkt)}
            </article>
            """
        )

    for pkt in paper_packets:
        wl = pkt["why_ladder"]
        l1 = pkt["mml"]["layer_1"]
        cards.append(
            f"""
            <article class="card mml-card" data-record="research_paper" data-kind="research_paper" data-limit="{esc(wl['fundamental_limit'])}" data-pillar="">
              <div class="badge-row">
                <span class="badge breakout">Full-Paper Review</span>
                <span class="badge scaling">Limit: {esc(LIMIT_PLAIN.get(wl['fundamental_limit'], wl['fundamental_limit']))}</span>
                <span class="badge plateau">{esc(pkt['review_status'])}</span>
              </div>
              <p class="hs-record">Paper summary, as recorded</p>
              <div class="card-title">{esc(pkt['title'])}</div>
              <div class="meta"><strong>{esc(l1['question_and_purpose'])}</strong></div>
              <div style="font-size:var(--t-label);">{esc(l1['layer_1_plain_answer'])}</div>
              {expandable_details(pkt)}
            </article>
            """
        )

    total_mml = len(cards)
    n_sub = total_mml - len(system_packets) - len(paper_packets)
    groups_html = "".join(
        f'<details class="hk-fold guide-group"><summary><span>{label} ({len(chunk)})</span></summary>'
        f'<div class="hk-fold__body"><div class="grid-2">{"".join(chunk)}</div></div></details>'
        for label, chunk in (
            ("Subthemes from the conference papers", cards[:n_sub]),
            ("Systems that companies run", cards[n_sub:n_sub + len(system_packets)]),
            ("Research papers read in full", cards[n_sub + len(system_packets):]),
        )
    )
    all_pkts = list(packets.values()) + system_packets + paper_packets
    per_limit = {k: sum(1 for x in all_pkts if x["why_ladder"]["fundamental_limit"] == k) for k, _ in limit_names}
    limit_rows = sorted(((v, per_limit[k]) for k, v in limit_names), key=lambda r: -r[1])
    limit_chart = H.chart_figure(
        "Guides that end at each limit",
        H.bar_chart([(n, c, str(c)) for n, c in limit_rows], max(c for _, c in limit_rows),
                    "Guides that end at each fundamental limit, largest first"),
        "Measured", 2, "Guides per fundamental limit, to scale",
        f"Counted from the fundamental_limit field of the {len(all_pkts)} packets this page is built from.",
    )
    body = f"""
    <p class="hk-kicker"><span>Guides</span><span>{total_mml} drafts</span></p>
    <h1>{total_mml} guides that explain each topic <em>in plain words first</em></h1>
    <div class="opening">
      <p class="lead">Each guide explains one topic, one company system or one research paper. There are 48 subthemes, {len(system_packets)} systems that companies run in production, and {len(paper_packets)} papers the repo reviewed in full. Each guide starts with an everyday question and a plain answer. It then explains, in five steps, the basic limit underneath.</p>
      <p class="lead">The guides are for anyone new to the field. They are drafts: no person has checked their meaning yet, so none of them is a claim. In the files this shows as <code>draft_awaiting_meaning_review</code> and <code>claims_allowed: false</code>.</p>
    </div>
    <details class="hk-fold"><summary><span>What the five steps and the six limits are</span></summary><div class="hk-fold__body">
      <p>Each guide has five steps. They are what changed, why it helps, and why that matters. Then comes where you see it in real life. Last is a test that would prove the explanation wrong.</p>
      <p>The third step names one of six basic limits. A limit is a reason a system cannot simply do better. There are six limits. They are missing information, waiting or movement, feedback or delay, too few examples, a fixed constraint, and a gap between the measure and the goal.</p>
    </div></details>
    <div class="fig-row">{H.ladder_drawing()}{limit_chart}</div>
    <div class="controls">
      <input id="q" type="search" aria-label="Search the guides" placeholder="Search titles, answers, examples and limits">
      <select id="fk" aria-label="Kind of guide">
        <option value="">All {total_mml} guides</option>
        <option value="conference_topic">48 subthemes</option>
        <option value="deployed_system">{len(system_packets)} systems that companies run</option>
        <option value="research_paper">{len(paper_packets)} papers read in full</option>
      </select>
      <select id="fl" aria-label="Limit"><option value="">All 6 limits</option>{limit_opts}</select>
      <select id="fp" aria-label="Pillar"><option value="">All 9 pillars (subthemes only)</option>{pillar_opts}</select>
    </div>
    <div id="mml-count" class="meta" style="margin-bottom:0.8rem;">Showing {total_mml} of {total_mml} guides. Open a group, or search, to see them.</div>
    <div id="mml-grid">{groups_html}</div>
    <nav class="next-step" aria-label="Where to go next">
      <a class="hk-btn" href="studio.html">Practise with the check questions</a>
      <a class="hk-btn hk-btn--line" href="library/index.html#briefs">Read the full briefs in the library</a>
      <a class="hk-btn hk-btn--line" href="labs.html">Try the six experiments</a>
    </nav>
    <script>
    (function(){{
      const q=document.getElementById('q'), fk=document.getElementById('fk'), fl=document.getElementById('fl'), fp=document.getElementById('fp'), cnt=document.getElementById('mml-count');
      const cards=[...document.querySelectorAll('.mml-card')];
      function apply(){{
        const t=q.value.toLowerCase();
        let shown=0;
        cards.forEach(c=>{{
          const ok = (!t || c.textContent.toLowerCase().includes(t))
            && (!fk.value || c.dataset.kind===fk.value)
            && (!fl.value || c.dataset.limit===fl.value)
            && (!fp.value || c.dataset.pillar===fp.value);
          c.style.display = ok ? '' : 'none';
          if(ok) shown++;
        }});
        cnt.textContent = `Showing ${{shown}} of ${{cards.length}} guides`;
        const active = t || fk.value || fl.value || fp.value;
        document.querySelectorAll('.guide-group').forEach(g=>{{
          const n=[...g.querySelectorAll('.mml-card')].filter(c=>c.style.display!=='none').length;
          g.style.display = n ? '' : 'none';
          if(active) g.open = true;
        }});
      }}
      [q,fk,fl,fp].forEach(el=>el.addEventListener('input',apply));
    }})();
    </script>
    """
    return page_shell(f"First Principles ({total_mml} MML)", "mml", body)


# One house-kit icon per pillar (publish/kit/glyphs/icons). It marks the pillar and carries no numbers.
PILLAR_ICONS = {
    "data-graphs-representations": "nodes",
    "retrieval-search-ranking": "lines",
    "recommender-systems-personalization": "badge",
    "foundation-models-agents-reasoning": "chip",
    "time-series-spatiotemporal-anomaly": "pulse",
    "causal-auctions-ads-marketplaces": "question",
    "evaluation-experimentation-offline-online": "check",
    "trust-safety-privacy-fairness": "shield",
    "systems-scaling-production-infra": "database",
}


def build_pillar_page(pillar: dict, packets: dict[str, dict]) -> str:
    sub_rows = []
    sub_blocks = []
    for s in pillar["subthemes"]:
        sub_rows.append(
            f"""
            <tr>
              <td><a href="#{esc(s['id'])}"><strong>{esc(s['name'])}</strong></a></td>
              <td class="num">{s['total']:,}</td>
              <td class="num">{s['early_share_pct']}% → {s['late_share_pct']}%</td>
              <td class="num">{s['velocity']}x</td>
              <td>{sparkline_svg(s['year_shares_pct'], color=pillar['color'])}</td>
              <td class="num">{s['industry_share_pct']}%</td>
              <td><span class="{badge_cls(s['maturity'])}">{esc(word(s['maturity']))}</span></td>
              <td><span class="{badge_cls(s['lead_signal'])}">{esc(word(s['lead_signal']))}</span></td>
            </tr>
            """
        )

        ind_items = []
        for ex in s.get("deployed_and_industry") or []:
            orgs = f" · {', '.join(ex['orgs'])}" if ex["orgs"] else ""
            out_txt = f"<div class='meta'><strong>Outcome:</strong> {esc(ex['deployed_outcome'][:260])}</div>" if ex["deployed_outcome"] else ""
            lim_txt = f"<div class='meta'><strong>Limits:</strong> {esc(ex['limits'][:220])}</div>" if ex["limits"] else ""
            ind_items.append(
                f"""
                <div class="ex-item ind">
                  <div><strong>{esc(ex['title'])}</strong></div>
                  <div class="meta">{esc(ex['venue'])} {ex['year']}{esc(orgs)} · <code>{esc(ex['evidence_depth'])}</code></div>
                  {out_txt}{lim_txt}
                </div>
                """
            )

        acad_items = []
        for ex in s.get("academic_frontier") or []:
            app_txt = f"<div class='meta'><strong>Approach:</strong> {esc(ex['approach'][:240])}</div>" if ex["approach"] else ""
            acad_items.append(
                f"""
                <div class="ex-item acad">
                  <div><strong>{esc(ex['title'])}</strong></div>
                  <div class="meta">{esc(ex['venue'])} {ex['year']} · <code>{esc(ex['evidence_depth'])}</code></div>
                  {app_txt}
                </div>
                """
            )

        mml_html = render_mml_box(packets[s["id"]]) if s["id"] in packets else ""

        sub_blocks.append(
            f"""
            <section class="sub-section" id="{esc(s['id'])}">
              <div style="display:flex;justify-content:space-between;align-items:flex-start;flex-wrap:wrap;gap:0.6rem;">
                <div>
                  <h3 style="margin:0;">{esc(s['name'])}</h3>
                  <p class="meta" style="margin:0.3rem 0 0;">{esc(s['definition'])}</p>
                </div>
                {sparkline_svg(s['year_shares_pct'], color=pillar['color'])}
              </div>
              <div class="badge-row" style="margin:0.75rem 0;">
                <span class="badge">{s['total']:,} records</span>
                <span class="{badge_cls(s['maturity'])}">{esc(word(s['maturity']))} · growth {s['velocity']}x</span>
                <span class="{badge_cls(s['lead_signal'])}">{esc(word(s['lead_signal']))} · {s['industry_share_pct']}% from industry</span>
              </div>
              {mml_html}
              <div class="grid-2">
                <div>
                  <div class="meta" style="font-weight:700;margin-bottom:0.4rem;">Industrial Lab &amp; Production Evidence</div>
                  {''.join(ind_items) or '<div class="meta">No industry-tagged exemplars yet in this subtheme.</div>'}
                </div>
                <div>
                  <div class="meta" style="font-weight:700;margin-bottom:0.4rem;">Academic Frontier Exemplars</div>
                  {''.join(acad_items) or '<div class="meta">No academic exemplars yet.</div>'}
                </div>
              </div>
            </section>
            """
        )

    subs = pillar["subthemes"]
    focus = max(range(len(subs)), key=lambda i: subs[i]["total"])
    top = max(s["total"] for s in subs)
    sub_chart = H.chart_figure(
        "Records in each subtheme",
        H.bar_chart([(s["name"], s["total"], f"{s['total']:,}") for s in subs], top, "Records in each subtheme"),
        "Measured", 2, "Records per subtheme, to scale",
        "Counted from data/trends.json: each record sits in one subtheme, as the repo's own classifier placed it.",
    )
    body = f"""
    <div class="meta"><a href="../index.html">← All 9 Pillars</a></div>
    <p class="hk-kicker pillar-kicker">{H.icon(PILLAR_ICONS[pillar['id']])}<span>Pillar</span></p>
    <h1 style="margin-top:0.4rem;">{esc(pillar['name'])}</h1>
    <p class="lead">{esc(pillar['description'])}</p>
    <div class="badge-row" style="margin-bottom:1.2rem;">
      <span class="badge">{pillar['total']:,} total records</span>
      <span class="{badge_cls(pillar['maturity'])}">{esc(word(pillar['maturity']))} · growth {pillar['velocity']}x</span>
      <span class="{badge_cls(pillar['lead_signal'])}">{esc(word(pillar['lead_signal']))} · {pillar['industry_share_pct']}% from industry</span>
    </div>
    <div class="fig-row">{H.pillar_drawing(len(subs), focus)}{sub_chart}</div>
    <h2>Subthemes ({len(pillar['subthemes'])})</h2>
    <div class="table-wrap">
      <table>
        <thead><tr><th>Subtheme</th><th class="num">Records</th><th class="num">Share Shift</th><th class="num">Velocity</th><th>5-Yr Curve</th><th class="num">Industry %</th><th>Maturity</th><th>Lead</th></tr></thead>
        <tbody>{''.join(sub_rows)}</tbody>
      </table>
    </div>
    <h2>Academia vs. Industrial Lab Dossiers &amp; First-Principles MML</h2>
    {''.join(sub_blocks)}
    """
    return page_shell(pillar["name"], "index", body, depth=1)


def build_explorer(trends: dict) -> str:
    pillar_opts = "".join(f'<option value="{esc(p["id"])}">{esc(p["name"])}</option>' for p in trends["pillars"])
    venue_opts = "".join(f'<option value="{esc(v)}">{esc(v)} ({c:,})</option>' for v, c in list(trends["venue_totals"].items())[:20])
    body = f"""
    <h1>Search every record</h1>
    <p class="lead">Search and filter all <strong>{trends['total_records']:,}</strong> records, with repeats removed. <span class="badge">Measured</span> They come from academic papers, industry tracks, company labs and systems in production.</p>
    <div class="controls">
      <input id="q" type="search" placeholder="Search title, org, subtheme...">
      <select id="fp"><option value="">All Pillars</option>{pillar_opts}</select>
      <select id="fv"><option value="">All Venues</option>{venue_opts}</select>
      <select id="fy"><option value="">All Years</option><option>2026</option><option>2025</option><option>2024</option><option>2023</option><option>2022</option></select>
      <select id="fs">
        <option value="">All Source Types</option>
        <option value="academia">Academia</option>
        <option value="industry_track">Industry Track</option>
        <option value="industrial_lab">Industrial Lab</option>
        <option value="engineering_blog">Engineering Blog</option>
      </select>
      <select id="fd">
        <option value="">All Evidence Depths</option>
        <option value="deployed_system">Deployed System</option>
        <option value="full_paper_review">Full Paper Review</option>
        <option value="deep_essay">Deep Essay</option>
        <option value="abstract">Abstract</option>
        <option value="title">Title Only</option>
      </select>
    </div>
    <div id="status" class="meta" style="margin-bottom:0.8rem;">Loading unified corpus...</div>
    <div class="table-wrap">
      <table>
        <thead><tr><th>Title</th><th>Year</th><th>Venue</th><th>Source</th><th>Depth</th><th>Subtheme</th></tr></thead>
        <tbody id="rows"></tbody>
      </table>
    </div>
    <script>
    (async function(){{
      const data = await (await fetch('explorer-data.json')).json();
      const q=document.getElementById('q'), fp=document.getElementById('fp'), fv=document.getElementById('fv'),
            fy=document.getElementById('fy'), fs=document.getElementById('fs'), fd=document.getElementById('fd'),
            tbody=document.getElementById('rows'), status=document.getElementById('status');
      function esc(s){{ return (s||'').replace(/[&<>"]/g, c=>({{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}}[c])); }}
      function render(){{
        const t = q.value.trim().toLowerCase();
        const filtered = data.filter(r =>
          (!fp.value || r.p===fp.value) &&
          (!fv.value || r.v===fv.value) &&
          (!fy.value || String(r.y)===fy.value) &&
          (!fs.value || r.st===fs.value) &&
          (!fd.value || r.d===fd.value) &&
          (!t || r.t.toLowerCase().includes(t) || r.s.includes(t) || (r.o||'').toLowerCase().includes(t))
        );
        status.textContent = `Showing ${{Math.min(200, filtered.length).toLocaleString()}} of ${{filtered.length.toLocaleString()}} matching records (total corpus: ${{data.length.toLocaleString()}})`;
        tbody.innerHTML = filtered.slice(0, 200).map(r => `
          <tr>
            <td><strong>${{esc(r.t)}}</strong>${{r.o ? `<div class="meta">${{esc(r.o)}}</div>` : ''}}</td>
            <td>${{r.y || ''}}</td>
            <td>${{esc(r.v)}}</td>
            <td><span class="badge">${{esc(r.st)}}</span></td>
            <td><code>${{esc(r.d)}}</code></td>
            <td><a href="pillars/${{esc(r.p)}}.html#${{esc(r.s)}}">${{esc(r.s)}}</a></td>
          </tr>
        `).join('');
      }}
      [q,fp,fv,fy,fs,fd].forEach(el=>el.addEventListener('input', render));
      render();
    }})();
    </script>
    """
    return page_shell("Corpus Explorer", "explorer", body)


def build_methodology(trends: dict, coverage: dict, ont: dict) -> str:
    notes_html = "".join(f"<li>{esc(n)}</li>" for n in coverage.get("notes", []))
    venue_rows = "".join(
        f"<tr><td>{esc(v)}</td><td class='num'>{c:,}</td></tr>" for v, c in trends["venue_totals"].items()
    )
    body = f"""
    <h1>How the atlas was made, <em>and what it cannot show</em></h1>
    <p class="lead">The atlas keeps these kinds of evidence apart: early finds, abstracts only, long essays, full paper reviews and systems in production. A rise in the number of papers on a topic is not proof that it works in production.</p>
    <h2>Data Sources &amp; Deduplication</h2>
    <ul>
      <li><strong>Upstream Repository 1 (<code>recsys-kdd-research</code>):</strong> 4,396 canonical catalog records (185 reviews including 20 full-paper reviews) + 1,352 six-conference expansion records (UMAP, ECML-PKDD, ECIR, CHI, SDM, FAccT).</li>
      <li><strong>Upstream Repository 2 (<code>data-mining-conferences-2026</code>):</strong> 1,938 papers across WWW, WSDM, SIGIR, and KDD (including 1,537 deep 10-field essays).</li>
      <li><strong>2022–2025 Multi-Year Baselines:</strong> {coverage.get('deduplicated_baseline_records', 0):,} arXiv-indexed records across RecSys, KDD, WWW, WSDM, SIGIR, CIKM, and ICDM.</li>
      <li><strong>Industrial Lab &amp; Production Registry:</strong> Curated deployed systems across 15+ labs plus org-tagged arXiv system papers (2023–2026).</li>
      <li><strong>Ontology Coverage:</strong> {ont['total_records']:,} deduplicated records classified across all {ont['subthemes_populated']}/{ont['total_defined_subthemes']} subthemes ({ont['unclassified_pct']}% unclassified).</li>
    </ul>
    <h2>Known Scope &amp; Rate-Limit Boundaries</h2>
    <ul>{notes_html}</ul>
    <h2>Venue Breakdown</h2>
    <div class="table-wrap">
      <table>
        <thead><tr><th>Venue</th><th class="num">Deduplicated Records</th></tr></thead>
        <tbody>{venue_rows}</tbody>
      </table>
    </div>
    """
    return page_shell("Methodology & Coverage", "methodology", body)


def main() -> None:
    trends = json.loads(TRENDS_PATH.read_text(encoding="utf-8"))
    dossiers = json.loads(DOSSIERS_PATH.read_text(encoding="utf-8"))
    coverage = json.loads(COVERAGE_PATH.read_text(encoding="utf-8")) if COVERAGE_PATH.exists() else {}
    ont = json.loads(ONT_AUDIT_PATH.read_text(encoding="utf-8"))
    records = [json.loads(line) for line in CORPUS_PATH.read_text(encoding="utf-8").splitlines() if line.strip()]

    packets: dict[str, dict] = {}
    system_packets: list[dict] = []
    paper_packets: list[dict] = []
    guide_href: dict[str, str] = {}
    if PACKETS_DIR.exists():
        for pf in sorted(PACKETS_DIR.glob("*.json")):
            packets[pf.stem] = json.loads(pf.read_text(encoding="utf-8"))
            guide_href[packets[pf.stem]["id"]] = f"library/briefs/{pf.stem}.html"
        if (PACKETS_DIR / "systems").exists():
            for pf in sorted((PACKETS_DIR / "systems").glob("*.json")):
                system_packets.append(json.loads(pf.read_text(encoding="utf-8")))
                guide_href[system_packets[-1]["id"]] = f"library/systems/{pf.stem}.html"
        if (PACKETS_DIR / "papers").exists():
            for pf in sorted((PACKETS_DIR / "papers").glob("*.json")):
                paper_packets.append(json.loads(pf.read_text(encoding="utf-8")))
                guide_href[paper_packets[-1]["id"]] = f"library/papers/{pf.stem}.html"

    radar = json.loads(RADAR_PATH.read_text(encoding="utf-8")) if RADAR_PATH.exists() else {}
    proofs = json.loads(PROOFS_PATH.read_text(encoding="utf-8")) if PROOFS_PATH.exists() else {}
    cross_field = json.loads(CROSS_FIELD_PATH.read_text(encoding="utf-8")) if CROSS_FIELD_PATH.exists() else {}

    PUBLISH_DIR.mkdir(parents=True, exist_ok=True)
    (PUBLISH_DIR / "pillars").mkdir(parents=True, exist_ok=True)
    (PUBLISH_DIR / ".nojekyll").write_text("", encoding="utf-8")
    (PUBLISH_DIR / "styles.css").write_text(CSS, encoding="utf-8")
    H.copy_kit(PUBLISH_DIR)
    if (PUBLISH_DIR / "library").exists():
        shutil.rmtree(PUBLISH_DIR / "library")
    md_docs = MD.build_all(page_shell, PUBLISH_DIR, H.library_drawing())

    (PUBLISH_DIR / "index.html").write_text(build_index(trends, ont), encoding="utf-8")
    (PUBLISH_DIR / "trends.html").write_text(build_trends(trends), encoding="utf-8")
    (PUBLISH_DIR / "mml.html").write_text(build_mml_index(trends, packets, system_packets, paper_packets, guide_href), encoding="utf-8")
    (PUBLISH_DIR / "labs.html").write_text(WP.build_labs_page(page_shell, esc, proofs), encoding="utf-8")
    (PUBLISH_DIR / "compare.html").write_text(EP.build_compare_page(page_shell, esc), encoding="utf-8")
    (PUBLISH_DIR / "tracks.html").write_text(EP.build_tracks_page(page_shell, esc), encoding="utf-8")
    (PUBLISH_DIR / "studio.html").write_text(WP.build_studio_page(page_shell, esc), encoding="utf-8")
    (PUBLISH_DIR / "advisor.html").write_text(WP.build_advisor_page(page_shell, esc), encoding="utf-8")
    (PUBLISH_DIR / "radar.html").write_text(WP.build_radar_page(page_shell, esc, radar), encoding="utf-8")
    (PUBLISH_DIR / "hub.html").write_text(EP.build_hub_page(page_shell, esc, cross_field), encoding="utf-8")
    (PUBLISH_DIR / "industry.html").write_text(build_industry(trends, records), encoding="utf-8")
    (PUBLISH_DIR / "explorer.html").write_text(build_explorer(trends), encoding="utf-8")
    (PUBLISH_DIR / "methodology.html").write_text(build_methodology(trends, coverage, ont), encoding="utf-8")

    all_mml_bundle = list(packets.values()) + system_packets + paper_packets
    (PUBLISH_DIR / "mml-packets.json").write_text(
        json.dumps(all_mml_bundle, separators=(",", ":"), ensure_ascii=False), encoding="utf-8"
    )

    for p in dossiers["pillars"]:
        (PUBLISH_DIR / "pillars" / f"{p['id']}.html").write_text(build_pillar_page(p, packets), encoding="utf-8")

    # Compact client-side index for explorer.html
    compact = [
        {
            "t": r["title"],
            "y": r.get("year"),
            "v": r.get("venue"),
            "st": r.get("source_type"),
            "d": r.get("evidence_depth"),
            "p": r.get("primary_pillar"),
            "s": r.get("primary_subtheme"),
            "o": ", ".join(r.get("orgs") or []),
        }
        for r in records
    ]
    (PUBLISH_DIR / "explorer-data.json").write_text(json.dumps(compact, separators=(",", ":"), ensure_ascii=False), encoding="utf-8")

    # Root forwarding page for legacy / root-based GitHub Pages
    (ROOT / "index.html").write_text(
        '<!doctype html><meta charset="utf-8"><title>RecSys, KDD & Data Mining Atlas</title>'
        '<meta http-equiv="refresh" content="0; url=publish/index.html">'
        '<link rel="canonical" href="publish/index.html">'
        '<p>Redirecting to <a href="publish/index.html">publish/index.html</a></p>\n',
        encoding="utf-8",
    )

    html_files = list(PUBLISH_DIR.rglob("*.html"))
    print(json.dumps({"published_html_pages": len(html_files), "explorer_records": len(compact)}, indent=2))


if __name__ == "__main__":
    main()
