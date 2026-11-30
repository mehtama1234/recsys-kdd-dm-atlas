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

CSS = """\
:root {
  --bg: #faf9f6;
  --surface: #ffffff;
  --surface-alt: #f3f1ec;
  --ink: #18181b;
  --muted: #52525b;
  --line: #e4e2dc;
  --accent: #1d4ed8;
  --accent-soft: #eff6ff;
  --ok: #15803d;
  --ok-bg: #f0fdf4;
  --warn: #b45309;
  --warn-bg: #fffbeb;
  --ind: #7c3aed;
  --ind-bg: #f5f3ff;
  --radius: 10px;
}
* { box-sizing: border-box; }
body {
  margin: 0;
  font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Inter, sans-serif;
  background: var(--bg);
  color: var(--ink);
  line-height: 1.55;
}
header.topbar {
  background: var(--surface);
  border-bottom: 1px solid var(--line);
  position: sticky;
  top: 0;
  z-index: 20;
}
.topbar-inner {
  max-width: 1180px;
  margin: 0 auto;
  padding: 0.85rem 1.25rem;
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  justify-content: space-between;
  gap: 1rem;
}
.brand {
  font-family: Georgia, "Times New Roman", serif;
  font-weight: 700;
  font-size: 1.15rem;
  color: var(--ink);
  text-decoration: none;
  letter-spacing: -0.01em;
}
nav.main-nav {
  display: flex;
  flex-wrap: wrap;
  gap: 0.35rem;
}
nav.main-nav a {
  text-decoration: none;
  color: var(--muted);
  font-size: 0.9rem;
  font-weight: 500;
  padding: 0.35rem 0.7rem;
  border-radius: 6px;
}
nav.main-nav a:hover, nav.main-nav a.active {
  background: var(--surface-alt);
  color: var(--ink);
}
main {
  max-width: 1180px;
  margin: 0 auto;
  padding: 2rem 1.25rem 4rem;
}
h1, h2, h3 {
  font-family: Georgia, "Times New Roman", serif;
  letter-spacing: -0.015em;
  line-height: 1.25;
}
h1 { font-size: 2rem; margin: 0 0 0.6rem; }
h2 { font-size: 1.4rem; margin: 2.2rem 0 0.9rem; border-bottom: 1px solid var(--line); padding-bottom: 0.4rem; }
h3 { font-size: 1.1rem; margin: 1.2rem 0 0.45rem; }
.lead { color: var(--muted); font-size: 1.05rem; max-width: 78ch; margin: 0 0 1.6rem; }
.kpi-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(170px, 1fr));
  gap: 0.9rem;
  margin: 1.2rem 0 2rem;
}
.kpi {
  background: var(--surface);
  border: 1px solid var(--line);
  border-radius: var(--radius);
  padding: 1rem 1.1rem;
}
.kpi-val { font-size: 1.65rem; font-weight: 700; line-height: 1.15; }
.kpi-lbl { font-size: 0.82rem; color: var(--muted); margin-top: 0.25rem; }
.grid-3 {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(330px, 1fr));
  gap: 1rem;
}
.grid-2 {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(460px, 1fr));
  gap: 1rem;
}
.card {
  background: var(--surface);
  border: 1px solid var(--line);
  border-radius: var(--radius);
  padding: 1.15rem 1.25rem;
  display: flex;
  flex-direction: column;
  gap: 0.55rem;
}
.card-title { font-weight: 700; font-size: 1.05rem; color: var(--ink); text-decoration: none; }
.card-title:hover { color: var(--accent); }
.meta { font-size: 0.84rem; color: var(--muted); }
.badge-row { display: flex; flex-wrap: wrap; gap: 0.4rem; align-items: center; }
.badge {
  display: inline-block;
  font-size: 0.74rem;
  font-weight: 600;
  padding: 0.16rem 0.52rem;
  border-radius: 999px;
  border: 1px solid var(--line);
  background: var(--surface-alt);
  color: var(--ink);
}
.badge.breakout { background: var(--ok-bg); color: var(--ok); border-color: #bbf7d0; }
.badge.scaling { background: var(--accent-soft); color: var(--accent); border-color: #bfdbfe; }
.badge.industry { background: var(--ind-bg); color: var(--ind); border-color: #ddd6fe; }
.badge.plateau { background: var(--warn-bg); color: var(--warn); border-color: #fde68a; }
.bar-track {
  width: 100%;
  height: 7px;
  background: var(--surface-alt);
  border-radius: 999px;
  overflow: hidden;
}
.bar-fill { height: 100%; border-radius: 999px; }
table {
  width: 100%;
  border-collapse: collapse;
  background: var(--surface);
  border: 1px solid var(--line);
  border-radius: var(--radius);
  overflow: hidden;
  font-size: 0.9rem;
}
th, td {
  padding: 0.65rem 0.8rem;
  border-bottom: 1px solid var(--line);
  text-align: left;
  vertical-align: top;
}
th { background: var(--surface-alt); font-weight: 600; font-size: 0.82rem; color: var(--muted); }
td.num, th.num { text-align: right; font-variant-numeric: tabular-nums; }
.table-wrap { overflow-x: auto; }
.controls {
  display: flex;
  flex-wrap: wrap;
  gap: 0.6rem;
  margin: 1rem 0 1.2rem;
  background: var(--surface);
  border: 1px solid var(--line);
  padding: 0.9rem;
  border-radius: var(--radius);
}
.controls input, .controls select {
  padding: 0.45rem 0.65rem;
  border: 1px solid var(--line);
  border-radius: 6px;
  font-size: 0.88rem;
  background: var(--bg);
  color: var(--ink);
}
.controls input { flex: 1 1 240px; }
.sub-section {
  background: var(--surface);
  border: 1px solid var(--line);
  border-radius: var(--radius);
  padding: 1.25rem;
  margin-bottom: 1.2rem;
}
.ex-item {
  border-left: 3px solid var(--line);
  padding: 0.45rem 0 0.45rem 0.85rem;
  margin: 0.6rem 0;
}
.ex-item.ind { border-left-color: var(--ind); }
.ex-item.acad { border-left-color: var(--accent); }
footer {
  max-width: 1180px;
  margin: 2rem auto 0;
  padding: 1.25rem;
  border-top: 1px solid var(--line);
  font-size: 0.84rem;
  color: var(--muted);
}
@media (max-width: 640px) {
  .grid-2, .grid-3 { grid-template-columns: 1fr; }
}
"""


def esc(s: object) -> str:
    return html.escape("" if s is None else str(s), quote=True)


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


def sparkline_svg(year_shares: dict[str, float], color: str = "#1d4ed8", w: int = 110, h: int = 28) -> str:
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
        f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" aria-label="2022-2026 share trend" role="img">'
        f'<polyline fill="none" stroke="{esc(color)}" stroke-width="2" points="{" ".join(pts)}"/>'
        f'<circle cx="{last_x}" cy="{last_y}" r="2.6" fill="{esc(color)}"/>'
        f"</svg>"
    )


def page_shell(title: str, active: str, body: str, depth: int = 0) -> str:
    prefix = "../" * depth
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
    ]
    nav_html = "".join(
        f'<a href="{prefix}{href}" class="{"active" if key == active else ""}">{esc(label)}</a>'
        for href, label, key in nav_items
    )
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)} — RecSys, KDD &amp; Data Mining Atlas</title>
<link rel="stylesheet" href="{prefix}styles.css">
</head>
<body>
<header class="topbar">
  <div class="topbar-inner">
    <a class="brand" href="{prefix}index.html">RecSys · KDD · Data Mining Atlas</a>
    <nav class="main-nav">{nav_html}</nav>
  </div>
</header>
<main>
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
      <div class="kpi"><div class="kpi-val">{trends['total_records']:,}</div><div class="kpi-lbl">Deduplicated records (2022–2026)</div></div>
      <div class="kpi"><div class="kpi-val">9 / 48</div><div class="kpi-lbl">Canonical pillars &amp; subthemes</div></div>
      <div class="kpi"><div class="kpi-val">{ind_total:,}</div><div class="kpi-lbl">Industry track &amp; industrial-lab records</div></div>
      <div class="kpi"><div class="kpi-val">{deployed}</div><div class="kpi-lbl">Curated deployed production systems</div></div>
      <div class="kpi"><div class="kpi-val">{ont['unclassified_pct']}%</div><div class="kpi-lbl">Unclassified / Other bucket</div></div>
    </div>
    """

    pillar_cards = []
    for p in trends["pillars"]:
        spark = sparkline_svg(p["year_shares_pct"], color=p["color"])
        top_v = ", ".join(f"{v['venue']} ({v['count']})" for v in p["top_venues"][:3])
        pillar_cards.append(
            f"""
            <article class="card" style="border-top: 3px solid {esc(p['color'])};">
              <div style="display:flex;justify-content:space-between;align-items:flex-start;gap:0.6rem;">
                <a class="card-title" href="pillars/{esc(p['id'])}.html">{esc(p['name'])}</a>
                {spark}
              </div>
              <div class="meta">{esc(p['description'])}</div>
              <div class="badge-row">
                <span class="badge">{p['total']:,} records</span>
                <span class="{badge_cls(p['maturity'])}">{esc(p['maturity'])}</span>
                <span class="{badge_cls(p['lead_signal'])}">{esc(p['lead_signal'])}</span>
                <span class="badge">{p['industry_share_pct']}% industry</span>
              </div>
              <div class="bar-track" title="Industry share: {p['industry_share_pct']}%">
                <div class="bar-fill" style="width:{min(100, p['industry_share_pct'])}%;background:{esc(p['color'])};"></div>
              </div>
              <div class="meta">Top venues: {esc(top_v)} · {len(p['subthemes'])} subthemes</div>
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
              <td><span class="{badge_cls(s['lead_signal'])}">{esc(s['lead_signal'])}</span></td>
            </tr>
            """
        )

    body = f"""
    <h1>RecSys, KDD &amp; Data Mining Intelligence Atlas</h1>
    <p class="lead">One end-to-end map of recommendation systems, search, knowledge discovery, and data mining across <strong>academia</strong>, <strong>conference industry tracks</strong>, and <strong>industrial research labs</strong> (2022–2026).</p>
    {kpis}
    <h2>Nine Canonical Pillars</h2>
    <div class="grid-3">{''.join(pillar_cards)}</div>
    <h2>Fastest-Rising Subthemes (2022–23 vs. 2025–26 Share Velocity)</h2>
    <div class="table-wrap">
      <table>
        <thead>
          <tr><th>Subtheme</th><th class="num">Records</th><th class="num">Share Shift</th><th class="num">Velocity</th><th>5-Yr Curve</th><th class="num">Industry %</th><th>Lead</th></tr>
        </thead>
        <tbody>{''.join(breakout_rows)}</tbody>
      </table>
    </div>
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
              <td><span class="{badge_cls(s['maturity'])}">{esc(s['maturity'])}</span></td>
              <td><span class="{badge_cls(s['lead_signal'])}">{esc(s['lead_signal'])}</span></td>
            </tr>
            """
        )

    pillar_opts = "".join(f'<option value="{esc(p["id"])}">{esc(p["name"])}</option>' for p in trends["pillars"])
    body = f"""
    <h1>Multi-Year Trend Atlas (2022–2026)</h1>
    <p class="lead">All 48 canonical subthemes ranked by share velocity from 2022–2023 baselines to 2025–2026, paired with industry participation and lead signals.</p>
    <div class="controls">
      <input id="q" type="search" placeholder="Filter subthemes...">
      <select id="fp"><option value="">All 9 Pillars</option>{pillar_opts}</select>
      <select id="fm">
        <option value="">All Maturity Tiers</option>
        <option>Breakout</option><option>Scaling / Productionizing</option><option>Mature</option><option>Plateauing</option>
      </select>
      <select id="fl">
        <option value="">All Lead Signals</option>
        <option>Industry-Led</option><option>Co-Evolving</option><option>Academia-Led</option>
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
    <h1>Industry &amp; Industrial Lab Radar</h1>
    <p class="lead">Tracking where industrial research labs and production engineering teams lead or co-evolve with academia, with explicit deployed outcomes and operational limits.</p>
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
        f"<li><strong>{esc(t['term'])}</strong> (<em>{esc(t['plain_anchor'])}</em>): {esc(t['definition'])}</li>"
        for t in l3["precise_terms"]
    )
    return f"""
    <div style="background:var(--surface-alt);border:1px solid var(--line);border-radius:8px;padding:0.9rem 1rem;margin:0.8rem 0;">
      <div class="badge-row" style="margin-bottom:0.45rem;">
        <span class="badge scaling">Limit: {esc(wl['fundamental_limit'])}</span>
        <span class="badge">MML Layer 1 (Everyday Words: {ew})</span>
        <span class="badge plateau">{esc(pkt['review_status'])}</span>
      </div>
      <div><strong>{esc(l1['question_and_purpose'])}</strong></div>
      <div style="margin-top:0.3rem;">{esc(l1['layer_1_plain_answer'])}</div>
      <div class="meta" style="margin-top:0.35rem;"><strong>When it changes:</strong> {esc(l1['answer_changing_condition'])}</div>
      <details style="margin-top:0.65rem;">
        <summary style="cursor:pointer;font-weight:600;font-size:0.88rem;color:var(--accent);">Open 5-Rung Why-Ladder, Analogy, Transfer Puzzle &amp; Precise Terms</summary>
        <div style="margin-top:0.65rem;font-size:0.9rem;">
          <p><strong>1. What changed:</strong> {esc(wl['what_changed'])}</p>
          <p><strong>2. Why it helps:</strong> {esc(wl['why_it_helps'])}</p>
          <p><strong>3. Why that matters ({esc(wl['fundamental_limit'])}):</strong> {esc(wl['why_that_matters'])}</p>
          <p><strong>4. Simple picture:</strong> {esc(wl['simple_picture'])}</p>
          <p><strong>5. Disproof test:</strong> {esc(wl['disproof_test'])}</p>
          <p><strong>Familiar situation:</strong> {esc(l2['familiar_situation'])} <em>(Does not preserve: {esc(l2['what_analogy_does_not_preserve'])})</em></p>
          <p><strong>Transfer puzzle:</strong> {esc(l2['transfer']['puzzle'])}</p>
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
) -> str:
    limit_names = [
        ("information", "Information"),
        ("waiting_or_movement", "Waiting or Movement"),
        ("feedback_or_delay", "Feedback or Delay"),
        ("sample_support", "Sample Support"),
        ("boundary_constraint", "Boundary Constraint"),
        ("incentive_or_proxy_gap", "Incentive or Proxy Gap"),
    ]
    limit_opts = "".join(f'<option value="{k}">{v}</option>' for k, v in limit_names)
    pillar_opts = "".join(f'<option value="{esc(p["id"])}">{esc(p["name"])}</option>' for p in trends["pillars"])

    def expandable_details(pkt: dict) -> str:
        wl = pkt["why_ladder"]
        l2 = pkt["mml"]["layer_2"]
        l3 = pkt["mml"]["layer_3"]
        terms_html = "".join(
            f"<li><strong>{esc(t['term'])}</strong> (<em>{esc(t['plain_anchor'])}</em>): {esc(t['definition'])}</li>"
            for t in l3["precise_terms"]
        )
        return f"""
        <details style="margin-top:0.45rem;">
          <summary style="cursor:pointer;font-weight:600;font-size:0.85rem;color:var(--accent);">Open 5-Rung Why-Ladder, Analogy &amp; Transfer Puzzle</summary>
          <div style="margin-top:0.5rem;font-size:0.86rem;">
            <p><strong>1. What changed:</strong> {esc(wl['what_changed'])}</p>
            <p><strong>2. Why it helps:</strong> {esc(wl['why_it_helps'])}</p>
            <p><strong>3. Why that matters ({esc(wl['fundamental_limit'])}):</strong> {esc(wl['why_that_matters'])}</p>
            <p><strong>4. Simple picture:</strong> {esc(wl['simple_picture'])}</p>
            <p><strong>5. Disproof test:</strong> {esc(wl['disproof_test'])}</p>
            <p><strong>Analogy boundary:</strong> {esc(l2['what_analogy_does_not_preserve'])}</p>
            <p><strong>Transfer puzzle:</strong> {esc(l2['transfer']['puzzle'])}</p>
            <ul style="margin:0.3rem 0 0.4rem 1.1rem;">{terms_html}</ul>
            <div class="meta">Source: <code>{esc(pkt['provenance']['source'])}</code> · SHA-256 <code>{esc(pkt['provenance']['sha256'][:12])}</code> · <code>claims_allowed: false</code></div>
          </div>
        </details>
        """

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
                    <span class="badge scaling">{esc(wl['fundamental_limit'])}</span>
                    <span class="{badge_cls(s['maturity'])}">{esc(s['maturity'])}</span>
                    <span class="{badge_cls(s['lead_signal'])}">{esc(s['lead_signal'])}</span>
                  </div>
                  <a class="card-title" href="pillars/{esc(p['id'])}.html#{esc(s['id'])}">{esc(s['name'])}</a>
                  <div class="meta"><strong>{esc(l1['question_and_purpose'])}</strong></div>
                  <div style="font-size:0.9rem;">{esc(l1['layer_1_plain_answer'])}</div>
                  {expandable_details(pkt)}
                </article>
                """
            )

    for pkt in system_packets:
        wl = pkt["why_ladder"]
        l1 = pkt["mml"]["layer_1"]
        cards.append(
            f"""
            <article class="card mml-card" data-kind="deployed_system" data-limit="{esc(wl['fundamental_limit'])}" data-pillar="">
              <div class="badge-row">
                <span class="badge industry">Deployed Industrial System</span>
                <span class="badge scaling">{esc(wl['fundamental_limit'])}</span>
                <span class="badge plateau">{esc(pkt['review_status'])}</span>
              </div>
              <a class="card-title" href="industry.html">{esc(pkt['title'])}</a>
              <div class="meta"><strong>{esc(l1['question_and_purpose'])}</strong></div>
              <div style="font-size:0.9rem;">{esc(l1['layer_1_plain_answer'])}</div>
              {expandable_details(pkt)}
            </article>
            """
        )

    for pkt in paper_packets:
        wl = pkt["why_ladder"]
        l1 = pkt["mml"]["layer_1"]
        cards.append(
            f"""
            <article class="card mml-card" data-kind="research_paper" data-limit="{esc(wl['fundamental_limit'])}" data-pillar="">
              <div class="badge-row">
                <span class="badge breakout">Full-Paper Review</span>
                <span class="badge scaling">{esc(wl['fundamental_limit'])}</span>
                <span class="badge plateau">{esc(pkt['review_status'])}</span>
              </div>
              <div class="card-title">{esc(pkt['title'])}</div>
              <div class="meta"><strong>{esc(l1['question_and_purpose'])}</strong></div>
              <div style="font-size:0.9rem;">{esc(l1['layer_1_plain_answer'])}</div>
              {expandable_details(pkt)}
            </article>
            """
        )

    total_mml = len(cards)
    body = f"""
    <h1>First-Principles Atlas ({total_mml} Validated 5-Rung Why-Ladder + MML Briefs)</h1>
    <p class="lead">Covering all <strong>48 canonical subthemes</strong>, <strong>{len(system_packets)} deployed industrial systems</strong>, and <strong>{len(paper_packets)} audited full-paper reviews</strong> — boiled down to everyday words first and anchored to the 6 fundamental limits. All packets remain <code>draft_awaiting_meaning_review</code> (<code>claims_allowed: false</code>) until human meaning review.</p>
    <div class="controls">
      <input id="q" type="search" placeholder="Search title, plain explanation, analogy, limit...">
      <select id="fk">
        <option value="">All {total_mml} Briefs</option>
        <option value="conference_topic">48 Subthemes</option>
        <option value="deployed_system">{len(system_packets)} Deployed Industrial Systems</option>
        <option value="research_paper">{len(paper_packets)} Audited Full-Paper Reviews</option>
      </select>
      <select id="fl"><option value="">All 6 Fundamental Limits</option>{limit_opts}</select>
      <select id="fp"><option value="">All 9 Pillars (Subthemes)</option>{pillar_opts}</select>
    </div>
    <div id="mml-count" class="meta" style="margin-bottom:0.8rem;">Showing {total_mml} of {total_mml} validated briefs</div>
    <div class="grid-2" id="mml-grid">{''.join(cards)}</div>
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
        cnt.textContent = `Showing ${{shown}} of ${{cards.length}} validated briefs`;
      }}
      [q,fk,fl,fp].forEach(el=>el.addEventListener('input',apply));
    }})();
    </script>
    """
    return page_shell(f"First Principles ({total_mml} MML)", "mml", body)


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
              <td><span class="{badge_cls(s['maturity'])}">{esc(s['maturity'])}</span></td>
              <td><span class="{badge_cls(s['lead_signal'])}">{esc(s['lead_signal'])}</span></td>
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
                <span class="{badge_cls(s['maturity'])}">{esc(s['maturity'])} ({s['velocity']}x)</span>
                <span class="{badge_cls(s['lead_signal'])}">{esc(s['lead_signal'])} ({s['industry_share_pct']}% industry)</span>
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

    body = f"""
    <div class="meta"><a href="../index.html">← All 9 Pillars</a></div>
    <h1 style="margin-top:0.4rem;">{esc(pillar['name'])}</h1>
    <p class="lead">{esc(pillar['description'])}</p>
    <div class="badge-row" style="margin-bottom:1.2rem;">
      <span class="badge">{pillar['total']:,} total records</span>
      <span class="{badge_cls(pillar['maturity'])}">{esc(pillar['maturity'])} ({pillar['velocity']}x)</span>
      <span class="{badge_cls(pillar['lead_signal'])}">{esc(pillar['lead_signal'])} ({pillar['industry_share_pct']}% industry)</span>
    </div>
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
    <h1>Unified Corpus Explorer</h1>
    <p class="lead">Search and filter across all <strong>{trends['total_records']:,}</strong> deduplicated records spanning academia, industry tracks, industrial labs, and deployed production systems.</p>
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
    <h1>Methodology, Coverage &amp; Evidence Boundaries</h1>
    <p class="lead">This atlas keeps discovery, abstract-only, deep-essay, full-paper review, and deployed-system evidence strictly separated so volume trends never masquerade as replicated production guarantees.</p>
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
    if PACKETS_DIR.exists():
        for pf in sorted(PACKETS_DIR.glob("*.json")):
            packets[pf.stem] = json.loads(pf.read_text(encoding="utf-8"))
        if (PACKETS_DIR / "systems").exists():
            for pf in sorted((PACKETS_DIR / "systems").glob("*.json")):
                system_packets.append(json.loads(pf.read_text(encoding="utf-8")))
        if (PACKETS_DIR / "papers").exists():
            for pf in sorted((PACKETS_DIR / "papers").glob("*.json")):
                paper_packets.append(json.loads(pf.read_text(encoding="utf-8")))

    radar = json.loads(RADAR_PATH.read_text(encoding="utf-8")) if RADAR_PATH.exists() else {}
    proofs = json.loads(PROOFS_PATH.read_text(encoding="utf-8")) if PROOFS_PATH.exists() else {}
    cross_field = json.loads(CROSS_FIELD_PATH.read_text(encoding="utf-8")) if CROSS_FIELD_PATH.exists() else {}

    PUBLISH_DIR.mkdir(parents=True, exist_ok=True)
    (PUBLISH_DIR / "pillars").mkdir(parents=True, exist_ok=True)
    (PUBLISH_DIR / ".nojekyll").write_text("", encoding="utf-8")
    (PUBLISH_DIR / "styles.css").write_text(CSS, encoding="utf-8")

    (PUBLISH_DIR / "index.html").write_text(build_index(trends, ont), encoding="utf-8")
    (PUBLISH_DIR / "trends.html").write_text(build_trends(trends), encoding="utf-8")
    (PUBLISH_DIR / "mml.html").write_text(build_mml_index(trends, packets, system_packets, paper_packets), encoding="utf-8")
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
