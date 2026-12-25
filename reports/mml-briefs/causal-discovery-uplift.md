# Causal Discovery & Uplift Modeling

> **Status:** `draft_awaiting_meaning_review` · **Claims allowed:** `false` · **Kind:** `conference_topic` · **ID:** `conference_topic:causal-discovery-uplift`

## Provenance

- **Source:** `reports/pillars/causal-auctions-ads-marketplaces.md`
- **SHA-256:** `33826074eaf867f9f11b1b75f749a3180f78e79b669483e268194f9151492d45`
- **Inspection scope:** `selected_sections_read`
- **Sections inspected:** Pillar overview and 'Causal Discovery & Uplift Modeling' section in reports/pillars/causal-auctions-ads-marketplaces.md (118 records, Mature, Co-Evolving).

## 5-Rung Why-Ladder

1. **What changed.** Targeting systems estimate incremental treatment effects (uplift / CATE) and causal graphs rather than targeting whoever has the highest raw predicted conversion probability.
2. **Why it helps.** Separating persuadable users from 'sure things' (who would buy anyway) and 'do-not-disturbs' focuses subsidies, coupons, or nudges where the action actually changes the outcome.
3. **Why that matters (a gap between the measure and the goal).** Predictive targeting hits a gap between the measure and the goal. Correlation predicts who *will* convert, not who converts *because* of the coupon. That wastes budget on people who would have bought anyway.
4. **Where you see it.** An online store plans to send a 20% off coupon. A simple system picks the shoppers most likely to buy. Many of them buy anyway, so the coupon only cuts the store's profit. An uplift system estimates how much the coupon changes each shopper's chance of buying. It sends coupons to shoppers whose choice actually depends on the discount.
5. **Disproof test.** Run a randomized holdout comparing uplift targeting against raw conversion-probability targeting at equal coupon budget. If uplift targeting fails to generate higher incremental profit per dollar spent, unmeasured confounding broke the causal estimate.

## MML Layer 1 — Everyday Words First

- **Declared everyday words (6).** `extra`, `cause`, `waste`, `nudge`, `would`, `change`

**Question & purpose.** Why is giving coupons to your most likely buyers often a waste of money?

**Plain answer.** Likely buyers would buy without a discount. Paying them creates no extra sales. Estimating who changes their mind because of the nudge puts the budget where it causes a real difference.

**Answer-changing condition.** This works only when past data separates real cause from coincidence. It also works when you test on a random group that gets no coupon. Hidden differences between groups fool the estimate.

## MML Layer 2 — Real Example, Limits & Transfer

**Where you see it.** A shopper gets a discount code by email for an item already sitting in their cart. They were going to buy it at full price. The store paid for a sale it already had.

**What this example does not show.** For any single customer, you never see both outcomes at the same moment. You see what happened with the coupon or without it, never both. So the effect for one person is always an estimate.

**Transfer puzzle.** A streaming app emails retention discounts to users predicted to renew next month and celebrates a 92% renewal rate among emailed users. Why is that metric misleading?

- **Strong.** Raw renewal rate measures outcome correlation, not incremental lift (a gap between the measure and the goal). Without a randomized holdout or valid counterfactual estimate, those 92% may have renewed anyway.
- **Partial.** Notes they need a control group without distinguishing conversion prediction from incremental uplift.
- **Misconception.** Treats a high conversion rate among targeted users as proof that the targeting campaign caused the conversions.

## MML Layer 3 — Precise Terms & Evidence Boundaries

### Precise Terms Anchored to Plain Meanings

- **Uplift Modeling / CATE** — *estimating who changes because of the nudge*. Estimating the Conditional Average Treatment Effect — the incremental change in outcome caused by an intervention.
- **Confounding** — *a hidden third factor creating fake cause*. An unobserved variable that affects both who receives a treatment and the outcome, biasing naive comparisons.
- **Counterfactual** — *what would have happened without the action*. The unobserved alternative outcome for the same user under a different treatment.

### Supported Evidence (Pinned to Source)

- The unified 2022–2026 atlas counts 118 records for Causal Discovery & Uplift Modeling. Of these, 102 are from academia, 4 from industry tracks, 10 from industrial labs and 2 from engineering blogs. The topic's share moved from 1.31% (2022–23) to 1.55% (2025–26). Velocity is 1.18x and the industry share is 13.6% (stage: Mature; lead: Co-Evolving).

### Exemplar papers, as recorded

- Industrial-lab & industry-track exemplars in source dossier: Optimizing Marketing Subsidies via Counterfactual Learning with Asymmetric Reward Function (SIGIR 2026, deep_essay); MCLMR: A Model-Agnostic Causal Learning Framework for Multi-Behavior Recommendation (WWW 2026, deep_essay); TRACE: A Conversational Framework for Sustainable Tourism Recommendation with Agentic Counterfactual Explanations (SIGIR 2026, deep_essay).
- Academic frontier exemplars in source dossier: Counterfactual Augmented Causal Reasoning for Aspect-Based Sentiment Analysis (WWW 2026, deep_essay); Beyond Semantic Relevance: Counterfactual Risk Minimization for Robust Retrieval-Augmented Generation (SIGIR 2026, deep_essay); From Sold-Out to Sales Uplift: Causal Inference for Intelligent Inventory Management on Online Travel Platforms (WWW 2026, deep_essay).

### Boundaries & Limits

- All counts come from the unified atlas corpus, not from a complete count of every proceedings paper. The corpus joins upstream 2024–2026 conference catalogs, 2022–2025 arXiv-indexed baselines and a curated industrial registry.
- Author-reported online or benchmark gains in linked papers were not independently reproduced.

### Exemplar limits, as recorded

- Recorded exemplar limit (Optimizing Marketing Subsidies via Counterfactual Learning w): The method assumes that historical subsidy allocations provide sufficient signal to estimate optimal subsidies, which may not hold if past policies were poorly designed. The asymmetric loss requires knowing profit margin
- Recorded exemplar limit (MCLMR: A Model-Agnostic Causal Learning Framework for Multi-): The abstract does not specify the exact causal graph, the intervention formula, the datasets, the target behaviors, or the size of the reported gains. The method depends on the causal assumptions being approximately righ
