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
4. **Where you see it:** An online shopping platform sets a price or discount on each order. A plain pricing system judges each choice only by the profit from that single sale. AIGP first trains a scoring model on past records to estimate what each price brings in over the following weeks, including repeat orders. It then shows the pricing system pairs of choices, one scored higher than the other. The system is trained to prefer the higher one. As a result, a discount that earns a little less today but brings customers back can win.
5. **Disproof test:** Validate the LTVE critic's value rankings against true 14-day randomized holdouts; if 14-day live GMV/ROI fails to match offline critic rankings, DPO inherited flawed critic labels.

## MML Layer 1 — Everyday Words First

- **Declared everyday words (6):** `price`, `later`, `value`, `coach`, `weeks`, `check`

**Question & purpose:** How can a pricing system choose a price that pays off over weeks, not just on the next sale?

**Plain answer:** First, a scoring model learns from millions of past price choices what value each one brought over later weeks. Then the pricing system is coached with pairs: a better-scored price and a worse-scored one. Checking real results over several weeks keeps the scores honest.

**Answer-changing condition:** The coaching is only as good as the scoring model. If that model misjudges which customers come back later, the pricing system learns the same mistake.

## MML Layer 2 — Real Example, Limits & Transfer

**Where you see it:** You open a shopping app and see a discount on your first order. The shop accepts a smaller profit on that order. It expects you to come back and order again over the next weeks. AIGP trains pricing to count those later repeat orders, not only the profit from today's sale.

**What this example does not show:** Long-term value here is measured as 7-day and 14-day GMV (total sales) and ROI (return on spending). These results keep shifting when competitors change their own prices. So the value scores need checks at several layers of reward, not against one fixed final outcome.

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
