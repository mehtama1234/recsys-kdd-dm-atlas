# DIGER: Differentiable Indexing & Exploration in Generative Recommendation (SIGIR 2026)

> **Status:** `draft_awaiting_meaning_review` · **Claims allowed:** `false` · **Kind:** `research_paper` · **ID:** `research_paper:diger`

## Provenance

- **Source:** `../recsys-kdd-research/papers/diger-review.md`
- **SHA-256:** `d1a6055eccbb500aa882faecea3b845dbc2a301b15866643672ce8184c9986c4`
- **Inspection scope:** `selected_sections_read`
- **Sections inspected:** Full-paper review card recsys-kdd-research/papers/diger-review.md (19 non-empty lines).

## 5-Rung Why-Ladder

1. **What changed.** DIGER connects semantic indexing directly to recommendation training using hard-sampled forward codes with soft Gumbel-updated codebooks and decaying exploration noise (SDUD / FrqUD) instead of frozen two-stage codebooks.
2. **Why it helps.** End-to-end differentiable updates align item codes with actual collaborative recommendation signals while controlled exploration prevents naive straight-through codebook collapse.
3. **Why that matters (missing information).** Two-stage discrete indexing hits an information limit: freezing item codes before recommendation training locks in content clusters that ignore collaborative taste signals, while naive discrete updates collapse onto a few overused codes.
4. **Where you see it.** A shopping or video app gives each item a short code made of a few parts. The recommender predicts the next item by writing out its code. In the older approach, the codes are fixed from item descriptions before the recommender trains. DIGER keeps updating the codes during recommender training, using what users actually pick together. It adds small random noise that fades over time, so items do not pile onto a few overused codes.
5. **Disproof test.** Test DIGER beyond its three leave-one-out benchmarks and small T5-style generator under chronological splits and full-scale catalogs; if gains narrow on larger catalogs or chronological splits, evidence remains bounded to the tested regime.

## MML Layer 1 — Everyday Words First

- **Declared everyday words (6).** `labels`, `learn`, `crowd`, `nudge`, `fit`, `test`

**Question & purpose.** Why does fixing item labels before training a recommender limit how well it fits real users?

**Plain answer.** Fixed labels group items only by their descriptions. They miss which items people actually enjoy together. Letting the labels learn during training lines them up with real behavior. A small nudge keeps too many items from crowding onto the same label.

**Answer-changing condition.** Joint label learning beat the fixed version on three small test collections. It has not yet been shown on huge live catalogs over time.

## MML Layer 2 — Real Example, Limits & Transfer

**Where you see it.** On a video app, two clips with different titles are often watched by the same people. A code built only from titles puts them far apart. When the codes are updated from viewing behavior, those clips get similar codes. The app then suggests one after you watch the other.

**What this example does not show.** When codes are updated during training, many items tend to collapse onto a few popular codes. The other codes then go unused. DIGER needs Gumbel-based exploration noise to keep the codes spread out and stable.

**Transfer puzzle.** A team connects a discrete item codebook end-to-end to their recommender using naive straight-through gradients and sees 80% of items collapse onto 5 codes. What mechanism does DIGER add?

- **Strong.** End-to-end indexing fixes frozen-code mismatch (information limit), and DIGER uses soft Gumbel updates with decaying exploration (SDUD/FrqUD) to prevent codebook collapse — while keeping evidence bounded to its small tested benchmarks.
- **Partial.** Mentions Gumbel noise to stop collapse without noting the frozen-code limit or benchmark scope.
- **Misconception.** Assumes any end-to-end differentiable codebook works out of the box without collapse controls or large-scale validation.

## MML Layer 3 — Precise Terms & Evidence Boundaries

### Precise Terms Anchored to Plain Meanings

- **Differentiable Semantic Indexing** — *updating item codes jointly with recommendation training*. Propagating recommendation gradients into discrete codebook assignments via soft Gumbel probabilities.
- **Codebook Collapse & Decay Exploration (SDUD / FrqUD)** — *stopping all items from piling onto a few codes*. Controlled noise schedules preventing frequently used discrete codes from monopolizing assignments.

### Supported Evidence (Pinned to Source)

- Audited full-paper review card: DIGER: differentiable indexing, exploration, and the limits of the evidence (SIGIR 2026).
- Pinned review source: recsys-kdd-research/papers/diger-review.md.

### Boundaries & Limits

- Findings and qualifications come from the audited full-paper inspection in recsys-kdd-research; no experiments or code were re-executed.
- Keep review_status='draft_awaiting_meaning_review' and claims_allowed=false until human meaning review.
