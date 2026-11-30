# UGR: Uncertainty-Aware Relative Confidence in Generative Recommendation (KDD 2026)

> **Status:** `draft_awaiting_meaning_review` · **Claims allowed:** `false` · **Kind:** `research_paper` · **ID:** `research_paper:ugr`

## Provenance

- **Source:** `../recsys-kdd-research/papers/ugr-review.md`
- **SHA-256:** `b8afe71cd483b0ab5d2af2fe890211f3c47011b5bd07590a3a83ab745bab05c0`
- **Inspection scope:** `selected_sections_read`
- **Sections inspected:** Full-paper review card recsys-kdd-research/papers/ugr-review.md (9 non-empty lines).

## 5-Rung Why-Ladder

1. **What changed:** UGR adds confidence-sensitive rewards, difficulty-aware optimization, and explicit confidence expression to generative recommendation (tested with Qwen3-8B and 4-level codes on Amazon and Yelp).
2. **Why it helps:** Separating high-confidence picks from uncertain guesses lets downstream selection prioritize items the model is relatively surer about.
3. **Why that matters (`information`):** Generative recommenders hit an information limit: raw token probabilities do not automatically reflect true reliability across easy vs. hard user histories, though UGR optimizes *relative* confidence ordering rather than calibrated true probabilities.
4. **Simple picture:** Having a quiz contestant circle 'sure' or 'guessing' next to each answer lets you trust their sure picks first — even if 'sure' means 'more likely than my other guesses' rather than an exact 90% probability.
5. **Disproof test:** Test whether UGR's expressed confidence scores match true empirical hit-rate probabilities (calibration curve); because the objective is relative ordering, raw scores should not be treated as calibrated probabilities without separate calibration.

## MML Layer 1 — Everyday Words First

- **Declared everyday words (6):** `sure`, `guess`, `order`, `rank`, `trust`, `chance`

**Question & purpose:** Can a generative recommender tell you which of its own picks it is most sure about?

**Plain answer:** Training the model to express how sure it feels lets you put its surer picks ahead of wild guesses. That improves relative ordering, even though the score is not an exact true chance.

**Answer-changing condition:** Relative confidence helps when you only need to sort better guesses ahead of shaky ones. If you need exact true probabilities for pricing or risk math, you still need separate calibration.

## MML Layer 2 — Analogy, Boundary & Transfer

**Familiar situation:** A friend ranking their three movie picks from 'definitely your style' to 'wild guess' without claiming exact percentages.

**What the analogy does not preserve:** People understand 'definitely' is informal, whereas engineers easily mistake numerical confidence outputs for true calibrated probabilities.

**Transfer puzzle:** An ads team takes UGR's confidence output and multiplies it directly by ad bid price as if it were an exact calibrated click probability. What mistake did they make?

- **Strong:** UGR improves relative confidence ordering (addressing uncertainty information limit), NOT empirical probability calibration; multiplying uncalibrated relative scores by bid dollars misprices auctions.
- **Partial:** Notes the scores aren't exact probabilities without tying it to UGR's relative-confidence objective.
- **Misconception:** Assumes an 'uncertainty-aware' model automatically outputs calibrated empirical probabilities.

## MML Layer 3 — Precise Terms & Evidence Boundaries

### Precise Terms Anchored to Plain Meanings

- **Relative Confidence Ordering** — *sorting surer picks above shakier ones*: UGR's Section 2.2 objective — ranking predictions by relative certainty rather than exact probability calibration.
- **Empirical Probability Calibration** — *matching a 70% score to a 70% real hit rate*: Statistical alignment between predicted confidence and observed outcome frequency (not guaranteed by relative ordering).

### Supported Evidence (Pinned to Source)

- Audited full-paper review card: UGR: relative confidence in generative recommendation (KDD 2026).
- Pinned review source: recsys-kdd-research/papers/ugr-review.md.

### Boundaries & Limits

- Findings and qualifications come from the audited full-paper inspection in recsys-kdd-research; no experiments or code were re-executed.
- Keep review_status='draft_awaiting_meaning_review' and claims_allowed=false until human meaning review.
