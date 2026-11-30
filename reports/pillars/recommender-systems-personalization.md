# Recommender Systems & Personalization

> Predicting and shaping personalized item slates, sequences, and interactive experiences.

- **Total records:** 1480 · **Maturity:** Scaling / Productionizing · **Lead signal:** Industry-Led · **Industry share:** 25.5% · **Velocity (2025–26 vs 2022–23):** 0.56x
- **Top venues:** RecSys (503), SIGIR (187), KDD (175), CIKM (165), WWW (115)
- **Top industrial labs:** Kuaishou (51), Meta (45), Google (34), Amazon (30), Alibaba (29), Tencent (28)

## Subtheme Overview

| Subtheme | Records | 2022–23 Share | 2025–26 Share | Velocity | Industry % | Maturity | Lead |
|---|---:|---:|---:|---:|---:|---|---|
| Generative Recommendation & Semantic IDs | 136 | 0.15% | 1.94% | 9.95x | 56.6% | Breakout | Industry-Led |
| Sequential & Long-Horizon Modeling | 125 | 2.19% | 1.44% | 0.67x | 20.8% | Scaling / Productionizing | Co-Evolving |
| Multi-Objective & Slate Ranking | 37 | 0.15% | 0.47% | 2.6x | 43.2% | Scaling / Productionizing | Industry-Led |
| Cold-Start & Cross-Domain Transfer | 81 | 1.17% | 0.95% | 0.82x | 23.5% | Scaling / Productionizing | Industry-Led |
| Conversational & Agentic RecSys | 297 | 3.65% | 3.72% | 1.02x | 20.2% | Scaling / Productionizing | Co-Evolving |
| Session, Context & Collaborative Filtering | 804 | 21.61% | 7.7% | 0.36x | 22.3% | Scaling / Productionizing | Industry-Led |

## Generative Recommendation & Semantic IDs

Autoregressive or diffusion-based recommendation generating item tokens or semantic IDs directly.

- **Counts:** 136 total (59 academia, 16 industry track, 60 industrial lab, 1 engineering blog)
- **Trajectory:** 0.15% (2022–23) → 1.94% (2025–26) · **Breakout** · **Industry-Led**

### Industrial Lab & Deployed Production Evidence
- **MTGR / Scaling Industrial Generative Recommendation with Heterogeneous Features** (arXiv 2025 [Meituan], `deployed_system`)
  - *Outcome:* Meituan reported online CTR/CVR gains and compute-scaling benefits in high-QPS local-services ranking.
  - *Limits:* Hybridizing cross features with generative tokens increases sequence length and serving memory footprint.
- **OneRec: Unifying Retrieve and Rank with Generative Recommender and Iterative Preference Alignment** (arXiv 2025 [Kuaishou], `deployed_system`)
  - *Outcome:* Kuaishou reported online watch-time gains (+1.68% to +6.56% across short-video feeds) while consolidating serving architecture.
  - *Limits:* Semantic codebook drift under rapid short-video churn and cold-start item onboarding remain operationally demanding.
- **Actions Speak Louder than Words: Trillion-Parameter Sequential Transducers for Generative Recommendations (HSTU)** (ICML 2024 [Meta], `deployed_system`)
  - *Outcome:* Meta reported scaling laws across orders of magnitude of compute and 12.4% online metric improvements in production deployment across large-scale surfaces.
  - *Limits:* Requires massive unified event logging, custom GPU kernels, and substantial training compute; transfer to small-catalog or low-traffic settings is unproven.
- **TIGER: Recommender Systems with Generative Retrieval (Semantic IDs via RQ-VAE)** (NeurIPS 2023 [Google], `deployed_system`)
  - *Outcome:* Established the Semantic ID paradigm widely adopted in subsequent YouTube, Google, Kuaishou, and Alibaba generative retrieval systems.
  - *Limits:* Requires periodic codebook retraining as catalogs evolve and constrained beam search to avoid invalid IDs.

### Academic Frontier Exemplars
- **Differentiable Semantic ID for Generative Recommendation** (SIGIR 2026, `full_paper_review`)
  - *Approach:* Controlled Gumbel exploration and soft updates improve the reported two-stage reference while avoiding naive STE collapse. Evaluation uses three datasets, leave-one-out splits and a small T5-style generator; most compari
- **Beyond Fixed Depths and Widths: Optimizing Textual Decoding Tries in LLM-based Generative Recommendation** (RecSys 2026, `full_paper_review`)
  - *Approach:* Full-paper card: papers/bonsai-review.md. Same-keyword GRLM reorganization supports decoder-structure importance. Global/local optimality results concern an idealized branching-only survival model with restrictive assump
- **Token-level Collaborative Alignment for LLM-based Generative Recommendation** (WWW 2026, `full_paper_review`)
  - *Approach:* Full review in papers/tca4rec-review.md. Prefix-conditioned CF probabilities supply token targets, but the printed loss is a negative log dot product, not conventional soft-label cross-entropy or distribution matching. T
- **Uncertainty-aware Generative Recommendation** (KDD 2026, `full_paper_review`)
  - *Approach:* UGR makes uncertainty operational through training and selection, but the most defensible claim is better relative ordering in the tested setting. Its favorable SID comparison and the scaling-view paper's text-generation

## Sequential & Long-Horizon Modeling

User behavior sequence modeling, lifelong histories, transformers, and state-space recsys.

- **Counts:** 125 total (99 academia, 7 industry track, 18 industrial lab, 1 engineering blog)
- **Trajectory:** 2.19% (2022–23) → 1.44% (2025–26) · **Scaling / Productionizing** · **Co-Evolving**

### Industrial Lab & Deployed Production Evidence
- **Foundation Models for Personalized Recommendations at Netflix** (EngineeringBlog 2025 [Netflix], `deployed_system`)
  - *Outcome:* Netflix reported consistent offline and online gains across multiple member surfaces from a single shared foundation backbone.
  - *Limits:* Latency budgets still require distilling or caching foundation representations rather than running full autoregressive decoding per request.
- **Countering Interest Over-Smoothing: Distilling Latent Factors via Diffusion for Multi-Interest Retrieval** (SIGIR 2026 [Amazon], `deep_essay`)
  - *Outcome:* The benefit is more targeted and precise recommendations that match specific interests rather than bland middle-ground suggestions. A user sees cooking content when they engage with cooking interests, and fitness content when they engage wi
  - *Limits:* The method assumes that interests are genuinely disentangled in user behavior, which may not hold if interests are correlated or overlapping. A cooking enthusiast might also be interested in nutrition, and these interest
- **Purifying Interaction Sequences: Topology-Aware Spectral Denoising for Side-Information Integrated Sequential Recommendation** (RecSys 2026 [Amazon], `abstract`)
- **SIREN: Unified Multi-Granularity Semantic Interaction for Multi-Modal Lifelong User Interest Modeling** (arXiv 2026 [Tencent], `abstract`)

### Academic Frontier Exemplars
- **Lifelong Sequential Recommendation with Adaptive Subsequence Compression and Contextual Fusion** (WWW 2026, `deep_essay`)
  - *Approach:* Compress your long history into a few smart summaries, keeping only the moments that truly shaped your tastes, so the computer can guess fast without throwing away what matters.
- **An Analysis of Attribute Utilization in Side Information-integrated Sequential Recommendation** (SIGIR 2026, `deep_essay`)
  - *Approach:* Shuffle the category labels on items and measure how much the recommendation breaks, revealing whether the system truly uses categories or ignores them.
- **Temporal-Series-Aware Adaptive Positional Encoding for Transformer-based Sequential Recommendation** (WWW 2026, `deep_essay`)
  - *Approach:* They improved prediction by having the AI track the pattern of time gaps between your actions, not just the gaps themselves, so it better understands your interests and mood.
- **Mamba Hawkes Process for Event Sequence Modeling** (WWW 2026, `deep_essay`)
  - *Approach:* Use a fast neural model that processes events one at a time, remembers long histories efficiently, and learns different time scales for different event types.

## Multi-Objective & Slate Ranking

Balancing relevance, diversity, novelty, freshness, retention, and whole-page/slate layouts.

- **Counts:** 37 total (21 academia, 7 industry track, 9 industrial lab, 0 engineering blog)
- **Trajectory:** 0.15% (2022–23) → 0.47% (2025–26) · **Scaling / Productionizing** · **Industry-Led**

### Industrial Lab & Deployed Production Evidence
- **Holistic Data Scheduler for LLM Pre-training via Multi-Objective Reinforcement Learning** (KDD 2026 [Alibaba], `deep_essay`)
  - *Outcome:* The payoff is faster LLM pre-training with better efficiency. By reaching comparable final model quality with 44% fewer tokens (and thus 44% less computation), the method saves enormous computational cost and environmental impact for large-
  - *Limits:* The method assumes that the three objectives (quality, cross-domain influence, stability) can be measured accurately during training. If these signals are noisy or biased, the agent might make poor mix adjustments. The S
- **Orthogonal Meta-learning Boosted Bayesian Optimization for Uncertain Multi-Objective Recommendation** (WWW 2026 [Meta], `deep_essay`)
  - *Outcome:* The payoff is a recommender that can act less like a one-size-fits-all ranking machine and more like a user-specific assistant balancing several goals. Grounded in the abstract, the paper offers a five-level autonomy framing for recommender
  - *Limits:* The input abstract is truncated before the empirical details finish, so the provided evidence does not show datasets, metrics, baselines, or the full reported result. The approach assumes that user needs can be observed 
- **Dart: Adaptive Tweedie Likelihood Mitigates the σ Escape Route in Cross-Platform Popularity Prediction** (RecSys 2026 [Meta], `abstract`)
- **Dart: Adaptive Tweedie Objective Mitigates the $sigma$ Escape Route in Cross-Platform Popularity Prediction** (RecSys 2026 [Meta], `abstract`)

### Academic Frontier Exemplars
- **M&#178;GR: Generative User Interest Modeling via Multi-Granularity Multi-Objective CoT for Industrial Recommendation** (SIGIR 2026, `deep_essay`)
  - *Approach:* Build interest predictions in layers: first guess broad categories like brand and price, then narrow down to the exact item, then predict what they'll order.
- **Analyzing the Impact of Image Novelty and Text Emotion on Meme Engagement: Evidence from Roe vs. Wade Verdict** (WWW 2026, `deep_essay`)
  - *Approach:* Measure how fresh each image looks and analyze word emotion, then find which combinations get the most shares and likes.
- **TSMOO: Solving Multi-Objective Experimentation with Constrained Thompson Sampling** (RecSys 2026, `abstract`)
  - *Approach:* TSMOO retains treatments while allocating traffic according to uncertain multi-constraint feasibility. Results are simulations replaying historical experiment patterns, not new live A/B trials. Inspect shared temporal ef
- **The Illusion of Control: Commensurability, Concentration, and Correlation in Multi-Objective Recommendation** (RecSys 2026, `abstract`)

## Cold-Start & Cross-Domain Transfer

Generalizing recommendations to new users, new items, or across domains and modalities.

- **Counts:** 81 total (62 academia, 8 industry track, 11 industrial lab, 0 engineering blog)
- **Trajectory:** 1.17% (2022–23) → 0.95% (2025–26) · **Scaling / Productionizing** · **Industry-Led**

### Industrial Lab & Deployed Production Evidence
- **GenHAR: Generalizing Cross-domain Human Activity Recognition for Last-mile Delivery** (KDD 2026, `deep_essay`)
  - *Outcome:* The payoff is a deployment-ready activity recognition system that works across the company's cities without retraining. The system can detect 2.15 billion real activities across cities, enabling accurate tracking of worker productivity. Imp
  - *Limits:* The method assumes that activities have consistent temporal structure across cities and sensors. If an activity is performed very differently in different regions (e.g., local traffic rules change how workers navigate), 
- **Set-Based Cross-Domain Recommendation** (SIGIR 2026 [Amazon], `deep_essay`)
  - *Outcome:* The practical payoff is better recommendations in sparse data scenarios. A music service can improve recommendations for users with few music ratings by using their movie preferences. A bookstore can recommend books to users with few book r
  - *Limits:* The paper does not establish that permutation-invariant architectures outperform simpler methods (like concatenating domain-specific embeddings) on standard benchmarks. The domain indicator is a simple binary tag; more c
- **Meta-Learning Driven Few-Shot Knowledge Transfer with Dual-Stage Adaptive Data Replay for Cross-Domain Recommendation** (WWW 2026 [Meta], `deep_essay`)
  - *Outcome:* The payoff is a cross-domain recommender that can work with few shared clues and avoid some of the damage caused by rigid transfer. According to the abstract, MFACDR is designed to handle diverse cross-domain scenarios by using overlapping 
  - *Limits:* The method assumes the overlapping parts are meaningful anchors. If the overlap is tiny, biased, stale, or not representative of the non-overlapping users and items, the learned alignment can confidently transfer the wro
- **Learning Cross-Domain Media Similarity from Amazon Reviews** (arXiv 2026 [Amazon], `abstract`)

### Academic Frontier Exemplars
- **Sharpness-Consistent Cross-Domain Recommendation for Cold-Start Items** (WWW 2026, `deep_essay`)
  - *Approach:* Use a technique that smooths out uneven training across new and popular items so the system generalizes better, sharing lessons across related categories.
- **DDIREC: Domain-Disentanglement on Item Representations for Cross-Domain Recommendation** (WSDM 2026, `deep_essay`)
  - *Approach:* Automatically sort item descriptions into three buckets: words unique to one domain, shared words, and universal words; transfer knowledge only where safe.
- **Bridging Time and Domains: A Time-aware Framework for Cross-Domain Sequential Recommendation** (WWW 2026, `deep_essay`)
  - *Approach:* Track when interactions actually happened, use that timing to guess what someone wants, and borrow hints from the person's behavior on other platforms.
- **Cross-Domain Interest Representation Learning for Scenario- and Task-Aware Recommendation** (SIGIR 2026, `deep_essay`)
  - *Approach:* Extract cross-app interests while honoring that each app has different recommendation scenarios and user behaviors, then align images and IDs for consistent features.

## Conversational & Agentic RecSys

Dialogue-driven, proactive, and LLM-agent recommendation workflows.

- **Counts:** 297 total (237 academia, 19 industry track, 37 industrial lab, 4 engineering blog)
- **Trajectory:** 3.65% (2022–23) → 3.72% (2025–26) · **Scaling / Productionizing** · **Co-Evolving**

### Industrial Lab & Deployed Production Evidence
- **Conversational & Proactive Music Discovery Agents at Spotify** (RecSys 2026 [Spotify], `deployed_system`)
  - *Outcome:* Spotify reported online engagement lifts over session-refinement baselines on conversational discovery surfaces.
  - *Limits:* Online lift conflates the broader conversational UX change with the underlying synthetic-data training loop.
- **HumanLLM: Towards Personalized Understanding and Simulation of Human Nature** (KDD 2026 [Amazon, Microsoft], `deep_essay`)
  - *Outcome:* Researchers can simulate populations of individual agents for social science experiments without human participants, enabling faster hypothesis testing. Businesses can predict customer behavior at an individual level, personalizing experien
  - *Limits:* The paper assumes public platform data accurately represents individual thinking; people present different selves on different platforms, and public posts are filtered versions. The dataset covers only users on specific 
- **PI2I: A Personalized Item-Based Collaborative Filtering Retrieval Framework** (WWW 2026 [Alibaba], `deep_essay`)
  - *Outcome:* The payoff is a retrieval stage that keeps item-based collaborative filtering usable at large scale while making it more personal. The abstract reports that PI2I outperforms traditional collaborative filtering methods in offline experiments
  - *Limits:* The paper's claims depend on the recorded interactions being a useful guide to future shopping intent. Clicks and purchases can reflect exposure, discounts, habit, or previous recommender choices, not only preference. Re
- **When &#38; How to Write for Personalized Demand-aware Query Rewriting in Video Search** (SIGIR 2026 [Tencent], `deep_essay`)
  - *Outcome:* Deployed at WeChat (1+ billion monthly active users) in the main video search scene, WeWrite achieved +1.07% improvement in long-form video viewing (>10 seconds), indicating users watched longer and more engaged videos, and reduced query re
  - *Limits:* The approach assumes personalizing queries based on user history improves retrieval, but if history is biased toward existing rankings rather than true preferences, the system learns from biased data. The GRPO reward sig

### Academic Frontier Exemplars
- **AgenticShop: Benchmarking Agentic Product Curation for Personalized Web Shopping** (WWW 2026, `deep_essay`)
  - *Approach:* AgenticShop evaluates open-web product curation with varied shopping scenarios, user profiles and verifiable personalization checklists. The abstract claims current agents are insufficient without listing model scores or
- **Exploring and Improving Cross- and Multi-Domain Personalized Question Answering via a Dual Retrieval Augmentation Approach** (SIGIR 2026, `deep_essay`)
  - *Approach:* When the system can't find enough facts about you in the right field, it also looks up public knowledge, combining both sources to give better answers.
- **Not All Information Brings Benefits: Personalization-Driven Agent Debate for Conversational Recommendation** (WWW 2026, `deep_essay`)
  - *Approach:* Have two virtual debaters decide which past conversations truly help and which hurt, then use only the helpful ones when deciding what to suggest next.
- **APPNet: Automatic Feature Partitioning-Based Parameter Personalized Network for Conversion Prediction in E-commerce** (WSDM 2026, `deep_essay`)
  - *Approach:* Automatically split features into two groups: some help predict who buys, others help customize the math separately per shopper type.

## Session, Context & Collaborative Filtering

Collaborative filtering, matrix factorization, session-based, POI, and context-aware recsys.

- **Counts:** 804 total (625 academia, 69 industry track, 110 industrial lab, 0 engineering blog)
- **Trajectory:** 21.61% (2022–23) → 7.7% (2025–26) · **Scaling / Productionizing** · **Industry-Led**

### Industrial Lab & Deployed Production Evidence
- **ONeRec: Towards Openness-Aware and Adaptive Proactive News Recommendation** (WWW 2026 [Kuaishou], `deep_essay`)
  - *Outcome:* The payoff is a news recommender that can actively reduce the passivity of history-only recommendation. Instead of repeatedly serving articles that mirror past reading, it can choose intermediate news items that are both currently relevant 
  - *Limits:* Several assumptions have to hold. Reading history must actually reveal openness to novelty, not just reflect what the site previously exposed or what happened to be available. The target news direction must be chosen res
- **An Action-Aware Generative Sequence Modeling for Short Video Recommendation** (SIGIR 2026 [Kuaishou], `deep_essay`)
  - *Outcome:* The benefit is more nuanced recommendations that match users' fine-grained interests within videos. A user who likes comedic openings but serious content can receive videos tailored to that combination. Recommendations become explainable: t
  - *Limits:* The method assumes that action sequences are predictable from historical sequences, which may not hold if user behavior is highly exploratory or influenced by external factors. The model requires rich action histories to
- **From Agnostic to Specific: Latent Preference Diffusion for Multi-Behavior Sequential Recommendation** (KDD 2026 [Kuaishou], `deep_essay`)
  - *Outcome:* The concrete payoff is better recommendations on multi-behavior sequences. Platforms with diverse user interactions (clicks, purchases, comments, shares) can now predict target behavior more accurately. The generative approach enables diver
  - *Limits:* The method assumes the MBAE can learn a meaningful shared latent space. If behaviors are truly independent (user's clicking preferences differ fundamentally from purchase preferences), forcing them into a shared space mi
- **CATS: Cluster-Aware Thompson Sampling for Negative Mining in Sequential Recommendation** (SIGIR 2026 [Amazon], `deep_essay`)
  - *Outcome:* The payoff is a better way to train sequential recommenders over very large item collections without checking every possible item. The abstract reports that CATS consistently beats standard and advanced negative-sampling baselines when used
  - *Limits:* The method depends on the item clusters being meaningful for preference. If the learned item map groups items by a surface property that does not match what users care about, same-cluster and neighboring-cluster risk wil

### Academic Frontier Exemplars
- **Unleashing the Potential of Neighbors: Diffusion-based Latent Neighbor Generation for Session-based Recommendation** (KDD 2026, `deep_essay`)
  - *Approach:* DiffSBR generates latent neighbor sessions using retrieval-augmented and self-augmented diffusion modules to synthesize high-quality augmented data.
- **ZoRRO: A Zero-Weight Personalized Recommender System for Scalable News Recommendation** (SIGIR 2026, `deep_essay`)
  - *Approach:* Build a fast, no-training system using just user and article statistics, delivering recommendations 600 times faster with quality nearly as good.
- **Multi-Perspective Driven Expected Location Preferences for Next POI Recommendations** (SIGIR 2026, `deep_essay`)
  - *Approach:* Separate your real preferences from forced external choices by looking at your behavior patterns and the distance between where you expected to go versus where you actually went.
- **VK-LSVD: A Large-Scale Industrial Dataset for Short-Video Recommendation** (WWW 2026, `deep_essay`)
  - *Approach:* Release a public dataset with 40 billion real user interactions from a major platform, so researchers can build and test new recommendation ideas fairly.
