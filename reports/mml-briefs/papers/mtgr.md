# MTGR: Industrial-Scale Generative Recommendation Retaining Cross Features (CIKM 2025)

> **Status:** `draft_awaiting_meaning_review` · **Claims allowed:** `false` · **Kind:** `research_paper` · **ID:** `research_paper:mtgr`

## Provenance

- **Source:** `../recsys-kdd-research/papers/mtgr-review.md`
- **SHA-256:** `8e64b1a2f35fe7941499e9ac53b7cab81f7e53916826249e973a06b65502eab6`
- **Inspection scope:** `selected_sections_read`
- **Sections inspected:** Full-paper review card recsys-kdd-research/papers/mtgr-review.md (26 non-empty lines).

## 5-Rung Why-Ladder

1. **What changed:** MTGR is an encoder-based candidate ranker (predicting CTR/CTCVR) that aggregates multiple candidates per user request to share HSTU-style user-history computation while keeping domain cross features via group layer normalization and masked attention.
2. **Why it helps:** Sharing heavy user-sequence encoding once across all candidates in a request cuts serving cost while preserving real-time cross features that pure sequence models drop.
3. **Why that matters (`waiting_or_movement`):** Industrial ranking hits a waiting_or_movement limit: recomputing a deep user transformer separately for every candidate item is too slow, so user-level aggregation plus masked cross-feature attention is needed for real-time local-commerce serving.
4. **Where you see it:** On a local food delivery app, a user opens the home screen. MTGR processes the user's long order history once for that request. It then scores 50 nearby candidate stores or dishes against that shared work, not 50 separate times. Each candidate keeps its own real-time cross features, which describe this user and this item together. A masking rule stops candidates from seeing each other while they are scored.
5. **Disproof test:** Disable user-level candidate aggregation or drop cross features on local-commerce traffic; if latency spikes linearly with candidate count or conversion drops, both shared user compute and cross features are load-bearing.

## MML Layer 1 — Everyday Words First

- **Declared everyday words (6):** `once`, `share`, `many`, `live`, `facts`, `fast`

**Question & purpose:** How can a heavy history model score many candidate items without repeating the slow work?

**Plain answer:** It reads the user's long history once per visit. It shares that work across all candidate items in the request. Each item keeps its own live facts attached, so serving stays fast without losing local context.

**Answer-changing condition:** Sharing pays off when each request scores many candidates for the same person. MTGR scores candidates it is given; it does not write open-ended text.

## MML Layer 2 — Real Example, Limits & Transfer

**Where you see it:** You open a food delivery app and see nearby restaurants ranked for you. The app scores many restaurants in that one moment. It reads your past orders once and reuses that work for every restaurant. That reuse lets the list appear quickly.

**What this example does not show:** MTGR uses attention masking, a rule that limits which inputs each item looks at during scoring. Candidates cannot see each other. Each candidate still sees the user's stored history and recent real-time events.

**Transfer puzzle:** An engineer describes MTGR as an autoregressive decoder that replaces candidate retrieval with open-ended text generation. What did they get wrong?

- **Strong:** MTGR is an encoder-based candidate ranker (CTR/CTCVR) that solves serving compute cost (waiting_or_movement) via user-level candidate aggregation while retaining heterogeneous cross features.
- **Partial:** Notes MTGR is a ranker without mentioning shared user computation or retained cross features.
- **Misconception:** Confuses MTGR's 'generative recommendation' framing with an open-ended autoregressive text generator.

## MML Layer 3 — Precise Terms & Evidence Boundaries

### Precise Terms Anchored to Plain Meanings

- **User-Level Candidate Aggregation** — *computing user history once for all candidates in a request*: Batching a user's candidates together with masked attention so heavy sequence compute is shared.
- **Encoder-Based Candidate Ranker** — *scoring supplied candidates for CTR/CTCVR*: Distinguishing MTGR's production ranking architecture from unconstrained autoregressive decoding.

### Supported Evidence (Pinned to Source)

- Audited full-paper review card: MTGR: share user computation while retaining cross features (CIKM 2025).
- Pinned review source: recsys-kdd-research/papers/mtgr-review.md.

### Boundaries & Limits

- Findings and qualifications come from the audited full-paper inspection in recsys-kdd-research; no experiments or code were re-executed.
- Keep review_status='draft_awaiting_meaning_review' and claims_allowed=false until human meaning review.
