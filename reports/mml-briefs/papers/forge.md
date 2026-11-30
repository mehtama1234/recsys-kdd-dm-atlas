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
4. **Simple picture:** As soon as you pick up a book in a store, a quiet assistant fetches 20 related titles onto a side cart in 200 milliseconds so they are already waiting before you turn the corner.
5. **Disproof test:** Move FORGE's 200 ms generative retrieval onto the synchronous critical serving path or remove the downstream ranker; if p99 latency spikes or ranking quality drops, asynchronous caching and downstream ranking are doing essential work.

## MML Layer 1 — Everyday Words First

- **Declared everyday words (6):** `wait`, `ahead`, `cache`, `click`, `ready`, `stage`

**Question & purpose:** How do giant shopping apps use slow code-generating retrieval without making users wait?

**Plain answer:** Run the slow code generator quietly in the background right after a user taps an item, stash its picks in a fast cache, and let the final ranker order them. That keeps picks ready without delaying the screen.

**Answer-changing condition:** Background caching works when user clicks give a brief head start before the next page loads. For cold first-screen loads with no prior tap, it cannot pre-fill in advance.

## MML Layer 2 — Analogy, Boundary & Transfer

**Familiar situation:** A waiter noticing you just ordered spicy tacos and bringing extra napkins to the table before you even ask.

**What the analogy does not preserve:** FORGE does not replace the downstream ranker — it feeds candidates into a cache that a separate ranking stage still scores.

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
