# Entity Resolution & Data Quality

> **Status:** `draft_awaiting_meaning_review` · **Claims allowed:** `false` · **Kind:** `conference_topic` · **ID:** `conference_topic:entity-resolution-data-quality`

## Provenance

- **Source:** `reports/pillars/data-graphs-representations.md`
- **SHA-256:** `55a80e368b11dbf1587f9974174c5be27f5e227a6ad1fb6506d4dfdfe193bc8d`
- **Inspection scope:** `selected_sections_read`
- **Sections inspected:** Pillar overview and 'Entity Resolution & Data Quality' section in reports/pillars/data-graphs-representations.md (55 records, Plateauing, Academia-Led).

## 5-Rung Why-Ladder

1. **What changed:** Pipelines pair blocking, schema matching, and learned entity alignment (including LLM-assisted verification) to merge duplicate records and repair missing fields before downstream modeling.
2. **Why it helps:** Linking scattered records of the same real-world entity stops downstream models from splitting one customer or product across fragmented histories and prevents garbage inputs from corrupting training.
3. **Why that matters (`information`):** Raw enterprise and web data hits an information limit: when the same person, store, or product appears under five spellings with missing fields, downstream learners receive fractured, contradictory evidence.
4. **Simple picture:** If a doctor keeps three separate folders for 'J. Smith', 'John Smith', and 'Johnny Smith', nobody sees the full allergy history until the folders are merged into one chart.
5. **Disproof test:** Measure downstream ranking or forecasting metrics before and after entity deduplication on a clean, single-ID dataset; if duplicate rates are near zero, extra resolution steps add latency and false-merge risk without lifting downstream quality.

## MML Layer 1 — Everyday Words First

- **Declared everyday words (6):** `records`, `same`, `merge`, `gaps`, `clean`, `split`

**Question & purpose:** Why do smart models fail when the same item or person is listed under slightly different names?

**Plain answer:** When one person is split across three messy records, each record looks incomplete and sends mixed signals. Checking and merging matching records first gives every later step one clean history.

**Answer-changing condition:** This pays off whenever data comes from many messy feeds. If every record already shares one strict ID, merging adds risk of wrong matches for no gain.

## MML Layer 2 — Analogy, Boundary & Transfer

**Familiar situation:** Combining two phone contact lists so your friend's work number and home number live under one card instead of two half-empty entries.

**What the analogy does not preserve:** Merging two contact cards is easy to undo by hand, whereas an automated false merge across millions of customer records silently corrupts billing, fraud, and personalization.

**Transfer puzzle:** An e-commerce marketplace merges seller catalogs where the same headphones appear under 12 slightly different titles and missing brand fields. What breaks if they skip deduplication, and what is the risk of over-merging?

- **Strong:** Explains that split histories starve each listing of click/review information (information limit), while aggressive merging falsely combines distinct models (e.g., Pro vs. Lite), corrupting price and compatibility.
- **Partial:** Notes that duplicates clutter search results, without addressing split training evidence or false-merge hazards.
- **Misconception:** Assumes a downstream ranking model will automatically realize 12 differently named SKUs are identical without entity resolution.

## MML Layer 3 — Precise Terms & Evidence Boundaries

### Precise Terms Anchored to Plain Meanings

- **Entity Resolution / Alignment** — *merging records that mean the same thing*: Identifying and linking records across one or more datasets that refer to the same real-world entity.
- **Blocking** — *narrowing candidate pairs before checking*: Partitioning records into small candidate buckets so pairwise matching avoids quadratic all-pairs comparisons.
- **Data Imputation** — *filling missing table entries carefully*: Estimating missing feature values while tracking uncertainty so missingness itself is not disguised as observed truth.

### Supported Evidence (Pinned to Source)

- Unified 2022–2026 atlas counts for Entity Resolution & Data Quality: 55 records (50 academia, 1 industry track, 4 industrial lab, 0 engineering blog); share shifted from 1.46% (2022–23) to 0.63% (2025–26) (0.45x velocity, 9.1% industry share, Plateauing, Academia-Led).
- Industrial-lab & industry-track exemplars in source dossier: Shift-Resilient Diffusive Imputation for Variable Subset Forecasting (WWW 2026, deep_essay); A Deployed Cohort-Aware Counterfactual Imputation Pipeline for Measuring Staggered Rollouts Under Extreme Seasonality: Evidence from Affirm's BNPL Platform (KDD 2026, title); Causal Effect Estimation under Informative Censoring: A Multiple-Imputation Approach with Shadow Calibration (KDD 2026, title).
- Academic frontier exemplars in source dossier: Not All Imputations are Trustworthy: An Uncertainty-aware Multi-modal Entity Alignment Framework (SIGIR 2026, deep_essay); SynSym: A Synthetic Data Generation Framework for Psychiatric Symptom Identification (KDD 2026, deep_essay); FSDI: Frequency-Shaped Diffusion For Time-Series Imputation (WWW 2026, deep_essay).

### Boundaries & Limits

- All counts reflect the unified atlas corpus (upstream 2024–2026 conference catalogs + 2022–2025 arXiv-indexed baselines + curated industrial registry) rather than an exhaustive proceedings census.
- Author-reported online or benchmark gains in linked papers were not independently reproduced.
- Recorded exemplar limit (Shift-Resilient Diffusive Imputation for Variable Subset For): The claims depend on the decomposition being meaningful: there must be some stable pattern to reuse and some variant pattern that can be learned from the available window. If every relationship among variables changes un
