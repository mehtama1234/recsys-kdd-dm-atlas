# Deep Survey: Why do messy tables, links, and photos break plain text readers?

> **Wave:** 1 · **Domain:** `recsys-kdd-dm-atlas` · **Fundamental Limit:** `sample_support` · **Covered Records:** 1,308
> **Verified Local Sources:** `reports/pillars/data-graphs-representations.md`, `data/trends.json`, `data/dossiers.json`, `data/industrial_production_registry.json`, `audits/mml_v2_audit.json`

## 1. Scope & Verified Corpus Counts

- **Data, Graphs & Representations** (`reports/pillars/data-graphs-representations.md`): **1,308** deduplicated records · Maturity: `Mature` · Lead: `Co-Evolving` · Industry share: **10.6%** · Velocity (2025–26 vs 2022–23): **0.86x**
  - *Graph Foundation Models*: 29 records (0.29% → 0.36%, 1.21x velocity, 3.4% industry, `Mature`)
  - *Knowledge Graphs & Reasoning*: 116 records (1.75% → 1.5%, 0.86x velocity, 5.2% industry, `Mature`)
  - *Heterogeneous & Dynamic Graphs*: 640 records (9.93% → 8.19%, 0.83x velocity, 8.6% industry, `Mature`)
  - *Tabular Learning & Foundation Models*: 81 records (2.04% → 0.87%, 0.44x velocity, 19.8% industry, `Plateauing`)
  - *Entity Resolution & Data Quality*: 55 records (1.46% → 0.63%, 0.45x velocity, 9.1% industry, `Plateauing`)
  - *Multimodal & Cross-Modal Representations*: 387 records (4.09% → 5.21%, 1.27x velocity, 14.5% industry, `Scaling / Productionizing`)

## 2. Core Mechanism & Causal Shift

- **What changed:** Data representation pipelines combine pre-trained graph foundation models, typed dynamic/knowledge graphs, structured tabular cross-feature networks (MultiTab), entity resolution, and multimodal vision-language encoders (Pinterest PinSage/VLM).
- **Why it helps:** Pre-trained graph and visual representations transfer structural and aesthetic cues to newly launched domains with few local labels, while structured table models preserve sharp numeric cutoffs and cross-column pairs.
- **Fundamental limit (`sample_support`):** Real enterprise data hits a sample_support limit: newly launched networks, rare entities, and niche visual catalogs lack enough local labeled examples to learn from scratch, while dirty duplicate records fracture available counts.

## 3. Evidence Boundaries & Disproof Criterion

- **Boundary / counterexample:** MultiTab's 196-dataset audit shows no single tabular model wins everywhere, and normalized scores shift with comparator lists and missing-column removal; visual encoders add cost without value on standardized industrial parts.
- **What local evidence does not establish:** MultiTab's conditional rankings depend on removing heavily missing columns and applying quantile preprocessing; performance on dirty uncleaned tables must be verified locally.
- **Disproof test:** Compare a pre-trained graph or tabular foundation model against tuned gradient-boosted trees on messy raw tables with 40% missing entries or graphs whose link rules invert pre-training norms; if simple trees win or transfer turns negative, pre-training assumptions failed.
