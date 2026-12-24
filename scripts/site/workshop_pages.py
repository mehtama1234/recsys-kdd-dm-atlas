"""Interactive Workshop pages for recsys-kdd-dm-atlas:
1. labs.html    - 6 Live Interactive Toy Experiments (one per Fundamental Limit)
2. studio.html  - Practice Room (86 Transfer Puzzles) & Meaning-Review Sign-Off Studio
3. advisor.html - Plain-English "What Should I Build?" Constraint Picker
4. radar.html   - Weekly Signal Radar ("What Changed This Week")
"""

from __future__ import annotations

from typing import Callable

import house as H


def build_labs_page(page_shell: Callable, esc: Callable, proofs: dict | None = None) -> str:
    proof_rows = "".join(
        f"""
        <tr>
          <td><strong>{esc(p['title'])}</strong><div class="badge-row" style="margin-top:0.25rem;"><span class="badge scaling">{esc(p['limit'])}</span></div></td>
          <td>{esc(p['takeaway'])}</td>
          <td><code>{esc(p['command'])}</code></td>
        </tr>
        """
        for p in ((proofs or {}).get("proofs") or [])
    )
    proof_section = f"""
    <h2>What the six Python simulations found</h2>
    <p class="lead">Each experiment above also has a Python simulation. A simulation is a small program that makes up data by fixed rules and measures what happens. Each one uses a fixed random seed (42), so it gives the same result every time. The repo runs all six on every change through GitHub Actions, its automatic build service. These results are Simulated: they come from made-up data, not from real systems.</p>
    <p class="fig-note">Run them yourself with <code>python3 scripts/proofs/run_all_proofs.py</code>.</p>
    <div class="table-wrap" style="margin-bottom:2rem;">
      <table>
        <thead><tr><th>Simulation and the limit it shows</th><th>Simulated result (seed 42)</th><th>Command to run it</th></tr></thead>
        <tbody>{proof_rows}</tbody>
      </table>
    </div>
    """ if proof_rows else ""

    info = next((p for p in ((proofs or {}).get("proofs") or []) if p.get("id") == "proof_information"), None)
    if info:
        m = info["metrics"]
        rows = [("Fresh shelf codes", m["fresh_shelf_code_hit5_pct"]), ("Stale codebook, day 30", m["stale_codebook_day30_hit5_pct"]),
                ("Flat random IDs", m["flat_random_id_hit5_pct"])]
        proof_chart = H.chart_figure(
            "How often the right item is in the top 5, for brand-new items",
            H.bar_chart([(n, v, f"{v:.1f}%") for n, v in rows], 100.0, "Top-5 hit rate on brand-new items, out of 100%"),
            "Simulated", 2, "Lab 1 proof run, bars out of 100%",
            "From data/proofs.json, written by scripts/proofs/run_all_proofs.py with seed 42.",
        )
    else:
        proof_chart = '<div class="hk-zone"><span><b>Not run.</b> The proof pack has no output yet.</span></div>'
    head = f"""
    <p class="hk-kicker"><span>Labs</span><span>Runs in your browser</span></p>
    <h1>Six small experiments <em>you can run in your browser</em></h1>
    <div class="opening">
      <p class="lead">Each experiment shows one of the six basic limits that the guides explain. You move the sliders, and a simple model in the page redraws the result at once. Nothing is sent anywhere, and no special hardware is needed.</p>
      <p class="lead">This page is for anyone who wants to see a limit happen. You will see how each limit changes a result, and what the repo's Python simulations found for the same six questions.</p>
    </div>
    <div class="fig-row">{H.labs_drawing()}{proof_chart}</div>
"""
    body = head + """

    <div class="grid-2">
      <!-- LAB 1: INFORMATION -->
      <section class="card" id="lab-information">
        <div class="badge-row">
          <span class="badge scaling">Limit 1: missing information</span>
          <a class="badge" href="pillars/recommender-systems-personalization.html#generative-recommendation-semantic-ids">Guide: item codes →</a>
        </div>
        <h3 style="margin:0.2rem 0;">Item codes that share a start, or random item numbers</h3>
        <div class="meta">A new item gets a code. Similar items get codes that start the same way. The system can then guess who will like a new item. A random number gives it nothing to go on. The code list goes out of date when many new items arrive between updates.</div>
        <div style="display:grid;gap:0.45rem;margin:0.5rem 0;font-size:var(--t-label);">
          <label>Share of items that are new each day: <strong id="l1-churn-v">12%</strong>
            <input id="l1-churn" type="range" min="1" max="35" value="12" style="width:100%;">
          </label>
          <label>Days between updates of the code list: <strong id="l1-ref-v">14 days</strong>
            <input id="l1-ref" type="range" min="1" max="30" value="14" style="width:100%;">
          </label>
          <label>How well an item's description predicts who likes it: <strong id="l1-trait-v">75%</strong>
            <input id="l1-trait" type="range" min="20" max="95" value="75" style="width:100%;">
          </label>
        </div>
        <p class="lab-key" id="l1-key"></p>
        <svg id="l1-svg" width="100%" height="150" viewBox="0 0 420 150" style="background:var(--surface-alt);border-radius:var(--r);"></svg>
        <div id="l1-out" class="meta"></div>
      </section>

      <!-- LAB 2: FEEDBACK OR DELAY -->
      <section class="card" id="lab-feedback">
        <div class="badge-row">
          <span class="badge scaling">Limit 2: feedback or delay</span>
          <a class="badge" href="pillars/systems-scaling-production-infra.html#continuous-training-freshness-feedback">Guide: daily retraining →</a>
        </div>
        <h3 style="margin:0.2rem 0;">Daily retraining undoes a push for variety</h3>
        <div class="meta">This repeats a YouTube Music finding. The app shows more varied songs, and on day 2 the share of varied plays goes up. The model retrains every day on what people played. Each day it learns around the push, and the gain shrinks.</div>
        <div style="display:grid;gap:0.45rem;margin:0.5rem 0;font-size:var(--t-label);">
          <label>Extra variety added when songs are shown: <strong id="l2-boost-v">30%</strong>
            <input id="l2-boost" type="range" min="5" max="60" value="30" style="width:100%;">
          </label>
          <label>How fast the daily retraining undoes it: <strong id="l2-speed-v">0.18</strong>
            <input id="l2-speed" type="range" min="2" max="40" value="18" style="width:100%;">
          </label>
          <label>How much listeners prefer songs they know: <strong id="l2-fam-v">70%</strong>
            <input id="l2-fam" type="range" min="20" max="95" value="70" style="width:100%;">
          </label>
        </div>
        <p class="lab-key" id="l2-key"></p>
        <svg id="l2-svg" width="100%" height="150" viewBox="0 0 420 150" style="background:var(--surface-alt);border-radius:var(--r);"></svg>
        <div id="l2-out" class="meta"></div>
      </section>

      <!-- LAB 3: BOUNDARY CONSTRAINT -->
      <section class="card" id="lab-boundary">
        <div class="badge-row">
          <span class="badge scaling">Limit 3: a fixed constraint</span>
          <a class="badge" href="pillars/causal-auctions-ads-marketplaces.html#two-sided-marketplaces-creator-economics">Guide: two-sided marketplaces →</a>
        </div>
        <h3 style="margin:0.2rem 0;">A delivery test with shared couriers: split by user, or by time</h3>
        <div class="meta">Leave the real rise in orders at 0%. The test that splits users into two groups still reports a win. It does so because the test group takes couriers away from the other group. The test that switches the whole city between versions by time does not.</div>
        <div style="display:grid;gap:0.45rem;margin:0.5rem 0;font-size:var(--t-label);">
          <label>How short of couriers the city is: <strong id="l3-tight-v">80%</strong>
            <input id="l3-tight" type="range" min="10" max="98" value="80" style="width:100%;">
          </label>
          <label>How much sooner the test group gets a courier: <strong id="l3-edge-v">25%</strong>
            <input id="l3-edge" type="range" min="0" max="50" value="25" style="width:100%;">
          </label>
          <label>Real rise in orders across the whole city: <strong id="l3-true-v">0%</strong>
            <input id="l3-true" type="range" min="0" max="15" value="0" style="width:100%;">
          </label>
        </div>
        <div id="l3-bars" style="display:grid;gap:0.55rem;margin:0.5rem 0;"></div>
        <div id="l3-out" class="meta"></div>
      </section>

      <!-- LAB 4: SAMPLE SUPPORT -->
      <section class="card" id="lab-sample">
        <div class="badge-row">
          <span class="badge scaling">Limit 4: too few examples</span>
          <a class="badge" href="mml.html">Guide: the guides page →</a>
        </div>
        <h3 style="margin:0.2rem 0;">Correcting an automatic grader (the Rogan–Gladen formula)</h3>
        <div class="meta">An AI model grades answers as pass or fail. Its raw pass rate is wrong when it makes mistakes. People check a sample of answers by hand to measure those mistakes. The Rogan–Gladen formula uses that sample to correct the rate. With few hand checks, or a grader that errs often, the range of possible true rates gets very wide.</div>
        <div style="display:grid;gap:0.45rem;margin:0.5rem 0;font-size:var(--t-label);">
          <label>Pass rate the grader reports (p̂): <strong id="l4-p-v">80%</strong>
            <input id="l4-p" type="range" min="20" max="95" value="80" style="width:100%;">
          </label>
          <label>Share of truly good answers the grader passes (q₁): <strong id="l4-q1-v">85%</strong>
            <input id="l4-q1" type="range" min="55" max="98" value="85" style="width:100%;">
          </label>
          <label>Share of truly bad answers the grader fails (q₀): <strong id="l4-q0-v">72%</strong>
            <input id="l4-q0" type="range" min="55" max="98" value="72" style="width:100%;">
          </label>
          <label>Answers people check by hand (m): <strong id="l4-m-v">150</strong>
            <input id="l4-m" type="range" min="30" max="1000" step="10" value="150" style="width:100%;">
          </label>
        </div>
        <div id="l4-out" style="background:var(--surface-alt);padding:0.75rem;border-radius:8px;font-size:var(--t-label);"></div>
      </section>

      <!-- LAB 5: WAITING OR MOVEMENT -->
      <section class="card" id="lab-waiting">
        <div class="badge-row">
          <span class="badge scaling">Limit 5: waiting or movement</span>
          <a class="badge" href="pillars/retrieval-search-ranking.html#multi-stage-cascade-ranking">Guide: ranking in stages →</a>
        </div>
        <h3 style="margin:0.2rem 0;">When the first filter and the final pick want different things</h3>
        <div class="meta">A video app first cuts 10,000 videos to a short list, ranked by likely clicks. A second step then picks by likely watch time. When clicks and watch time disagree, the first step throws away the best videos. The second step never sees them.</div>
        <div style="display:grid;gap:0.45rem;margin:0.5rem 0;font-size:var(--t-label);">
          <label>Videos kept on the short list (out of 10,000): <strong id="l5-k-v">200</strong>
            <input id="l5-k" type="range" min="20" max="1000" step="20" value="200" style="width:100%;">
          </label>
          <label>How often the first filter and the final goal agree: <strong id="l5-align-v">45%</strong>
            <input id="l5-align" type="range" min="10" max="98" value="45" style="width:100%;">
          </label>
        </div>
        <div id="l5-bars" style="display:grid;gap:0.55rem;margin:0.5rem 0;"></div>
        <div id="l5-out" class="meta"></div>
      </section>

      <!-- LAB 6: INCENTIVE OR PROXY GAP -->
      <section class="card" id="lab-proxy">
        <div class="badge-row">
          <span class="badge scaling">Limit 6: a gap between the measure and the goal</span>
          <a class="badge" href="pillars/causal-auctions-ads-marketplaces.html#causal-discovery-uplift">Guide: who a coupon changes →</a>
        </div>
        <h3 style="margin:0.2rem 0;">Coupons: people who would buy anyway, or people a coupon changes</h3>
        <div class="meta">A shop sends coupons to the people most likely to buy. Many of them use the coupon, so the numbers look good. But many would have bought at full price. The shop gives away money on each of those orders.</div>
        <div style="display:grid;gap:0.45rem;margin:0.5rem 0;font-size:var(--t-label);">
          <label>Share of the people sent coupons who would buy anyway: <strong id="l6-sure-v">70%</strong>
            <input id="l6-sure" type="range" min="20" max="90" value="70" style="width:100%;">
          </label>
          <label>Coupon value per order ($): <strong id="l6-disc-v">$10</strong>
            <input id="l6-disc" type="range" min="2" max="25" value="10" style="width:100%;">
          </label>
          <label>Profit on a full-price order ($): <strong id="l6-marg-v">$30</strong>
            <input id="l6-marg" type="range" min="15" max="60" value="30" style="width:100%;">
          </label>
        </div>
        <div id="l6-bars" style="display:grid;gap:0.55rem;margin:0.5rem 0;"></div>
        <div id="l6-out" class="meta"></div>
      </section>
    </div>

    <script>
    (function(){
      function lineSvg(svgEl, series, yMax, labels){
        const w=420, h=150, pad=24;
        let html = `<line x1="${pad}" y1="${h-pad}" x2="${w-10}" y2="${h-pad}" style="stroke:var(--line-strong)" />`;
        series.forEach(s => {
          const pts = s.vals.map((v,i)=>{
            const x = pad + i*(w-pad-14)/(s.vals.length-1);
            const y = (h-pad) - (Math.max(0,Math.min(yMax,v))/yMax)*(h-2*pad);
            return `${x.toFixed(1)},${y.toFixed(1)}`;
          }).join(' ');
          html += `<polyline fill="none" style="stroke:${s.dash?'var(--mute)':'var(--ink)'}" stroke-width="2.4"${s.dash?' stroke-dasharray="6 5"':''} points="${pts}" />`;
        });
        svgEl.innerHTML = html;
        const key = document.getElementById(svgEl.id.replace('-svg','-key'));
        if (key) key.textContent = labels;
      }
      function barRow(label, pct, color, txt){
        return `<div><div style="display:flex;justify-content:space-between;font-size:var(--t-label);"><span>${label}</span><strong>${txt}</strong></div>
        <div class="bar-track"><div class="bar-fill" style="width:${Math.max(2,Math.min(100,pct))}%;background:${color};"></div></div></div>`;
      }

      // Lab 1: Information / Shelf Codes vs Random IDs
      function runL1(){
        const churn = +document.getElementById('l1-churn').value / 100;
        const ref = +document.getElementById('l1-ref').value;
        const trait = +document.getElementById('l1-trait').value / 100;
        document.getElementById('l1-churn-v').textContent = Math.round(churn*100)+'%';
        document.getElementById('l1-ref-v').textContent = ref+' days';
        document.getElementById('l1-trait-v').textContent = Math.round(trait*100)+'%';
        const flat=[], sem=[];
        for(let d=0; d<30; d++){
          const sinceRef = d % ref;
          const flatHit = Math.max(8, 62 * (1 - churn*1.6));
          const drift = Math.exp(-churn * sinceRef * 0.45);
          const semHit = Math.max(10, 62 * (0.35 + 0.65 * trait) * drift + 8);
          flat.push(flatHit); sem.push(semHit);
        }
        lineSvg(document.getElementById('l1-svg'), [{vals:sem},{vals:flat,dash:true}], 80, 'Solid line: shelf codes (Semantic IDs) · Dashed line: flat random IDs');
        const avgS = (sem.reduce((a,b)=>a+b,0)/30).toFixed(1), avgF = (flat.reduce((a,b)=>a+b,0)/30).toFixed(1);
        document.getElementById('l1-out').innerHTML = `30-day avg cold-start hit rate: <strong>${avgS}%</strong> (Shelf Codes) vs <strong>${avgF}%</strong> (Random IDs). Notice the sawtooth drops when refresh interval is long under high churn.`;
      }

      // Lab 2: Feedback / Continuous Training Neutralization
      function runL2(){
        const boost = +document.getElementById('l2-boost').value;
        const speed = +document.getElementById('l2-speed').value / 100;
        const fam = +document.getElementById('l2-fam').value / 100;
        document.getElementById('l2-boost-v').textContent = boost+'%';
        document.getElementById('l2-speed-v').textContent = speed.toFixed(2);
        document.getElementById('l2-fam-v').textContent = Math.round(fam*100)+'%';
        const base = 22;
        const div = [], refLine = [];
        for(let d=0; d<28; d++){
          const decay = Math.exp(-speed * fam * d * 0.9);
          div.push(base + boost * decay);
          refLine.push(base);
        }
        lineSvg(document.getElementById('l2-svg'), [{vals:div},{vals:refLine,dash:true}], 90, 'Solid line: variety share over 28 days · Dashed line: level without the boost');
        document.getElementById('l2-out').innerHTML = `Day 2 variety: <strong>${div[1].toFixed(1)}%</strong> (+${(div[1]-base).toFixed(1)} pts) → Day 21: <strong>${div[20].toFixed(1)}%</strong> (+${(div[20]-base).toFixed(1)} pts). Daily updates quietly undo ${Math.round(100*(1-(div[20]-base)/boost))}% of the serving tweak.`;
      }

      // Lab 3: Boundary Constraint / Switchback vs User A/B
      function runL3(){
        const tight = +document.getElementById('l3-tight').value / 100;
        const edge = +document.getElementById('l3-edge').value / 100;
        const trueLift = +document.getElementById('l3-true').value;
        document.getElementById('l3-tight-v').textContent = Math.round(tight*100)+'%';
        document.getElementById('l3-edge-v').textContent = Math.round(edge*100)+'%';
        document.getElementById('l3-true-v').textContent = trueLift+'%';
        const stolen = tight * edge * 36;
        const userAB = trueLift + stolen;
        const switchback = trueLift;
        document.getElementById('l3-bars').innerHTML =
          barRow('User-Level A/B Reported Lift (Biased)', userAB*3, 'var(--mute)', `+${userAB.toFixed(1)}%`) +
          barRow('Whole-City Switchback Lift (True Net)', switchback*3, 'var(--ink)', `+${switchback.toFixed(1)}%`);
        document.getElementById('l3-out').innerHTML = `Fake lift from stealing control's couriers: <strong>+${stolen.toFixed(1)}%</strong>. Even with 0% real demand gain, user-level A/B reports a false launch win.`;
      }

      // Lab 4: Sample Support / Rogan-Gladen
      function runL4(){
        const p = +document.getElementById('l4-p').value / 100;
        const q1 = +document.getElementById('l4-q1').value / 100;
        const q0 = +document.getElementById('l4-q0').value / 100;
        const m = +document.getElementById('l4-m').value;
        document.getElementById('l4-p-v').textContent = Math.round(p*100)+'%';
        document.getElementById('l4-q1-v').textContent = Math.round(q1*100)+'%';
        document.getElementById('l4-q0-v').textContent = Math.round(q0*100)+'%';
        document.getElementById('l4-m-v').textContent = m;
        const denom = q0 + q1 - 1;
        const theta = Math.max(0, Math.min(1, (p + q0 - 1) / denom));
        const se = Math.sqrt((p*(1-p)/1000) + (q1*(1-q1) + q0*(1-q0))/(m*denom*denom));
        const lo = Math.max(0, (theta - 1.96*se)*100), hi = Math.min(100, (theta + 1.96*se)*100);
        document.getElementById('l4-out').innerHTML =
          `Raw judge pass rate: <strong>${(p*100).toFixed(1)}%</strong><br>` +
          `Adjusted true human rate (θ̂): <strong>${(theta*100).toFixed(1)}%</strong><br>` +
          `Honest 95% error range: <strong>[${lo.toFixed(1)}% , ${hi.toFixed(1)}%]</strong> (width ${(hi-lo).toFixed(1)} pts)`;
      }

      // Lab 5: Waiting / Funnel Alignment
      function runL5(){
        const k = +document.getElementById('l5-k').value;
        const align = +document.getElementById('l5-align').value / 100;
        document.getElementById('l5-k-v').textContent = k;
        document.getElementById('l5-align-v').textContent = Math.round(align*100)+'%';
        const survival = Math.min(99, 100 * (1 - Math.exp(-align * (k/140) * 1.45)));
        const dropped = 100 - survival;
        document.getElementById('l5-bars').innerHTML =
          barRow('Best final-goal items surviving pre-filter', survival, 'var(--ink)', `${survival.toFixed(1)}%`) +
          barRow('Lost at early hand-off (invisible to final picker)', dropped, 'var(--mute)', `${dropped.toFixed(1)}%`);
        document.getElementById('l5-out').innerHTML = `No matter how smart your final picker is, it can never rescue the <strong>${dropped.toFixed(1)}%</strong> of top items cut upstream.`;
      }

      // Lab 6: Proxy Gap / Uplift vs Likely Buyers
      function runL6(){
        const sure = +document.getElementById('l6-sure').value / 100;
        const disc = +document.getElementById('l6-disc').value;
        const marg = +document.getElementById('l6-marg').value;
        document.getElementById('l6-sure-v').textContent = Math.round(sure*100)+'%';
        document.getElementById('l6-disc-v').textContent = '$'+disc;
        document.getElementById('l6-marg-v').textContent = '$'+marg;
        const n = 1000;
        // Likely buyers: sure% would buy anyway (lose disc), 12% persuaded (gain marg-disc)
        const persuadableA = Math.max(0.05, (1 - sure) * 0.4);
        const netLikely = n * (persuadableA * (marg - disc) - sure * disc);
        // Uplift targeting: 20% sure-things, 42% persuadable
        const netUplift = n * (0.42 * (marg - disc) - 0.20 * disc);
        const scaleMax = Math.max(1000, Math.abs(netLikely), Math.abs(netUplift));
        document.getElementById('l6-bars').innerHTML =
          barRow('Target Likely Buyers (Net Profit Impact)', Math.max(4, (netLikely/scaleMax)*100), 'var(--mute)', `${netLikely>=0?'+':''}$${Math.round(netLikely).toLocaleString()}`) +
          barRow('Target Mind-Changers / Uplift (Net Profit Impact)', Math.max(4, (netUplift/scaleMax)*100), 'var(--ink)', `${netUplift>=0?'+':''}$${Math.round(netUplift).toLocaleString()}`);
        document.getElementById('l6-out').innerHTML = `Targeting likely buyers gives away <strong>$${Math.round(n*sure*disc).toLocaleString()}</strong> to people who were already buying.`;
      }

      ['l1-churn','l1-ref','l1-trait'].forEach(id=>document.getElementById(id).addEventListener('input',runL1));
      ['l2-boost','l2-speed','l2-fam'].forEach(id=>document.getElementById(id).addEventListener('input',runL2));
      ['l3-tight','l3-edge','l3-true'].forEach(id=>document.getElementById(id).addEventListener('input',runL3));
      ['l4-p','l4-q1','l4-q0','l4-m'].forEach(id=>document.getElementById(id).addEventListener('input',runL4));
      ['l5-k','l5-align'].forEach(id=>document.getElementById(id).addEventListener('input',runL5));
      ['l6-sure','l6-disc','l6-marg'].forEach(id=>document.getElementById(id).addEventListener('input',runL6));
      runL1(); runL2(); runL3(); runL4(); runL5(); runL6();
    })();
    </script>
    """
    next_step = """
    <nav class="next-step" aria-label="Where to go next">
      <a class="hk-btn" href="mml.html">Read the guide behind each limit</a>
      <a class="hk-btn hk-btn--line" href="advisor.html">Pick what to build for your own system</a>
    </nav>
    """
    return page_shell("6 Live Toy Experiments & Proof Pack", "labs", body + proof_section + next_step)


def build_studio_page(page_shell: Callable, esc: Callable) -> str:
    body = """
    <h1>Practise and review <em>all 86 guides</em></h1>
    <p class="lead">Test what you understand with puzzles that ask you to use an idea in a new setting. Or review the draft guides: accept, revise or reject each guide. Then download your signed review file. Everything saves in your browser.</p>

    <div class="kpi-grid" id="st-kpis">
      <div class="kpi"><div class="kpi-val" id="k-total">86</div><div class="kpi-lbl">Total validated guides</div></div>
      <div class="kpi"><div class="kpi-val" id="k-practiced">0</div><div class="kpi-lbl">Puzzles practiced</div></div>
      <div class="kpi"><div class="kpi-val" id="k-strong">0</div><div class="kpi-lbl">Self-graded Strong</div></div>
      <div class="kpi"><div class="kpi-val" id="k-reviewed">0</div><div class="kpi-lbl">Human Meaning-Reviewed</div></div>
    </div>

    <div class="controls">
      <select id="st-mode">
        <option value="practice">Mode: Transfer Puzzle Practice</option>
        <option value="review">Mode: Human Meaning-Review Sign-Off</option>
      </select>
      <select id="st-kind">
        <option value="">All 86 Guides</option>
        <option value="conference_topic">48 Subthemes</option>
        <option value="deployed_system">18 Deployed Industrial Systems</option>
        <option value="research_paper">20 Audited Full-Paper Reviews</option>
      </select>
      <select id="st-limit">
        <option value="">All 6 Fundamental Limits</option>
        <option value="information">information</option>
        <option value="waiting_or_movement">waiting_or_movement</option>
        <option value="feedback_or_delay">feedback_or_delay</option>
        <option value="sample_support">sample_support</option>
        <option value="boundary_constraint">boundary_constraint</option>
        <option value="incentive_or_proxy_gap">incentive_or_proxy_gap</option>
      </select>
      <button id="st-next" type="button" style="padding:0.45rem 0.9rem;border-radius:6px;border:1px solid var(--ink);background:var(--ink);color:var(--paper);font-weight:600;cursor:pointer;">Next Unfinished →</button>
      <button id="st-export" type="button" style="padding:0.45rem 0.9rem;border-radius:6px;border:1px solid var(--line);background:var(--surface-alt);color:var(--ink);font-weight:600;cursor:pointer;">Export Review Ledger JSON</button>
    </div>

    <div class="grid-2" style="grid-template-columns: 320px 1fr;">
      <aside class="card" style="max-height:680px;overflow-y:auto;padding:0.75rem;">
        <div class="meta" style="margin-bottom:0.4rem;">Pick a guide (<span id="st-list-cnt">86</span>)</div>
        <div id="st-list" style="display:grid;gap:0.35rem;"></div>
      </aside>
      <section class="card" id="st-stage">
        <div class="meta">Loading all 86 validated packets...</div>
      </section>
    </div>

    <script>
    (async function(){
      const packets = await (await fetch('mml-packets.json')).json();
      const STORAGE_KEY = 'recsys_kdd_dm_studio_v1';
      let state = {};
      try { state = JSON.parse(localStorage.getItem(STORAGE_KEY) || '{}'); } catch(e){ state = {}; }
      function save(){ localStorage.setItem(STORAGE_KEY, JSON.stringify(state)); updateKpis(); }

      const modeEl = document.getElementById('st-mode'), kindEl = document.getElementById('st-kind'),
            limitEl = document.getElementById('st-limit'), listEl = document.getElementById('st-list'),
            stageEl = document.getElementById('st-stage');
      let currentId = packets[0]?.id || '';

      function esc(s){ return (s||'').replace(/[&<>"]/g, c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c])); }
      function filtered(){
        return packets.filter(p =>
          (!kindEl.value || p.kind === kindEl.value) &&
          (!limitEl.value || p.why_ladder.fundamental_limit === limitEl.value)
        );
      }
      function updateKpis(){
        const vals = Object.values(state);
        document.getElementById('k-total').textContent = packets.length;
        document.getElementById('k-practiced').textContent = vals.filter(v => v.grade).length;
        document.getElementById('k-strong').textContent = vals.filter(v => v.grade === 'strong').length;
        document.getElementById('k-reviewed').textContent = vals.filter(v => v.decision).length;
      }
      function renderList(){
        const items = filtered();
        document.getElementById('st-list-cnt').textContent = items.length;
        listEl.innerHTML = items.map(p => {
          const st = state[p.id] || {};
          const tag = st.decision ? `[${st.decision}]` : (st.grade ? `[${st.grade}]` : '');
          const active = p.id === currentId ? 'background:var(--sand);border-color:var(--ink);' : '';
          return `<button type="button" data-id="${esc(p.id)}" style="text-align:left;padding:0.45rem 0.6rem;border:1px solid var(--line);border-radius:6px;background:var(--bg);cursor:pointer;${active}">
            <div style="font-weight:600;font-size:var(--t-label);color:var(--ink);">${esc(p.title)}</div>
            <div class="meta" style="font-size:var(--t-label);">${esc(p.why_ladder.fundamental_limit)} ${esc(tag)}</div>
          </button>`;
        }).join('');
        listEl.querySelectorAll('button').forEach(b => b.addEventListener('click', () => { currentId = b.dataset.id; renderList(); renderStage(); }));
      }
      function renderStage(){
        const p = packets.find(x => x.id === currentId) || filtered()[0];
        if(!p){ stageEl.innerHTML = '<div class="meta">No guides match this filter.</div>'; return; }
        currentId = p.id;
        const st = state[p.id] || {};
        const wl = p.why_ladder, l1 = p.mml.layer_1, l2 = p.mml.layer_2, l3 = p.mml.layer_3;

        if(modeEl.value === 'practice'){
          stageEl.innerHTML = `
            <div class="badge-row">
              <span class="badge scaling">${esc(wl.fundamental_limit)}</span>
              <span class="badge">${esc(p.kind)}</span>
              ${st.grade ? `<span class="badge breakout">Last grade: ${esc(st.grade)}</span>` : ''}
            </div>
            <h2 style="margin:0.3rem 0 0.5rem;border:none;padding:0;">${esc(p.title)}</h2>
            <div style="background:var(--surface-alt);padding:0.9rem;border-radius:8px;margin-bottom:0.8rem;">
              <div class="meta" style="font-weight:700;">Transfer Puzzle (Try answering in your own words first):</div>
              <p style="margin:0.4rem 0 0;">${esc(l2.transfer.puzzle)}</p>
            </div>
            <textarea id="st-ans" rows="4" placeholder="Write your reasoning here before revealing the rubric..." style="width:100%;padding:0.65rem;border:1px solid var(--line);border-radius:6px;font-family:inherit;font-size:var(--t-label);">${esc(st.answer || '')}</textarea>
            <div style="display:flex;flex-wrap:wrap;gap:0.5rem;margin:0.7rem 0;">
              <button id="st-reveal" type="button" style="padding:0.45rem 0.9rem;border-radius:6px;border:1px solid var(--ink);background:var(--ink);color:var(--paper);font-weight:600;cursor:pointer;">Reveal Rubric &amp; Plain Answer</button>
              <button class="grade-btn" data-g="strong" type="button" style="padding:0.45rem 0.8rem;border-radius:6px;border:1px solid var(--line-strong);background:var(--ok-bg);color:var(--ok);font-weight:600;cursor:pointer;">Self-Grade: Strong</button>
              <button class="grade-btn" data-g="partial" type="button" style="padding:0.45rem 0.8rem;border-radius:6px;border:1px solid var(--line-strong);background:var(--warn-bg);color:var(--warn);font-weight:600;cursor:pointer;">Partial</button>
              <button class="grade-btn" data-g="missed" type="button" style="padding:0.45rem 0.8rem;border-radius:6px;border:1px solid var(--line-strong);background:var(--card);color:var(--ink);font-weight:600;cursor:pointer;">Missed</button>
            </div>
            <div id="st-rubric" style="display:none;border-top:1px solid var(--line);padding-top:0.8rem;font-size:var(--t-label);">
              <p><strong>Strong:</strong> ${esc(l2.transfer.rubric.strong)}</p>
              <p><strong>Partial:</strong> ${esc(l2.transfer.rubric.partial)}</p>
              <p><strong>Misconception:</strong> ${esc(l2.transfer.rubric.misconception)}</p>
              <hr style="border:none;border-top:1px solid var(--line);margin:0.8rem 0;">
              <p><strong>Plain Answer (Layer 1):</strong> ${esc(l1.layer_1_plain_answer)}</p>
              <p><strong>When it changes:</strong> ${esc(l1.answer_changing_condition)}</p>
              <p><strong>Where you see it:</strong> ${esc(wl.simple_picture)}</p>
            </div>
          `;
          document.getElementById('st-ans').addEventListener('input', e => {
            state[p.id] = { ...(state[p.id]||{}), answer: e.target.value }; save();
          });
          document.getElementById('st-reveal').addEventListener('click', () => {
            document.getElementById('st-rubric').style.display = 'block';
          });
          stageEl.querySelectorAll('.grade-btn').forEach(btn => btn.addEventListener('click', () => {
            state[p.id] = { ...(state[p.id]||{}), grade: btn.dataset.g, graded_at: new Date().toISOString() };
            save(); renderList(); renderStage();
          }));
        } else {
          stageEl.innerHTML = `
            <div class="badge-row">
              <span class="badge plateau">${esc(p.review_status)}</span>
              <span class="badge scaling">${esc(wl.fundamental_limit)}</span>
              ${st.decision ? `<span class="badge breakout">Your decision: ${esc(st.decision)}</span>` : ''}
            </div>
            <h2 style="margin:0.3rem 0 0.5rem;border:none;padding:0;">${esc(p.title)}</h2>
            <div class="meta">Source: <code>${esc(p.provenance.source)}</code> · SHA-256 <code>${esc(p.provenance.sha256.slice(0,12))}</code></div>
            <p><strong>1. What changed:</strong> ${esc(wl.what_changed)}</p>
            <p><strong>2. Why it helps:</strong> ${esc(wl.why_it_helps)}</p>
            <p><strong>3. Fundamental limit (${esc(wl.fundamental_limit)}):</strong> ${esc(wl.why_that_matters)}</p>
            <p><strong>4. Where you see it:</strong> ${esc(wl.simple_picture)}</p>
            <p><strong>5. Disproof test:</strong> ${esc(wl.disproof_test)}</p>
            <p><strong>Layer 1 Plain Answer:</strong> ${esc(l1.layer_1_plain_answer)} <em>(${esc(l1.answer_changing_condition)})</em></p>
            <p><strong>Where you see it:</strong> ${esc(l2.familiar_situation)}</p>
            <p><strong>What this example does not show:</strong> ${esc(l2.what_analogy_does_not_preserve)}</p>
            <textarea id="st-note" rows="2" placeholder="Optional human review note..." style="width:100%;padding:0.55rem;border:1px solid var(--line);border-radius:6px;font-family:inherit;font-size:var(--t-label);">${esc(st.note || '')}</textarea>
            <div style="display:flex;flex-wrap:wrap;gap:0.5rem;margin-top:0.65rem;">
              <button class="dec-btn" data-d="accept" type="button" style="padding:0.45rem 0.9rem;border-radius:6px;border:1px solid var(--line-strong);background:var(--ok-bg);color:var(--ok);font-weight:600;cursor:pointer;">Accept (Approve Meaning)</button>
              <button class="dec-btn" data-d="revise" type="button" style="padding:0.45rem 0.9rem;border-radius:6px;border:1px solid var(--line-strong);background:var(--warn-bg);color:var(--warn);font-weight:600;cursor:pointer;">Needs Revision</button>
              <button class="dec-btn" data-d="reject" type="button" style="padding:0.45rem 0.9rem;border-radius:6px;border:1px solid var(--line-strong);background:var(--card);color:var(--ink);font-weight:600;cursor:pointer;">Reject</button>
            </div>
          `;
          document.getElementById('st-note').addEventListener('input', e => {
            state[p.id] = { ...(state[p.id]||{}), note: e.target.value }; save();
          });
          stageEl.querySelectorAll('.dec-btn').forEach(btn => btn.addEventListener('click', () => {
            state[p.id] = { ...(state[p.id]||{}), decision: btn.dataset.d, reviewed_at: new Date().toISOString() };
            save(); renderList(); renderStage();
          }));
        }
      }

      document.getElementById('st-next').addEventListener('click', () => {
        const items = filtered();
        const isRev = modeEl.value === 'review';
        const next = items.find(p => isRev ? !(state[p.id]?.decision) : !(state[p.id]?.grade));
        if(next){ currentId = next.id; renderList(); renderStage(); }
      });
      document.getElementById('st-export').addEventListener('click', () => {
        const payload = {
          exported_at_utc: new Date().toISOString(),
          total_packets: packets.length,
          decisions: state,
        };
        const blob = new Blob([JSON.stringify(payload, null, 2)], {type: 'application/json'});
        const a = document.createElement('a');
        a.href = URL.createObjectURL(blob);
        a.download = 'meaning_review_ledger.json';
        a.click();
      });

      [modeEl, kindEl, limitEl].forEach(el => el.addEventListener('input', () => { renderList(); renderStage(); }));
      updateKpis(); renderList(); renderStage();
    })();
    </script>
    """
    return page_shell("Practice & Review Studio", "studio", body)


def build_advisor_page(page_shell: Callable, esc: Callable) -> str:
    body = """
    <h1>What should I build? <em>A picker</em></h1>
    <p class="lead">Pick the situation closest to yours. You get a plain starting set of tools and a list of big-company tricks to <strong>skip</strong>. You also get the first 3 tests to run before launch.</p>

    <div class="controls" style="display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:0.8rem;">
      <label class="meta">1. How big is your catalog?<br>
        <select id="ad-cat" style="width:100%;margin-top:0.25rem;">
          <option value="small">Small (&lt; 100k items)</option>
          <option value="medium" selected>Medium (100k – 10M items)</option>
          <option value="giant">Giant (10M+ items)</option>
        </select>
      </label>
      <label class="meta">2. How fast do items go stale?<br>
        <select id="ad-churn" style="width:100%;margin-top:0.25rem;">
          <option value="slow">Slow (months — books, gear)</option>
          <option value="medium" selected>Medium (days — retail, news)</option>
          <option value="fast">Fast (minutes/hours — short video)</option>
        </select>
      </label>
      <label class="meta">3. Speed deadline per request?<br>
        <select id="ad-lat" style="width:100%;margin-top:0.25rem;">
          <option value="strict" selected>Strict live (&lt; 30 ms)</option>
          <option value="relaxed">Relaxed (100 – 300 ms)</option>
          <option value="async">Background / cached OK</option>
        </select>
      </label>
      <label class="meta">4. Shared physical supply? (drivers, rooms, kitchens)<br>
        <select id="ad-sup" style="width:100%;margin-top:0.25rem;">
          <option value="no" selected>No (unlimited digital copies)</option>
          <option value="yes">Yes (scarce shared supply)</option>
        </select>
      </label>
      <label class="meta">5. Team &amp; compute size?<br>
        <select id="ad-team" style="width:100%;margin-top:0.25rem;">
          <option value="small" selected>Small team (1–10 engineers)</option>
          <option value="mid">Mid-size org</option>
          <option value="hyper">Hyperscaler lab</option>
        </select>
      </label>
    </div>

    <div class="grid-3" id="ad-out"></div>

    <script>
    (function(){
      function render(){
        const cat = document.getElementById('ad-cat').value;
        const churn = document.getElementById('ad-churn').value;
        const lat = document.getElementById('ad-lat').value;
        const sup = document.getElementById('ad-sup').value;
        const team = document.getElementById('ad-team').value;

        const use = [], skip = [], tests = [];

        // Retrieval & representations
        if(cat === 'small'){
          use.push('<strong>Exact + simple meaning lookup:</strong> Plain in-memory tables + hybrid lexical/dense search (BM25 + compact vectors).');
          skip.push('<strong>Skip trillion-parameter scaling (Meta HSTU):</strong> With under 100k items, data size — not model size — is your ceiling.');
          skip.push('<strong>Skip collisionless Cuckoo tables (Monolith):</strong> Your full catalog fits cleanly in plain RAM with zero hash collisions.');
        } else if(cat === 'medium'){
          use.push('<strong>Hybrid lexical + dense index (HNSW/IVF):</strong> Catches both exact product codes and loose wording in milliseconds.');
          use.push('<strong>Two-stage funnel with calibrated pre-filter:</strong> Keep the early filter aligned with your final business goal.');
        } else {
          use.push('<strong>Multi-stage funnel + Semantic IDs (TIGER / FORGE):</strong> Shared prefix codes help brand-new items from day one.');
          use.push('<strong>Collisionless / filtered ID tables (Monolith) + GPU serving (Merlin):</strong> Prevents rare items from getting overwritten.');
        }

        // Freshness & training cadence
        if(churn === 'fast'){
          use.push('<strong>Fast streaming updates + live event filtering:</strong> Catch viral items before their window closes.');
          tests.push('<strong>21-day feedback-loop check:</strong> Verify daily/hourly retraining does not undo your variety boosts (YouTube Music lesson).');
          if(cat === 'giant') skip.push('<strong>Never freeze a Semantic ID codebook:</strong> Under hourly churn, stale codebooks silently misfile new uploads.');
        } else if(churn === 'slow'){
          use.push('<strong>Clean daily or weekly batch updates:</strong> Far simpler, steadier, and less prone to feedback loops.');
          skip.push('<strong>Skip minute-by-minute live training (Monolith):</strong> Adds heavy ops risk with almost zero gain on slow catalogs.');
        } else {
          use.push('<strong>Daily model refresh + live session/inventory filter:</strong> Fresh enough for daily turnover without tight feedback-loop wobble.');
        }

        // Latency
        if(lat === 'strict'){
          use.push('<strong>Distilled fast scorer + shared user-history pass (MTGR style):</strong> Compute user history once per request and score candidates in parallel.');
          skip.push('<strong>Skip synchronous LLM decoding on the critical path:</strong> Even FORGE runs 200ms generative retrieval asynchronously into a cache.');
        } else if(lat === 'async'){
          use.push('<strong>Asynchronous background retrieval (FORGE style) + cached foundation profiles (Netflix style):</strong> Pre-compute rich picks right after clicks.');
        } else {
          use.push('<strong>Fast retriever + compact cross-encoder reranker:</strong> Deep side-by-side comparison on top 20–50 picks fits comfortably.');
        }

        // Physical supply
        if(sup === 'yes'){
          use.push('<strong>Two-sided marketplace ranking + Switchback A/B tests (DoorDash / Uber style):</strong> Balance consumer demand with live driver/kitchen load.');
          skip.push('<strong>Skip standard user-level A/B tests for dispatch/supply changes:</strong> Treatment users simply steal couriers from control, faking a +10% lift.');
          tests.push('<strong>Switchback vs. User-A/B check:</strong> Confirm any lift survives whole-area time-flip testing.');
        } else {
          use.push('<strong>User-level A/B testing with before-test baseline adjustment (CUPED):</strong> Cuts noise so you spot real 0.5% gains faster.');
        }

        // Team scale
        if(team === 'small'){
          use.push('<strong>Strong simple baselines first:</strong> Gradient-boosted trees / compact two-tower + clean chronological offline splits.');
          skip.push('<strong>Skip custom GPU kernels and end-to-end generative recsys v1:</strong> High engineering tax before basic funnel and evaluation hygiene are nailed.');
        }

        // Universal tests
        tests.push('<strong>Strict time-split + full-catalog offline check:</strong> Never trust random leave-one-out or 99-decoy benchmarks (ReDial &amp; Convergent Validity lessons).');
        tests.push('<strong>Human-anchored check if using LLM judges:</strong> Adjust raw judge pass rates with Rogan–Gladen error bars on ≥150 human labels.');

        document.getElementById('ad-out').innerHTML = `
          <article class="card">
            <h3 style="margin:0;">What to Build</h3>
            <ul style="margin:0.4rem 0 0 1.1rem;font-size:var(--t-label);">${use.map(x=>`<li style="margin-bottom:0.45rem;">${x}</li>`).join('')}</ul>
          </article>
          <article class="card">
            <h3 style="margin:0;">Big-Tech Tricks to Skip</h3>
            <ul style="margin:0.4rem 0 0 1.1rem;font-size:var(--t-label);">${skip.map(x=>`<li style="margin-bottom:0.45rem;">${x}</li>`).join('') || '<li>At hyperscaler scale with fast churn, most industrial patterns apply — still guard against codebook drift and feedback loops.</li>'}</ul>
          </article>
          <article class="card">
            <h3 style="margin:0;">First Tests Before Launch</h3>
            <ul style="margin:0.4rem 0 0 1.1rem;font-size:var(--t-label);">${tests.slice(0,4).map(x=>`<li style="margin-bottom:0.45rem;">${x}</li>`).join('')}</ul>
            <div class="meta" style="margin-top:auto;"><a href="labs.html">Try these limits in the 6 Live Toy Experiments →</a></div>
          </article>
        `;
      }
      ['ad-cat','ad-churn','ad-lat','ad-sup','ad-team'].forEach(id=>document.getElementById(id).addEventListener('input',render));
      render();
    })();
    </script>
    """
    return page_shell("What Should I Build? Picker", "advisor", body)


def build_radar_page(page_shell: Callable, esc: Callable, radar: dict) -> str:
    bf = radar.get("blog_feeds") or {}
    feed_rows = "".join(
        f"""
        <tr>
          <td><strong>{esc(f['org'])}</strong></td>
          <td><span class="badge {'breakout' if f['status']=='ok' else 'plateau'}">{esc(f['status'])}</span></td>
          <td class="num">{f['matched_posts']}</td>
          <td class="meta">{esc(f['error'] or 'Live RSS ingested')}</td>
        </tr>
        """
        for f in (bf.get("feeds") or [])
    )

    blog_rows = "".join(
        f"""
        <tr>
          <td>{'<a href="'+esc(b['url'])+'" target="_blank" rel="noopener"><strong>'+esc(b['title'])+'</strong></a>' if b['url'] else '<strong>'+esc(b['title'])+'</strong>'}
              <div class="meta">{esc(b['summary'][:180])}</div></td>
          <td>{esc(', '.join(b['orgs']))}</td>
          <td>{b['year']}</td>
          <td><a href="pillars/{esc(b['pillar'])}.html#{esc(b['subtheme'])}">{esc(b['subtheme'])}</a></td>
        </tr>
        """
        for b in (radar.get("recent_engineering_blogs") or [])[:30]
    )

    lab_rows = "".join(
        f"""
        <tr>
          <td>{'<a href="'+esc(x['url'])+'" target="_blank" rel="noopener"><strong>'+esc(x['title'])+'</strong></a>' if x['url'] else '<strong>'+esc(x['title'])+'</strong>'}</td>
          <td>{esc(', '.join(x['orgs']))}</td>
          <td>{x['year']}</td>
          <td><a href="pillars/{esc(x['pillar'])}.html#{esc(x['subtheme'])}">{esc(x['subtheme'])}</a></td>
        </tr>
        """
        for x in (radar.get("recent_industrial_preprints") or [])[:25]
    )

    body = f"""
    <h1>What changed this week</h1>
    <p class="lead">This page updates every Monday through GitHub Actions. It lists new engineering blog posts and the newest early papers from company labs. It also shows whether each news feed is working. Last update: <strong>{esc(radar.get('generated_at_utc', '—'))}</strong>.</p>
    <div class="kpi-grid">
      <div class="kpi"><div class="kpi-val">{radar.get('total_corpus', 0):,}</div><div class="kpi-lbl">Total deduplicated records</div></div>
      <div class="kpi"><div class="kpi-val">{bf.get('feeds_succeeded', 0)} / {bf.get('feeds_attempted', 0)}</div><div class="kpi-lbl">Live engineering RSS feeds OK</div></div>
      <div class="kpi"><div class="kpi-val">{bf.get('total_matched_posts', 0)}</div><div class="kpi-lbl">Matched engineering blog posts</div></div>
      <div class="kpi"><div class="kpi-val">{len(radar.get('recent_industrial_preprints') or [])}</div><div class="kpi-lbl">Recent 2025–26 lab preprints tracked</div></div>
    </div>

    <h2>Latest Industrial Engineering Blog Posts</h2>
    <div class="table-wrap">
      <table>
        <thead><tr><th>Post</th><th>Company</th><th>Year</th><th>Mapped Subtheme</th></tr></thead>
        <tbody>{blog_rows}</tbody>
      </table>
    </div>

    <h2>Recent 2025–2026 Industrial-Lab Preprints (arXiv)</h2>
    <div class="table-wrap">
      <table>
        <thead><tr><th>Paper</th><th>Lab</th><th>Year</th><th>Mapped Subtheme</th></tr></thead>
        <tbody>{lab_rows}</tbody>
      </table>
    </div>

    <h2>Live RSS Feed Health Ledger</h2>
    <div class="table-wrap">
      <table>
        <thead><tr><th>Company</th><th>Status</th><th class="num">Matched Posts</th><th>Notes</th></tr></thead>
        <tbody>{feed_rows}</tbody>
      </table>
    </div>
    """
    return page_shell("Weekly Signal Radar", "radar", body)
