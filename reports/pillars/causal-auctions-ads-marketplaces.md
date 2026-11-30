# Causal Inference, Auctions, Ads & Marketplaces

> Decision-making under intervention, online advertising auctions, pricing, and marketplace equilibrium.

- **Total records:** 484 · **Maturity:** Scaling / Productionizing · **Lead signal:** Industry-Led · **Industry share:** 24.8% · **Velocity (2025–26 vs 2022–23):** 0.89x
- **Top venues:** KDD (118), WWW (82), SIGIR (59), CIKM (57), RecSys (42)
- **Top industrial labs:** Alibaba (23), Meta (10), Tencent (10), Kuaishou (9), Amazon (8), Meituan (7)

## Subtheme Overview

| Subtheme | Records | 2022–23 Share | 2025–26 Share | Velocity | Industry % | Maturity | Lead |
|---|---:|---:|---:|---:|---:|---|---|
| Causal Discovery & Uplift Modeling | 118 | 1.31% | 1.55% | 1.18x | 13.6% | Mature | Co-Evolving |
| Autobidding, Pacing & Ad Auctions | 115 | 1.17% | 1.49% | 1.26x | 39.1% | Scaling / Productionizing | Industry-Led |
| Two-Sided Marketplaces & Creator Economics | 75 | 0.88% | 0.96% | 1.09x | 13.3% | Mature | Co-Evolving |
| Pricing, Assortment & E-Commerce Conversion | 114 | 1.9% | 1.32% | 0.7x | 29.8% | Scaling / Productionizing | Industry-Led |
| RL & Long-Term Value Optimization | 62 | 1.46% | 0.68% | 0.48x | 24.2% | Scaling / Productionizing | Industry-Led |

## Causal Discovery & Uplift Modeling

Estimating treatment effects, causal graphs, instrumental variables, and uplift targeting.

- **Counts:** 118 total (102 academia, 4 industry track, 10 industrial lab, 2 engineering blog)
- **Trajectory:** 1.31% (2022–23) → 1.55% (2025–26) · **Mature** · **Co-Evolving**

### Industrial Lab & Deployed Production Evidence
- **Optimizing Marketing Subsidies via Counterfactual Learning with Asymmetric Reward Function** (SIGIR 2026 [Microsoft], `deep_essay`)
  - *Outcome:* The practical benefit is higher profit from subsidy allocation. By optimizing for actual profit rather than treatment effect accuracy, companies allocate subsidies to the items where they move customer decisions most profitably. This reduce
  - *Limits:* The method assumes that historical subsidy allocations provide sufficient signal to estimate optimal subsidies, which may not hold if past policies were poorly designed. The asymmetric loss requires knowing profit margin
- **MCLMR: A Model-Agnostic Causal Learning Framework for Multi-Behavior Recommendation** (WWW 2026 [Microsoft], `deep_essay`)
  - *Outcome:* The payoff is a plug-in way to make existing multi-behavior recommenders less dependent on biased action logs. The abstract claims MCLMR can be integrated into various multi-behavior architectures, uses causal intervention for unbiased pref
  - *Limits:* The abstract does not specify the exact causal graph, the intervention formula, the datasets, the target behaviors, or the size of the reported gains. The method depends on the causal assumptions being approximately righ
- **TRACE: A Conversational Framework for Sustainable Tourism Recommendation with Agentic Counterfactual Explanations** (SIGIR 2026 [Google], `deep_essay`)
  - *Outcome:* Users report higher satisfaction with their overall travel plans and report greater reflection on environmental impact of their choices. The system successfully recommends greener alternatives that users actually select at meaningful rates.
  - *Limits:* The method assumes that users will reflect on sustainability and adjust their choices when alternatives are presented; some users may ignore sustainability entirely regardless. Counterfactual explanations are only useful
- **Enhancing Multi-Valued Treatment Uplift Modeling with Knowledge Sharing and RCT Data** (SIGIR 2026 [Kuaishou], `deep_essay`)
  - *Outcome:* The system was deployed at Kuaishou, a major platform serving tens of millions of users. Large-scale online A/B tests showed consistent gains in personalized treatment decisions compared to baselines. This means the system can reliably iden
  - *Limits:* The codebook representation might miss important user heterogeneity if codebook size is too small; if the codebook is too large, stability gains are lost. Cross-Treatment Self-Attention assumes treatments are related sem

### Academic Frontier Exemplars
- **Counterfactual Augmented Causal Reasoning for Aspect-Based Sentiment Analysis** (WWW 2026, `deep_essay`)
  - *Approach:* They create fake examples showing what happens if a shortcut word changes, then train the model to ignore those shortcuts.
- **Beyond Semantic Relevance: Counterfactual Risk Minimization for Robust Retrieval-Augmented Generation** (SIGIR 2026, `deep_essay`)
  - *Approach:* Simulate user biases during training to teach the system what evidence actually convinces the AI to give the right answer despite biased prompts.
- **From Sold-Out to Sales Uplift: Causal Inference for Intelligent Inventory Management on Online Travel Platforms** (WWW 2026, `deep_essay`)
  - *Approach:* Use statistical causality math to predict which inventory additions would genuinely increase the platform's total revenue, and check hotel acceptance odds and room scarcity before acting.
- **To Search or Not to Search: Aligning the Decision Boundary of Deep Search Agents via Causal Intervention** (WWW 2026, `deep_essay`)
  - *Approach:* Use logic to find when the agent's stopping point is wrong, then retrain it to know the right moment to answer instead of searching more.

## Autobidding, Pacing & Ad Auctions

Mechanism design, RTB bidding, budget pacing, and sponsored search/feed ad allocation.

- **Counts:** 115 total (70 academia, 12 industry track, 28 industrial lab, 5 engineering blog)
- **Trajectory:** 1.17% (2022–23) → 1.49% (2025–26) · **Scaling / Productionizing** · **Industry-Led**

### Industrial Lab & Deployed Production Evidence
- **AIGB / Generative Auto-Bidding in Online Advertising Auctions** (NeurIPS 2024 [Alibaba], `deployed_system`)
  - *Outcome:* Alibaba reported improved GMV and ROI constraint satisfaction in live e-commerce ad auctions.
  - *Limits:* Offline-to-online market equilibrium shifts when multiple advertisers adopt generative bidders simultaneously.
- **Generative Auto-Bidding with Unified Modeling and Exploration** (SIGIR 2026 [Alibaba], `deep_essay`)
  - *Outcome:* The concrete payoffs from this approach are measurable and significant. On standard benchmarks, this approach outperforms simpler alternatives. The improvements come from better structure handling and reasoning. Real deployments benefit fro
  - *Limits:* This approach has limitations that should be understood. It assumes certain properties of input data that may not always hold. It depends on quality of structure and relationships being correctly extracted. If source inf
- **Q-Regularized Generative Auto-Bidding: From Suboptimal Trajectories to Optimal Policies** (KDD 2026 [Alibaba], `deep_essay`)
  - *Outcome:* Advertisers can now optimize spending automatically, achieving better ROI without expensive manual bidding or extensive hyperparameter tuning. The system learns from historical data and safely explores better policies without deploying unte
  - *Limits:* The paper assumes historical data contains diverse enough examples for Q-learning to generalize; if history is narrow, Q-estimates are unreliable. The Decision Transformer assumes sequential decision structure; some auct
- **Beyond Single Slot: Joint Optimization for Multi-Slot Guaranteed Display Advertising** (SIGIR 2026 [Meituan], `deep_essay`)
  - *Outcome:* The payoff is twofold: platforms see higher revenue per page because slots are filled more efficiently without redundant duplicate exposure, and merchants see better contract fulfillment with predictable spread across pages and time. Users 
  - *Limits:* The method assumes contract imbalance is mild—no single contract dominates all inventory—and that merchant scores are stable within a page view. If the merchant pool is very small or if contracts are extremely diverse in

### Academic Frontier Exemplars
- **TAR: Generative Auto-Bidding and Budget Pacing via Multi-Scale Trajectory Modeling** (SIGIR 2026, `deep_essay`)
  - *Approach:* Generate sequences of bids and budgets at coarse time scales where feedback is dense, then refine them at finer scales, so the AI learns from clear, timely signals and can make stable long-term plans.
- **LBM: Hierarchical Large Auto-Bidding Model via Reasoning and Acting** (WWW 2026, `deep_essay`)
  - *Approach:* Use an AI system that reads and writes language to think through the economics first, then make specific bid decisions, bringing human reasoning to automated auctions.
- **AHBid: An Adaptable Hierarchical Bidding Framework for Cross-Channel Advertising** (WWW 2026, `deep_essay`)
  - *Approach:* Use a system that plans budget changes from historical patterns, then adjusts moment-by-moment when reality shifts from the plan.
- **ZIPBid: Hierarchical Zero-shot Incremental Spend Planning for Auto-bidding** (SIGIR 2026, `deep_essay`)
  - *Approach:* Combined AI reading ad text and trends for daily budget plans with a real-time control system adjusting bids minute-by-minute.

## Two-Sided Marketplaces & Creator Economics

Matching supply and demand, creator incentives, ridesharing/delivery dispatch, and equilibrium.

- **Counts:** 75 total (65 academia, 5 industry track, 5 industrial lab, 0 engineering blog)
- **Trajectory:** 0.88% (2022–23) → 0.96% (2025–26) · **Mature** · **Co-Evolving**

### Industrial Lab & Deployed Production Evidence
- **Two-Sided Marketplace Ranking & Real-Time Dispatch Optimization at DoorDash and Uber** (KDD 2024 [DoorDash, Uber], `deployed_system`)
  - *Outcome:* Reported reductions in late deliveries and interference bias compared to naive user-level randomization.
  - *Limits:* Switchback experiments have lower statistical power and require careful geographic/temporal clustering.
- **LiquidityPool: Game-Theoretic Analysis of Stakeholder Revenue in Ranking-Dependent DeFi** (WWW 2026 [Huawei], `deep_essay`)
  - *Outcome:* The abstract presents LiquidityPool as a fund-aggregation protocol and reports a multi-leader/multi-follower game analysis, a critical asymmetry threshold, convergence toward concentration under the stated conditions, and validation with re
  - *Limits:* The available abstract does not provide the payoff equation, leader/follower timing, information assumptions, stability proof details, Ethereum sample period, pool fees, governance, withdrawal rules, or the definition of
- **Quantum-Safe, Efficient, and AI-Enhanced Blockchains for the Web: A Cooperative Tutorial on Quantum Computing, Blockchain Applications, and Data Standards** (WWW 2026 [Amazon], `deep_essay`)
  - *Outcome:* The abstract presents a cooperative tutorial and roadmap covering quantum computing, post-quantum and quantum-assisted cryptography, blockchain architecture, privacy, governance, and data standards. It also includes hands-on comparison of c
  - *Limits:* The available abstract does not identify a selected post-quantum algorithm, formal threat model, migration schedule, benchmark workload, consensus design, or quantum-backend result. A quantum computer that demonstrates a
- **Determinants and Effects of Buy Box Suppression on Amazon** (WWW 2026 [Amazon], `deep_essay`)
  - *Outcome:* The payoff is a clearer account of a marketplace control that was underexplored despite shaping most Amazon sales. The paper provides a high-frequency dataset and open-source collection code, so other researchers can inspect suppression rat
  - *Limits:* The evidence is strong for the observed products, period, and measures, but it is not unlimited. The dataset covers 17,754 products over eight weeks in 2024, so rules could differ across categories, seasons, countries, o

### Academic Frontier Exemplars
- **Alzo: Auto-Tuning with Reinforcement Learning for DAG-based Blockchains** (WWW 2026, `deep_essay`)
  - *Approach:* Use trial-and-reward learning to automatically adjust the most critical settings in real time, watching performance at each stage to stay fast and stable under any load.
- **Decentralized Video Provenance at the Edge: Blockchain-Assisted Integrity for Security Camera Streams** (WWW 2026, `deep_essay`)
  - *Approach:* Use blockchain—a tamper-proof ledger—to record when footage was captured and unchanged, making fake-detection possible without trusting one authority.
- **ZABAPAD 2026: 1st Workshop on Zero-knowledge Proof and Blockchain for WEB 4.0: Advancing the Post-quantum and Decentralized Era** (WWW 2026, `deep_essay`)
  - *Approach:* A workshop explores zero-knowledge proofs (ways to prove facts without showing the data) and blockchain for secure, decentralized identity.
- **AbFlow: End-to-end Paratope-Centric Antibody Design by Interaction Enhanced Flow Matching** (KDD 2026, `deep_essay`)
  - *Approach:* Use flow-matching with equivariant surface encoders to end-to-end design antibodies, leveraging antigen interaction data to refine CDR-H3 and global structure.

## Pricing, Assortment & E-Commerce Conversion

Dynamic pricing, conversion modeling, demand forecasting, and e-commerce merchandising.

- **Counts:** 114 total (80 academia, 15 industry track, 17 industrial lab, 2 engineering blog)
- **Trajectory:** 1.9% (2022–23) → 1.32% (2025–26) · **Scaling / Productionizing** · **Industry-Led**

### Industrial Lab & Deployed Production Evidence
- **Airbnb Search Ranking: Real-Time Personalization, Pricing Elasticity & Marketplace Conversion** (KDD 2024 [Airbnb], `deployed_system`)
  - *Outcome:* Airbnb reported sustained booking conversion gains and higher trip-quality scores in live search.
  - *Limits:* Long booking-to-stay lag delays ground-truth satisfaction feedback by weeks or months.
- **Beyond Item-Level Prediction: Fine-Grained CVR Modeling with Price SKU in E-Commerce Recommendation** (WWW 2026 [Alibaba], `deep_essay`)
  - *Outcome:* The abstract reports that PSKU4Rec reduces sparsity by six times, improves offline CVR accuracy and price consistency on Taobao App data, and passes online A/B testing. It also describes a PSKU-aware prediction network and an application mo
  - *Limits:* The abstract does not specify the price-grouping rule, feature set, dataset size, category breakdown, A/B sample size, or which outcome each online test measures. Grouping by price can discard size, color, bundle, brand,
- **Cheaper is Better: A Discount-Aware Network for Conversion Rate Prediction in E-commerce Recommendation System** (SIGIR 2026 [Alibaba], `deep_essay`)
  - *Outcome:* The payoff is measured in improved conversion prediction: offline AUC improved by 1.61%, and in online A/B tests, the model achieved 3.63% improvement in post-click conversion rate and 2.23% improvement in Gross Merchandise Value. These imp
  - *Limits:* The method assumes Fourier decomposition accurately captures discount patterns, but if discount behavior is chaotic or driven by external shocks (e.g., competitor pricing), the frequency components may not generalize. Th
- **ChorusCVR: Chorus Supervision for Entire Space Post-Click Conversion Rate Modeling** (WSDM 2026 [Kuaishou], `deep_essay`)
  - *Outcome:* The payoff is a CVR model that can be trained for the population it will actually score online, while using negative examples more carefully. Grounded in the abstract, ChorusCVR offers a debiased entire-space CVR approach and adds a Negativ
  - *Limits:* The abstract is truncated, so several details cannot be checked here: the exact auxiliary tasks, loss functions, datasets, and measured gains are not available in the input. The approach assumes the module can reliably d

### Academic Frontier Exemplars
- **MMRM: A Multiplex Multimodal Representation Model for Product Ranking in E-commerce Search** (SIGIR 2026, `deep_essay`)
  - *Approach:* Build a system that processes photos and text through one AI model using multiple learning tasks at once, so rankings improve without slowing down.
- **TemporalExpertNet: Cross-Temporal Knowledge Reuse for Promotion-Aware CVR Prediction** (WSDM 2026, `deep_essay`)
  - *Approach:* Build a model with stable parts and promotion-sensitive parts that adjust separately, then learn which parts to use for each sale period.
- **Using Brand Knowledge Bases and LLM Agents to Enhance E-commerce Retailers' Catalog Quality** (WSDM 2026, `deep_essay`)
  - *Approach:* Use brand reference data and an AI system to automatically fix and match product information at the same time instead of separately.
- **Demand-Calibrated Facet Diversification with Deployable Soft Quotas for E-Commerce Search** (SIGIR 2026, `deep_essay`)
  - *Approach:* Measure what variety shoppers actually want by watching their behavior, then gently adjust rankings to hit that diversity goal without slowing search.

## RL & Long-Term Value Optimization

Bandits, offline RL, and sequential decision optimization for cumulative user/business value.

- **Counts:** 62 total (47 academia, 7 industry track, 8 industrial lab, 0 engineering blog)
- **Trajectory:** 1.46% (2022–23) → 0.68% (2025–26) · **Scaling / Productionizing** · **Industry-Led**

### Industrial Lab & Deployed Production Evidence
- **Effective Online 3D Bin Packing with Lookahead Parcels Using Monte Carlo Tree Search** (KDD 2026, `deep_essay`)
  - *Outcome:* The payoff is robust packing performance even as item distributions change substantially. Real deployments see 4% average improvement in online settings and over 10% gains under significant distributional shifts, meaning more items fit in e
  - *Limits:* The method assumes that lookahead information is accurate and available, which may not hold if items are mislabeled or if the queue is disrupted by rush orders. If lookahead is unavailable or too short for the method to 
- **A Long-term Value Prediction Framework In Video Ranking** (WWW 2026 [Alibaba], `deep_essay`)
  - *Outcome:* The payoff is long-term value estimation at ranking time for billion-scale short-video platforms. In practical terms, the system buys a cleaner decision under the pressure named by the paper: scale, delay, privacy, scarcity, attack, energy,
  - *Limits:* The main assumptions are that the evidence preserved by the method is the evidence that really matters, and that the measured patterns continue outside the reported setting. the abstract says the current focus is the aut
- **CC-OR-Net: A Unified Framework for LTV Prediction through Structural Decoupling** (WWW 2026 [Microsoft], `deep_essay`)
  - *Outcome:* The payoff is a lifetime value predictor designed for commercial use rather than only average numerical neatness. The abstract says CC-OR-Net was evaluated on real-world datasets with more than 300 million users and achieved a better tradeo
  - *Limits:* Several assumptions must hold. The customer value tiers must be meaningful enough that an ordered decomposition helps rather than forcing artificial boundaries. The input data must contain signals that distinguish future
- **High Fidelity Textual User Representation over Heterogeneous Sources via Reinforcement Learning** (arXiv 2026 [LinkedIn], `abstract`)

### Academic Frontier Exemplars
- **Revisiting IPS-based Algorithms for Off-Policy Evaluation of Contextual Bandits** (WWW 2026, `deep_essay`)
  - *Approach:* Analyzed why offline tests give unstable answers and found that logging behavior, seed values, and dataset size all shift rankings unpredictably, so teams need more robust evaluation practices.
- **Toward Generalized Web Agent Training: A Deep Dive into Entropy-Balanced Reinforcement Learning** (WWW 2026, `deep_essay`)
  - *Approach:* Balance exploration by pre-checking uncertainty before each step and penalizing too many risky tool calls in a row, while updating the policy to learn from high-risk moments.
- **Anonymous Linear Bandits for Multi-User Systems** (WWW 2026, `deep_essay`)
  - *Approach:* Use a method that picks the best choice for each person while keeping their identity hidden throughout the whole process.
- **ReSuMe: Retriever-Summarizer Mutual Enhancement via Reinforcement Learning** (WWW 2026, `deep_essay`)
  - *Approach:* Train a summarizer to write summaries the search tool loves, and retrain the search tool on those summaries, swapping back and forth until they fit.
