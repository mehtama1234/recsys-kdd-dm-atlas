"""Additional interactive pages for recsys-kdd-dm-atlas:
1. compare.html - Side-by-Side System / Paper / Subtheme Comparator (all 86 MML briefs)
2. tracks.html  - 3 Guided Role Learning Tracks (Beginner, Production Engineer, Researcher)
3. hub.html     - Cross-Field AI Hub connecting Vision, Graphics, Speech, Robotics & RecSys/KDD/DM
"""

from __future__ import annotations

from typing import Callable


def build_compare_page(page_shell: Callable, esc: Callable) -> str:
    body = """
    <h1>Compare any two systems, papers or subthemes</h1>
    <p class="lead">Pick any two of the <strong>86 draft guides</strong> and see them side by side. <span class="badge">Measured</span> You can compare what changed, which basic limit each one hits, the results reported and where each one fails.</p>

    <div class="badge-row" style="margin-bottom:0.9rem;">
      <span class="meta" style="font-weight:700;">Quick comparisons:</span>
      <button type="button" class="badge preset-btn" data-a="deployed_system:meta-hstu" data-b="deployed_system:kuaishou-onerec" style="cursor:pointer;">Meta HSTU vs. Kuaishou OneRec</button>
      <button type="button" class="badge preset-btn" data-a="deployed_system:meituan-mtgr" data-b="deployed_system:meta-hstu" style="cursor:pointer;">Meituan MTGR vs. Meta HSTU</button>
      <button type="button" class="badge preset-btn" data-a="deployed_system:google-tiger" data-b="deployed_system:bytedance-monolith" style="cursor:pointer;">Google TIGER vs. ByteDance Monolith</button>
      <button type="button" class="badge preset-btn" data-a="research_paper:judge-reporting" data-b="research_paper:true" style="cursor:pointer;">Judge Reporting vs. TRUE</button>
      <button type="button" class="badge preset-btn" data-a="deployed_system:doordash-uber-marketplace" data-b="deployed_system:airbnb-search-ranking" style="cursor:pointer;">DoorDash/Uber vs. Airbnb</button>
    </div>

    <div class="controls" style="display:grid;grid-template-columns:1fr 1fr;gap:0.8rem;">
      <label class="meta">Item A<br><select id="cmp-a" style="width:100%;margin-top:0.25rem;"></select></label>
      <label class="meta">Item B<br><select id="cmp-b" style="width:100%;margin-top:0.25rem;"></select></label>
    </div>

    <div class="table-wrap" id="cmp-table">
      <div class="meta">Loading 86 guides...</div>
    </div>

    <script>
    (async function(){
      const packets = await (await fetch('mml-packets.json')).json();
      const selA = document.getElementById('cmp-a'), selB = document.getElementById('cmp-b'), out = document.getElementById('cmp-table');
      function esc(s){ return (s||'').replace(/[&<>"]/g, c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c])); }
      const kindLabel = {conference_topic:'Subtheme', deployed_system:'Deployed System', research_paper:'Full Paper'};
      const opts = packets.map(p => `<option value="${esc(p.id)}">[${kindLabel[p.kind]||p.kind}] ${esc(p.title)}</option>`).join('');
      selA.innerHTML = opts; selB.innerHTML = opts;
      selA.value = 'deployed_system:meta-hstu';
      selB.value = 'deployed_system:kuaishou-onerec';

      function render(){
        const a = packets.find(p => p.id === selA.value) || packets[0];
        const b = packets.find(p => p.id === selB.value) || packets[1];
        const rows = [
          ['Type', kindLabel[a.kind]||a.kind, kindLabel[b.kind]||b.kind],
          ['Fundamental Limit', `<code>${esc(a.why_ladder.fundamental_limit)}</code>`, `<code>${esc(b.why_ladder.fundamental_limit)}</code>`],
          ['Everyday Question', esc(a.mml.layer_1.question_and_purpose), esc(b.mml.layer_1.question_and_purpose)],
          ['Plain Answer (Layer 1)', esc(a.mml.layer_1.layer_1_plain_answer), esc(b.mml.layer_1.layer_1_plain_answer)],
          ['When It Changes', esc(a.mml.layer_1.answer_changing_condition), esc(b.mml.layer_1.answer_changing_condition)],
          ['1. What Changed', esc(a.why_ladder.what_changed), esc(b.why_ladder.what_changed)],
          ['2. Why It Helps', esc(a.why_ladder.why_it_helps), esc(b.why_ladder.why_it_helps)],
          ['4. Where you see it', esc(a.why_ladder.simple_picture), esc(b.why_ladder.simple_picture)],
          ['5. Disproof Test', esc(a.why_ladder.disproof_test), esc(b.why_ladder.disproof_test)],
          ['Reported Evidence', (a.mml.layer_3.evidence.supported_claims||[]).map(x=>`• ${esc(x)}`).join('<br>'), (b.mml.layer_3.evidence.supported_claims||[]).map(x=>`• ${esc(x)}`).join('<br>')],
          ['Known Limits', (a.mml.layer_3.evidence.boundaries_and_limits||[]).map(x=>`• ${esc(x)}`).join('<br>'), (b.mml.layer_3.evidence.boundaries_and_limits||[]).map(x=>`• ${esc(x)}`).join('<br>')],
        ];
        out.innerHTML = `<table>
          <thead><tr><th style="width:18%;">Dimension</th><th style="width:41%;">${esc(a.title)}</th><th style="width:41%;">${esc(b.title)}</th></tr></thead>
          <tbody>${rows.map(r=>`<tr><td><strong>${r[0]}</strong></td><td>${r[1]}</td><td>${r[2]}</td></tr>`).join('')}</tbody>
        </table>`;
      }
      selA.addEventListener('change', render);
      selB.addEventListener('change', render);
      document.querySelectorAll('.preset-btn').forEach(btn => btn.addEventListener('click', () => {
        selA.value = btn.dataset.a; selB.value = btn.dataset.b; render();
      }));
      render();
    })();
    </script>
    """
    return page_shell("Compare Any Two", "compare", body)


def build_tracks_page(page_shell: Callable, esc: Callable) -> str:
    tracks = [
        (
            "beginner",
            "Track 1: New to RecSys, Search & Data Mining",
            "Start with zero background. Build clean mental models in plain words before touching technical terms.",
            "var(--ink)",
            [
                ("b1", "Browse the 9 Pillars on the Landscape page", "index.html", "See the whole field as 9 simple building blocks."),
                ("b2", "Play with the 6 Live Toy Experiments", "labs.html", "Move the sliders to see shelf codes, funnels, and feedback loops live."),
                ("b3", "Read Dense & Hybrid Retrieval + RAG (Plain Layer 1)", "pillars/retrieval-search-ranking.html#dense-hybrid-retrieval", "Understand how fast search finds meaning in milliseconds."),
                ("b4", "Read Generative Recommendation & Semantic IDs", "pillars/recommender-systems-personalization.html#generative-recommendation-semantic-ids", "See why shared shelf codes beat random IDs on new items."),
                ("b5", "Try 3 Transfer Puzzles in the Practice Room", "studio.html", "Test your understanding and check yourself against the rubric."),
                ("b6", "Explore the Cross-Field AI Hub", "hub.html", "See how these same 6 limits appear in Vision, Speech, and Robotics."),
            ],
        ),
        (
            "engineer",
            "Track 2: Production ML & Systems Engineer",
            "Focus on what actually ships at scale, what breaks in production, and which big-tech tricks to skip.",
            "var(--ink)",
            [
                ("e1", "Run the 'What Should I Build?' Picker for your real stack", "advisor.html", "Get a tailored stack, anti-pattern warnings, and first tests."),
                ("e2", "Compare Meta HSTU vs. Kuaishou OneRec vs. Meituan MTGR", "compare.html", "Contrast compute scaling, unified generation, and retained cross features."),
                ("e3", "Run the Switchback & Continuous Retraining Labs", "labs.html#lab-boundary", "See fake +43% user-A/B lifts and daily retraining neutralization."),
                ("e4", "Study the Industry & Industrial Lab Radar", "industry.html", "Inspect all 18 deployed production systems with explicit limits."),
                ("e5", "Read Multi-Stage Cascade Calibration & GPU Serving", "pillars/systems-scaling-production-infra.html#low-latency-gpu-edge-serving", "Master latency, caching, and pre-ranker alignment."),
                ("e6", "Check the Weekly Signal Radar", "radar.html", "Scan the latest engineering posts from Netflix, Meta, NVIDIA, Amazon, Pinterest."),
            ],
        ),
        (
            "researcher",
            "Track 3: PhD & Research Scientist",
            "Focus on 2022–2026 breakout velocity, evaluation validity, falsification tests, and open research bets.",
            "var(--ink)",
            [
                ("r1", "Inspect the 2022–2026 Multi-Year Trend Atlas", "trends.html", "Find Breakout vs. Plateauing subthemes and Industry-Led vs. Academia-Led gaps."),
                ("r2", "Read Convergent Validity, ReDial & Rogan–Gladen Judge Reporting", "mml.html", "Filter by '20 Audited Full-Paper Reviews' to inspect exact methodological limits."),
                ("r3", "Run the Rogan–Gladen Calibration Lab & Proof Pack", "labs.html#lab-sample", "Verify why raw LLM-judge rates mislead and how finite m widens CIs."),
                ("r4", "Compare BONSAI, Scaling View, DIGER & TCA4Rec", "compare.html", "Contrast four audited 2026 full papers on generative recommendation."),
                ("r5", "Complete Human Meaning Review on 5 Draft Guides", "studio.html", "Switch to Meaning-Review mode and export a signed ledger JSON."),
                ("r6", "Audit Methodology & Coverage Boundaries", "methodology.html", "Inspect exact corpus counts, deduplication rules, and API bounds."),
            ],
        ),
    ]

    track_html = []
    for tid, title, desc, color, steps in tracks:
        items = "".join(
            f"""
            <label style="display:flex;gap:0.65rem;align-items:flex-start;padding:0.55rem 0;border-bottom:1px solid var(--line);cursor:pointer;">
              <input type="checkbox" class="tr-cb" data-track="{tid}" data-step="{sid}" style="margin-top:0.25rem;">
              <div>
                <a href="{esc(href)}" style="font-weight:600;color:var(--ink);text-decoration:none;">{esc(label)} →</a>
                <div class="meta">{esc(note)}</div>
              </div>
            </label>
            """
            for sid, label, href, note in steps
        )
        track_html.append(
            f"""
            <section class="card" style="border-top:3px solid {color};">
              <div style="display:flex;justify-content:space-between;align-items:center;">
                <h2 style="margin:0;border:none;padding:0;font-size:1.2rem;">{esc(title)}</h2>
                <span class="badge" id="prog-{tid}">0 / {len(steps)}</span>
              </div>
              <div class="meta">{esc(desc)}</div>
              <div class="bar-track"><div class="bar-fill" id="bar-{tid}" style="width:0%;background:{color};"></div></div>
              <div>{items}</div>
            </section>
            """
        )

    body = f"""
    <h1>3 guided learning paths</h1>
    <p class="lead">Follow a step-by-step path for your role. Tick each step as you finish it. Your progress saves in your browser.</p>
    <div class="grid-3">{''.join(track_html)}</div>
    <script>
    (function(){{
      const KEY = 'recsys_kdd_dm_tracks_v1';
      let done = {{}};
      try {{ done = JSON.parse(localStorage.getItem(KEY) || '{{}}'); }} catch(e){{ done = {{}}; }}
      const cbs = [...document.querySelectorAll('.tr-cb')];
      function update(){{
        const totals = {{}}, counts = {{}};
        cbs.forEach(cb => {{
          const t = cb.dataset.track, s = cb.dataset.step;
          totals[t] = (totals[t]||0) + 1;
          cb.checked = !!done[s];
          if(cb.checked) counts[t] = (counts[t]||0) + 1;
        }});
        Object.keys(totals).forEach(t => {{
          const c = counts[t]||0, tot = totals[t];
          document.getElementById('prog-'+t).textContent = `${{c}} / ${{tot}}`;
          document.getElementById('bar-'+t).style.width = `${{Math.round(100*c/tot)}}%`;
        }});
      }}
      cbs.forEach(cb => cb.addEventListener('change', () => {{
        done[cb.dataset.step] = cb.checked;
        localStorage.setItem(KEY, JSON.stringify(done));
        update();
      }}));
      update();
    }})();
    </script>
    """
    return page_shell("3 Guided Learning Tracks", "tracks", body)


def build_hub_page(page_shell: Callable, esc: Callable, cross_field: dict) -> str:
    eco_cards = []
    for e in cross_field.get("ecosystems") or []:
        ideas = "".join(f'<span class="badge">{esc(k)}</span>' for k in e["key_ideas"][:4])
        eco_cards.append(
            f"""
            <article class="card">
              <div style="display:flex;justify-content:space-between;align-items:flex-start;gap:0.5rem;">
                <a class="card-title" href="{esc(e['url'])}" target="_blank" rel="noopener">{esc(e['field'])} ↗</a>
              </div>
              <div class="meta"><strong>Venues:</strong> {esc(e['venues'])}</div>
              <div class="meta"><strong>Coverage:</strong> {esc(e['scale'])}</div>
              <div class="badge-row">{ideas}</div>
            </article>
            """
        )

    transfer_rows = []
    for t in cross_field.get("cross_field_transfers") or []:
        transfer_rows.append(
            f"""
            <tr>
              <td><strong>{esc(t['idea'])}</strong><div class="badge-row" style="margin-top:0.3rem;"><span class="badge scaling">{esc(t['limit'])}</span></div></td>
              <td>{esc(t['origin'])}</td>
              <td>{esc(t['recsys_kdd'])}</td>
              <td>{esc(t['other_fields'])}</td>
              <td>{esc(t['shared_failure'])}</td>
            </tr>
            """
        )

    body = f"""
    <h1>Ideas shared across AI fields: <em>vision, graphics, speech, robotics and recommendation</em></h1>
    <p class="lead">Ideas often move from one research field to another. This hub links all <strong>{len(cross_field.get('ecosystems') or [])} conference sites</strong> in this workspace. <span class="badge">Measured</span> It shows how six core ideas appear in several fields, under the same 6 basic limits.</p>

    <h2>Connected Live Conference Atlases</h2>
    <div class="grid-3">{''.join(eco_cards)}</div>

    <h2>How 6 Big Ideas Jump Across AI Fields</h2>
    <div class="table-wrap">
      <table>
        <thead>
          <tr><th>Idea &amp; Fundamental Limit</th><th>Where It Started</th><th>In RecSys · KDD · Data Mining</th><th>In Vision · Speech · Graphics · Robotics</th><th>Shared Failure Mode</th></tr>
        </thead>
        <tbody>{''.join(transfer_rows)}</tbody>
      </table>
    </div>
    """
    return page_shell("Cross-Field AI Hub", "hub", body)
