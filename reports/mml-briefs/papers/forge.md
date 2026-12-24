# FORGE: Industrial Semantic Identifiers and Asynchronous Generative Retrieval (KDD 2026)

> **Status:** `draft_awaiting_meaning_review` · **Claims allowed:** `false` · **Kind:** `research_paper` · **ID:** `research_paper:forge`

## Provenance

- **Source:** `../recsys-kdd-research/papers/forge-review.md`
- **SHA-256:** `359c0458225b64a85bf328244355a158938a43522c4013f49b1e4cdc5c7781b6`
- **Inspection scope:** `selected_sections_read`
- **Sections inspected:** Full-paper review card recsys-kdd-research/papers/forge-review.md (8 non-empty lines).

## 5-Rung Why-Ladder

1. **What changed:** FORGE builds multimodal + behavioral contrastive semantic IDs at industrial scale (131M users, 251M items, 14B interactions) and runs generative retrieval asynchronously after item-detail clicks, caching candidates in 200 ms while keeping a downstream ranker.
2. **Why it helps:** Running generative retrieval asynchronously into a cache absorbs decoding latency off the critical request path while preserving a specialized downstream ranker for final scoring.
3. **Why that matters (`waiting_or_movement`):** Billion-scale generative retrieval hits a waiting_or_movement limit: synchronous autoregressive decoding over 251M items is too slow for the main request path, so real industrial deployment decouples it asynchronously and keeps downstream ranking.
4. **Where you see it:** On a large shopping app, a user taps an item to open its detail page. That tap starts FORGE's item generator in the background. Within 200 milliseconds it produces 20 related items and stores them in fast memory. When the user moves on, those items are already waiting. A separate ranking stage still orders them before they appear.
5. **Disproof test:** Move FORGE's 200 ms generative retrieval onto the synchronous critical serving path or remove the downstream ranker; if p99 latency spikes or ranking quality drops, asynchronous caching and downstream ranking are doing essential work.

## MML Layer 1 — Everyday Words First

- **Declared everyday words (6):** `wait`, `ahead`, `cache`, `click`, `ready`, `stage`

**Question & purpose:** How do huge shopping apps use a slow item-suggestion generator without making users wait?

**Plain answer:** The slow generator runs in the background right after a user's click on an item. Its picks are stored ahead of time, ready for the next page. A later ranking stage orders them, so the screen does not wait.

**Answer-changing condition:** This works when a click gives a short head start before the next page loads. For a first screen with no earlier click, nothing is prepared ahead.

## MML Layer 2 — Real Example, Limits & Transfer

**Where you see it:** You tap a product on a shopping app and read its page. When you go back, related items are already loaded. They were prepared right after your tap, while you were reading. You do not wait for the slow suggestion step.

**What this example does not show:** FORGE does not replace the final ranking step. It only places candidate items in fast storage. A separate ranking stage still scores them before anything is shown.

**Transfer puzzle:** A team cites FORGE to argue they should delete their downstream ranker and run 200 ms generative decoding synchronously on every homepage request. What did they misread?

- **Strong:** FORGE works around serving latency (waiting_or_movement) by running generative retrieval asynchronously into a 200 ms cache while explicitly retaining a downstream ranking stage.
- **Partial:** Notes 200 ms is too slow synchronously without noting FORGE retains the downstream ranker.
- **Misconception:** Thinks FORGE proves synchronous single-stage generative retrieval replaced downstream ranking.

## MML Layer 3 — Precise Terms & Evidence Boundaries

### Precise Terms Anchored to Plain Meanings

- **Asynchronous Cached Generative Retrieval** — *running slow generation quietly into a fast cache*: Triggering 200 ms generative candidate lookup after an item-detail click so results are pre-cached.
- **AL-GR Industrial Scale** — *131M users, 251M items, 14B interactions*: Production dataset scale reported in FORGE alongside strict next-day testing.

### Supported Evidence (Pinned to Source)

- Audited full-paper review card: FORGE: industrial semantic identifiers and their evaluation (KDD 2026).
- Pinned review source: recsys-kdd-research/papers/forge-review.md.

### Boundaries & Limits

- Findings and qualifications come from the audited full-paper inspection in recsys-kdd-research; no experiments or code were re-executed.
- Keep review_status='draft_awaiting_meaning_review' and claims_allowed=false until human meaning review.
