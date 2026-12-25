"""Show the repo's reader-facing Markdown files as site pages (Python standard library only).

Each Markdown file is rendered as written: headings, lists, tables, code and links all work, and no raw Markdown is
left on the page. The .md files are never changed. Every page opens with a short plain-words note that says what the
document is, who it is for and what a reader takes away. Those notes are written here, in GROUPS.
"""

from __future__ import annotations

import re
from html import escape
from pathlib import Path
from typing import Callable

ROOT = Path(__file__).resolve().parents[2]

# --------------------------------------------------------------------------------------------------------------------
# A small Markdown renderer: the subset these files use.
# --------------------------------------------------------------------------------------------------------------------
_CODE = re.compile(r"`([^`]+)`")
_LINK = re.compile(r"\[([^\]]+)\]\(([^)\s]+)\)")
_BOLD = re.compile(r"\*\*(.+?)\*\*")
_ITAL = re.compile(r"(?<![\w*])\*(?!\s)([^*]+?)(?<!\s)\*(?![\w*])")


def inline(text: str, link_fix: Callable[[str], str | None] | None = None) -> str:
    """Escape the text, then turn code spans, links, bold and italic into HTML. Code spans are protected first."""
    keep: list[str] = []

    def stash(html: str) -> str:
        keep.append(html)
        return f"\x00{len(keep) - 1}\x00"

    text = _CODE.sub(lambda m: stash(f"<code>{escape(m.group(1))}</code>"), text)

    def link(m: re.Match) -> str:
        label, href = m.group(1), m.group(2)
        if href.startswith(("http://", "https://", "mailto:", "#")):
            return stash(f'<a href="{escape(href)}">{inline(label)}</a>')
        fixed = link_fix(href) if link_fix else None
        if fixed:
            return stash(f'<a href="{escape(fixed)}">{inline(label)}</a>')
        return stash(f"{inline(label)} (<code>{escape(href)}</code>)")

    text = _LINK.sub(link, text)
    text = escape(text, quote=False)
    text = _BOLD.sub(r"<strong>\1</strong>", text)
    text = _ITAL.sub(r"<em>\1</em>", text)
    return re.sub("\x00(\\d+)\x00", lambda m: keep[int(m.group(1))], text)


def _is_table_sep(line: str) -> bool:
    return bool(re.fullmatch(r"\s*\|?\s*:?-{3,}:?\s*(\|\s*:?-{3,}:?\s*)*\|?\s*", line))


def _cells(line: str) -> list[str]:
    line = line.strip()
    if line.startswith("|"):
        line = line[1:]
    if line.endswith("|") and not line.endswith("\\|"):
        line = line[:-1]
    return [c.strip().replace("\\|", "|") for c in re.split(r"(?<!\\)\|", line)]


_LIST = re.compile(r"^(\s*)([-*+]|\d+[.)])\s+(.*)$")


def render(md: str, link_fix: Callable[[str], str | None] | None = None, h_shift: int = 0) -> str:
    """Render Markdown to HTML. h_shift moves headings down (1 turns # into h2), so a page keeps one h1."""
    lines = md.replace("\r\n", "\n").split("\n")
    out: list[str] = []
    i, n = 0, len(lines)
    il = lambda t: inline(t, link_fix)  # noqa: E731

    while i < n:
        line = lines[i]
        s = line.strip()
        if not s:
            i += 1
            continue
        # fenced code
        if s.startswith("```"):
            j = i + 1
            buf = []
            while j < n and not lines[j].strip().startswith("```"):
                buf.append(lines[j])
                j += 1
            out.append(f'<pre class="md-pre"><code>{escape(chr(10).join(buf))}</code></pre>')
            i = j + 1
            continue
        # heading
        m = re.match(r"^(#{1,6})\s+(.*?)\s*#*\s*$", s)
        if m:
            lvl = min(6, len(m.group(1)) + h_shift)
            out.append(f"<h{lvl}>{il(m.group(2))}</h{lvl}>")
            i += 1
            continue
        # rule
        if re.fullmatch(r"(-{3,}|\*{3,}|_{3,})", s):
            out.append("<hr>")
            i += 1
            continue
        # blockquote
        if s.startswith(">"):
            buf = []
            while i < n and lines[i].strip().startswith(">"):
                buf.append(re.sub(r"^\s*>\s?", "", lines[i]))
                i += 1
            out.append(f'<blockquote class="md-note">{render(chr(10).join(buf), link_fix, h_shift)}</blockquote>')
            continue
        # table
        if "|" in s and i + 1 < n and _is_table_sep(lines[i + 1]):
            head = _cells(lines[i])
            aligns = []
            for c in _cells(lines[i + 1]):
                aligns.append("right" if c.endswith(":") and not c.startswith(":") else "center" if c.startswith(":") and c.endswith(":") else "")
            i += 2
            rows = []
            while i < n and "|" in lines[i] and lines[i].strip():
                rows.append(_cells(lines[i]))
                i += 1
            th = "".join(f'<th scope="col"{" class=num" if (k < len(aligns) and aligns[k] == "right") else ""}>{il(c)}</th>' for k, c in enumerate(head))
            body = "".join(
                "<tr>" + "".join(f'<td{" class=num" if (k < len(aligns) and aligns[k] == "right") else ""}>{il(c)}</td>' for k, c in enumerate(r)) + "</tr>"
                for r in rows
            )
            out.append(f'<div class="table-wrap"><table><thead><tr>{th}</tr></thead><tbody>{body}</tbody></table></div>')
            continue
        # list (nested by indentation)
        if _LIST.match(line):
            html, i = _render_list(lines, i, il)
            out.append(html)
            continue
        # paragraph: until a blank line or another block starts
        buf = []
        while i < n and lines[i].strip() and not (
            re.match(r"^\s*(#{1,6}\s|>|```)", lines[i]) or _LIST.match(lines[i])
            or ("|" in lines[i] and i + 1 < n and _is_table_sep(lines[i + 1]))
        ):
            buf.append(lines[i])
            i += 1
        parts = []
        for k, b in enumerate(buf):
            br = "<br>" if b.endswith("  ") and k < len(buf) - 1 else ""
            parts.append(il(b.strip()) + br)
        out.append("<p>" + " ".join(parts) + "</p>")
    return "\n".join(out)


def _render_list(lines: list[str], i: int, il: Callable[[str], str]) -> tuple[str, int]:
    """Render a run of list lines into nested <ul>/<ol>. Indentation of two or more spaces opens a deeper list."""
    stack: list[tuple[int, str]] = []  # (indent, tag)
    out: list[str] = []
    n = len(lines)
    while i < n:
        line = lines[i]
        if not line.strip():
            # a blank line ends the list unless the next line is still a list item
            if i + 1 < n and _LIST.match(lines[i + 1]):
                i += 1
                continue
            break
        m = _LIST.match(line)
        if not m:
            if stack and line.startswith(" "):  # a continuation line of the current item
                out[-1] = out[-1] + " " + il(line.strip())
                i += 1
                continue
            break
        ind, marker, text = len(m.group(1).replace("\t", "    ")), m.group(2), m.group(3)
        tag = "ol" if marker[0].isdigit() else "ul"
        if not stack or ind > stack[-1][0]:
            start = ""
            if tag == "ol" and marker[:-1] != "1":
                start = f' start="{int(marker[:-1])}"'
            out.append(f"<{tag}{start}>")
            stack.append((ind, tag))
        else:
            while stack and ind < stack[-1][0]:
                out.append(f"</li></{stack.pop()[1]}>")
            if stack and stack[-1][1] != tag:
                out.append(f"</li></{stack.pop()[1]}><{tag}>")
                stack.append((ind, tag))
            else:
                out.append("</li>")
        out.append(f"<li>{il(text)}")
        i += 1
    while stack:
        out.append(f"</li></{stack.pop()[1]}>")
    return "".join(out), i


# --------------------------------------------------------------------------------------------------------------------
# Which files are shown, grouped, each group with a plain-words opening.
# --------------------------------------------------------------------------------------------------------------------
GROUPS = [
    {
        "key": "surveys", "name": "Deep surveys", "glob": ["research/deep-surveys/*.md"],
        "what": "This is a long survey of one research area. It was written by this repo's research process from its own records.",
        "who": "It is for readers who want the full detail: the main ideas, the papers, the deployed systems and the limits of the evidence.",
        "take": "You will see what changed in the area between 2022 and 2026, what each change does, and what the evidence does not show.",
    },
    {
        "key": "pillars", "name": "Pillar reports", "glob": ["reports/pillars/*.md"],
        "what": "This is the report for one of the atlas's nine pillars. A pillar is one large area of the field, such as search or recommendation.",
        "who": "It is for readers who want every subtheme in the area, with the record counts and example papers the atlas found.",
        "take": "You will see how many records each subtheme has, how its share changed over the years, and which papers and systems stand for it.",
    },
    {
        "key": "summaries", "name": "Topic summaries", "glob": ["mml/*.md"],
        "what": "This is a short summary of one survey topic. It opens with a question in everyday words and then answers it step by step.",
        "who": "It is for readers who want the main point of a topic before they read the long survey.",
        "take": "You will get the plain answer, the five-step explanation of why it holds, and the test that would show it is wrong.",
    },
    {
        "key": "writeups", "name": "Short write-ups", "glob": ["data/exports/notebooklm/*-clean-writeup.md"],
        "what": "This is a three-minute write-up of one survey topic. It was made as a companion to the long survey.",
        "who": "It is for readers who have a few minutes and want the core idea and its limits.",
        "take": "You will get the plain takeaway, the five-step explanation, and what the evidence does not establish.",
    },
    {
        "key": "briefs", "name": "Subtheme briefs", "glob": ["reports/mml-briefs/*.md"],
        "what": "This is a brief on one subtheme. A subtheme is one narrow topic inside a pillar.",
        "who": "It is for readers who want one topic explained from an everyday question up to the technical terms.",
        "take": "You will get the plain answer, the five-step explanation, a check question you can try, and where the claims come from.",
    },
    {
        "key": "systems", "name": "Deployed-system briefs", "glob": ["reports/mml-briefs/systems/*.md"],
        "what": "This is a brief on one system that a company runs in production. It is built from the repo's own registry of production systems.",
        "who": "It is for engineers and curious readers who want to know what the system changed and why that matters.",
        "take": "You will get what the system changed, the limit it works against, a test that would disprove the explanation, and its sources.",
    },
    {
        "key": "papers", "name": "Paper briefs", "glob": ["reports/mml-briefs/papers/*.md"],
        "what": "This is a brief on one research paper that the repo reviewed in full.",
        "who": "It is for readers who want to know what the paper did, what it found and where its findings stop.",
        "take": "You will get the paper's change, why it matters, the test that would disprove the explanation, and the review's source file.",
    },
    {
        "key": "first-principles", "name": "First-principles brief", "glob": ["first-principles/*.brief.md"],
        "what": "This is a first-principles brief. It explains one question by going down to the basic limit underneath it.",
        "who": "It is for readers who want to know why offline scores and live tests can disagree.",
        "take": "You will get the five-step explanation, its source and how much of that source was read.",
    },
    {
        "key": "about", "name": "About this repository", "glob": ["README.md"],
        "what": "This is the repository's README file, shown as a page.",
        "who": "It is for readers who want to know what the atlas contains and how its pipeline is run.",
        "take": "You will get the list of the site's parts and the commands that rebuild and check it.",
    },
]

# Markdown files that are not shown as their own page, and why.
NOT_SHOWN = {
    "AGENTS.md": "Not reader content: writing rules for people and tools that edit the repo.",
    "data/exports/BACKFILL-QUEUE.md": "Not reader content: a log of the Drive sync job.",
    "data/exports/notebooklm/INDEX.md": "Not reader content: a file index for the NotebookLM export.",
}
BUNDLE_RE = re.compile(r"data/exports/notebooklm/(.+)-notebooklm-source\.md$")


def _title(md: str, fallback: str) -> str:
    for line in md.split("\n"):
        m = re.match(r"^#\s+(.*)$", line.strip())
        if m:
            return m.group(1).strip()
    return fallback


def _strip_first_h1(md: str) -> str:
    out, done = [], False
    for line in md.split("\n"):
        if not done and re.match(r"^#\s+", line.strip()):
            done = True
            continue
        out.append(line)
    return "\n".join(out)


def collect() -> list[dict]:
    docs = []
    for g in GROUPS:
        files = sorted({p for pat in g["glob"] for p in ROOT.glob(pat)})
        for f in files:
            rel = f.relative_to(ROOT).as_posix()
            slug = f.name[:-3].replace(".brief", "") if g["key"] != "about" else "readme"
            slug = slug.replace("-clean-writeup", "")
            md = f.read_text(encoding="utf-8")
            docs.append({"group": g, "rel": rel, "slug": slug, "md": md, "title": inline(_title(md, slug)),
                         "plain_title": _title(md, slug), "href": f"library/{g['key']}/{slug}.html"})
    return docs


def inventory(docs: list[dict]) -> list[tuple[str, str, str]]:
    """Every .md file in the repo with the page that shows it and its status (for the PR table)."""
    shown = {d["rel"]: d for d in docs}
    by_slug = {(d["group"]["key"], d["slug"]): d for d in docs}
    rows = []
    for f in sorted(ROOT.rglob("*.md")):
        rel = f.relative_to(ROOT).as_posix()
        if rel.startswith((".git/", "node_modules/")):
            continue
        if rel in shown:
            rows.append((rel, shown[rel]["href"], "Shown, rendered as written, with a plain-words opening"))
        elif rel in NOT_SHOWN:
            rows.append((rel, "—", NOT_SHOWN[rel]))
        elif BUNDLE_RE.search(rel):
            slug = BUNDLE_RE.search(rel).group(1)
            a, b = by_slug.get(("surveys", slug)), by_slug.get(("summaries", slug))
            pages = " + ".join(x["href"] for x in (a, b) if x)
            rows.append((rel, pages, "Covered: this file is the survey and the summary joined into one file for NotebookLM"))
        else:
            rows.append((rel, "—", "Not shown"))
    return rows


def _opening(g: dict) -> str:
    return (f'<aside class="hk-here doc-open"><span class="hk-here__k">About this page</span>'
            f'<p>{escape(g["what"])} {escape(g["who"])} {escape(g["take"])}</p></aside>')


# A brief about one paper or one deployed system is that source's summary, kept as recorded. In other briefs,
# the lists of exemplar papers are kept as recorded. Both are marked data-record, so the plain-words check
# reads them for facts but not for sentence length.
RECORD_NOTE = {"papers": "Paper summary, as recorded", "systems": "System summary, as recorded"}


def mark_records(body_html: str, group_key: str) -> str:
    if group_key in RECORD_NOTE:
        return (f'<div data-record="{group_key}"><p class="hs-record">{RECORD_NOTE[group_key]}</p>'
                f'{body_html}</div>')
    return re.sub(r'(<h(\d)[^>]*>[^<]*, as recorded</h\2>\s*<ul>.*?</ul>)',
                  r'<div data-record="paper">\1</div>', body_html, flags=re.S)


def build_doc_page(page_shell: Callable, d: dict, nxt: dict | None, prev: dict | None) -> str:
    g = d["group"]
    body_html = mark_records(render(_strip_first_h1(d["md"]), h_shift=1), g["key"])
    nav = []
    if prev:
        nav.append(f'<a class="hk-btn hk-btn--line" href="../../{prev["href"]}" rel="prev">Previous: {prev["title"]}</a>')
    if nxt:
        nav.append(f'<a class="hk-btn" href="../../{nxt["href"]}" rel="next">Next: {nxt["title"]}</a>')
    nav.append('<a class="hk-btn hk-btn--line" href="../index.html">Back to the library</a>')
    body = f"""
    <p class="hk-kicker"><span>Library</span><span>{escape(g['name'])}</span></p>
    <h1 class="doc-title">{d['title']}</h1>
    {_opening(g)}
    <p class="doc-src">Source file: <code>{escape(d['rel'])}</code>. The text below is shown as written in that file.</p>
    <article class="prose">{body_html}</article>
    <nav class="next-step" aria-label="Where to go next">{''.join(nav)}</nav>
    """
    return page_shell(d["plain_title"], "library", body, depth=2)


def build_library_index(page_shell: Callable, docs: list[dict], drawing: str) -> str:
    sections = []
    for g in GROUPS:
        items = [d for d in docs if d["group"] is g]
        if not items:
            continue
        li = [f'<li><a href="{g["key"]}/{d["slug"]}.html">{d["title"]}</a></li>' for d in items]
        count = f"{len(items)} document" + ("" if len(items) == 1 else "s")
        if len(li) > 8:
            lis = (''.join(li[:6]) + '</ul><details class="hk-fold"><summary><span>Show all '
                   + f'{count} in this group</span></summary><div class="hk-fold__body"><ul class="lib-list">' + ''.join(li[6:]) + '</ul></div></details><ul class="lib-list">')
        else:
            lis = "".join(li)
        sections.append(
            f'<section class="lib-group" id="{g["key"]}"><h2>{escape(g["name"])} <span class="lib-n">· {count}</span></h2>'
            f'<p class="lead">{escape(g["what"])} {escape(g["who"])}</p><ul class="lib-list">{lis}</ul></section>'
        )
    sections = [x.replace('<ul class="lib-list"></ul>', '') for x in sections]
    total = len(docs)
    body = f"""
    <p class="hk-kicker"><span>Library</span><span>Every write-up</span></p>
    <h1>The library: <em>every written report in the atlas</em></h1>
    <p class="lead">This page lists every written report in the atlas, {total} in all. They are grouped from the longest surveys down to one-page briefs. Pick a group, then open any document to read it in full.</p>
    <div class="fig-row fig-row--solo">{drawing}</div>
    {''.join(sections)}
    <nav class="next-step" aria-label="Where to go next"><a class="hk-btn" href="surveys/{docs[0]['slug']}.html">Start with the first deep survey</a><a class="hk-btn hk-btn--line" href="../index.html">Back to the landscape</a></nav>
    """
    return page_shell("Library", "library", body, depth=1)


def build_all(page_shell: Callable, publish_dir: Path, drawing: str) -> list[dict]:
    docs = collect()
    for g in GROUPS:
        items = [d for d in docs if d["group"] is g]
        for k, d in enumerate(items):
            out = publish_dir / d["href"]
            out.parent.mkdir(parents=True, exist_ok=True)
            nxt = items[k + 1] if k + 1 < len(items) else None
            prev = items[k - 1] if k > 0 else None
            out.write_text(build_doc_page(page_shell, d, nxt, prev), encoding="utf-8")
    (publish_dir / "library" / "index.html").write_text(build_library_index(page_shell, docs, drawing), encoding="utf-8")
    return docs
