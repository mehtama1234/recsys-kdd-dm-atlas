# Systems, Scaling & Production Infrastructure

> Making large-scale data mining, search, and recommendation fast, affordable, and reliable in production.

- **Total records:** 431 · **Maturity:** Scaling / Productionizing · **Lead signal:** Industry-Led · **Industry share:** 24.6% · **Velocity (2025–26 vs 2022–23):** 1.32x
- **Top venues:** KDD (79), WWW (79), SIGIR (64), RecSys (50), CIKM (35)
- **Top industrial labs:** NVIDIA (15), Meta (13), ByteDance (9), Google (9), Pinterest (8), Alibaba (7)

## Subtheme Overview

| Subtheme | Records | 2022–23 Share | 2025–26 Share | Velocity | Industry % | Maturity | Lead |
|---|---:|---:|---:|---:|---:|---|---|
| Scaling Laws for RecSys & IR | 51 | 0.44% | 0.68% | 1.49x | 52.9% | Scaling / Productionizing | Industry-Led |
| Feature Stores, Embeddings & Vector Indexes | 21 | 0.44% | 0.26% | 0.63x | 19.0% | Plateauing | Co-Evolving |
| Compression, Quantization & Distillation | 181 | 1.61% | 2.39% | 1.47x | 13.8% | Breakout | Co-Evolving |
| Low-Latency GPU, Cloud & Edge Serving | 165 | 1.46% | 2.13% | 1.44x | 27.9% | Scaling / Productionizing | Industry-Led |
| Continuous Training, Freshness & Feedback Loops | 13 | 0.29% | 0.17% | 0.65x | 30.8% | Scaling / Productionizing | Industry-Led |

## Scaling Laws for RecSys & IR

Compute, data, and parameter scaling regimes for industrial ranking and retrieval models.

- **Counts:** 51 total (24 academia, 15 industry track, 12 industrial lab, 0 engineering blog)
- **Trajectory:** 0.44% (2022–23) → 0.68% (2025–26) · **Scaling / Productionizing** · **Industry-Led**

### Industrial Lab & Deployed Production Evidence
- **Bending the Scaling Law Curve in Large-Scale Recommendation Systems** (KDD 2026 [Meta], `full_paper_review`)
- **Unified Semantic Modeling Framework for Large-Scale Job Understanding at Linkedin** (SIGIR 2026 [LinkedIn], `deep_essay`)
  - *Outcome:* The payoff is accurate, scalable job understanding. Job postings are reliably categorized, skills extracted, job levels identified correctly. This powers search (users filter by seniority), recommendations (match candidate skills to require
  - *Limits:* The method assumes that the taxonomy of attributes covers the jobs users care about—if a new job type appears (e.g., prompt engineer five years ago), the system may struggle until fine-tuned on examples. It relies on the
- **Energy Scaling Laws for Diffusion Models: Quantifying Compute in Image Generation** (FAccT 2026 [NVIDIA], `abstract`)
- **Exploiting Feature-invariant Scaling Laws for Efficient A/B Experimentation in Recommendation Systems** (arXiv 2026 [Meta], `abstract`)

### Academic Frontier Exemplars
- **Scaling and Stabilizing Large-Scale Embedding-Based Retrieval** (SIGIR 2026, `deep_essay`)
  - *Approach:* Improve training signals with better negative examples and transfer old model knowledge to a stronger new model so retrieval gains power without losing learned patterns.
- **C3Flow: SIMD-Style Concurrent Claude Code Workflow for Scaling Deep Research** (SIGIR 2026, `deep_essay`)
  - *Approach:* Run many independent AI agents in parallel, each handling one research task, so dozens of papers or fact checks finish together instead of waiting for each one to complete.
- **Coarse-Fine: A Novel VPA Strategy for Boosting Resource Utilization of Transient Offline Tasks** (WWW 2026, `deep_essay`)
  - *Approach:* Watch overall cluster load trends to make rough resource guesses, then fine-tune for each task using a sliding window of recent history, without needing predictive models.
- **Exploring Training and Inference Scaling Laws in Generative Retrieval** (SIGIR 2025, `abstract`)

## Feature Stores, Embeddings & Vector Indexes

Embedding table compression, hash/ID tables, HNSW/IVF vector indexes, and distributed storage.

- **Counts:** 21 total (17 academia, 2 industry track, 2 industrial lab, 0 engineering blog)
- **Trajectory:** 0.44% (2022–23) → 0.26% (2025–26) · **Plateauing** · **Co-Evolving**

### Industrial Lab & Deployed Production Evidence
- **Monolith: Real Time Recommendation System With Collisionless Embedding Table** (RecSys 2022 [ByteDance], `deployed_system`)
  - *Outcome:* ByteDance reported significant online engagement gains from minute-level freshness over multi-hour batch sync.
  - *Limits:* High operational complexity for fault-tolerant parameter snapshots and risk of rapid feedback-loop amplification.
- **MonacGraph: A Monadic Second-Order Logic Extended Graph Database System with Community-Aware Storage** (SIGIR 2026 [Google], `deep_essay`)
  - *Outcome:* MonacGraph demonstrates a working graph database where you can express and execute complex set-level queries on real graph data. This opens up analyses that were previously impractical to express, allowing organizations and researchers to e
  - *Limits:* The system depends on precomputed community structures; if the graph is constantly changing, precomputation is costly. It also assumes that set-level queries are the right abstraction for the application; if most queries
- **Multi-Probe Zero Collision Hash (MPZCH): Mitigating Embedding Collisions and Enhancing Model Freshness in Large-Scale Recommenders** (RecSys 2026, `abstract`)
- **REWEAVE: Online Learning for Workload-Adaptive HNSW Indexes** (arXiv 2026 [Amazon], `abstract`)

### Academic Frontier Exemplars
- **Accelerating Storage-based Training for Graph Neural Networks** (KDD 2026, `deep_essay`)
  - *Approach:* Use block-wise I/O processing and hyperbatch-based minibatching to amortize overhead and fully utilize storage bandwidth.
- **Enhancing Domain-Adaptive Hashing via Evidential Learning and Progressive Alignment** (WWW 2026, `deep_essay`)
  - *Approach:* Separate noisy labels from clean ones using uncertainty estimates, then gradually align the search system across domains by prioritizing well-matched images first.
- **AgentSearch: Indexing, Retrieval, and Ranking of AI Agents** (SIGIR 2026, `deep_essay`)
  - *Approach:* Build search systems designed for AI tools themselves, ranking them by what they can actually do rather than keywords.
- **The Promise vs. Reality of NFT Decentralization: An Empirical Study of Storage Strategies and Defects** (WWW 2026, `deep_essay`)
  - *Approach:* Analyze 16 million real NFTs and map storage problems into eight vulnerability types—from access failures to forgeries—then score their real-world severity.

## Compression, Quantization & Distillation

Knowledge distillation, pruning, quantization, and small-model transfer for serving efficiency.

- **Counts:** 181 total (156 academia, 9 industry track, 14 industrial lab, 2 engineering blog)
- **Trajectory:** 1.61% (2022–23) → 2.39% (2025–26) · **Breakout** · **Co-Evolving**

### Industrial Lab & Deployed Production Evidence
- **Accelerating Generative Recommendation via Simple Categorical User Sequence Compression** (WSDM 2026 [Meta], `deep_essay`)
  - *Outcome:* The payoff is a cheaper path to long-history recommendation. The abstract reports that, on two large-scale datasets, the approach achieves up to a sixfold reduction in computational cost compared with HSTU. It also reports up to 39 percent 
  - *Limits:* The abstract does not prove that category-based compression will work for every catalog or every user. It assumes item categorical features are available and meaningful, and that users' important interests can often be p
- **HyFunc: Accelerating LLM-based Function Calls for Agentic AI through Hybrid-Model Cascade and Dynamic Templating** (KDD 2026 [Microsoft], `deep_essay`)
  - *Outcome:* The payoff is faster function calling that enables real-time agentic systems. Agents can respond to user intents in hundreds of milliseconds instead of seconds, making interactive applications practical. Reduced latency also cuts computatio
  - *Limits:* The method assumes that user intent can be reliably compressed into a soft token that a retriever can understand. If users describe functions in ways that don't align with the retriever's embedding space, relevant functi
- **HybridSparse: An End-to-End Hybrid Framework for Efficient Large-Scale Retrieval** (SIGIR 2026 [Microsoft], `deep_essay`)
  - *Outcome:* In production for Bing advertising retrieval, the hybrid approach delivered +1.30% RPM (revenue per mille, measuring revenue per thousand impressions), a standard e-commerce business metric. This translates directly to higher revenue becaus
  - *Limits:* The approach assumes that sparse and dense signals can be meaningfully combined through a single model; if they measure completely different aspects of relevance that conflict fundamentally, alignment may not improve ran
- **SkyDistill: Navigating Fuzzy Flight Search Ranking via Precise Intent Distillation** (SIGIR 2026 [Huawei], `deep_essay`)
  - *Outcome:* Offline metrics show the distilled student outperforms baselines trained only on fuzzy data. Online A/B tests show improved conversion rates on fuzzy queries, meaning more users who explore actually convert to booking. For the platform, thi
  - *Limits:* The quality of the student model is bounded by the quality of the teacher. If the teacher has learned biases (favoring expensive premium airlines, favoring direct flights), those biases transfer to the student. The paper

### Academic Frontier Exemplars
- **Efficient Sparse Retrieval with Lightweight Superblock Pruning** (SIGIR 2026, `deep_essay`)
  - *Approach:* Skip entire blocks of irrelevant documents before even looking at them, using a simpler, faster method than before.
- **jina-embeddings-v5-text: Compact and Robust Text Embedding Models using Task-Targeted Distillation** (SIGIR 2026, `deep_essay`)
  - *Approach:* Shrink a large working model down to a small one while keeping its smarts intact, and make it robust against compression for storage efficiency.
- **Layer-wise Token Compression for Efficient Document Reranking** (SIGIR 2026, `deep_essay`)
  - *Approach:* Combine smaller groups of words at middle stages of processing rather than at the start, so the system can skip unnecessary details.
- **EdgeGen: Efficient LLM-Empowered Model Generation with Quantization-Aware NAS** (WWW 2026, `deep_essay`)
  - *Approach:* Multi-beam MCTS with quantization-aware search space and constraint validation

## Low-Latency GPU, Cloud & Edge Serving

Inference serving, caching, on-device/edge deployment, and hardware-aware kernels.

- **Counts:** 165 total (119 academia, 12 industry track, 14 industrial lab, 20 engineering blog)
- **Trajectory:** 1.46% (2022–23) → 2.13% (2025–26) · **Scaling / Productionizing** · **Industry-Led**

### Industrial Lab & Deployed Production Evidence
- **NVIDIA Merlin, HugeCTR & GPU-Accelerated Vector/Embedding Serving for RecSys** (EngineeringBlog 2024 [NVIDIA], `deployed_system`)
  - *Outcome:* Demonstrated order-of-magnitude throughput-per-watt gains over CPU serving on DLRM and transformer recsys benchmarks.
  - *Limits:* Requires hardware-specific engineering and careful memory-tier tuning to prevent tail-latency spikes.
- **Camel: Frame-Level Bandwidth Estimation for Low-Latency Live Streaming under Video Bitrate Undershooting** (WWW 2026 [Microsoft], `deep_essay`)
  - *Outcome:* The payoff is a better live-streaming control loop for real deployments. In the full repo record, Camel is evaluated on a real-world platform with 250M users and 2B sessions across more than 150 countries, plus controlled simulations. The r
  - *Limits:* The method assumes frame-level feedback is available quickly enough to guide live sending decisions and that it reflects path capacity better than packet-level signals in the studied setting. It also assumes the sender c
- **DTransKT: A Dual Transferable Knowledge Tracing Framework for Cross-Disciplinary Self-Adaptation** (WWW 2026 [Meta], `deep_essay`)
  - *Outcome:* The payoff is a more portable tutoring signal. Instead of needing a fully mature knowledge tracing model and abundant student data for every discipline, DTransKT aims to make existing models adapt under direct transfer settings. The abstrac
  - *Limits:* Several assumptions must hold. The meta-skill graph must capture learning structure that actually transfers across disciplines; if the matched nodes only look similar by accident, evidence will be moved to the wrong plac
- **Policy-Grounded Dynamic Facet Suggestions for Job Search** (SIGIR 2026 [LinkedIn], `deep_essay`)
  - *Outcome:* Users see facet suggestions that help them refine search and find relevant jobs faster. This increases suggestion engagement and improves search outcomes—users view more jobs, apply more, find better job matches. The abstract reports signif
  - *Limits:* The method assumes that the taxonomy of facets covers the space of refinements users care about—if a user wants a facet that does not exist, the system cannot help. It relies on past behavior to model user preference, wh

### Academic Frontier Exemplars
- **LaTune: Lightweight and Adaptive Configuration Tuning for LLM Inference on Edge Devices** (WWW 2026, `deep_essay`)
  - *Approach:* Find the most impactful settings, borrow what worked on similar devices before, and pick the best one dynamically based on what resources are available right now.
- **Blind-QEM: A Privacy-Preserving Framework for Quantum Error Mitigation via Zero-Knowledge Proofs** (WWW 2026, `deep_essay`)
  - *Approach:* Use cryptographic proofs to let the service fix errors using only aggregate statistics without ever seeing the full circuit itself.
- **Causality with Knowledge Graphs: Semantics and Inference** (WSDM 2026, `deep_essay`)
  - *Approach:* Extend causal reasoning frameworks to work directly with organized fact webs, respecting their structure, incompleteness, and semantic rules.
- **Joint Graph Learning for Robust Causal Inference over Knowledge Graphs** (WSDM 2026, `deep_essay`)
  - *Approach:* Use a system that learns from connection patterns to fill missing pieces and measure effects while accounting for how entities ripple through the network.

## Continuous Training, Freshness & Feedback Loops

Real-time model updates, online streaming training, feature freshness, and feedback-loop control.

- **Counts:** 13 total (9 academia, 2 industry track, 2 industrial lab, 0 engineering blog)
- **Trajectory:** 0.29% (2022–23) → 0.17% (2025–26) · **Scaling / Productionizing** · **Industry-Led**

### Industrial Lab & Deployed Production Evidence
- **Continuous Training Neutralizes Serving Diversity Interventions on YouTube Music** (RecSys 2026 [Google], `deployed_system`)
  - *Outcome:* YouTube Music reported that continuous retraining can neutralize serving interventions and that reducing popularity dominance does not automatically yield true discovery.
  - *Limits:* Single-platform music domain; exact retraining cadence and counterfactual controls determine effect magnitude.
- **Adaptive Continual Learning with User-Incremental Forward Compatibility for Meta-Augmented Cold-Start Recommenders** (WSDM 2026 [Meta], `deep_essay`)
  - *Outcome:* The payoff is a cold-start recommender that is meant for dynamic streaming environments rather than a static training snapshot. It can assimilate novel preferences from new users arriving over continual periods while preserving common prefe
  - *Limits:* Several assumptions have to hold. The few-shot interaction records must contain enough signal to reveal preference rather than accidental exposure, promotion effects, or noise from the recommender's previous choices. The
- **Beyond Existing Retrievals: Cross-Scenario Incremental Sample Learning Framework** (WSDM 2026 [Alibaba], `deep_essay`)
  - *Outcome:* The payoff is a retrieval system that treats additional cross-scenario data as a way to expand coverage, not just as more examples to memorize. The abstract reports that IncRec is validated through offline tests and online A/B tests, then d
  - *Limits:* The claim depends on the current retrieval system having measurable redundancy. If existing models already cover mostly distinct candidate regions, the incremental target may be smaller. It also depends on correctly iden
- **Breaking the Loop: An Empirical Comparison of Strategies for Novelty and Freshness in YouTube Music** (RecSys 2026 [Google], `abstract`)

### Academic Frontier Exemplars
- **Full Retraining, Incremental Fine-tuning, and Hybrid Serving: Model Updating and Serving for Industrial Generative Recommender Systems** (SIGIR 2026, `deep_essay`)
  - *Approach:* Keep a stable older model trained on long history, lightly update it on recent data, then route newly-active users to the updated model at serving time.
- **Incremental Multi-Behavior Recommendation** (SIGIR 2026, `deep_essay`)
  - *Approach:* Learn from many types of actions at once and update gradually, remembering behaviors from before while adapting to what people do now.
- **E2PL: Effective and Efficient Prompt Learning for Incomplete Multi-view Multi-Label Class Incremental Learning** (WWW 2026, `deep_essay`)
  - *Approach:* Built a system that learns flexible patterns that work when views are missing and adapts to new classes without exploding in size, by compressing the learned patterns into atomic pieces.
- **Alexa Teacher Model: Pretraining and Distilling Multi-Billion-Parameter Encoders for Natural Language Understanding Systems** (KDD 2022, `abstract`)
