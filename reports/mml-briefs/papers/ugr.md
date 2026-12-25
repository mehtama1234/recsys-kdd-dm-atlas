# UGR: Uncertainty-Aware Relative Confidence in Generative Recommendation (KDD 2026)

> **Status:** `draft_awaiting_meaning_review` · **Claims allowed:** `false` · **Kind:** `research_paper` · **ID:** `research_paper:ugr`

## Provenance

- **Source:** `../recsys-kdd-research/papers/ugr-review.md`
- **SHA-256:** `b8afe71cd483b0ab5d2af2fe890211f3c47011b5bd07590a3a83ab745bab05c0`
- **Inspection scope:** `selected_sections_read`
- **Sections inspected:** Full-paper review card recsys-kdd-research/papers/ugr-review.md (9 non-empty lines).

## 5-Rung Why-Ladder

1. **What changed.** UGR adds confidence-sensitive rewards, difficulty-aware optimization, and explicit confidence expression to generative recommendation (tested with Qwen3-8B and 4-level codes on Amazon and Yelp).
2. **Why it helps.** Separating high-confidence picks from uncertain guesses lets downstream selection prioritize items the model is relatively surer about.
3. **Why that matters (missing information).** Generative recommenders hit an information limit: raw token probabilities do not automatically reflect true reliability across easy vs. hard user histories, though UGR optimizes *relative* confidence ordering rather than calibrated true probabilities.
4. **Where you see it.** A shopping or review app uses a language model that writes out item codes to recommend items. UGR trains the model to also state how sure it is about each pick. Rewards depend on that confidence, and hard user histories are treated differently from easy ones. The app then shows surer picks first. The confidence means 'more likely than my other picks', not an exact chance such as 90%.
5. **Disproof test.** Test whether UGR's expressed confidence scores match true empirical hit-rate probabilities; if raw scores deviate from empirical hit rates on a calibration curve, they cannot be used as true probabilities without separate calibration.

## MML Layer 1 — Everyday Words First

- **Declared everyday words (6).** `sure`, `guess`, `order`, `rank`, `trust`, `chance`

**Question & purpose.** Can a recommender that writes out its picks tell you which ones it is most sure about?

**Plain answer.** Training the model to state how sure it is lets you put surer picks ahead of each guess. That improves the order of picks. The score is still not an exact true chance.

**Answer-changing condition.** Relative confidence helps when you only need to rank strong guesses ahead of shaky ones. Pricing or risk math needs exact true chances, which require a separate check.

## MML Layer 2 — Real Example, Limits & Transfer

**Where you see it.** A shopping app shows a row of suggested items. Some match your past purchases closely, and others are long shots. A model that knows which is which puts the strong matches first.

**What this example does not show.** A confidence number is easy to read as a true probability, but here it is not one. UGR trains the order of confidence between picks, not exact chances. Engineers often mistake such numbers for true probabilities.

**Transfer puzzle.** An ads team takes UGR's confidence output and multiplies it directly by ad bid price as if it were an exact calibrated click probability. What mistake did they make?

- **Strong.** UGR improves relative confidence ordering (addressing uncertainty information limit), NOT empirical probability calibration; multiplying uncalibrated relative scores by bid dollars misprices auctions.
- **Partial.** Notes the scores aren't exact probabilities without tying it to UGR's relative-confidence objective.
- **Misconception.** Assumes an 'uncertainty-aware' model automatically outputs calibrated empirical probabilities.

## MML Layer 3 — Precise Terms & Evidence Boundaries

### Precise Terms Anchored to Plain Meanings

- **Relative Confidence Ordering** — *sorting surer picks above shakier ones*. UGR's Section 2.2 objective — ranking predictions by relative certainty rather than exact probability calibration.
- **Empirical Probability Calibration** — *matching a 70% score to a 70% real hit rate*. Statistical alignment between predicted confidence and observed outcome frequency (not guaranteed by relative ordering).

### Supported Evidence (Pinned to Source)

- Audited full-paper review card: UGR: relative confidence in generative recommendation (KDD 2026).
- Pinned review source: recsys-kdd-research/papers/ugr-review.md.

### Boundaries & Limits

- Findings and qualifications come from the audited full-paper inspection in recsys-kdd-research; no experiments or code were re-executed.
- Keep review_status='draft_awaiting_meaning_review' and claims_allowed=false until human meaning review.
