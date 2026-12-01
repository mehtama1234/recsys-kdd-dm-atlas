# recsys-kdd-dm-atlas — Why do likely-buyer coupons and consumer-only ranking backfire in real markets?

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

---

# Why do likely-buyer coupons and consumer-only ranking backfire in real markets?

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** extra, budget, shared, price, both, waste

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** Why can maximizing raw clicks, single-auction bids, or one-sided consumer scores waste money and break real marketplaces?

Giving discounts to likely buyers wastes money on people who would have bought anyway, and pushing every diner to one tiny kitchen creates long lines. Measuring real extra lift, pacing fixed daily budgets across the day, and balancing both sides of a shared market align choices with lasting value.

## 5-Rung Why-Ladder (Fundamental Limit: `incentive_or_proxy_gap`)
1. **What changed:** Commercial systems shift from raw conversion/click prediction to causal uplift (CATE), trajectory-level generative auto-bidding (Alibaba AIGB), multi-week long-term value pricing (KDD AIGP), price-elastic booking rankers (Airbnb), and two-sided marketplace dispatch (DoorDash/Uber).
2. **Why it helps:** Uplift focuses subsidies on persuadable users, trajectory bidding respects daily budget/ROI limits across traffic waves, and two-sided balancing prevents finite supply congestion.
3. **Why that matters:** Market decisions hit an incentive_or_proxy_gap limit (plus hard supply/budget boundaries): raw clicks and short-term conversions diverge from incremental profit, multi-week retention, and shared-supply marketplace equilibrium.
4. **Simple picture:** Handing a 20% off coupon to someone already standing at the cash register gives away profit without creating one extra sale.
5. **What would disprove it:** Run a randomized holdout comparing uplift targeting vs. likely-buyer targeting at equal budget, or compare a user-randomized marketplace A/B test against a whole-city switchback; if user-level gains vanish under switchback or multi-agent rollout, proxy/interference bias drove the offline win.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** Directing rush-hour cars across two bridges instead of routing everyone onto the shortest bridge until it gridlocks.
- **Where the analogy breaks:** Bridges do not quit if they get too few cars, whereas couriers, merchants, and creators leave a platform if ranking starves them of income, and rival ad bidders actively change clearing prices.
- **Boundary / counterexample:** Digital media with unlimited copies does not suffer physical courier congestion; switchback experiments remove cannibalization bias but have fewer test windows, requiring longer runtimes to detect small effects.
- **Transfer puzzle:** A delivery app runs a user-level A/B test giving treatment users priority courier dispatch; treatment orders rise 10%, so leadership forecasts +10% total company orders on full launch. *Why will full launch likely deliver near 0% net lift, and what test exposes this beforehand?*
  - *Strong answer:* Couriers are finite and shared (boundary_constraint + proxy gap); treatment users cannibalized control's couriers, which a whole-city switchback experiment reveals before launch.
  - *Common misconception:* Assumes a user-randomized lift in a supply-constrained marketplace scales linearly to 100% rollout.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **Uplift Modeling (CATE)** (targeting mind-changers for real extra sales), **Generative Auto-Bidding (AIGB) & LTV Pricing (AIGP)** (planning whole-day bids and multi-week pricing under limits), **Switchback Experimentation** (flipping an entire city zone on and off over time blocks)
- **Source:** `research/deep-surveys/causal-auctions-marketplaces.md` (SHA-256: `3653e78eb88ab5e1…`)
- **What proof does not establish:** AIGP's 7-day (+8.3% GMV) and 14-day gains depend on layered reward validation because DPO inherits any estimation error inside its LTVE critic.
