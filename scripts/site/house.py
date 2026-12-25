"""House-style layer for the static site: stylesheet, kit copy, and the drawn figures on the key pages.

The kit's core files live in vendor/house-kit (MIT, see vendor/house-kit/LICENSE). build_site.py copies them into
publish/house-kit on every build (tokens.css and fonts.css are then rewritten by kit_bridge.py to load the current
house kit in publish/kit), and this module draws each figure at build time with the kit's drawkit library,
so pages ship plain SVG and need no script to show it.

Evidence labels used on figures (one per figure, nothing appended):
  Measured           counted or read directly from this repo's own data files
  Simulated          output of this repo's own seeded simulations (scripts/proofs)
  Planning estimate  a forward figure someone chose for planning
  Assumed            a value taken as given, not checked
  Not known          the repo has no source for it
  Illustrative       a drawing that carries no numbers
"""

from __future__ import annotations

import shutil
import sys
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
KIT_SRC = ROOT / "vendor" / "house-kit"
sys.path.insert(0, str(KIT_SRC))
from drawkit.scene import Scene, defs  # noqa: E402

LABELS = ("Measured", "Simulated", "Planning estimate", "Assumed", "Not known", "Illustrative")

# Files the published site needs from the kit (the drawkit Python stays at build time).
KIT_PUBLISH = (
    "LICENSE", "VERSION", "tokens.css", "components.css", "components.js", "premium.css", "premium.js",
    "fonts.css", "fonts/source-serif-4-latin-wght-normal.woff2", "fonts/source-serif-4-latin-wght-italic.woff2",
    "fonts/LICENSE-SourceSerif4.txt", "drawkit/drawkit.css",
)


def copy_kit(publish_dir: Path) -> None:
    dst = publish_dir / "house-kit"
    if dst.exists():
        shutil.rmtree(dst)
    for rel in KIT_PUBLISH:
        out = dst / rel
        out.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(KIT_SRC / rel, out)
    # tokens.css and fonts.css now load the current house kit (publish/kit); see kit_bridge.py.
    from kit_bridge import write as write_bridge  # noqa: E402
    write_bridge()


def head_links(prefix: str) -> str:
    k = f"{prefix}house-kit/"
    return (
        f'<link rel="stylesheet" href="{k}fonts.css">\n'
        f'<link rel="stylesheet" href="{k}tokens.css">\n'
        f'<link rel="stylesheet" href="{k}components.css">\n'
        f'<link rel="stylesheet" href="{k}drawkit/drawkit.css">\n'
        f'<link rel="stylesheet" href="{k}premium.css">\n'
        f'<link rel="stylesheet" href="{prefix}styles.css">\n'
        f'<script src="{k}premium.js"></script>\n'
        f'<script src="{k}components.js" defer></script>'
    )


def svg_defs() -> str:
    return defs()


# --------------------------------------------------------------------------------------------------------------------
# Stylesheet. Every colour is a kit token, every font size a --t-* token. It keeps the page's existing class names so
# all 22 generated pages take the house look without their words changing.
# --------------------------------------------------------------------------------------------------------------------
CSS = """\
/* Site layer over the house kit (vendor/house-kit). Colours and sizes come only from the kit's tokens.
   Old names below are kept as aliases so inline styles written by the generators resolve to house tokens. */
.sr-only{position:absolute;width:1px;height:1px;padding:0;margin:-1px;overflow:hidden;clip:rect(0,0,0,0);white-space:nowrap;border:0}
.guide-more{display:inline-flex;align-items:center;min-height:44px;margin-top:0.35rem;font-size:var(--t-label);font-weight:600;color:var(--ink);text-decoration:underline;text-underline-offset:3px}
:root {
  --bg: var(--paper);
  --surface: var(--card);
  --surface-alt: var(--sand);
  --muted: var(--mute);
  --accent: var(--ink);
  --accent-soft: var(--sand);
  --ok: var(--ink);
  --ok-bg: var(--card);
  --warn: var(--ink);
  --warn-bg: var(--sand);
  --ind: var(--ink);
  --ind-bg: var(--sand);
  --radius: var(--r);
}
body { font-size: var(--t-body); line-height: 1.6; }

/* ---- frame ---- */
.hk-appbar__brand b { font-size: var(--t-lede); }
.site-nav { border-bottom: 1px solid var(--line); background: var(--paper); }
.site-nav ul { list-style: none; margin: 0 auto; padding: var(--s1) var(--s3); max-width: 1180px; display: flex; flex-wrap: wrap; gap: var(--s0); }
.site-nav a {
  display: inline-flex; align-items: center; min-height: var(--hit); padding: 0 var(--s1);
  font: 500 var(--t-label)/1.2 var(--font-ui); color: var(--mute); text-decoration: none; border-radius: var(--r);
  box-shadow: inset 0 -2px 0 transparent;
}
.site-nav a:hover { color: var(--ink); background: var(--sand); }
.site-nav a[aria-current="page"] { color: var(--ink); box-shadow: inset 0 -2px 0 var(--ink); }
@media (max-width: 760px) {
  .site-nav ul { flex-wrap: nowrap; overflow-x: auto; padding: var(--s0) var(--gutter); scrollbar-width: thin; }
  .site-nav a { white-space: nowrap; }
}
main { max-width: 1180px; margin: 0 auto; padding: var(--s4) var(--s3) var(--s6); }
@media (max-width: 760px) { main { padding: var(--s3) var(--gutter) var(--s5); } }
footer {
  max-width: 1180px; margin: var(--s4) auto 0; padding: var(--s3); border-top: 1px solid var(--line);
  font: 400 var(--t-label)/1.55 var(--font-ui); color: var(--quiet);
}

/* ---- type ---- */
h1, h2, h3 { font-family: var(--font-display); font-weight: 400; color: var(--ink); }
h1 { font-size: var(--t-board); line-height: 1.1; letter-spacing: -.02em; margin: 0 0 var(--s15); }
h1 em, .hk-board__head em { font-style: italic; color: var(--ink); }
h2 { font-size: var(--t-h2); margin: var(--s5) 0 var(--s2); padding-bottom: var(--s1); border-bottom: 1px solid var(--line); }
h3 { font-size: var(--t-h3); margin: var(--s3) 0 var(--s1); }
.lead { color: var(--mute); font-size: var(--t-read); max-width: 72ch; margin: 0 0 var(--s3); }
p { max-width: 78ch; }
a { color: var(--ink); }
code { overflow-wrap: anywhere; font-family: var(--font-mono); font-size: var(--t-label); background: var(--sand); padding: 0 var(--s0); border-radius: 3px; }
strong { font-weight: 600; }
.hk-kicker { margin: 0 0 var(--s1); }

/* ---- count tiles ---- */
.kpi-grid {
  display: grid; grid-template-columns: repeat(auto-fit, minmax(170px, 1fr)); gap: 0; margin: var(--s3) 0 var(--s4);
  border: 1px solid var(--line); border-radius: var(--r); background: var(--card); overflow: hidden;
}
.kpi { padding: var(--s2) var(--s3); border-right: 1px solid var(--line); border-bottom: 1px solid var(--line); margin: 0 -1px -1px 0; }
.kpi-val { font: 400 var(--t-panel)/1.1 var(--font-display); color: var(--ink); font-variant-numeric: lining-nums tabular-nums; }
.kpi-lbl { font: 500 var(--t-label)/1.4 var(--font-ui); color: var(--mute); margin-top: var(--s0); }

/* ---- cards ---- */
.grid-3 { display: grid; grid-template-columns: repeat(auto-fill, minmax(330px, 1fr)); gap: var(--s2); }
.grid-2 { display: grid; grid-template-columns: repeat(auto-fill, minmax(460px, 1fr)); gap: var(--s2); }
.card {
  background: var(--card); border: 1px solid var(--line); border-radius: var(--r); padding: var(--s3);
  display: flex; flex-direction: column; gap: var(--s1); min-width: 0;
}
.card-title { font: 600 var(--t-body)/1.35 var(--font-ui); color: var(--ink); text-decoration: none; }
a.card-title { display: inline-flex; align-items: center; min-height: var(--hit); text-decoration: underline; text-decoration-color: var(--hair-2); text-underline-offset: 4px; }
a.card-title:hover { text-decoration-color: var(--ink); }
.meta { font: 400 var(--t-label)/1.5 var(--font-ui); color: var(--mute); }
.hs-record { margin: 0; font: 600 var(--t-label)/1.4 var(--font-ui); letter-spacing: .02em; color: var(--mute); }
.badge-row { display: flex; flex-wrap: wrap; gap: var(--s0) var(--s1); align-items: center; }
.badge {
  display: inline-flex; align-items: center; max-width: 100%; overflow-wrap: anywhere; font: 500 var(--t-label)/1.2 var(--font-ui); padding: 2px var(--s1);
  border-radius: 999px; border: 1px solid var(--line-strong); background: transparent; color: var(--ink);
}
a.badge { min-height: var(--hit); padding: 0 var(--s15); text-decoration: none; }
.badge.breakout, .badge.scaling, .badge.industry { background: var(--sand); border-color: var(--line-strong); color: var(--ink); }
.badge.plateau { border-style: dashed; color: var(--mute); }
.bar-track { width: 100%; height: 8px; background: var(--sand); border-radius: 2px; overflow: hidden; }
.bar-fill { height: 100%; border-radius: 0; background: var(--ink); }
.spark polyline { stroke: var(--ink); }
.spark circle { fill: var(--ink); }

/* ---- tables ---- */
table {
  width: 100%; border-collapse: collapse; background: var(--card); border: 1px solid var(--line);
  border-radius: var(--r); overflow: hidden; font: 400 var(--t-label)/1.5 var(--font-ui);
}
th, td { padding: var(--s15) var(--s15); border-bottom: 1px solid var(--line); text-align: left; vertical-align: top; }
th { background: var(--sand); font: 600 var(--t-label)/1.3 var(--font-ui); color: var(--mute); }
td.num, th.num { text-align: right; font-variant-numeric: tabular-nums; }
.table-wrap { overflow-x: auto; }
td .badge { white-space: nowrap; }

/* ---- controls ---- */
.controls {
  display: flex; flex-wrap: wrap; gap: var(--s15); margin: var(--s2) 0 var(--s3);
  background: var(--card); border: 1px solid var(--line); padding: var(--s2); border-radius: var(--r);
}
input, select, textarea, button { font: 400 var(--t-body)/1.3 var(--font-ui); color: var(--ink); }
.controls input, .controls select, select, input[type="search"], input[type="text"], input[type="number"] {
  min-height: var(--hit); padding: 0 var(--s15); border: 1px solid var(--line-strong); border-radius: var(--r);
  background: var(--paper); color: var(--ink); max-width: 100%;
}
.controls input { flex: 1 1 240px; }
textarea { border: 1px solid var(--line-strong); background: var(--paper); }
input[type="range"] { min-height: var(--hit); accent-color: var(--ink); }
button { min-height: var(--hit); cursor: pointer; }
summary { min-height: var(--hit); display: flex; align-items: center; gap: var(--s1); cursor: pointer; color: var(--ink); }
label { min-height: var(--hit); }
/* checkbox: a 22px drawn box inside a 44px touch area; negative margin keeps the row's layout */
input[type="checkbox"] {
  appearance: none; flex: none; width: var(--hit); height: var(--hit); margin: -11px -5px -11px -11px; padding: 0;
  border: 0; border-radius: 0; background: transparent; cursor: pointer;
  box-shadow: inset 0 0 0 11px var(--card), inset 0 0 0 13px var(--ink), inset 0 0 0 22px var(--card);
}
input[type="checkbox"]:checked { box-shadow: inset 0 0 0 11px var(--card), inset 0 0 0 13px var(--ink), inset 0 0 0 16px var(--card), inset 0 0 0 22px var(--ink); }
label > div > a, label > span > a { display: inline-flex; align-items: center; min-height: var(--hit); }
input[type="radio"] { width: 22px; height: 22px; accent-color: var(--ink); }
.sub-section { background: var(--card); border: 1px solid var(--line); border-radius: var(--r); padding: var(--s3); margin-bottom: var(--s2); }
.ex-item { border-top: 1px solid var(--line); padding: var(--s1) 0; margin: var(--s1) 0; }
.ex-item.ind, .ex-item.acad { border-top-color: var(--line-strong); }

/* ---- figures ---- */
.fig-row { display: grid; grid-template-columns: minmax(0, 1.6fr) minmax(0, 1fr); gap: var(--s4); align-items: start; margin: var(--s3) 0 var(--s4); }
.fig-row > * { min-width: 0; }
.pillar-kicker { display: flex; align-items: center; gap: var(--s1); margin-top: var(--s3); }
.pillar-link { display: inline-flex; align-items: flex-start; gap: var(--s1); }
.pillar-link svg, .pillar-kicker svg { flex: none; width: 28px; height: 28px; fill: none; stroke: currentColor; stroke-width: 1.7; stroke-linecap: round; stroke-linejoin: round; color: var(--ink); }  /* the kit rule for .kit-glyph-icons */
@media (max-width: 900px) { .fig-row { grid-template-columns: minmax(0, 1fr); gap: var(--s3); } }
.hk-figure { margin: 0; }
.fig-note { font: 400 var(--t-label)/1.5 var(--font-ui); color: var(--quiet); margin: var(--s1) 0 0; }
.hbars { list-style: none; margin: 0; padding: 0; display: grid; gap: var(--s15); }
.hbars li { display: grid; grid-template-columns: minmax(0, 1fr) auto; column-gap: var(--s2); row-gap: var(--s0); align-items: baseline; }
.hb-n { font: 400 var(--t-label)/1.35 var(--font-ui); color: var(--ink); }
.hb-v { font: 600 var(--t-label)/1.35 var(--font-ui); color: var(--ink); font-variant-numeric: tabular-nums; }
.hb-bar { grid-column: 1 / -1; width: 100%; height: 10px; display: block; }
.hb-track { fill: var(--sand); }
.hb-fill { fill: var(--ink); }
.chart-fig { margin: 0; background: var(--card); border: 1px solid var(--line); border-radius: var(--r); padding: var(--s2) var(--s3); }
.chart-fig h3 { margin-top: 0; font-size: var(--t-body); font-family: var(--font-ui); font-weight: 600; }
.chart-fig .hk-figplate { margin-top: var(--s15); }
.lab-key { font: 400 var(--t-label)/1.4 var(--font-ui); color: var(--mute); margin: 0; min-height: 1.4em; }

/* ---- library and long reading ---- */
.fig-row--solo { grid-template-columns: minmax(0, 1fr); max-width: 900px; }
.doc-title { font-size: var(--t-board); max-width: 30ch; }
.doc-open { max-width: 72ch; margin: var(--s2) 0 var(--s3); }
.doc-src { font: 400 var(--t-label)/1.5 var(--font-ui); color: var(--quiet); }
.prose { max-width: 72ch; font: 400 var(--t-read)/1.7 var(--font-read); }
.prose h2 { font-size: var(--t-h2); margin-top: var(--s5); }
.prose h3 { font-size: var(--t-h3); margin-top: var(--s4); }
.prose h4, .prose h5, .prose h6 { font: 600 var(--t-body)/1.4 var(--font-ui); margin: var(--s3) 0 var(--s1); }
.prose ul, .prose ol { padding-left: var(--s3); margin: 0 0 var(--s2); }
.prose li { margin: var(--s0) 0; }
.prose li > ul, .prose li > ol { margin: var(--s0) 0; }
.prose .table-wrap { margin: var(--s2) 0 var(--s3); max-width: none; }
.prose table { font-size: var(--t-label); }
.prose hr { border: 0; border-top: 1px solid var(--line); margin: var(--s4) 0; }
.md-note { margin: var(--s2) 0; padding: var(--s15) var(--s2); background: var(--sand); border-radius: var(--r); font: 400 var(--t-label)/1.6 var(--font-ui); color: var(--mute); }
.md-note p { margin: 0; }
.md-pre { background: var(--sand); padding: var(--s2); border-radius: var(--r); overflow-x: auto; font: 400 var(--t-label)/1.5 var(--font-mono); }
.md-pre code { background: none; padding: 0; }
.next-step { display: flex; flex-wrap: wrap; gap: var(--s15); margin: var(--s5) 0 0; padding-top: var(--s3); border-top: 1px solid var(--line); }
.next-step .hk-btn { max-width: 100%; white-space: normal; text-align: left; }
.lib-group h2 .lib-n { font-size: var(--t-body); color: var(--mute); font-family: var(--font-ui); }
.lib-list { columns: 2 320px; column-gap: var(--s4); padding: 0; list-style: none; margin: 0; }
.lib-list li { break-inside: avoid; border-top: 1px solid var(--line); }
.lib-list a { display: flex; align-items: center; min-height: var(--hit); padding: var(--s1) 0; font: 400 var(--t-body)/1.4 var(--font-ui); }
.opening { max-width: 72ch; }
.opening .lead { margin-bottom: var(--s15); }

@media (max-width: 640px) {
  .grid-2, .grid-3 { grid-template-columns: minmax(0, 1fr) !important; }
}
"""


# --------------------------------------------------------------------------------------------------------------------
# A hand-made horizontal bar chart in house ink. Drawn to scale from the numbers given; text sized so it never renders
# under 14px at a 390px-wide phone (the chart is drawn in units of the column it sits in).
# --------------------------------------------------------------------------------------------------------------------
def bar_chart(rows: list[tuple[str, float, str]], vmax: float, title: str) -> str:
    """rows: (name, value, value text). Each bar starts at zero and is drawn to value / vmax of the track, so the
    picture is to scale. Names and values are HTML text, so they wrap on a phone and never shrink under 14px."""
    items = []
    for name, val, txt in rows:
        frac = max(0.0, min(1.0, val / vmax)) * 100
        items.append(
            f'<li><span class="hb-n">{escape(name)}</span><span class="hb-v">{escape(txt)}</span>'
            f'<svg class="hb-bar" viewBox="0 0 100 6" preserveAspectRatio="none" aria-hidden="true">'
            f'<rect class="hb-track" x="0" y="0" width="100" height="6"/><rect class="hb-fill" x="0" y="0" width="{frac:.2f}" height="6"/></svg></li>'
        )
    return f'<ol class="hbars" aria-label="{escape(title)}">{"".join(items)}</ol>'


def chart_figure(heading: str, chart_html: str, label: str, n: int, caption: str, note: str = "") -> str:
    assert label in LABELS, label
    nt = f'<p class="fig-note">{escape(note)}</p>' if note else ""
    return (
        f'<figure class="chart-fig"><h3>{escape(heading)}</h3>{chart_html}{nt}'
        f'<figcaption class="hk-figplate"><b class="hk-figplate__n">FIG. {n}</b><span class="hk-figplate__t">{escape(caption)}</span>'
        f'<span class="hk-pill hk-label" data-hk-label>{escape(label)}</span></figcaption></figure>'
    )


# --------------------------------------------------------------------------------------------------------------------
# Signature drawings (one per key page). They carry no numbers, so each is labelled Illustrative.
# --------------------------------------------------------------------------------------------------------------------
def atlas_drawing() -> str:
    """Home page: four kinds of source feed one sorting machine, which files records into a cabinet of pillars.
    The guides that come out wait on a human meaning review, which has not been done yet (drawn as a gap)."""
    S = Scene(13, gp=False)
    S.slab(-1, -1, 38, 14, .5, grid=2)
    # four source stacks along the back edge
    names = ["Academic papers", "Conference industry tracks", "Industrial research labs", "Engineering blogs"]
    for i, n in enumerate(names):
        y = i * 3.2
        S.sub(n)
        S.shadow(0, y, 3.4, 2.4, .5, .5)
        for k in range(3):
            S.box(0 + k * .08, y + k * .06, .5 + k * .55, 3.4, 2.4, .45, key=y * 10 + k)
        S.line((3.4, y + 1.2, 1.2), (9, 5.2, 1.6), "dash", key=200 + i)
    # the sorting machine: the one part in focus
    S.sub("Merge, remove duplicates and sort")
    S.shadow(9, 3, 7, 5, .9, .9)
    S.box(9, 3, .5, 7, 5, 4, cls="focus", key=400)
    S.box(10.5, 3.6, 4.5, 3, 2, .6, key=401)
    S.halo((12.5, 5.5, .5), 5.6)
    S.tube([(16, 5.5, 2.4), (21, 5.5, 2.4)], .3, key=402)
    # the cabinet: one continuous block with drawer lines
    S.sub("Cabinet of pillars and subthemes")
    S.shadow(21, 2, 6, 7, 1, 1)
    S.box(21, 2, .5, 6, 7, 6, key=500)
    for r in range(1, 3):
        z = .5 + r * 2
        S.line((27, 2, z), (27, 9, z), "ln", key=501)
    for c in range(1, 3):
        yy = 2 + c * 7 / 3
        S.line((27, yy, .5), (27, yy, 6.5), "ln", key=502)
    S.tube([(27, 5.5, 2.4), (30.5, 5.5, 2.4)], .3, key=503)
    # human meaning review: not done yet
    S.sub("Human meaning review")
    S.ghost(30.5, 3.5, .5, 4.5, 4, 3, key=600)
    S.callout((1.7, 0, 1.9), -10, -46, "A", "Academic papers", side="above", phone=False)
    S.callout((1.7, 3.2 * 3 + 2.4, .9), -40, 40, "B", "Industry tracks, labs and blogs", side="below")
    S.callout((12.5, 3, 4.5), 0, -60, "C", "Merge, remove repeats, sort", state="focus", side="above")
    S.callout((24, 2, 6.5), 30, -48, "D", "Pillars and subthemes", side="above", phone=False)
    S.callout((32.75, 7.5, .5), 30, 46, "E", "Human meaning review", "Not run", state="notrun", side="below")
    return S.figure(
        "Four kinds of source feed one machine that merges, removes repeats and sorts records into a cabinet of pillars; "
        "the human meaning review after it has not been run",
        "Illustrative", n=1, caption="How the atlas is put together", labels_ok=LABELS,
    )


def icon(name: str) -> str:
    """A house-kit line icon, inline, from the vendored kit (publish/kit/glyphs/icons)."""
    svg = (ROOT / "publish" / "kit" / "glyphs" / "icons" / f"{name}.svg").read_text(encoding="utf-8").strip()
    return svg.replace("<svg ", '<svg focusable="false" ', 1)


def pillar_drawing(n_sub: int, focus: int, n: int = 1) -> str:
    """Pillar pages: the home page's cabinet, adapted. One drawer per subtheme; the drawer of the largest subtheme is
    pulled out and is the one rust focus. Drawers are all the same size, so the drawing carries no numbers."""
    S = Scene(13, gp=False)
    S.slab(-1, -1, 22, 12, .5, grid=2)
    h = 1.3
    top = .5 + n_sub * h
    S.sub("A pillar")
    S.shadow(3, 2, 7, 7, 1, 1)
    S.box(3, 2, .5, 7, 7, n_sub * h, key=100)
    for r in range(1, n_sub):
        z = .5 + r * h
        S.line((10, 2, z), (10, 9, z), "ln", key=110 + r)
    S.sub("The largest subtheme")
    z0 = .5 + focus * h
    S.shadow(10, 3, 5, 5, .6, .6)
    S.box(10, 3, z0 + .15, 5, 5, h - .3, cls="focus", key=200)
    S.halo((12.5, 5.5, z0), 4.4)
    S.callout((6.5, 2, top), -20, -50, "P", "One pillar", side="above")
    S.callout((15, 5.5, z0 + h / 2), 40, 40, "S", "Largest subtheme, pulled out", state="focus", side="below")
    return S.figure(
        "A cabinet with one drawer for each subtheme of this pillar; the drawer of the largest subtheme is pulled out",
        "Illustrative", n=n, caption="A pillar and its subthemes. The open drawer is the largest subtheme by record count (see Fig. 2).", labels_ok=LABELS,
    )


def ladder_drawing() -> str:
    """Guides page: the five-rung why-ladder drawn as five steps up to a wall, the fundamental limit."""
    S = Scene(14, gp=False)
    S.slab(-1, -1, 24, 9, .5, grid=2)
    rungs = ["What changed", "Why it helps", "Why that matters", "Where you see it", "Disproof test"]
    for i, n in enumerate(rungs):
        x = i * 3.4
        S.sub(n)
        S.shadow(x, 1.5, 2.6, 4, .5, .5)
        S.box(x, 1.5, .5, 2.6, 4, 1 + i * 1.2, cls="focus" if i == 2 else "", key=10 + i)
    S.halo((2 * 3.4 + 1.3, 3.5, .5), 3.4)
    # the wall: one of the fundamental limits
    S.sub("A fundamental limit")
    S.box(17.4, 0, .5, 1.2, 7, 8.5, key=40)
    S.flat([(17.4, .3, 1.2), (17.4, 6.7, 1.2), (17.4, 6.7, 8.4), (17.4, .3, 8.4)], "tex", key=41)
    # the meaning review that has not happened yet
    S.sub("Human meaning review")
    S.ghost(19.4, 1.5, .5, 2.6, 4, 2.4, key=50)
    S.callout((1.3, 5.5, 1), -30, 40, "1", "What changed", side="below")
    S.callout((4.7, 1.5, 2.7), -20, -50, "2", "Why it helps", side="above", phone=False)
    S.callout((8.1, 5.5, 2.9), 0, 54, "3", "Why that matters", state="focus", side="below")
    S.callout((11.5, 1.5, 5.1), -10, -56, "4", "Where you see it", side="above", phone=False)
    S.callout((14.9, 5.5, 5.3), 20, 60, "5", "Disproof test", side="below", phone=False)
    S.callout((18, 0, 9), 30, -40, "L", "One of six limits", side="above")
    S.callout((20.7, 5.5, .5), 40, 30, "R", "Human meaning review", "Not run", state="notrun", side="below")
    return S.figure(
        "Five steps of rising height in front of a wall labelled as one fundamental limit; the third step, why that matters, "
        "is the step that touches the wall; the human meaning review beside the wall has not been run",
        "Illustrative", n=1, caption="The five-rung why-ladder", labels_ok=LABELS,
    )


def labs_drawing() -> str:
    """Labs page: six small benches on one floor, one per fundamental limit. Each toy also has a Python proof run."""
    S = Scene(13, gp=False)
    S.slab(-1, -1, 30, 15, .5, grid=2)
    benches = ["Shelf codes", "Retraining loop", "Shared couriers", "Judge check", "Funnel", "Coupons"]
    for i, n in enumerate(benches):
        r, c = divmod(i, 3)
        x, y = c * 9.5, r * 7
        S.sub(n)
        S.shadow(x, y, 6, 4, .6, .6)
        # a bench: a top on two legs, and a small screen with a slider on it
        S.box(x, y, .5, .5, 4, 2.6, key=x + y + 1)
        S.box(x + 5.5, y, .5, .5, 4, 2.6, key=x + y + 1.1)
        S.box(x, y, 3.1, 6, 4, .4, key=x + y + 2)
        S.box(x + 1.5, y + 1, 3.5, 3, 1.8, 1.8, cls="focus" if i == 0 else "", key=x + y + 3)
        S.line((x + 1.8, y + 1, 4.4), (x + 4.7, y + 1, 4.4), "ln", key=x + y + 4)
    S.halo((3, 2, .5), 4.2)
    pos = [(3, 0, 5.3), (12.5, 0, 5.3), (22, 0, 5.3), (3, 11, 3.5), (12.5, 11, 3.5), (22, 11, 3.5)]
    for i, (n, p) in enumerate(zip(benches, pos)):
        st = "focus" if i == 0 else ""
        if i < 3:
            S.callout(p, -10 + i * 6, -46, str(i + 1), n, state=st, side="above", phone=i != 1)
        else:
            S.callout(p, -20 + (i - 3) * 6, 46, str(i + 1), n, side="below", phone=i != 4)
    return S.figure(
        "Six small benches on one floor, one toy experiment for each fundamental limit; the first bench, shelf codes, is in focus",
        "Illustrative", n=1, caption="Six toy experiments, one per limit", labels_ok=LABELS,
    )


def library_drawing() -> str:
    """Library page: one long shelf of documents, from thick surveys on the left to thin briefs on the right.
    Each group is one continuous block, so nothing in the drawing can be counted."""
    S = Scene(13, gp=False)
    S.slab(-1, -1, 40, 9, .5, grid=2)
    S.sub("Shelf")
    S.box(0, 2, .5, 37, 5, .5, key=1)
    blocks = [("Deep surveys", 4.5, 6.5), ("Pillar reports", 4, 5.6), ("Summaries and write-ups", 4.5, 4.4),
              ("Subtheme briefs", 7, 3.8), ("System and paper briefs", 6.5, 3.4), ("About", 2, 2.6)]
    x = .5
    for i, (name, w, h) in enumerate(blocks):
        S.sub(name)
        S.box(x, 2.6, 1, w, 3.8, h, cls="focus" if i == 0 else "", key=10 + i)
        for k in range(1, int(w)):
            S.line((x + k, 2.6, 1 + h), (x + k, 6.4, 1 + h), "ln", key=10 + i + .5)
        x += w + .9
    S.halo((2.75, 4.5, .5), 4)
    S.callout((2.75, 2.6, 7.5), -10, -40, "1", "Deep surveys", state="focus", side="above")
    S.callout((8.9, 6.4, 3.5), -20, 50, "2", "Pillar reports", side="below", phone=False)
    S.callout((14.5, 2.6, 5.4), 10, -50, "3", "Summaries and write-ups", side="above")
    S.callout((21.2, 6.4, 2.8), 0, 50, "4", "Subtheme briefs", side="below")
    S.callout((28.6, 2.6, 4.4), 20, -44, "5", "System and paper briefs", side="above", phone=False)
    return S.figure(
        "A long shelf of documents, from thick surveys on the left to thin one-page briefs on the right; the surveys are in focus",
        "Illustrative", n=1, caption="The written reports, longest first", labels_ok=LABELS,
    )
