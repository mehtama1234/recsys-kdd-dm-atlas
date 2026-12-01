# Deep Survey: Why do shared item codes beat random IDs when millions of new items arrive?

> **Wave:** 1 · **Domain:** `recsys-kdd-dm-atlas` · **Fundamental Limit:** `information` · **Covered Records:** 1,480
> **Verified Local Sources:** `reports/pillars/recommender-systems-personalization.md`, `data/trends.json`, `data/dossiers.json`, `data/industrial_production_registry.json`, `audits/mml_v2_audit.json`

## 1. Scope & Verified Corpus Counts

- **Recommender Systems & Personalization** (`reports/pillars/recommender-systems-personalization.md`): **1,480** deduplicated records · Maturity: `Scaling / Productionizing` · Lead: `Industry-Led` · Industry share: **25.5%** · Velocity (2025–26 vs 2022–23): **0.56x**
  - *Generative Recommendation & Semantic IDs*: 136 records (0.15% → 1.94%, 9.95x velocity, 56.6% industry, `Breakout`)
  - *Sequential & Long-Horizon Modeling*: 125 records (2.19% → 1.44%, 0.67x velocity, 20.8% industry, `Scaling / Productionizing`)
  - *Multi-Objective & Slate Ranking*: 37 records (0.15% → 0.47%, 2.6x velocity, 43.2% industry, `Scaling / Productionizing`)
  - *Cold-Start & Cross-Domain Transfer*: 81 records (1.17% → 0.95%, 0.82x velocity, 23.5% industry, `Scaling / Productionizing`)
  - *Conversational & Agentic RecSys*: 297 records (3.65% → 3.72%, 1.02x velocity, 20.2% industry, `Scaling / Productionizing`)
  - *Session, Context & Collaborative Filtering*: 804 records (21.61% → 7.7%, 0.36x velocity, 22.3% industry, `Scaling / Productionizing`)

## 2. Core Mechanism & Causal Shift

- **What changed:** Recommender systems replace flat random item ID tables and separate retrieve-then-rerank funnels with hierarchical multi-token Semantic IDs and unified sequence generators (Google TIGER, Meta HSTU, Kuaishou OneRec, Meituan MTGR, FORGE, DIGER).
- **Why it helps:** Similar items share leading code prefixes so newly uploaded or rare items inherit preference signal immediately, while unified generation removes early stage hand-offs that drop relevant candidates.
- **Fundamental limit (`information`):** Recommendation catalogs hit a fundamental information limit: flat random IDs carry zero shared structure across sparse or newly uploaded items, and upstream stage boundaries discard sequence context before final scoring.

## 3. Evidence Boundaries & Disproof Criterion

- **Boundary / counterexample:** On small, slow-changing catalogs with plenty of clicks per item, or when real-time local cross features (distance, inventory, price) dominate, flat-ID or hybrid cross-feature rankers (like Meituan MTGR) match or beat pure sequence code generation at lower serving cost.
- **What local evidence does not establish:** Author-reported online lifts (Meta HSTU 12.4%, Kuaishou OneRec +1.68% to +6.56%) were not independently replicated and depend on hyperscaler event scale and custom serving infrastructure.
- **Disproof test:** Hold total compute and catalog size constant on a stable catalog with abundant clicks per item or freeze the codebook under rapid churn; if hierarchical code generation fails to beat a tuned flat-ID cascade once codebook drift is measured, the advantage does not hold in that regime.
