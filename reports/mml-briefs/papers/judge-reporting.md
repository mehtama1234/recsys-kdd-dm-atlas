# How to Correctly Report LLM-as-a-Judge Evaluations (ICML 2026)

> **Status:** `draft_awaiting_meaning_review` · **Claims allowed:** `false` · **Kind:** `research_paper` · **ID:** `research_paper:judge-reporting`

## Provenance

- **Source:** `../recsys-kdd-research/papers/judge-reporting-review.md`
- **SHA-256:** `e88c76404c788547e8a46731dfa3f33e5f1841e8c72881dbc21428ac1664f8ad`
- **Inspection scope:** `selected_sections_read`
- **Sections inspected:** Full-paper review card recsys-kdd-research/papers/judge-reporting-review.md (19 non-empty lines).

## 5-Rung Why-Ladder

1. **What changed:** The paper applies the Rogan–Gladen prevalence correction `theta_hat = (p_hat + q0_hat - 1) / (q0_hat + q1_hat - 1)` using a human-labeled calibration set to estimate true human success rates and confidence intervals from noisy LLM judges.
2. **Why it helps:** Correcting raw judge pass rates for measured sensitivity (`q1`) and specificity (`q0`) removes systematic judge error and reports honest uncertainty intervals instead of overconfident raw percentages.
3. **Why that matters (`sample_support`):** Automated judge reporting hits a sample_support limit: a finite calibration set (e.g., m=200 human labels) leaves real uncertainty in `q0` and `q1`, so raw LLM judge percentages misstate both the true human rate and its error bar.
4. **Simple picture:** If a rapid medical test has a known 10% false-positive rate, you adjust the raw count of positive tests and include a margin of error instead of reporting the raw count as exact disease prevalence.
5. **Disproof test:** Apply the Rogan–Gladen correction when `q0 + q1` is close to 1 (a near-random judge) or when the calibration set comes from a different distribution than the evaluated items; confidence intervals widen dramatically or bias returns.

## MML Layer 1 — Everyday Words First

- **Declared everyday words (6):** `test`, `error`, `true`, `check`, `range`, `honest`

**Question & purpose:** Why is reporting a raw '82% pass rate' from an automated judge misleading, and how do you fix it?

**Plain answer:** Every automated judge makes false passes and false fails. Measuring those two error rates on a human check set lets you adjust the raw score and report an honest error range for the true human rate.

**Answer-changing condition:** This adjustment works when the human check set matches the real test items and the judge is clearly better than a coin flip. If the judge is near-random or the check set does not match, the range blows up.

## MML Layer 2 — Analogy, Boundary & Transfer

**Familiar situation:** Calibrating a cheap kitchen thermometer against boiling and freezing water before trusting its reading on a roast.

**What the analogy does not preserve:** A thermometer's offset is stable across foods, whereas an LLM judge's sensitivity and specificity can shift sharply when you switch to a new prompt or model family.

**Transfer puzzle:** A team evaluates 1,000 answers with an LLM judge (raw pass rate 80%) and checks 200 human labels showing 85% sensitivity and 80% specificity, yet reports '80% ± 1%' using a naive binomial bar. What is wrong?

- **Strong:** Naive bars ignore judge misclassification and finite calibration uncertainty (sample_support); Rogan–Gladen adjustment plus calibration-aware intervals are required to estimate true human success rate honestly.
- **Partial:** Notes the judge makes errors without mentioning sensitivity/specificity adjustment or calibration sample uncertainty.
- **Misconception:** Assumes evaluating 10,000 more items with an uncalibrated LLM judge shrinks the bias or error bar to near zero.

## MML Layer 3 — Precise Terms & Evidence Boundaries

### Precise Terms Anchored to Plain Meanings

- **Rogan–Gladen Estimator** — *correcting raw judge scores for false passes and false fails*: Estimating true human success rate `theta_hat = (p_hat + q0_hat - 1)/(q0_hat + q1_hat - 1)` from judge sensitivity `q1` and specificity `q0`.
- **Calibration-Aware Confidence Interval** — *including human-check sample size in the error bar*: Uncertainty intervals accounting for both evaluation size `n` and human calibration size `m`.

### Supported Evidence (Pinned to Source)

- Audited full-paper review card: How to Correctly Report LLM-as-a-Judge Evaluations (ICML 2026).
- Pinned review source: recsys-kdd-research/papers/judge-reporting-review.md.

### Boundaries & Limits

- Findings and qualifications come from the audited full-paper inspection in recsys-kdd-research; no experiments or code were re-executed.
- Keep review_status='draft_awaiting_meaning_review' and claims_allowed=false until human meaning review.
