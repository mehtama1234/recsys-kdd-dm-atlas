# Deep Survey: Why do likely-buyer coupons and consumer-only ranking backfire in real markets?

> **Wave:** 2 · **Domain:** `recsys-kdd-dm-atlas` · **Fundamental Limit:** `incentive_or_proxy_gap` · **Covered Records:** 484
> **Verified Local Sources:** `reports/pillars/causal-auctions-ads-marketplaces.md`, `data/trends.json`, `data/dossiers.json`, `data/industrial_production_registry.json`, `audits/mml_v2_audit.json`

## 1. Scope & Verified Corpus Counts

- **Causal Inference, Auctions, Ads & Marketplaces** (`reports/pillars/causal-auctions-ads-marketplaces.md`): **484** deduplicated records · Maturity: `Scaling / Productionizing` · Lead: `Industry-Led` · Industry share: **24.8%** · Velocity (2025–26 vs 2022–23): **0.89x**
  - *Causal Discovery & Uplift Modeling*: 118 records (1.31% → 1.55%, 1.18x velocity, 13.6% industry, `Mature`)
  - *Autobidding, Pacing & Ad Auctions*: 115 records (1.17% → 1.49%, 1.26x velocity, 39.1% industry, `Scaling / Productionizing`)
  - *Two-Sided Marketplaces & Creator Economics*: 75 records (0.88% → 0.96%, 1.09x velocity, 13.3% industry, `Mature`)
  - *Pricing, Assortment & E-Commerce Conversion*: 114 records (1.9% → 1.32%, 0.7x velocity, 29.8% industry, `Scaling / Productionizing`)
  - *RL & Long-Term Value Optimization*: 62 records (1.46% → 0.68%, 0.48x velocity, 24.2% industry, `Scaling / Productionizing`)

## 2. Core Mechanism & Causal Shift

- **What changed:** Commercial systems shift from raw conversion/click prediction to causal uplift (CATE), trajectory-level generative auto-bidding (Alibaba AIGB), multi-week long-term value pricing (KDD AIGP), price-elastic booking rankers (Airbnb), and two-sided marketplace dispatch (DoorDash/Uber).
- **Why it helps:** Uplift focuses subsidies on persuadable users, trajectory bidding respects daily budget/ROI limits across traffic waves, and two-sided balancing prevents finite supply congestion.
- **Fundamental limit (`incentive_or_proxy_gap`):** Market decisions hit an incentive_or_proxy_gap limit (plus hard supply/budget boundaries): raw clicks and short-term conversions diverge from incremental profit, multi-week retention, and shared-supply marketplace equilibrium.

## 3. Evidence Boundaries & Disproof Criterion

- **Boundary / counterexample:** Digital media with unlimited copies does not suffer physical courier congestion; switchback experiments remove cannibalization bias but have fewer test windows, requiring longer runtimes to detect small effects.
- **What local evidence does not establish:** AIGP's 7-day (+8.3% GMV) and 14-day gains depend on layered reward validation because DPO inherits any estimation error inside its LTVE critic.
- **Disproof test:** Run a randomized holdout comparing uplift targeting vs. likely-buyer targeting at equal budget, or compare a user-randomized marketplace A/B test against a whole-city switchback; if user-level gains vanish under switchback or multi-agent rollout, proxy/interference bias drove the offline win.
