# On the Convergent Validity of Offline Evaluation Designs for Recommender Systems (RecSys 2026)

> **Status:** `draft_awaiting_meaning_review` · **Claims allowed:** `false` · **Kind:** `research_paper` · **ID:** `research_paper:convergent-validity`

## Provenance

- **Source:** `../recsys-kdd-research/papers/convergent-validity-review.md`
- **SHA-256:** `ea83e1834b97633f9240a2c1315fca0c0459d8cad12e64ff58959f935b862430`
- **Inspection scope:** `selected_sections_read`
- **Sections inspected:** Full-paper review card recsys-kdd-research/papers/convergent-validity-review.md (27 non-empty lines).

## 5-Rung Why-Ladder

1. **What changed:** Parajuli, Barenji, and Ekstrand evaluated 45 LensKit recommender variants against denser feedback references rather than assuming sparse full-candidate offline splits are automatically valid ground truth.
2. **Why it helps:** Checking whether different offline designs agree with a denser reference exposes when sparse test splits rank models inconsistently or depend heavily on implicit-threshold choices.
3. **Why that matters (`sample_support`):** Offline evaluation hits a sample_support limit: sparse interaction matrices miss most true user preferences, so even full-candidate offline metrics are noisy measurements rather than exact truth.
4. **Simple picture:** Checking two bathroom scales against a calibrated clinic scale reveals that even the fancier home scale still drifts by a few pounds.
5. **Disproof test:** Compare rankings of the 45 LensKit variants across implicit-feedback thresholds and denser reference sets; if rank correlation shifts materially across thresholds, no single sparse offline setup is a gold-standard oracle.

## MML Layer 1 — Everyday Words First

- **Declared everyday words (6):** `scale`, `check`, `sparse`, `agree`, `noisy`, `truth`

**Question & purpose:** If we remove obvious shortcuts from an offline test, does that mean its model rankings are finally guaranteed to be right?

**Plain answer:** Even a cleaner offline test only sees a tiny slice of what users actually like. Checking whether different test setups agree with denser feedback shows that every offline score is still a noisy gauge, not final truth.

**Answer-changing condition:** Comparing against denser feedback improves confidence in offline checks, yet even denser offline logs still cannot prove live human satisfaction.

## MML Layer 2 — Analogy, Boundary & Transfer

**Familiar situation:** Comparing two weather apps against a backyard rain gauge — closer agreement helps, yet one backyard gauge still does not measure rainfall across the whole county.

**What the analogy does not preserve:** Rainfall is a direct physical quantity, whereas offline recommendation splits depend on arbitrary rating-to-implicit thresholds that change which model looks best.

**Transfer puzzle:** A team switches from sampled offline metrics to full-candidate sparse offline evaluation and declares their offline leaderboard 'ground truth'. What warning does this paper raise?

- **Strong:** Sparse full-candidate offline evaluation still suffers from missing preference support (sample_support) and threshold sensitivity; a better reference point is still a noisy measurement, not online truth.
- **Partial:** Notes offline evaluation isn't perfect without mentioning denser-reference convergent validity or threshold sensitivity.
- **Misconception:** Assumes full-candidate offline evaluation eliminates measurement uncertainty.

## MML Layer 3 — Precise Terms & Evidence Boundaries

### Precise Terms Anchored to Plain Meanings

- **Convergent Validity** — *whether two measurement setups agree on model order*: Testing whether an offline evaluation design produces rankings consistent with a denser reference evaluation.
- **Implicit-Training Threshold Sensitivity** — *rankings shifting when 'positive click' cutoff moves*: Changes in relative model ordering caused by different binarization rules on ratings or interactions.

### Supported Evidence (Pinned to Source)

- Audited full-paper review card: Convergent validity: a better reference point is still a measurement (RecSys 2026).
- Pinned review source: recsys-kdd-research/papers/convergent-validity-review.md.

### Boundaries & Limits

- Findings and qualifications come from the audited full-paper inspection in recsys-kdd-research; no experiments or code were re-executed.
- Keep review_status='draft_awaiting_meaning_review' and claims_allowed=false until human meaning review.
