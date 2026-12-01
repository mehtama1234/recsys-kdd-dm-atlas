# Deep Survey: Why do fast search funnels drop the best answers unless stages stay aligned?

> **Wave:** 1 · **Domain:** `recsys-kdd-dm-atlas` · **Fundamental Limit:** `waiting_or_movement` · **Covered Records:** 514
> **Verified Local Sources:** `reports/pillars/retrieval-search-ranking.md`, `data/trends.json`, `data/dossiers.json`, `data/industrial_production_registry.json`, `audits/mml_v2_audit.json`

## 1. Scope & Verified Corpus Counts

- **Retrieval, Search & Ranking** (`reports/pillars/retrieval-search-ranking.md`): **514** deduplicated records · Maturity: `Mature` · Lead: `Industry-Led` · Industry share: **15.2%** · Velocity (2025–26 vs 2022–23): **0.8x**
  - *Dense & Hybrid Retrieval*: 129 records (3.5% → 1.52%, 0.44x velocity, 10.1% industry, `Plateauing`)
  - *Neural & LLM Reranking*: 124 records (3.21% → 1.43%, 0.45x velocity, 22.6% industry, `Scaling / Productionizing`)
  - *Retrieval-Augmented Generation (RAG)*: 177 records (0.44% → 2.51%, 5.22x velocity, 14.1% industry, `Breakout`)
  - *Multi-Stage Cascade Ranking*: 22 records (0.44% → 0.29%, 0.69x velocity, 40.9% industry, `Scaling / Productionizing`)
  - *Conversational & Interactive Search*: 18 records (0.58% → 0.2%, 0.4x velocity, 11.1% industry, `Plateauing`)
  - *Query Understanding & Intent*: 44 records (0.0% → 0.65%, 14.0x velocity, 2.3% industry, `Mature`)

## 2. Core Mechanism & Causal Shift

- **What changed:** Modern search pairs hybrid lexical-dense retrieval, calibrated multi-stage cascades (Alibaba/Tencent pre-ranking alignment), position-debiased listwise reranking (ECIR DebiasFirst), and catalog-grounded RAG (Amazon Rufus, Microsoft Bing Prometheus).
- **Why it helps:** Pre-built lexical and vector indexes keep lookup in milliseconds, calibrating early filters against final outcomes prevents upstream candidate loss, and live passage retrieval supplies fresh verifiable facts.
- **Fundamental limit (`waiting_or_movement`):** Web-scale search hits a waiting_or_movement limit: cross-attention over millions of pages exceeds interactive latency budgets, forcing a multi-stage funnel where stage misalignment or prompt-order bias silently degrades final answers.

## 3. Evidence Boundaries & Disproof Criterion

- **Boundary / counterexample:** When every query is an exact part number or database key, a plain lexical index is faster and avoids semantic drift; when retrieved notes omit a spec (e.g., BPA-free status), RAG must abstain instead of guessing.
- **What local evidence does not establish:** Pre-ranker reward calibration holds only while surrounding retrieval and final stages remain fixed; any objective shift requires recalibration.
- **Disproof test:** Shuffle the input order of top-20 candidates fed to a listwise reranker or change the final stage objective without recalibrating the pre-filter; if top-5 outputs flip with input order or end-to-end recall drops, alignment and position debiasing are broken.
