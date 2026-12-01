# recsys-kdd-dm-atlas — Why do likely-buyer coupons and consumer-only ranking backfire in real markets?

# Deep First-Principles Survey: Why do likely-buyer coupons and consumer-only ranking backfire in real markets?

> **Wave:** 2 · **Topic Slug:** `causal-auctions-marketplaces` · **Domain:** `recsys-kdd-dm-atlas` · **Fundamental Limit:** `incentive_or_proxy_gap` · **Verified Corpus Records:** 484
> **Pinned Local Sources:** `reports/pillars/causal-auctions-ads-marketplaces.md`, `data/dossiers.json`, `data/trends.json`, `data/industrial_production_registry.json`, `data/exports/lab-verification-results.json`, `packets/**/*.json`

## 1. Executive Framing & 2022–2026 Landscape

**Everyday puzzle:** Why can maximizing raw clicks, single-auction bids, or one-sided consumer scores waste money and break real marketplaces?

Giving discounts to likely buyers wastes money on people who would have bought anyway, and pushing every diner to one tiny kitchen creates long lines. Measuring real extra lift, pacing fixed daily budgets across the day, and balancing both sides of a shared market align choices with lasting value.

| Subtheme | Records | 2022–23 Share | 2025–26 Share | Velocity | Industry % | Maturity | Lead |
| --- | ---: | ---: | ---: | ---: | ---: | --- | --- |
| Causal Discovery & Uplift Modeling | 118 | 1.31% | 1.55% | 1.18x | 13.6% | Mature | Co-Evolving |
| Autobidding, Pacing & Ad Auctions | 115 | 1.17% | 1.49% | 1.26x | 39.1% | Scaling / Productionizing | Industry-Led |
| Two-Sided Marketplaces & Creator Economics | 75 | 0.88% | 0.96% | 1.09x | 13.3% | Mature | Co-Evolving |
| Pricing, Assortment & E-Commerce Conversion | 114 | 1.9% | 1.32% | 0.7x | 29.8% | Scaling / Productionizing | Industry-Led |
| RL & Long-Term Value Optimization | 62 | 1.46% | 0.68% | 0.48x | 24.2% | Scaling / Productionizing | Industry-Led |

## 2. Subtheme-by-Subtheme Deep Dive (Academia vs. Industrial Labs vs. Production)

### Causal Discovery & Uplift Modeling (`causal-discovery-uplift`)

- **Definition:** Estimating treatment effects, causal graphs, instrumental variables, and uplift targeting.
- **Counts & Trajectory:** **118** records (102 academia, 4 industry track, 10 industrial lab, 2 engineering blog) · Share: **1.31% → 1.55%** (1.18x) · **Mature** · **Co-Evolving**
- **Fundamental Limit (`incentive_or_proxy_gap`):** Predictive targeting hits an incentive_or_proxy_gap limit: correlation predicts who *will* convert, not who converts *because* of the coupon — wasting budget on people who would have bought anyway.
- **Plain-Language Mechanism:** Likely buyers were already going to buy without a discount, so paying them creates no extra sales. Estimating who actually changes their mind because of the nudge puts budget where it makes a real difference. *This works only when past data lets you separate real cause from coincidence, or when you test with a random holdout group. Hidden differences between groups can fool the estimate.*
- **What Changed:** Targeting systems estimate incremental treatment effects (uplift / CATE) and causal graphs rather than targeting whoever has the highest raw predicted conversion probability.
- **Simple Picture:** Handing a 20% off coupon to someone already walking up to the cash register with the item gives away margin without creating a single extra sale.
- **Disproof Test:** Run a randomized holdout comparing uplift targeting against raw conversion-probability targeting at equal coupon budget; if uplift targeting fails to generate higher incremental profit per dollar spent, unmeasured confounding broke the causal estimate.
- **Industrial Lab & Deployed Production Evidence:**
  - **Optimizing Marketing Subsidies via Counterfactual Learning with Asymmetric Reward Function** (SIGIR 2026 [Microsoft], `deep_essay`)
    - *Reported outcome:* The practical benefit is higher profit from subsidy allocation. By optimizing for actual profit rather than treatment effect accuracy, companies allocate subsidies to the items where they move customer decisions most profitably. This reduces wasted subsidy on low-margin items or 
    - *Stated limits:* The method assumes that historical subsidy allocations provide sufficient signal to estimate optimal subsidies, which may not hold if past policies were poorly designed. The asymmetric loss requires knowing profit margins, which must be specified correctly. Th
  - **MCLMR: A Model-Agnostic Causal Learning Framework for Multi-Behavior Recommendation** (WWW 2026 [Microsoft], `deep_essay`)
    - *Reported outcome:* The payoff is a plug-in way to make existing multi-behavior recommenders less dependent on biased action logs. The abstract claims MCLMR can be integrated into various multi-behavior architectures, uses causal intervention for unbiased preference estimation, dynamically fuses aux
    - *Stated limits:* The abstract does not specify the exact causal graph, the intervention formula, the datasets, the target behaviors, or the size of the reported gains. The method depends on the causal assumptions being approximately right: if the graph leaves out an important 
  - **TRACE: A Conversational Framework for Sustainable Tourism Recommendation with Agentic Counterfactual Explanations** (SIGIR 2026 [Google], `deep_essay`)
    - *Reported outcome:* Users report higher satisfaction with their overall travel plans and report greater reflection on environmental impact of their choices. The system successfully recommends greener alternatives that users actually select at meaningful rates. Real deployment showed that users appre
    - *Stated limits:* The method assumes that users will reflect on sustainability and adjust their choices when alternatives are presented; some users may ignore sustainability entirely regardless. Counterfactual explanations are only useful if genuinely viable greener alternative
- **Academic Frontier Exemplars:**
  - **Counterfactual Augmented Causal Reasoning for Aspect-Based Sentiment Analysis** (WWW 2026, `deep_essay`)
    - *Approach & qualification:* They create fake examples showing what happens if a shortcut word changes, then train the model to ignore those shortcuts.
  - **Beyond Semantic Relevance: Counterfactual Risk Minimization for Robust Retrieval-Augmented Generation** (SIGIR 2026, `deep_essay`)
    - *Approach & qualification:* Simulate user biases during training to teach the system what evidence actually convinces the AI to give the right answer despite biased prompts.
  - **From Sold-Out to Sales Uplift: Causal Inference for Intelligent Inventory Management on Online Travel Platforms** (WWW 2026, `deep_essay`)
    - *Approach & qualification:* Use statistical causality math to predict which inventory additions would genuinely increase the platform's total revenue, and check hotel acceptance odds and room scarcity before acting.

### Autobidding, Pacing & Ad Auctions (`autobidding-pacing-ad-auctions`)

- **Definition:** Mechanism design, RTB bidding, budget pacing, and sponsored search/feed ad allocation.
- **Counts & Trajectory:** **115** records (70 academia, 12 industry track, 28 industrial lab, 5 engineering blog) · Share: **1.17% → 1.49%** (1.26x) · **Scaling / Productionizing** · **Industry-Led**
- **Fundamental Limit (`boundary_constraint`):** Real-time ad auctions hit a boundary_constraint limit: every advertiser has a hard daily budget and ROI floor competing against other strategic bidders whose prices shift hour by hour.
- **Plain-Language Mechanism:** A hard daily budget means overspending early leaves nothing for better bargains later in the day. Pacing bids across the whole day balances winning good spots while staying inside budget and return limits. *Trajectory pacing works well when daily traffic patterns are steady. When rival bidders suddenly change tactics at the same time, yesterday's price curve breaks.*
- **What Changed:** Ad platforms replace myopic per-impression bid rules with trajectory-level RL and generative/diffusion auto-bidders (e.g., Alibaba AIGB) that pace spend across the full day under strict ROI and budget constraints.
- **Simple Picture:** Going to a day-long estate auction with a strict $500 envelope means saving bids for afternoon bargains instead of spending all $500 in the first ten minutes.
- **Disproof Test:** Test a generative auto-bidder in a multi-agent market where rival advertisers also adapt their bids simultaneously; if offline single-agent gains disappear under equilibrium shift, the bidder overfit static historical prices.
- **Industrial Lab & Deployed Production Evidence:**
  - **AIGB / Generative Auto-Bidding in Online Advertising Auctions** (NeurIPS 2024 [Alibaba], `deployed_system`)
    - *Reported outcome:* Alibaba reported improved GMV and ROI constraint satisfaction in live e-commerce ad auctions.
    - *Stated limits:* Offline-to-online market equilibrium shifts when multiple advertisers adopt generative bidders simultaneously.
  - **Generative Auto-Bidding with Unified Modeling and Exploration** (SIGIR 2026 [Alibaba], `deep_essay`)
    - *Reported outcome:* The concrete payoffs from this approach are measurable and significant. On standard benchmarks, this approach outperforms simpler alternatives. The improvements come from better structure handling and reasoning. Real deployments benefit from the system's reliability and robustnes
    - *Stated limits:* This approach has limitations that should be understood. It assumes certain properties of input data that may not always hold. It depends on quality of structure and relationships being correctly extracted. If source information is fundamentally wrong or incom
  - **Q-Regularized Generative Auto-Bidding: From Suboptimal Trajectories to Optimal Policies** (KDD 2026 [Alibaba], `deep_essay`)
    - *Reported outcome:* Advertisers can now optimize spending automatically, achieving better ROI without expensive manual bidding or extensive hyperparameter tuning. The system learns from historical data and safely explores better policies without deploying untested strategies to live auctions. E-comm
    - *Stated limits:* The paper assumes historical data contains diverse enough examples for Q-learning to generalize; if history is narrow, Q-estimates are unreliable. The Decision Transformer assumes sequential decision structure; some auction systems may not be naturally sequent
- **Academic Frontier Exemplars:**
  - **TAR: Generative Auto-Bidding and Budget Pacing via Multi-Scale Trajectory Modeling** (SIGIR 2026, `deep_essay`)
    - *Approach & qualification:* Generate sequences of bids and budgets at coarse time scales where feedback is dense, then refine them at finer scales, so the AI learns from clear, timely signals and can make stable long-term plans.
  - **LBM: Hierarchical Large Auto-Bidding Model via Reasoning and Acting** (WWW 2026, `deep_essay`)
    - *Approach & qualification:* Use an AI system that reads and writes language to think through the economics first, then make specific bid decisions, bringing human reasoning to automated auctions.
  - **AHBid: An Adaptable Hierarchical Bidding Framework for Cross-Channel Advertising** (WWW 2026, `deep_essay`)
    - *Approach & qualification:* Use a system that plans budget changes from historical patterns, then adjusts moment-by-moment when reality shifts from the plan.

### Two-Sided Marketplaces & Creator Economics (`two-sided-marketplaces-creator-economics`)

- **Definition:** Matching supply and demand, creator incentives, ridesharing/delivery dispatch, and equilibrium.
- **Counts & Trajectory:** **75** records (65 academia, 5 industry track, 5 industrial lab, 0 engineering blog) · Share: **0.88% → 0.96%** (1.09x) · **Mature** · **Co-Evolving**
- **Fundamental Limit (`boundary_constraint`):** Two-sided platforms hit a boundary_constraint limit: physical supply is finite and shared, so improving one user's match directly consumes supply needed by another user (network interference).
- **Plain-Language Mechanism:** Real kitchens, drivers, and seats are limited and shared. Pushing everyone toward the same top pick creates long lines and delays, so ranking must balance both sides of the market at once. *Supply balancing is vital whenever items or slots are scarce (rides, tables, couriers). For digital files with unlimited copies, one user watching does not block another.*
- **What Changed:** Marketplace ranking and dispatch systems jointly optimize both sides of the market (consumers + couriers/merchants/creators) and evaluate with cluster or switchback tests instead of consumer-only ranking.
- **Simple Picture:** Sending every hungry diner in town to the single highest-rated tiny cafe creates a two-hour line that ruins the meal for everyone, while great cafes next door sit empty.
- **Disproof Test:** Compare a standard user-randomized A/B test against a time-region switchback test on a supply-constrained delivery market; if the user-level test shows a huge lift that vanishes under switchback, the apparent gain was cannibalized from control users.
- **Industrial Lab & Deployed Production Evidence:**
  - **Two-Sided Marketplace Ranking & Real-Time Dispatch Optimization at DoorDash and Uber** (KDD 2024 [DoorDash, Uber], `deployed_system`)
    - *Reported outcome:* Reported reductions in late deliveries and interference bias compared to naive user-level randomization.
    - *Stated limits:* Switchback experiments have lower statistical power and require careful geographic/temporal clustering.
  - **LiquidityPool: Game-Theoretic Analysis of Stakeholder Revenue in Ranking-Dependent DeFi** (WWW 2026 [Huawei], `deep_essay`)
    - *Reported outcome:* The abstract presents LiquidityPool as a fund-aggregation protocol and reports a multi-leader/multi-follower game analysis, a critical asymmetry threshold, convergence toward concentration under the stated conditions, and validation with real Ethereum data. It also reports that 9
    - *Stated limits:* The available abstract does not provide the payoff equation, leader/follower timing, information assumptions, stability proof details, Ethereum sample period, pool fees, governance, withdrawal rules, or the definition of social welfare. The result depends on c
  - **Quantum-Safe, Efficient, and AI-Enhanced Blockchains for the Web: A Cooperative Tutorial on Quantum Computing, Blockchain Applications, and Data Standards** (WWW 2026 [Amazon], `deep_essay`)
    - *Reported outcome:* The abstract presents a cooperative tutorial and roadmap covering quantum computing, post-quantum and quantum-assisted cryptography, blockchain architecture, privacy, governance, and data standards. It also includes hands-on comparison of cloud quantum backends through Amazon Bra
    - *Stated limits:* The available abstract does not identify a selected post-quantum algorithm, formal threat model, migration schedule, benchmark workload, consensus design, or quantum-backend result. A quantum computer that demonstrates a small circuit in the cloud is not evide
- **Academic Frontier Exemplars:**
  - **Alzo: Auto-Tuning with Reinforcement Learning for DAG-based Blockchains** (WWW 2026, `deep_essay`)
    - *Approach & qualification:* Use trial-and-reward learning to automatically adjust the most critical settings in real time, watching performance at each stage to stay fast and stable under any load.
  - **Decentralized Video Provenance at the Edge: Blockchain-Assisted Integrity for Security Camera Streams** (WWW 2026, `deep_essay`)
    - *Approach & qualification:* Use blockchain—a tamper-proof ledger—to record when footage was captured and unchanged, making fake-detection possible without trusting one authority.
  - **ZABAPAD 2026: 1st Workshop on Zero-knowledge Proof and Blockchain for WEB 4.0: Advancing the Post-quantum and Decentralized Era** (WWW 2026, `deep_essay`)
    - *Approach & qualification:* A workshop explores zero-knowledge proofs (ways to prove facts without showing the data) and blockchain for secure, decentralized identity.

### Pricing, Assortment & E-Commerce Conversion (`pricing-assortment-ecommerce`)

- **Definition:** Dynamic pricing, conversion modeling, demand forecasting, and e-commerce merchandising.
- **Counts & Trajectory:** **114** records (80 academia, 15 industry track, 17 industrial lab, 2 engineering blog) · Share: **1.9% → 1.32%** (0.7x) · **Scaling / Productionizing** · **Industry-Led**
- **Fundamental Limit (`incentive_or_proxy_gap`):** Retail ranking hits an incentive_or_proxy_gap limit: cheap-looking or clickbait listings draw high click rates but fail to convert or trigger high returns, diverging sharply from true purchase value.
- **Plain-Language Mechanism:** People click on flashy items out of curiosity without buying, or return items whose hidden fees or fit disappoint them. Ranking by real price fit and completed, kept orders aligns the shelf with what buyers actually want. *Full-funnel ranking matters when buying is rarer and costlier than clicking. If every click already represents a finished action, click rate is close enough.*
- **What Changed:** E-commerce rankers model price elasticity, multi-step conversion funnels (click → cart → purchase → non-return), and fine-grained SKU assortment instead of optimizing raw product clicks.
- **Simple Picture:** Putting a flashy $500 jacket in the store window draws lots of people inside to look, but stocking well-priced coats people actually buy and keep pays the rent.
- **Disproof Test:** Track post-purchase return rates, host/seller acceptance, and net bookings alongside click-through rate; if a ranker boosts clicks while net completed orders or trip quality drop, the funnel proxy is misaligned.
- **Industrial Lab & Deployed Production Evidence:**
  - **Airbnb Search Ranking: Real-Time Personalization, Pricing Elasticity & Marketplace Conversion** (KDD 2024 [Airbnb], `deployed_system`)
    - *Reported outcome:* Airbnb reported sustained booking conversion gains and higher trip-quality scores in live search.
    - *Stated limits:* Long booking-to-stay lag delays ground-truth satisfaction feedback by weeks or months.
  - **Beyond Item-Level Prediction: Fine-Grained CVR Modeling with Price SKU in E-Commerce Recommendation** (WWW 2026 [Alibaba], `deep_essay`)
    - *Reported outcome:* The abstract reports that PSKU4Rec reduces sparsity by six times, improves offline CVR accuracy and price consistency on Taobao App data, and passes online A/B testing. It also describes a PSKU-aware prediction network and an application module for estimated transaction price and
    - *Stated limits:* The abstract does not specify the price-grouping rule, feature set, dataset size, category breakdown, A/B sample size, or which outcome each online test measures. Grouping by price can discard size, color, bundle, brand, availability, and quality differences t
  - **Cheaper is Better: A Discount-Aware Network for Conversion Rate Prediction in E-commerce Recommendation System** (SIGIR 2026 [Alibaba], `deep_essay`)
    - *Reported outcome:* The payoff is measured in improved conversion prediction: offline AUC improved by 1.61%, and in online A/B tests, the model achieved 3.63% improvement in post-click conversion rate and 2.23% improvement in Gross Merchandise Value. These improvements directly increase platform rev
    - *Stated limits:* The method assumes Fourier decomposition accurately captures discount patterns, but if discount behavior is chaotic or driven by external shocks (e.g., competitor pricing), the frequency components may not generalize. The de-bias module assumes the selection m
- **Academic Frontier Exemplars:**
  - **MMRM: A Multiplex Multimodal Representation Model for Product Ranking in E-commerce Search** (SIGIR 2026, `deep_essay`)
    - *Approach & qualification:* Build a system that processes photos and text through one AI model using multiple learning tasks at once, so rankings improve without slowing down.
  - **TemporalExpertNet: Cross-Temporal Knowledge Reuse for Promotion-Aware CVR Prediction** (WSDM 2026, `deep_essay`)
    - *Approach & qualification:* Build a model with stable parts and promotion-sensitive parts that adjust separately, then learn which parts to use for each sale period.
  - **Using Brand Knowledge Bases and LLM Agents to Enhance E-commerce Retailers' Catalog Quality** (WSDM 2026, `deep_essay`)
    - *Approach & qualification:* Use brand reference data and an AI system to automatically fix and match product information at the same time instead of separately.

### RL & Long-Term Value Optimization (`reinforcement-learning-long-term-value`)

- **Definition:** Bandits, offline RL, and sequential decision optimization for cumulative user/business value.
- **Counts & Trajectory:** **62** records (47 academia, 7 industry track, 8 industrial lab, 0 engineering blog) · Share: **1.46% → 0.68%** (0.48x) · **Scaling / Productionizing** · **Industry-Led**
- **Fundamental Limit (`feedback_or_delay`):** Myopic optimization hits a feedback_or_delay limit: actions taken today (like sending too many push notifications or showing repetitive content) cause delayed churn or loyalty days later.
- **Plain-Language Mechanism:** Pushing hard for a click today — like sending constant alerts — can burn people out so they leave next week. Scoring actions by their total value across future visits keeps today's choice aligned with lasting return. *Long-horizon planning pays off when today's choice changes whether someone comes back later. When visits are rare one-offs, planning far ahead mostly adds noise.*
- **What Changed:** Sequential decision policies use bandits and offline reinforcement learning to optimize cumulative multi-session value (LTV, retention) rather than greedily maximizing immediate next-click reward.
- **Simple Picture:** A good personal trainer does not push you to exhaustion on day one for a big workout score; they pace intensity so you actually come back all month.
- **Disproof Test:** Evaluate an offline RL policy using high-confidence off-policy bounds and a multi-week online holdout; if cumulative 28-day retention does not beat a tuned multi-objective greedy ranker, high variance in long-horizon credit assignment is erasing the theoretical gain.
- **Industrial Lab & Deployed Production Evidence:**
  - **Effective Online 3D Bin Packing with Lookahead Parcels Using Monte Carlo Tree Search** (KDD 2026, `deep_essay`)
    - *Reported outcome:* The payoff is robust packing performance even as item distributions change substantially. Real deployments see 4% average improvement in online settings and over 10% gains under significant distributional shifts, meaning more items fit in each container, fewer containers ship, an
    - *Stated limits:* The method assumes that lookahead information is accurate and available, which may not hold if items are mislabeled or if the queue is disrupted by rush orders. If lookahead is unavailable or too short for the method to detect shifts, the adaptive exploration 
  - **A Long-term Value Prediction Framework In Video Ranking** (WWW 2026 [Alibaba], `deep_essay`)
    - *Reported outcome:* The payoff is long-term value estimation at ranking time for billion-scale short-video platforms. In practical terms, the system buys a cleaner decision under the pressure named by the paper: scale, delay, privacy, scarcity, attack, energy, explanation, or coupled infrastructure.
    - *Stated limits:* The main assumptions are that the evidence preserved by the method is the evidence that really matters, and that the measured patterns continue outside the reported setting. the abstract says the current focus is the author dimension and does not prove that ev
  - **CC-OR-Net: A Unified Framework for LTV Prediction through Structural Decoupling** (WWW 2026 [Microsoft], `deep_essay`)
    - *Reported outcome:* The payoff is a lifetime value predictor designed for commercial use rather than only average numerical neatness. The abstract says CC-OR-Net was evaluated on real-world datasets with more than 300 million users and achieved a better tradeoff across key business metrics than prio
    - *Stated limits:* Several assumptions must hold. The customer value tiers must be meaningful enough that an ordered decomposition helps rather than forcing artificial boundaries. The input data must contain signals that distinguish future high-value users from ordinary users; a
- **Academic Frontier Exemplars:**
  - **Revisiting IPS-based Algorithms for Off-Policy Evaluation of Contextual Bandits** (WWW 2026, `deep_essay`)
    - *Approach & qualification:* Analyzed why offline tests give unstable answers and found that logging behavior, seed values, and dataset size all shift rankings unpredictably, so teams need more robust evaluation practices.
  - **Toward Generalized Web Agent Training: A Deep Dive into Entropy-Balanced Reinforcement Learning** (WWW 2026, `deep_essay`)
    - *Approach & qualification:* Balance exploration by pre-checking uncertainty before each step and penalizing too many risky tool calls in a row, while updating the policy to learn from high-risk moments.
  - **Anonymous Linear Bandits for Multi-User Systems** (WWW 2026, `deep_essay`)
    - *Approach & qualification:* Use a method that picks the best choice for each person while keeping their identity hidden throughout the whole process.

## 3. Curated Deployed Industrial Systems

### AIGB / Generative Auto-Bidding in Online Advertising Auctions (Alibaba · NeurIPS 2024)
- **Problem:** Markovian RL auto-bidders struggle under non-stationary ad auction competition and strict multi-constraint ROI/budget pacing.
- **Approach:** Models trajectory-level auto-bidding with conditional diffusion planners trained on logged auction trajectories.
- **Author-Reported Production Outcome:** Alibaba reported improved GMV and ROI constraint satisfaction in live e-commerce ad auctions.
- **Operational & Transfer Limits:** Offline-to-online market equilibrium shifts when multiple advertisers adopt generative bidders simultaneously.

### Two-Sided Marketplace Ranking & Real-Time Dispatch Optimization at DoorDash and Uber (DoorDash, Uber · KDD 2024)
- **Problem:** Consumer ranking in delivery and mobility marketplaces directly affects courier load, merchant prep times, and network interference.
- **Approach:** Jointly optimizes consumer conversion, ETA reliability, and marketplace supply balance, evaluated with switchback and cluster-randomized A/B tests.
- **Author-Reported Production Outcome:** Reported reductions in late deliveries and interference bias compared to naive user-level randomization.
- **Operational & Transfer Limits:** Switchback experiments have lower statistical power and require careful geographic/temporal clustering.

### Airbnb Search Ranking: Real-Time Personalization, Pricing Elasticity & Marketplace Conversion (Airbnb · KDD 2024)
- **Problem:** Accommodation search involves unique inventory, strong price sensitivity, host acceptance constraints, and rare high-stakes conversions.
- **Approach:** Combines listing/user embeddings with multi-task neural rankers incorporating trip-context, total price, and host reliability.
- **Author-Reported Production Outcome:** Airbnb reported sustained booking conversion gains and higher trip-quality scores in live search.
- **Operational & Transfer Limits:** Long booking-to-stay lag delays ground-truth satisfaction feedback by weeks or months.

## 4. Audited Full-Paper Reviews & Methodological Qualifications

### AIGP: Long-Term Value Alignment for Pricing (KDD 2026 ADS)
- **Source:** `../recsys-kdd-research/papers/aigp-review.md` (SHA-256 `b6aa8a7de533`) · **Limit:** `feedback_or_delay`
- **Plain Takeaway:** Train a value estimator on millions of past multi-step histories to score which prices pay off over weeks, then coach the pricing policy on those better-vs-worse pairs. Checking real multi-week results keeps the estimator honest. *Coaching from a value estimator only works as well as the estimator itself. If the estimator misjudges long-term retention, the coached pricing policy inherits that exact blind spot.*
- **What Changed:** AIGP trains a double critic with expectile value regression and 3-step TD on 5M historical transitions (LTVE), then uses its action rankings to construct preference pairs for DPO alignment of pricing policies.
- **Disproof / Qualification Test:** Validate the LTVE critic's value rankings against true 14-day randomized holdouts; if 14-day live GMV/ROI fails to match offline critic rankings, DPO inherited flawed critic labels.

### Breaking Determinism: Off-Policy Evaluation for Ad Auctions (WSDM 2026)
- **Source:** `../recsys-kdd-research/papers/auction-ope-review.md` (SHA-256 `02e1482f931e`) · **Limit:** `sample_support`
- **Plain Takeaway:** Even when your own bid rule is fixed, rival bids bounce around naturally. Grouping market prices into smart bins lets you estimate winning chances from rival movement, while capping extreme weights keeps the estimate steady. *This works only when rival bids vary enough to cover the prices your new rule wants to test, and capping extreme weights can still hide rare high-value bids.*
- **What Changed:** DPM-OPE splits auction market scores into adaptive quantile bins, estimates a non-parametric bin hazard in place of missing policy propensities for SNIPS, and clips weights at the 99th percentile.
- **Disproof / Qualification Test:** Test DPM-OPE when competing bids are tightly concentrated or when weight clipping at the 99th percentile truncates large tail bids; if clipping hides rare high-value auctions, bias grows sharply.

## 5. Zero-GPU Verification Lab (Deterministic Reproducible Proof)

- **Lab ID:** `lab06_causal_auctions_marketplaces` (`labs/lab06_causal_auctions_marketplaces.py`, `passed: True`)
- **Fundamental Limit Tested:** `incentive_or_proxy_gap`
- **Measured Metrics (Seed 42):** `{"likely_buyer_coupon_net_usd": -4050.0, "uplift_coupon_net_usd": 3750.0, "user_ab_fake_marketplace_lift_pct": 50.1, "switchback_true_lift_pct": 0.0}`
- **Verified Takeaway:** Likely-buyer coupons LOST $4,050 vs +$3,750 for uplift; user-level A/B faked +50.1% on shared couriers where switchback measured 0.0%.

## 6. Synthesis Boundaries & What Evidence Does Not Establish

- **Counterexample / Boundary:** Digital media with unlimited copies does not suffer physical courier congestion; switchback experiments remove cannibalization bias but have fewer test windows, requiring longer runtimes to detect small effects.
- **What local evidence does not establish:** AIGP's 7-day (+8.3% GMV) and 14-day gains depend on layered reward validation because DPO inherits any estimation error inside its LTVE critic.
- **Falsification / Disproof Test:** Run a randomized holdout comparing uplift targeting vs. likely-buyer targeting at equal budget, or compare a user-randomized marketplace A/B test against a whole-city switchback; if user-level gains vanish under switchback or multi-agent rollout, proxy/interference bias drove the offline win.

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
- **Source:** `research/deep-surveys/causal-auctions-marketplaces.md` (SHA-256: `ed4d37ae0ec83eae…`)
- **What proof does not establish:** AIGP's 7-day (+8.3% GMV) and 14-day gains depend on layered reward validation because DPO inherits any estimation error inside its LTVE critic.
