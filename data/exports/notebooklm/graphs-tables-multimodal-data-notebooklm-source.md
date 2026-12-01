# recsys-kdd-dm-atlas — Why do messy tables, links, and photos break plain text readers?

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

---

# Why do messy tables, links, and photos break plain text readers?

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** table, links, photo, clean, scarce, shared

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** Why can't a plain text reader handle spreadsheets, evolving networks, and product photos on its own when local labels are scarce?

Spreadsheets hide meaning in sharp column cutoffs, networks hide meaning in multi-step links, and photos show style that short titles omit. When local labels are scarce, sharing pre-trained graph, table, and visual structures supplies signal right away — provided messy duplicates are cleaned first.

## 5-Rung Why-Ladder (Fundamental Limit: `sample_support`)
1. **What changed:** Data representation pipelines combine pre-trained graph foundation models, typed dynamic/knowledge graphs, structured tabular cross-feature networks (MultiTab), entity resolution, and multimodal vision-language encoders (Pinterest PinSage/VLM).
2. **Why it helps:** Pre-trained graph and visual representations transfer structural and aesthetic cues to newly launched domains with few local labels, while structured table models preserve sharp numeric cutoffs and cross-column pairs.
3. **Why that matters:** Real enterprise data hits a sample_support limit: newly launched networks, rare entities, and niche visual catalogs lack enough local labeled examples to learn from scratch, while dirty duplicate records fracture available counts.
4. **Simple picture:** Trying to judge a house from three scattered, half-empty index cards without a photo, street map, or combined price-per-square-foot table hides what matters most.
5. **What would disprove it:** Compare a pre-trained graph or tabular foundation model against tuned gradient-boosted trees on messy raw tables with 40% missing entries or graphs whose link rules invert pre-training norms; if simple trees win or transfer turns negative, pre-training assumptions failed.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** A seasoned doctor arriving at a small rural clinic recognizes rare patterns immediately from thousands of past charts and X-rays despite scarce local records.
- **Where the analogy breaks:** Human anatomy stays constant across clinics, whereas two networks (say, a citation graph and a fraud ring) can obey opposite link rules where borrowed weights mislead.
- **Boundary / counterexample:** MultiTab's 196-dataset audit shows no single tabular model wins everywhere, and normalized scores shift with comparator lists and missing-column removal; visual encoders add cost without value on standardized industrial parts.
- **Transfer puzzle:** A home-goods marketplace expands into a new country with almost no past sales labels, duplicate seller listings, and generic two-word titles like 'wood lamp'. *Which three representation steps unlock cold-start matching, and what could still cause transfer to fail?*
  - *Strong answer:* Deduplicate split seller listings, apply multimodal image-text alignment to capture visual style omitted by generic titles, and transfer cross-country priors to overcome scarce local labels (sample_support) — while guarding against negative transfer if local tastes/sizes differ.
  - *Common misconception:* Assumes waiting for more clicks or using a bigger text-only model on two-word titles solves scarce local labels.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **Graph Foundation Model / Text-Attributed Graph** (shared map reader trained across many networks), **Entity Resolution** (merging duplicate records into one clean history), **Cross-Modal Alignment (PinSage / VLM)** (putting photos, boards, and words on one shared map)
- **Source:** `research/deep-surveys/graphs-tables-multimodal-data.md` (SHA-256: `3d6a6dfd8e5a321e…`)
- **What proof does not establish:** MultiTab's conditional rankings depend on removing heavily missing columns and applying quantile preprocessing; performance on dirty uncleaned tables must be verified locally.
