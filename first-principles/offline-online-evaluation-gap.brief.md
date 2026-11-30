# Why Offline Recommendation Scores Disagree with Live A/B Tests

> **Status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`  
> **Packet ID:** `research_topic:offline-online-evaluation-gap` | **Kind:** `research_topic`  
> **Source:** `reports/pillars/evaluation-experimentation-offline-online.md` (`sha256: 3e0882b9593476c935f3b8b60e97ea106f675f942f89f916de2ba0fd2fc6962f`)  
> **Inspection scope:** `selected_sections_read`

---

## 5-Rung Why-Ladder

1. **What changed:** Evaluation work pairs historical click benchmarks with causal estimators, variance-reduced live A/B tests, and calibrated relevance judges instead of trusting offline ranking scores alone.
2. **Why it helps:** Historical logs only record clicks on items the old system chose to show; testing against those static logs rewards copying the old system's exposure bias rather than discovering better items.
3. **Why that matters (Fundamental limit: `incentive_or_proxy_gap`):** Offline click replay is a narrow stand-in for real user satisfaction, so optimizing offline scores widens the gap between benchmark wins and live user outcomes.
4. **Simple picture:** Judging a new restaurant menu only by how well it predicts what regulars ordered from last year's menu — any brand-new dish looks like a mistake.
5. **Disproof test:** If ranking changes that raise offline click scores consistently produce matching gains in live randomized user retention tests, then offline replay is already a faithful proxy.

---

## Mental-Model-Lab (MML) 3-Layer Plain-Language Brief

### Layer 1 — Everyday Words First
- **Declared everyday words:** `past`, `clicks`, `shown`, `guess`, `live`, `match`
- **Question & purpose:** Why can a new feed ranker win on past click logs and still lose when real people try it?
- **Plain answer:** Past logs only show clicks on items that were actually shown. A new ranker can score high by matching old habits while missing what people would enjoy live.
- **When the answer changes:** When past logs include randomized exploration across items, offline estimates track live results much more closely.

### Layer 2 — Analogy, Limits & Transfer
- **Familiar situation:** Rating a new DJ only on whether they play songs the old DJ already got cheers for, never letting the crowd hear new tracks.
- **What the analogy does not preserve:** Live feeds also suffer from network and supply effects where showing one item to everyone changes what is available for other users.
- **Unfamiliar transfer puzzle:** An online store tests a new search ranker on last month's purchase logs and sees a big jump, then launches it live and sales drop. What hidden trap explains the flip?
- **Rubric:**
  - **Strong:** Identifies that past logs reflect what the old ranker exposed, so offline replay rewards mimicking old exposure or clickbait instead of true live conversion.
  - **Partial:** Says past data is outdated without naming exposure bias or proxy mismatch.
  - **Misconception:** Assumes the live A/B test must have a software bug because the offline score went up.

### Layer 3 — Precise Terms & Evidence Boundaries
- **Offline-to-online gap** — the mismatch between scores on historical logs and outcomes in live user tests
- **Exposure bias** — only seeing reactions to items the old system chose to display
- **A/B experiment** — randomly splitting live users between the old and new system to measure real impact

- **Evidence boundaries:** Grounded in reports/pillars/evaluation-experimentation-offline-online.md (448 records across KDD, SIGIR, RecSys, CIKM, WWW; 11.4% industry share).
- **Verification note:** Pinned to reports/pillars/evaluation-experimentation-offline-online.md; awaiting human meaning review.
