# DIGER: Differentiable Indexing & Exploration in Generative Recommendation (SIGIR 2026)

> **Status:** `draft_awaiting_meaning_review` · **Claims allowed:** `false` · **Kind:** `research_paper` · **ID:** `research_paper:diger`

## Provenance

- **Source:** `../recsys-kdd-research/papers/diger-review.md`
- **SHA-256:** `d1a6055eccbb500aa882faecea3b845dbc2a301b15866643672ce8184c9986c4`
- **Inspection scope:** `selected_sections_read`
- **Sections inspected:** Full-paper review card recsys-kdd-research/papers/diger-review.md (19 non-empty lines).

## 5-Rung Why-Ladder

1. **What changed:** DIGER connects semantic indexing directly to recommendation training using hard-sampled forward codes with soft Gumbel-updated codebooks and decaying exploration noise (SDUD / FrqUD) instead of frozen two-stage codebooks.
2. **Why it helps:** End-to-end differentiable updates align item codes with actual collaborative recommendation signals while controlled exploration prevents naive straight-through codebook collapse.
3. **Why that matters (`information`):** Two-stage discrete indexing hits an information limit: freezing item codes before recommendation training locks in content clusters that ignore collaborative taste signals, while naive discrete updates collapse onto a few overused codes.
4. **Simple picture:** Letting a bookstore adjust its shelf labels gradually as it watches which books readers actually buy together, while nudging overcrowded shelves so every section stays useful.
5. **Disproof test:** Test DIGER beyond its three leave-one-out benchmarks and small T5-style generator under chronological splits and full-scale catalogs; if gains narrow on larger catalogs or chronological splits, evidence remains bounded to the tested regime.

## MML Layer 1 — Everyday Words First

- **Declared everyday words (6):** `labels`, `learn`, `crowd`, `nudge`, `fit`, `test`

**Question & purpose:** Why can freezing item codes before training a recommender limit how well recommendations fit real users?

**Plain answer:** Frozen codes only group items by surface descriptions, missing which items people actually enjoy together. Letting the codes adjust gently during training — with small nudges to stop crowding — lines up the labels with real behavior.

**Answer-changing condition:** End-to-end code learning beat the frozen reference on three small benchmarks, but has not yet been proven on massive live catalogs with chronological splits.

## MML Layer 2 — Analogy, Boundary & Transfer

**Familiar situation:** Re-sorting a kitchen pantry after cooking for a month so spices you always grab together sit on the same shelf, instead of leaving them strictly alphabetical.

**What the analogy does not preserve:** Alphabetical shelves never collapse into one empty drawer, whereas differentiable discrete codebooks easily collapse onto a few popular codes unless stabilized with Gumbel exploration.

**Transfer puzzle:** A team connects a discrete item codebook end-to-end to their recommender using naive straight-through gradients and sees 80% of items collapse onto 5 codes. What mechanism does DIGER add?

- **Strong:** End-to-end indexing fixes frozen-code mismatch (information limit), and DIGER uses soft Gumbel updates with decaying exploration (SDUD/FrqUD) to prevent codebook collapse — while keeping evidence bounded to its small tested benchmarks.
- **Partial:** Mentions Gumbel noise to stop collapse without noting the frozen-code limit or benchmark scope.
- **Misconception:** Assumes any end-to-end differentiable codebook works out of the box without collapse controls or large-scale validation.

## MML Layer 3 — Precise Terms & Evidence Boundaries

### Precise Terms Anchored to Plain Meanings

- **Differentiable Semantic Indexing** — *updating item codes jointly with recommendation training*: Propagating recommendation gradients into discrete codebook assignments via soft Gumbel probabilities.
- **Codebook Collapse & Decay Exploration (SDUD / FrqUD)** — *stopping all items from piling onto a few codes*: Controlled noise schedules preventing frequently used discrete codes from monopolizing assignments.

### Supported Evidence (Pinned to Source)

- Audited full-paper review card: DIGER: differentiable indexing, exploration, and the limits of the evidence (SIGIR 2026).
- Pinned review source: recsys-kdd-research/papers/diger-review.md.

### Boundaries & Limits

- Findings and qualifications come from the audited full-paper inspection in recsys-kdd-research; no experiments or code were re-executed.
- Keep review_status='draft_awaiting_meaning_review' and claims_allowed=false until human meaning review.
