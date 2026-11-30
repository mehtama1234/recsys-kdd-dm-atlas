# Causal Discovery & Uplift Modeling

> **Status:** `draft_awaiting_meaning_review` · **Claims allowed:** `false` · **Kind:** `conference_topic` · **ID:** `conference_topic:causal-discovery-uplift`

## Provenance

- **Source:** `reports/pillars/causal-auctions-ads-marketplaces.md`
- **SHA-256:** `33826074eaf867f9f11b1b75f749a3180f78e79b669483e268194f9151492d45`
- **Inspection scope:** `selected_sections_read`
- **Sections inspected:** Pillar overview and 'Causal Discovery & Uplift Modeling' section in reports/pillars/causal-auctions-ads-marketplaces.md (118 records, Mature, Co-Evolving).

## 5-Rung Why-Ladder

1. **What changed:** Targeting systems estimate incremental treatment effects (uplift / CATE) and causal graphs rather than targeting whoever has the highest raw predicted conversion probability.
2. **Why it helps:** Separating persuadable users from 'sure things' (who would buy anyway) and 'do-not-disturbs' focuses subsidies, coupons, or nudges where the action actually changes the outcome.
3. **Why that matters (`incentive_or_proxy_gap`):** Predictive targeting hits an incentive_or_proxy_gap limit: correlation predicts who *will* convert, not who converts *because* of the coupon — wasting budget on people who would have bought anyway.
4. **Simple picture:** Handing a 20% off coupon to someone already walking up to the cash register with the item gives away margin without creating a single extra sale.
5. **Disproof test:** Run a randomized holdout comparing uplift targeting against raw conversion-probability targeting at equal coupon budget; if uplift targeting fails to generate higher incremental profit per dollar spent, unmeasured confounding broke the causal estimate.

## MML Layer 1 — Everyday Words First

- **Declared everyday words (6):** `extra`, `cause`, `waste`, `nudge`, `would`, `change`

**Question & purpose:** Why is giving coupons to your most likely buyers often a waste of money?

**Plain answer:** Likely buyers were already going to buy without a discount, so paying them creates no extra sales. Estimating who actually changes their mind because of the nudge puts budget where it makes a real difference.

**Answer-changing condition:** This works only when past data lets you separate real cause from coincidence, or when you test with a random holdout group. Hidden differences between groups can fool the estimate.

## MML Layer 2 — Analogy, Boundary & Transfer

**Familiar situation:** Watering only the dry plants that will perk up, instead of pouring extra water on plants sitting in a puddle.

**What the analogy does not preserve:** You can see dry soil directly, whereas for any single customer you can never observe both worlds (with coupon and without coupon) at the exact same moment.

**Transfer puzzle:** A streaming app emails retention discounts to users predicted to renew next month and celebrates a 92% renewal rate among emailed users. Why is that metric misleading?

- **Strong:** Raw renewal rate measures outcome correlation, not incremental lift (incentive_or_proxy_gap); without a randomized holdout or valid counterfactual estimate, those 92% may have renewed anyway.
- **Partial:** Notes they need a control group without distinguishing conversion prediction from incremental uplift.
- **Misconception:** Treats a high conversion rate among targeted users as proof that the targeting campaign caused the conversions.

## MML Layer 3 — Precise Terms & Evidence Boundaries

### Precise Terms Anchored to Plain Meanings

- **Uplift Modeling / CATE** — *estimating who changes because of the nudge*: Estimating the Conditional Average Treatment Effect — the incremental change in outcome caused by an intervention.
- **Confounding** — *a hidden third factor creating fake cause*: An unobserved variable that affects both who receives a treatment and the outcome, biasing naive comparisons.
- **Counterfactual** — *what would have happened without the action*: The unobserved alternative outcome for the same user under a different treatment.

### Supported Evidence (Pinned to Source)

- Unified 2022–2026 atlas counts for Causal Discovery & Uplift Modeling: 118 records (102 academia, 4 industry track, 10 industrial lab, 2 engineering blog); share shifted from 1.31% (2022–23) to 1.55% (2025–26) (1.18x velocity, 13.6% industry share, Mature, Co-Evolving).
- Industrial-lab & industry-track exemplars in source dossier: Optimizing Marketing Subsidies via Counterfactual Learning with Asymmetric Reward Function (SIGIR 2026, deep_essay); MCLMR: A Model-Agnostic Causal Learning Framework for Multi-Behavior Recommendation (WWW 2026, deep_essay); TRACE: A Conversational Framework for Sustainable Tourism Recommendation with Agentic Counterfactual Explanations (SIGIR 2026, deep_essay).
- Academic frontier exemplars in source dossier: Counterfactual Augmented Causal Reasoning for Aspect-Based Sentiment Analysis (WWW 2026, deep_essay); Beyond Semantic Relevance: Counterfactual Risk Minimization for Robust Retrieval-Augmented Generation (SIGIR 2026, deep_essay); From Sold-Out to Sales Uplift: Causal Inference for Intelligent Inventory Management on Online Travel Platforms (WWW 2026, deep_essay).

### Boundaries & Limits

- All counts reflect the unified atlas corpus (upstream 2024–2026 conference catalogs + 2022–2025 arXiv-indexed baselines + curated industrial registry) rather than an exhaustive proceedings census.
- Author-reported online or benchmark gains in linked papers were not independently reproduced.
- Recorded exemplar limit (Optimizing Marketing Subsidies via Counterfactual Learning w): The method assumes that historical subsidy allocations provide sufficient signal to estimate optimal subsidies, which may not hold if past policies were poorly designed. The asymmetric loss requires knowing profit margin
- Recorded exemplar limit (MCLMR: A Model-Agnostic Causal Learning Framework for Multi-): The abstract does not specify the exact causal graph, the intervention formula, the datasets, the target behaviors, or the size of the reported gains. The method depends on the causal assumptions being approximately righ
