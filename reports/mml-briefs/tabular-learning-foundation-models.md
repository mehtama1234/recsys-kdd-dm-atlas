# Tabular Learning & Foundation Models

> **Status:** `draft_awaiting_meaning_review` · **Claims allowed:** `false` · **Kind:** `conference_topic` · **ID:** `conference_topic:tabular-learning-foundation-models`

## Provenance

- **Source:** `reports/pillars/data-graphs-representations.md`
- **SHA-256:** `55a80e368b11dbf1587f9974174c5be27f5e227a6ad1fb6506d4dfdfe193bc8d`
- **Inspection scope:** `selected_sections_read`
- **Sections inspected:** Pillar overview and 'Tabular Learning & Foundation Models' section in reports/pillars/data-graphs-representations.md (81 records, Plateauing, Co-Evolving).

## 5-Rung Why-Ladder

1. **What changed.** Tabular foundation models and structured cross-feature networks learn explicit feature interactions and in-context table priors. They do not treat table rows as plain text or as independent flat numbers.
2. **Why it helps.** Capturing sharp threshold splits and cross-column combinations preserves non-smooth relational signals (like exact price-to-income ratios or category pairs) that smooth text encoders blur.
3. **Why that matters (missing information).** Structured tables hit a limit of missing information. Crucial meaning lives in sharp column boundaries and joint combinations across columns that vanish when columns are read independently.
4. **Where you see it.** A bank decides whether a loan is safe. The answer depends on income and debt read together, at an exact cutoff. A table model learns this rule from rows of past loans. It checks the two columns as a pair against the cutoff. A text model that reads the row as a sentence tends to blur that exact line.
5. **Disproof test.** Compare a tabular foundation model against gradient-boosted trees on large high-cardinality tables with shifting schemas. If boosted trees match or beat it at a fraction of the serving cost, tabular pre-training adds no net value there.

## MML Layer 1 — Everyday Words First

- **Declared everyday words (6).** `table`, `rows`, `columns`, `pairs`, `cutoff`, `rules`

**Question & purpose.** Why do models that read sentences well still stumble on simple tables?

**Plain answer.** Tables hide their meaning in sharp cutoffs and pairs of columns read together. Models built for tables check exact column pairs and cutoffs directly. Text models blur each row into loose words and miss these rules.

**Answer-changing condition.** This matters most when a table has strict number cutoffs or few rows. When columns are mostly free-form text, a plain text model can do as well.

## MML Layer 2 — Real Example, Limits & Transfer

**Where you see it.** You fill out a tax form where two boxes added together decide your bracket. Going just over the cutoff changes the rule that applies to you.

**What this example does not show.** Most business tables have no written rule. Their entries are noisy, linked to each other, and often missing. The cutoffs must be learned from the data.

**Transfer puzzle.** An insurance team feeds spreadsheet claims (age, vehicle type, deductible, zip code) as plain English sentences into a general text model and sees poor risk scores. Why did that happen, and what fixes it?

- **Strong.** Sees that turning rows into text blurs sharp numeric cutoffs and cross-column interactions (a limit of missing information). Recommends explicit tabular/cross-feature models, and notes boosted trees as a strong baseline.
- **Partial.** Suggests using a tabular model without explaining why column pairs and sharp cutoffs are lost in text form.
- **Misconception.** Claims writing longer English prompts around the spreadsheet rows will fix numeric cutoff accuracy.

## MML Layer 3 — Precise Terms & Evidence Boundaries

### Precise Terms Anchored to Plain Meanings

- **Tabular Foundation Model** — *pre-trained spreadsheet reader*. A model pre-trained across many synthetic or real tables to make in-context predictions on new tables (e.g., TabPFN family).
- **Feature Interaction / Cross Network** — *checking column pairs directly*. Model layers that explicitly multiply or cross feature columns to capture joint effects (e.g., DeepFM, DCN).
- **Click-Through Rate (CTR) Prediction** — *estimating whether a user clicks a shown item*. A core industrial tabular-plus-ID prediction task over user, item, and context columns.

### Supported Evidence (Pinned to Source)

- The unified 2022–2026 atlas counts 81 records for Tabular Learning & Foundation Models. Of these, 65 are from academia, 5 from industry tracks, 11 from industrial labs and 0 from engineering blogs. The topic's share moved from 2.04% (2022–23) to 0.87% (2025–26). Velocity is 0.44x and the industry share is 19.8% (stage: Plateauing; lead: Co-Evolving).

### Exemplar papers, as recorded

- Industrial-lab & industry-track exemplars in source dossier: Deep Situation-Aware Interaction Network for Click-Through Rate Prediction (arXiv 2026, abstract); Topology-Masked Unified Backbone for Joint Feature Interaction and Multi-Domain Sequence Modeling (arXiv 2026, abstract); UniCon: A Unified Context-Centric Modeling Paradigm for CTR Prediction (arXiv 2026, abstract).
- Academic frontier exemplars in source dossier: MultiTab: A Comprehensive Benchmark Suite for Multi-Dimensional Evaluation in Tabular Domains (KDD 2026, full_paper_review); HE-DeepFM: An FHE Inference System for CTR Prediction with Efficient FM Interactions (SIGIR 2026, deep_essay); Multi-Branch Cooperation Networks for Enhanced Click-Through Rate Prediction in Large-Scale E-Commerce Search (WWW 2026, deep_essay).

### Boundaries & Limits

- All counts come from the unified atlas corpus, not from a complete count of every proceedings paper. The corpus joins upstream 2024–2026 conference catalogs, 2022–2025 arXiv-indexed baselines and a curated industrial registry.
- Author-reported online or benchmark gains in linked papers were not independently reproduced.
