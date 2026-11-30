# AIGP: Long-Term Value Alignment for Pricing (KDD 2026 ADS)

> **Status:** `draft_awaiting_meaning_review` · **Claims allowed:** `false` · **Kind:** `research_paper` · **ID:** `research_paper:aigp`

## Provenance

- **Source:** `../recsys-kdd-research/papers/aigp-review.md`
- **SHA-256:** `b6aa8a7de533bb392b271e59f9ec13cd95670cce49517299c7f755c645a17830`
- **Inspection scope:** `selected_sections_read`
- **Sections inspected:** Full-paper review card recsys-kdd-research/papers/aigp-review.md (20 non-empty lines).

## 5-Rung Why-Ladder

1. **What changed:** AIGP trains a double critic with expectile value regression and 3-step TD on 5M historical transitions (LTVE), then uses its action rankings to construct preference pairs for DPO alignment of pricing policies.
2. **Why it helps:** Anchoring preference alignment to a multi-step long-term value critic aligns pricing decisions with 7-to-14-day GMV, ROI, and milestone outcomes rather than myopic single-transaction margin.
3. **Why that matters (`feedback_or_delay`):** Dynamic pricing hits a feedback_or_delay limit: today's price or discount shapes customer retention and repeat orders over weeks, so value must be validated across multi-week horizons rather than single-click conversion.
4. **Simple picture:** Coaching a store manager on pricing using two-week repeat-customer totals instead of judging every discount solely on the next ten minutes at the register.
5. **Disproof test:** Validate the LTVE critic's value rankings against true 14-day randomized holdouts (not just offline critic scores); because DPO inherits any flaw in the critic's action rankings, reward validation has multiple layers that can fail independently.

## MML Layer 1 — Everyday Words First

- **Declared everyday words (6):** `price`, `later`, `value`, `coach`, `weeks`, `check`

**Question & purpose:** How can a pricing system optimize two-week customer value instead of chasing quick one-time sales?

**Plain answer:** Train a value estimator on millions of past multi-step histories to score which prices pay off over weeks, then coach the pricing policy on those better-vs-worse pairs. Checking real multi-week results keeps the estimator honest.

**Answer-changing condition:** Coaching from a value estimator only works as well as the estimator itself. If the estimator misjudges long-term retention, the coached pricing policy inherits that exact blind spot.

## MML Layer 2 — Analogy, Boundary & Transfer

**Familiar situation:** Training a chess player using a coach who scores positions by who wins ten moves later, not who grabs a pawn right now.

**What the analogy does not preserve:** Chess has fixed rules and a clear checkmate, whereas multi-week pricing value (7-day and 14-day GMV/ROI) still faces shifting competitors and requires layered reward validation.

**Transfer puzzle:** A pricing team copies AIGP's critic-to-DPO pipeline, sees high offline DPO reward scores, and ships without a 14-day online holdout. What layered validation risk did they skip?

- **Strong:** Long-term pricing faces delayed outcomes (feedback_or_delay); because DPO aligns to the LTVE critic's rankings, any error in critic estimation propagates straight into the policy unless validated on multi-week online holdouts.
- **Partial:** Notes the critic could be wrong without connecting it to delayed multi-week reward validation.
- **Misconception:** Assumes high offline DPO alignment against a learned LTV critic guarantees true 14-day business gains.

## MML Layer 3 — Precise Terms & Evidence Boundaries

### Precise Terms Anchored to Plain Meanings

- **LTVE Double Critic (Expectile + 3-Step TD)** — *estimating multi-week value from 5M past transitions*: Offline long-term value estimator supplying action rankings for pricing preference alignment.
- **Critic-to-DPO Preference Alignment** — *turning value rankings into coaching pairs*: Constructing preferred-vs-rejected pricing pairs from LTVE to align a generative/policy model (reporting 7-day GMV +8.3%, ROI +7.2%).

### Supported Evidence (Pinned to Source)

- Audited full-paper review card: AIGP: long-term value alignment for pricing (KDD 2026 ADS).
- Pinned review source: recsys-kdd-research/papers/aigp-review.md.

### Boundaries & Limits

- Findings and qualifications come from the audited full-paper inspection in recsys-kdd-research; no experiments or code were re-executed.
- Keep review_status='draft_awaiting_meaning_review' and claims_allowed=false until human meaning review.
