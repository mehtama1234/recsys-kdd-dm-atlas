# Tabular Learning & Foundation Models

> **Status:** `draft_awaiting_meaning_review` · **Claims allowed:** `false` · **Kind:** `conference_topic` · **ID:** `conference_topic:tabular-learning-foundation-models`

## Provenance

- **Source:** `reports/pillars/data-graphs-representations.md`
- **SHA-256:** `691a5df0ba7a5caab41e3e85b3b5c83881326e394c952cd5737e839f9eaf2c15`
- **Inspection scope:** `selected_sections_read`
- **Sections inspected:** Pillar overview and 'Tabular Learning & Foundation Models' section in reports/pillars/data-graphs-representations.md (81 records, Plateauing, Co-Evolving).

## 5-Rung Why-Ladder

1. **What changed:** Tabular foundation models and structured cross-feature networks learn explicit feature interactions and in-context table priors rather than treating table rows as plain text or independent flat numbers.
2. **Why it helps:** Capturing sharp threshold splits and cross-column combinations preserves non-smooth relational signals (like exact price-to-income ratios or category pairs) that smooth text encoders blur.
3. **Why that matters (`information`):** Structured tables hit an information limit: crucial meaning lives in sharp column boundaries and joint combinations across columns that vanish when columns are read independently.
4. **Simple picture:** Checking whether a loan is safe requires reading income and debt together at an exact cutoff, not skimming each column alone as a fuzzy paragraph.
5. **Disproof test:** Compare a tabular foundation model against gradient-boosted trees on large high-cardinality tables with shifting schemas; if boosted trees match or beat it at a fraction of serving cost, tabular pre-training adds no net value there.

## MML Layer 1 — Everyday Words First

- **Declared everyday words (6):** `table`, `rows`, `columns`, `pairs`, `cutoff`, `rules`

**Question & purpose:** Why do models that read sentences well still stumble on simple spreadsheets?

**Plain answer:** Spreadsheets hide their meaning in sharp cutoffs and pairs of columns read together. Models built for tables check exact column pairs and cutoffs directly instead of blurring rows into loose text.

**Answer-changing condition:** This matters most when a table has strict numeric cutoffs or small row counts. When columns are mostly free-form text, a plain text reader can match it.

## MML Layer 2 — Analogy, Boundary & Transfer

**Familiar situation:** A tax form where two boxes combined cross a strict bracket cutoff; reading the numbers as prose misses the exact rule.

**What the analogy does not preserve:** Tax brackets are written down explicitly, whereas real business tables contain noisy, correlated, and missing entries whose cutoffs must be learned from data.

**Transfer puzzle:** An insurance team feeds spreadsheet claims (age, vehicle type, deductible, zip code) as plain English sentences into a general text model and sees poor risk scores. Why did that happen, and what fixes it?

- **Strong:** Identifies that sharp numeric cutoffs and cross-column interactions (information limit) are blurred by text serialization; recommends explicit tabular/cross-feature models and notes boosted trees as a strong baseline.
- **Partial:** Suggests using a tabular model without explaining why column pairs and sharp cutoffs are lost in text form.
- **Misconception:** Claims writing longer English prompts around the spreadsheet rows will fix numeric cutoff accuracy.

## MML Layer 3 — Precise Terms & Evidence Boundaries

### Precise Terms Anchored to Plain Meanings

- **Tabular Foundation Model** — *pre-trained spreadsheet reader*: A model pre-trained across many synthetic or real tables to make in-context predictions on new tables (e.g., TabPFN family).
- **Feature Interaction / Cross Network** — *checking column pairs directly*: Model layers that explicitly multiply or cross feature columns to capture joint effects (e.g., DeepFM, DCN).
- **Click-Through Rate (CTR) Prediction** — *estimating whether a user clicks a shown item*: A core industrial tabular-plus-ID prediction task over user, item, and context columns.

### Supported Evidence (Pinned to Source)

- Unified 2022–2026 atlas counts for Tabular Learning & Foundation Models: 81 records (65 academia, 5 industry track, 11 industrial lab, 0 engineering blog); share shifted from 2.04% (2022–23) to 0.88% (2025–26) (0.44x velocity, 19.8% industry share, Plateauing, Co-Evolving).
- Industrial-lab & industry-track exemplars in source dossier: Deep Situation-Aware Interaction Network for Click-Through Rate Prediction (arXiv 2026, abstract); Topology-Masked Unified Backbone for Joint Feature Interaction and Multi-Domain Sequence Modeling (arXiv 2026, abstract); UniCon: A Unified Context-Centric Modeling Paradigm for CTR Prediction (arXiv 2026, abstract).
- Academic frontier exemplars in source dossier: MultiTab: A Comprehensive Benchmark Suite for Multi-Dimensional Evaluation in Tabular Domains (KDD 2026, full_paper_review); HE-DeepFM: An FHE Inference System for CTR Prediction with Efficient FM Interactions (SIGIR 2026, deep_essay); Multi-Branch Cooperation Networks for Enhanced Click-Through Rate Prediction in Large-Scale E-Commerce Search (WWW 2026, deep_essay).

### Boundaries & Limits

- All counts reflect the unified atlas corpus (upstream 2024–2026 conference catalogs + 2022–2025 arXiv-indexed baselines + curated industrial registry) rather than an exhaustive proceedings census.
- Author-reported online or benchmark gains in linked papers were not independently reproduced.
