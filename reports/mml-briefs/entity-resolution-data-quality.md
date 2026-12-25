# Entity Resolution & Data Quality

> **Status:** `draft_awaiting_meaning_review` · **Claims allowed:** `false` · **Kind:** `conference_topic` · **ID:** `conference_topic:entity-resolution-data-quality`

## Provenance

- **Source:** `reports/pillars/data-graphs-representations.md`
- **SHA-256:** `55a80e368b11dbf1587f9974174c5be27f5e227a6ad1fb6506d4dfdfe193bc8d`
- **Inspection scope:** `selected_sections_read`
- **Sections inspected:** Pillar overview and 'Entity Resolution & Data Quality' section in reports/pillars/data-graphs-representations.md (55 records, Plateauing, Academia-Led).

## 5-Rung Why-Ladder

1. **What changed.** Pipelines pair blocking, schema matching, and learned entity alignment (including LLM-assisted verification) to merge duplicate records and repair missing fields before downstream modeling.
2. **Why it helps.** Linking scattered records of the same real-world entity stops downstream models from splitting one customer or product across broken-up histories. It also stops bad inputs from corrupting training.
3. **Why that matters (missing information).** Raw enterprise and web data hits a limit of missing information. The same person, store, or product may appear under five spellings with missing fields. Then downstream learners receive broken, contradictory evidence.
4. **Where you see it.** A store's customer data comes from its website, its app, and its shops. One customer appears as 'J. Smith', 'John Smith', and 'Johnny Smith'. A matching system compares names, emails, and addresses. It merges records that belong to the same person and fills missing fields. The recommender then sees one full purchase history instead of three partial ones.
5. **Disproof test.** Measure downstream ranking or forecasting metrics before and after entity deduplication on a clean, single-ID dataset. If duplicate rates are near zero, extra resolution steps add latency and false-merge risk without lifting downstream quality.

## MML Layer 1 — Everyday Words First

- **Declared everyday words (6).** `records`, `same`, `merge`, `gaps`, `clean`, `split`

**Question & purpose.** Why do smart models fail when the same item or person appears under slightly different names?

**Plain answer.** When one person is split across three messy records, each record looks incomplete. The records also send mixed signals. Checking and merging matching records first gives every later step one clean history.

**Answer-changing condition.** This pays off whenever data comes from many messy sources with gaps. If every record already shares one strict ID, merging adds the risk of wrong matches for no gain.

## MML Layer 2 — Real Example, Limits & Transfer

**Where you see it.** A person merges two phone contact lists. Their friend's work number and home number end up on one card. Before, there were two half-empty entries for the same friend.

**What this example does not show.** One wrong merge on a phone is easy to undo by hand. An automated wrong merge across millions of customer records goes unnoticed. It corrupts billing, fraud checks, and personal suggestions.

**Transfer puzzle.** An e-commerce marketplace merges seller catalogs where the same headphones appear under 12 slightly different titles and missing brand fields. What breaks if they skip deduplication, and what is the risk of over-merging?

- **Strong.** Explains that split histories starve each listing of click/review information (information limit), while aggressive merging falsely combines distinct models (e.g., Pro vs. Lite), corrupting price and compatibility.
- **Partial.** Notes that duplicates clutter search results, without addressing split training evidence or false-merge hazards.
- **Misconception.** Assumes a downstream ranking model will automatically realize 12 differently named SKUs are identical without entity resolution.

## MML Layer 3 — Precise Terms & Evidence Boundaries

### Precise Terms Anchored to Plain Meanings

- **Entity Resolution / Alignment** — *merging records that mean the same thing*. Identifying and linking records across one or more datasets that refer to the same real-world entity.
- **Blocking** — *narrowing candidate pairs before checking*. Partitioning records into small candidate buckets so pairwise matching avoids quadratic all-pairs comparisons.
- **Data Imputation** — *filling missing table entries carefully*. Estimating missing feature values while tracking uncertainty so missingness itself is not disguised as observed truth.

### Supported Evidence (Pinned to Source)

- The unified 2022–2026 atlas counts 55 records for Entity Resolution & Data Quality. Of these, 50 are from academia, 1 from industry tracks, 4 from industrial labs and 0 from engineering blogs. The topic's share moved from 1.46% (2022–23) to 0.63% (2025–26). Velocity is 0.45x and the industry share is 9.1% (stage: Plateauing; lead: Academia-Led).

### Exemplar papers, as recorded

- Industrial-lab & industry-track exemplars in source dossier: Shift-Resilient Diffusive Imputation for Variable Subset Forecasting (WWW 2026, deep_essay); A Deployed Cohort-Aware Counterfactual Imputation Pipeline for Measuring Staggered Rollouts Under Extreme Seasonality: Evidence from Affirm's BNPL Platform (KDD 2026, title); Causal Effect Estimation under Informative Censoring: A Multiple-Imputation Approach with Shadow Calibration (KDD 2026, title).
- Academic frontier exemplars in source dossier: Not All Imputations are Trustworthy: An Uncertainty-aware Multi-modal Entity Alignment Framework (SIGIR 2026, deep_essay); SynSym: A Synthetic Data Generation Framework for Psychiatric Symptom Identification (KDD 2026, deep_essay); FSDI: Frequency-Shaped Diffusion For Time-Series Imputation (WWW 2026, deep_essay).

### Boundaries & Limits

- All counts come from the unified atlas corpus, not from a complete count of every proceedings paper. The corpus joins upstream 2024–2026 conference catalogs, 2022–2025 arXiv-indexed baselines and a curated industrial registry.
- Author-reported online or benchmark gains in linked papers were not independently reproduced.

### Exemplar limits, as recorded

- Recorded exemplar limit (Shift-Resilient Diffusive Imputation for Variable Subset For): The claims depend on the decomposition being meaningful: there must be some stable pattern to reuse and some variant pattern that can be learned from the available window. If every relationship among variables changes un
