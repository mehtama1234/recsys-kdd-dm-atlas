# recsys-kdd-dm-atlas — Why do live training loops, privacy limits, and hardware bottlenecks reshape every real system?

# Deep First-Principles Survey: Why do live training loops, privacy limits, and hardware bottlenecks reshape every real system?

> **Wave:** 2 · **Topic Slug:** `trust-safety-scaling-production` · **Domain:** `recsys-kdd-dm-atlas` · **Fundamental Limit:** `feedback_or_delay` · **Verified Corpus Records:** 1,505
> **Pinned Local Sources:** `reports/pillars/trust-safety-privacy-fairness.md`, `reports/pillars/systems-scaling-production-infra.md`, `data/dossiers.json`, `data/trends.json`, `data/industrial_production_registry.json`, `data/exports/lab-verification-results.json`, `packets/**/*.json`

## 1. Executive Framing & 2022–2026 Landscape

**Everyday puzzle:** Why can a model that looks great in a lab lose user trust, stall on hardware, or undo its own fairness and variety rules once running live?

Live systems run inside tight loops and real limits. Minute-by-minute updates catch fresh hits yet can quietly undo serving variety tweaks, giant ID tables choke hardware until reshaped, and privacy or fairness rules set hard boundaries that click counts never measure.

| Subtheme | Records | 2022–23 Share | 2025–26 Share | Velocity | Industry % | Maturity | Lead |
| --- | ---: | ---: | ---: | ---: | ---: | --- | --- |
| Popularity, Exposure & Position Bias | 30 | 1.02% | 0.32% | 0.35x | 10.0% | Plateauing | Academia-Led |
| Fairness & Multi-Stakeholder Accountability | 705 | 2.63% | 10.1% | 3.79x | 3.0% | Breakout | Co-Evolving |
| Privacy, Federated Learning & Unlearning | 136 | 1.75% | 1.79% | 1.02x | 3.7% | Mature | Co-Evolving |
| Misinformation, Manipulation & Social Dynamics | 45 | 1.61% | 0.45% | 0.3x | 4.4% | Plateauing | Academia-Led |
| Adversarial Robustness & Security | 158 | 2.04% | 2.04% | 1.0x | 6.3% | Mature | Academia-Led |
| Scaling Laws for RecSys & IR | 51 | 0.44% | 0.68% | 1.49x | 52.9% | Scaling / Productionizing | Industry-Led |
| Feature Stores, Embeddings & Vector Indexes | 21 | 0.44% | 0.26% | 0.63x | 19.0% | Plateauing | Co-Evolving |
| Compression, Quantization & Distillation | 181 | 1.61% | 2.39% | 1.47x | 13.8% | Breakout | Co-Evolving |
| Low-Latency GPU, Cloud & Edge Serving | 165 | 1.46% | 2.13% | 1.44x | 27.9% | Scaling / Productionizing | Industry-Led |
| Continuous Training, Freshness & Feedback Loops | 13 | 0.29% | 0.17% | 0.65x | 30.8% | Scaling / Productionizing | Industry-Led |

## 2. Subtheme-by-Subtheme Deep Dive (Academia vs. Industrial Labs vs. Production)

### Popularity, Exposure & Position Bias (`popularity-exposure-position-bias`)

- **Definition:** Diagnosing and mitigating popularity amplification, filter bubbles, drift, and exposure skew.
- **Counts & Trajectory:** **30** records (27 academia, 1 industry track, 2 industrial lab, 0 engineering blog) · Share: **1.02% → 0.32%** (0.35x) · **Plateauing** · **Academia-Led**
- **Fundamental Limit (`feedback_or_delay`):** Interactive feeds hit a feedback_or_delay limit: showing popular items at the top generates more clicks, which trains tomorrow's model to show them even more, creating self-reinforcing exposure skew and drift.
- **Plain-Language Mechanism:** Items placed at the top get clicked more simply because people see them first, and those extra clicks tell tomorrow's model to push them even harder. Adjusting for position and fame breaks that one-way loop. *Debiasing helps when good lesser-known items are being hidden by the loop. If a famous item is popular simply because almost everyone truly prefers it, hiding it hurts users.*
- **What Changed:** Ranking systems explicitly model position, familiarity, and popularity biases and audit multi-day exposure drift (e.g., controlled-account audits) rather than treating raw click counts as unbiased preference.
- **Simple Picture:** If a bookstore puts only last week's top-10 bestsellers by the front door and hides new authors in the back corner, next week's sales receipts simply confirm the same 10 books.
- **Disproof Test:** Run a multi-week live study under continuous retraining (like the YouTube Music industry study) measuring both popularity concentration and genuine discovery; if continuous retraining neutralizes a serving-time debiasing boost within days, static debiasing is insufficient.
- **Industrial Lab & Deployed Production Evidence:**
  - **Learning to Alleviate Familiarity Bias in Video Recommendation** (WWW 2026 [Google], `deep_essay`)
    - *Reported outcome:* The abstract reports offline evaluation and online A/B testing in a real recommendation system. It says LAFB increases novel watch-time share, exposure for emerging creators, and overall content diversity while keeping overall watch time and short-term satisfaction stable, and it
    - *Stated limits:* The available abstract does not specify the familiarity features, correction formula, candidate-set coverage, experiment duration, user and creator definitions, or statistical uncertainty. Familiarity can reflect real preference, and a debiasing factor can low
  - **Baseline and Incremental: User, Item, and Request Debiasing in Instagram Feed Ranking** (arXiv 2026 [Meta], `abstract`)
  - **USD: A User-Intent-Driven Sampling and Dual-Debiasing Framework for Large-Scale Homepage Recommendations** (RecSys 2025 [Alibaba], `abstract`)
- **Academic Frontier Exemplars:**
  - **Cross-Category Basket Recommendation via Transactional Debiasing and Graph Propagation** (SIGIR 2026, `deep_essay`)
    - *Approach & qualification:* Learn true complementarity from purchase patterns while filtering out false signals from bestsellers, then spread those connections to rare and new items.
  - **SAGERec: Sampling and Gating for Enhanced Long-Tail Item Recommendations** (WSDM 2026, `deep_essay`)
    - *Approach & qualification:* Identify which unpopular items matter to each user, then use two specialized models plus a learned selector to recommend better choices.
  - **Long-Tailed Recognition of Evidential Experts for Graph-level Classification** (WWW 2026, `deep_essay`)
    - *Approach & qualification:* Use multiple experts with evidence-based beliefs (modeled as probability distributions) and uncertainty estimates, so the system combines their views robustly for both common and rare categories.

### Fairness & Multi-Stakeholder Accountability (`fairness-multi-stakeholder-accountability`)

- **Definition:** Algorithmic fairness, participatory design, transparency, explainability, and governance.
- **Counts & Trajectory:** **705** records (684 academia, 3 industry track, 17 industrial lab, 1 engineering blog) · Share: **2.63% → 10.1%** (3.79x) · **Breakout** · **Co-Evolving**
- **Fundamental Limit (`incentive_or_proxy_gap`):** Consumer-only optimization hits an incentive_or_proxy_gap limit: maximizing one stakeholder's immediate metric can systematically starve minority providers, candidates, or viewpoints unless multi-stakeholder constraints are explicitly encoded.
- **Plain-Language Mechanism:** Optimizing only for quick consumer clicks can quietly starve smaller creators or underrepresented groups of visibility. Setting explicit balance rules and giving affected groups a voice keeps trade-offs open instead of hidden. *Balance rules work only when teams agree on which groups and outcomes matter and guard against people gaming the rules. Vague fairness goals with no clear measure change nothing.*
- **What Changed:** Ranking and decision systems incorporate multi-stakeholder fairness constraints, participatory input, and transparent explanations (e.g., LinkedIn representative job exposure, FAccT participatory ranking) instead of optimizing consumer clicks alone.
- **Simple Picture:** A city transit board cannot design bus routes solely around the fastest express line for downtown commuters if it leaves outer neighborhoods with zero buses.
- **Disproof Test:** Audit both consumer satisfaction and provider exposure parity across tiers over time; if parity constraints hold only on static tests or if transparency controls fail when gamed adversarially (as in FAccT 2026), the fairness guarantee breaks.
- **Industrial Lab & Deployed Production Evidence:**
  - **LinkedIn Feed & Job Search: Multi-Stakeholder Fairness, Graph Retrieval & LLM Reranking** (KDD 2025 [LinkedIn], `deployed_system`)
    - *Reported outcome:* LinkedIn reported improved qualified-applicant rates while maintaining fairness parity constraints in production.
    - *Stated limits:* Trade-offs between short-term click metrics and long-term hiring outcomes require explicit executive guardrails.
  - **Long Story Short: Auditing U.S. Political Polarization in Recommendations for Long- vs. Short-form Videos on YouTube** (WWW 2026 [Google], `deep_essay`)
    - *Reported outcome:* The payoff is a concrete audit of a growing part of YouTube that the abstract says had been understudied: Shorts recommendations. The study provides a matched large-scale comparison between short-form and long-form recommendation behavior, based on 50,000 recommendation pairs fro
    - *Stated limits:* Several assumptions must hold for the audit to be trusted. The matched short and long videos need to be similar enough that the format comparison is meaningful; if the short version edits the story into a different message, matching is weaker. The labels for p
  - **Audit?of?Audits for the Web: Bayesian Meta?Evaluation that Yields Interval?Valued, Threshold?Aligned Fairness Claims** (WWW 2026 [Meta], `deep_essay`)
    - *Reported outcome:* The payoff is a more defensible fairness claim for web governance. The abstract reports that, across a synthetic Audit Zoo, a CivilComments-WILDS content moderation case study, and an ad delivery simulation, the meta-evaluator reaches near-nominal coverage, meaning its intervals 
    - *Stated limits:* The claims depend on the audits being related enough to pool. If the audits measure incompatible harms, come from badly shifted data, or omit important groups, the combined interval can still be misleading. The soft coherence constraints assume coarse and inte
- **Academic Frontier Exemplars:**
  - **Putting Popularity Bias Mitigation to the Test: A User-Centric Evaluation in Music Recommenders** (RecSys 2024, `full_paper_review`)
    - *Approach & qualification:* Full review in papers/popularity-user-study-review.md.40-person randomized-order music task with five forced choices per list; Spotify-expanded profiles and no mainstream users. No significant satisfaction difference is not noninferiority. SEM mechanism is not
  - **Trustworthy Personalized Retrieval in the LLM Era: Fairness, Bias Awareness, Privacy, and Multimodality** (SIGIR 2026, `deep_essay`)
    - *Approach & qualification:* Measure hidden bias in rankings, design systems that show users the bias, and audit the whole pipeline for fairness.
  - **Fairness at a Glance: Can We Audit Model Fairness Before Training Completes?** (WWW 2026, `deep_essay`)
    - *Approach & qualification:* Fairness patterns emerge early in training; stopping unfair models at the 25% mark cuts total training cost by 74% while keeping fair ones running.

### Privacy, Federated Learning & Unlearning (`privacy-federated-unlearning`)

- **Definition:** Differential privacy, federated recsys/DM, machine unlearning, and membership inference defense.
- **Counts & Trajectory:** **136** records (131 academia, 1 industry track, 4 industrial lab, 0 engineering blog) · Share: **1.75% → 1.79%** (1.02x) · **Mature** · **Co-Evolving**
- **Fundamental Limit (`boundary_constraint`):** Personalization hits a boundary_constraint limit: legal regulations (like GDPR right-to-be-forgotten) and user privacy expectations strictly bound what raw personal data may leave a device or remain memorized in weights.
- **Plain-Language Mechanism:** Each device learns small updates locally and shares only blurred summaries, while forget-steps scrub a user's trace when they opt out. That keeps raw private data off central servers while still learning group patterns. *Local updates only protect privacy when blurred enough to block reconstruction attacks. Unprotected updates can still leak private text even when raw files never leave the phone.*
- **What Changed:** Systems keep raw user data on-device via federated learning, add differential privacy noise, and support machine unlearning (forgetting deleted users' influence) instead of centralizing all raw personal logs forever.
- **Simple Picture:** A neighborhood survey collects anonymous tallies at each house instead of posting everyone's private diary on a central bulletin board, and erases your card cleanly if you ask to opt out.
- **Disproof Test:** Run gradient-inversion or membership-inference attacks against a federated or unlearned model (even with LoRA adapters); if an attacker can still reconstruct user text or tell whether a forgotten user was in training, the privacy claim fails.
- **Industrial Lab & Deployed Production Evidence:**
  - **Snap Spotlight & Real-Time On-Device / Cloud Personalization Under Trust Constraints** (UMAP 2025 [Snap], `deployed_system`)
    - *Reported outcome:* Informed production feed personalization and trust-calibration design on mobile social surfaces.
    - *Stated limits:* User trust perceptions vary widely by transparency framing and cannot be inferred from engagement clicks alone.
  - **FedUMM: A General Framework for Federated Learning with Unified Multimodal Models** (WWW 2026 [NVIDIA], `deep_essay`)
    - *Reported outcome:* The payoff is a practical recipe for training unified multimodal models when central data collection is undesirable or impossible. The abstract reports that FedUMM remains competitive with centralized training on VQA v2 and GenEval, with only slight degradation as client count an
    - *Stated limits:* The abstract supports an empirical experience report, not a universal guarantee. The method assumes the frozen BLIP3o backbone already has enough broad capability that small adapters can express the needed changes. It also assumes server aggregation of adapter
  - **Does Ad-Free Mean Less Data Collection? An Empirical Study of Platform Data Practices and User Expectations** (WWW 2026 [Meta], `deep_essay`)
    - *Reported outcome:* The payoff is a clearer way to evaluate paid ad-free subscriptions as privacy products, not just advertising products. The paper shows that removing visible ads does not necessarily mean removing ad-related data collection or retention. It grounds that claim in exports from Insta
    - *Stated limits:* The abstract supports a careful empirical claim, not a complete audit of every internal database or every platform. Data exports show what is exposed through export tools, which may not equal all retained data or all backend uses. The three platforms are major
- **Academic Frontier Exemplars:**
  - **DIARY: Differentially Private Recovery with Adaptive Privacy Budgets in Federated Unlearning** (WWW 2026, `deep_essay`)
    - *Approach & qualification:* Carefully split privacy protection across training and recovery steps so the system can forget someone's data without breaking down.
  - **WinFLoRA: Incentivizing Client-Adaptive Aggregation in Federated LoRA under Privacy Heterogeneity** (WWW 2026, `deep_essay`)
    - *Approach & qualification:* Give more influence to people who protect their privacy less, rewarding them for helping the shared model improve while letting everyone choose their own privacy level.
  - **CelebCaption: A Benchmark Dataset for Identity-Sensitive Unlearning in Image Captioning** (WSDM 2026, `deep_essay`)
    - *Approach & qualification:* Build a test dataset with famous faces and varied captions to measure whether unlearning actually removes a person's influence from image descriptions.

### Misinformation, Manipulation & Social Dynamics (`misinformation-manipulation-social`)

- **Definition:** Fact verification, rumor/fake-news detection, influence maximization, and social network dynamics.
- **Counts & Trajectory:** **45** records (43 academia, 1 industry track, 1 industrial lab, 0 engineering blog) · Share: **1.61% → 0.45%** (0.3x) · **Plateauing** · **Academia-Led**
- **Fundamental Limit (`information`):** Misinformation detection hits an information limit: modern synthetic or edited rumors look stylistically identical to real news, so veracity cannot be determined from text style alone without external evidence and provenance.
- **Plain-Language Mechanism:** False claims can be written in calm, polished language that looks just like real reporting. Checking each claim against trusted sources and watching for coordinated fake crowds gives real proof instead of style guesses. *Source checking works when reliable evidence exists to check against. During fast-breaking events before verified facts exist, automated labels can be wrong and need clear uncertainty notices.*
- **What Changed:** Verification and social-integrity pipelines combine multi-step evidence retrieval, claim decomposition, and social-cascade network analysis instead of judging isolated posts from surface writing style alone.
- **Simple Picture:** A counterfeit $100 bill printed on crisp paper fools a quick glance; checking the watermark against official records and tracing who dumped 500 identical bills at once exposes the fake.
- **Disproof Test:** Test a fact-checker on newly emerging breaking events with conflicting early reports and adversarial paraphrases; if accuracy collapses outside static benchmark datasets (CHEF/HOVER), the verifier relies on dataset artifacts rather than grounded evidence.
- **Industrial Lab & Deployed Production Evidence:**
  - **MUSER: A MUlti-Step Evidence Retrieval Enhancement Framework for Fake News Detection** (KDD 2023, `abstract`)
  - **Expert-led Debunking of Health Misinformation on TikTok** (CHI 2026 [ByteDance], `title`)
- **Academic Frontier Exemplars:**
  - **Fact-Checking Strategies in Web: Lateral Navigation in the Browser Boosts Health Misinformation Detection Even Under Confirmation Bias** (WWW 2026, `deep_essay`)
    - *Approach & qualification:* Test real people fact-checking health rumors and measure how tab-switching and time off-site predict accuracy, finding that checking multiple sources cuts through bias.
  - **A Fact-Checking Framework with Denoising Evidence Retrieval and LLM-Based Debate Verification** (WWW 2026, `deep_essay`)
    - *Approach & qualification:* Filter out bad evidence before checking, then have an AI system debate both sides of a claim and teach a smaller model to decide if it's true.
  - **DHOW-MiLLA: Joint Workshop on Diffusion of Harmful Content on Online Web and Countering Misinformation in the Age of LLMs and Agents** (WWW 2026, `deep_essay`)
    - *Approach & qualification:* Bring together experts who study different kinds of harmful content across platforms and languages to share methods and find common patterns.

### Adversarial Robustness & Security (`adversarial-robustness-security`)

- **Definition:** Data poisoning, shilling attacks, jailbreaks, prompt injection, and watermarking/provenance.
- **Counts & Trajectory:** **158** records (148 academia, 0 industry track, 10 industrial lab, 0 engineering blog) · Share: **2.04% → 2.04%** (1.0x) · **Mature** · **Academia-Led**
- **Fundamental Limit (`boundary_constraint`):** Open web systems hit a boundary_constraint limit: anyone can publish web pages, create fake accounts, or embed hidden instructions in retrieved text, so security must hold against worst-case adversarial inputs, not just average random noise.
- **Plain-Language Mechanism:** Normal tests measure average random mistakes, not a clever attacker hunting for weak spots. Treating every outside page or profile as untrusted and testing against worst-case tricks guards the system before attackers find the gap. *Hardening pays off whenever outsiders can write content or send inputs into your system. Inside a closed, trusted setup with no outside inputs, heavy defenses add friction for little gain.*
- **What Changed:** Defenders harden recommenders, RAG stores, and models against data poisoning, shilling, prompt injection, and backdoors using certified bounds, anomaly filtering, and watermarking rather than assuming clean, cooperative inputs.
- **Simple Picture:** A bank vault is tested against a burglar with a crowbar, not just against whether the door stays shut in a gentle breeze.
- **Disproof Test:** Red-team the defended pipeline with adaptive attacks designed knowing the defense (e.g., indirect prompt injection inside retrieved pages or stealthy shilling profiles); if an adaptive attacker bypasses the filter with <1% injected data, the defense only stopped naive static attacks.
- **Industrial Lab & Deployed Production Evidence:**
  - **SEW: Strengthening Robustness of Black-box DNN Watermarking via Specificity Enhancement** (KDD 2026 [Alibaba], `deep_essay`)
    - *Reported outcome:* In practice: SEW defends against all six tested removal attacks—fine-tuning, model pruning, distillation, quantization, sparsification, and more—with watermarks remaining verifiable and usable. The model still works normally on real downstream tasks with zero performance penalty.
    - *Stated limits:* The paper does not claim this approach works in every possible setting. It works when certain assumptions hold: perhaps when data has specific structure, when you have sufficient labeled examples, or when certain simplifications remain valid. Real deployment m
  - **The Devil Within, The Cure Without: Securing Locally Private Graph Learning under Poisoning** (WWW 2026 [Meta], `deep_essay`)
    - *Reported outcome:* The payoff is a more realistic version of private graph learning. The paper does not only ask whether local differential privacy can hide user features and edges; it asks whether the resulting system can survive coordinated poisoning while still doing useful node classification. 
    - *Stated limits:* The abstract leaves several assumptions open. CureNet must rely on poisoned submissions being detectable after local perturbation, either because they are abnormal, structurally suspicious, or harmful in ways pruning can catch. If attackers mimic honest noisy 
  - **ARuleCon: Agentic Security Rule Conversion** (WWW 2026 [Google, Microsoft], `deep_essay`)
    - *Reported outcome:* The payoff is portable security detection knowledge. A team can provide a source rule and target-vendor documentation, then use ARuleCon to produce a converted rule with less manual distillation and remapping. The abstract reports better fidelity than baseline large-language-mode
    - *Stated limits:* The claims depend on the intermediate representation capturing the full detection logic of the source rule. If the source uses behavior that the neutral layer cannot express, conversion may lose meaning before target generation begins. Retrieval also depends o
- **Academic Frontier Exemplars:**
  - **A2GBD: Attack-Agnostic Graph Backdoor Defense** (WWW 2026, `deep_essay`)
    - *Approach & qualification:* Spot suspicious nodes in the network first, then automatically pick defense strategies without knowing what attack was used.
  - **Graph Adversarial Defense via Hilbert-Schmidt Independence Criterion against Influence Maximization Attacks** (WWW 2026, `deep_essay`)
    - *Approach & qualification:* They designed a defense that watches if input features still carry the information needed for correct answers, filtering out junk while keeping the signal, and tested it on many attack types.
  - **SJBP: A Platform to Launch a Novel Jailbreak Attack on Large Language Models Based on Content's Spatial Distribution** (WWW 2026, `deep_essay`)
    - *Approach & qualification:* They found that spreading harmful instructions across many separate pieces bypasses AI safety checks 95% of the time, and built a new defense to spot this trick.

### Scaling Laws for RecSys & IR (`scaling-laws-recsys-ir`)

- **Definition:** Compute, data, and parameter scaling regimes for industrial ranking and retrieval models.
- **Counts & Trajectory:** **51** records (24 academia, 15 industry track, 12 industrial lab, 0 engineering blog) · Share: **0.44% → 0.68%** (1.49x) · **Scaling / Productionizing** · **Industry-Led**
- **Fundamental Limit (`boundary_constraint`):** Traditional recommendation architectures hit a boundary_constraint limit: giant sparse ID embedding tables are memory-bandwidth bound rather than compute bound, so throwing more GPUs at them yields flat returns until the architecture itself becomes compute-scalable.
- **Plain-Language Mechanism:** Old recommendation systems spent most of their time looking up giant ID tables, so extra power sat idle at a memory choke point. Giving the system a uniform step-by-step shape lets more power turn into steady payoff as you scale. *Bigger scale only gives a real payoff when you have huge event streams and enough traffic to cover the bill. On a small catalog, a compact setup hits the ceiling cheaply.*
- **What Changed:** Industrial labs replace heterogeneous hand-crafted DLRM stacks with homogeneous sequence-transformer architectures (e.g., Meta HSTU/ULTRA-HSTU) that exhibit smooth compute-and-data scaling laws.
- **Simple Picture:** Widening a highway only speeds up traffic if you also remove the single-lane tollbooth choking every car at the entrance.
- **Disproof Test:** Measure quality gain per 10x compute increase on a small-catalog or low-traffic domain while accounting for serving FLOPs and memory cost; if the scaling slope flattens early or serving cost outstrips business lift, large-scale compute scaling does not pay off in that regime.
- **Industrial Lab & Deployed Production Evidence:**
  - **Bending the Scaling Law Curve in Large-Scale Recommendation Systems** (KDD 2026 [Meta], `full_paper_review`)
  - **Unified Semantic Modeling Framework for Large-Scale Job Understanding at Linkedin** (SIGIR 2026 [LinkedIn], `deep_essay`)
    - *Reported outcome:* The payoff is accurate, scalable job understanding. Job postings are reliably categorized, skills extracted, job levels identified correctly. This powers search (users filter by seniority), recommendations (match candidate skills to requirements), recruiter tools (understand tale
    - *Stated limits:* The method assumes that the taxonomy of attributes covers the jobs users care about—if a new job type appears (e.g., prompt engineer five years ago), the system may struggle until fine-tuned on examples. It relies on the quality of training data; biased or out
  - **Energy Scaling Laws for Diffusion Models: Quantifying Compute in Image Generation** (FAccT 2026 [NVIDIA], `abstract`)
- **Academic Frontier Exemplars:**
  - **Scaling and Stabilizing Large-Scale Embedding-Based Retrieval** (SIGIR 2026, `deep_essay`)
    - *Approach & qualification:* Improve training signals with better negative examples and transfer old model knowledge to a stronger new model so retrieval gains power without losing learned patterns.
  - **C3Flow: SIMD-Style Concurrent Claude Code Workflow for Scaling Deep Research** (SIGIR 2026, `deep_essay`)
    - *Approach & qualification:* Run many independent AI agents in parallel, each handling one research task, so dozens of papers or fact checks finish together instead of waiting for each one to complete.
  - **Coarse-Fine: A Novel VPA Strategy for Boosting Resource Utilization of Transient Offline Tasks** (WWW 2026, `deep_essay`)
    - *Approach & qualification:* Watch overall cluster load trends to make rough resource guesses, then fine-tune for each task using a sliding window of recent history, without needing predictive models.

### Feature Stores, Embeddings & Vector Indexes (`feature-stores-embeddings-vector-indexes`)

- **Definition:** Embedding table compression, hash/ID tables, HNSW/IVF vector indexes, and distributed storage.
- **Counts & Trajectory:** **21** records (17 academia, 2 industry track, 2 industrial lab, 0 engineering blog) · Share: **0.44% → 0.26%** (0.63x) · **Plateauing** · **Co-Evolving**
- **Fundamental Limit (`waiting_or_movement`):** Serving millions of entities hits a waiting_or_movement limit: moving terabytes of sparse embeddings across memory tiers or recomputing features live violates millisecond SLAs, while naive hashing corrupts tail items.
- **Plain-Language Mechanism:** Cramming billions of IDs into a tiny hashed table causes mix-ups, while scanning everything live is too slow. Filtering out dead IDs, indexing nearby vectors, and using one shared feature shelf keeps lookups fast and exact. *Heavy index and table engineering pays off at millions of IDs and strict millisecond deadlines. When a catalog easily fits in plain memory, simple tables avoid extra operational risk.*
- **What Changed:** Systems deploy collisionless/filtered embedding tables (e.g., ByteDance Monolith), hierarchical HNSW/IVF vector indexes, and unified online-offline feature stores instead of ad-hoc hashed tables and mismatched offline/serving feature scripts.
- **Simple Picture:** Organizing a warehouse with clear aisle indexes and keeping the exact same part labels on the order form and the shelf lets workers grab the right box in seconds without grabbing the wrong twin.
- **Disproof Test:** Compare collisionless/eviction-managed embedding tables and unified feature stores against simple hashed tables on memory footprint, tail-latency p99, and training-serving parity; if catalog cardinality is small (<100k IDs), simple in-memory tables achieve zero collisions with far less complexity.
- **Industrial Lab & Deployed Production Evidence:**
  - **Monolith: Real Time Recommendation System With Collisionless Embedding Table** (RecSys 2022 [ByteDance], `deployed_system`)
    - *Reported outcome:* ByteDance reported significant online engagement gains from minute-level freshness over multi-hour batch sync.
    - *Stated limits:* High operational complexity for fault-tolerant parameter snapshots and risk of rapid feedback-loop amplification.
  - **MonacGraph: A Monadic Second-Order Logic Extended Graph Database System with Community-Aware Storage** (SIGIR 2026 [Google], `deep_essay`)
    - *Reported outcome:* MonacGraph demonstrates a working graph database where you can express and execute complex set-level queries on real graph data. This opens up analyses that were previously impractical to express, allowing organizations and researchers to extract insights about community structur
    - *Stated limits:* The system depends on precomputed community structures; if the graph is constantly changing, precomputation is costly. It also assumes that set-level queries are the right abstraction for the application; if most queries are about individual nodes or paths, th
  - **Multi-Probe Zero Collision Hash (MPZCH): Mitigating Embedding Collisions and Enhancing Model Freshness in Large-Scale Recommenders** (RecSys 2026, `abstract`)
- **Academic Frontier Exemplars:**
  - **Accelerating Storage-based Training for Graph Neural Networks** (KDD 2026, `deep_essay`)
    - *Approach & qualification:* Use block-wise I/O processing and hyperbatch-based minibatching to amortize overhead and fully utilize storage bandwidth.
  - **Enhancing Domain-Adaptive Hashing via Evidential Learning and Progressive Alignment** (WWW 2026, `deep_essay`)
    - *Approach & qualification:* Separate noisy labels from clean ones using uncertainty estimates, then gradually align the search system across domains by prioritizing well-matched images first.
  - **AgentSearch: Indexing, Retrieval, and Ranking of AI Agents** (SIGIR 2026, `deep_essay`)
    - *Approach & qualification:* Build search systems designed for AI tools themselves, ranking them by what they can actually do rather than keywords.

### Compression, Quantization & Distillation (`compression-quantization-distillation`)

- **Definition:** Knowledge distillation, pruning, quantization, and small-model transfer for serving efficiency.
- **Counts & Trajectory:** **181** records (156 academia, 9 industry track, 14 industrial lab, 2 engineering blog) · Share: **1.61% → 2.39%** (1.47x) · **Breakout** · **Co-Evolving**
- **Fundamental Limit (`waiting_or_movement`):** High-QPS production serving hits a waiting_or_movement limit: moving full-precision weights for huge models across GPU memory on every user request exceeds both millisecond latency budgets and hardware cost ceilings.
- **Plain-Language Mechanism:** Train the giant model offline, then have it teach a small fast model and shrink its numbers so it runs cheaply in milliseconds. That keeps most of the good decisions at a fraction of the time and cost. *Shrinking works best when the small model is tested on hard edge cases, not just easy averages. If compression quietly breaks rare or safety-critical cases, the speedup is a false saving.*
- **What Changed:** Serving pipelines distill large teacher models into compact student rankers/verifiers and apply FP8/INT8 quantization and pruning instead of serving raw billion-parameter models directly on every request.
- **Simple Picture:** A master chef writes a crisp one-page prep card so line cooks can plate 200 dinners an hour at almost the same quality instead of having the master chef cook every single dish alone.
- **Disproof Test:** Measure not just average NDCG/accuracy after distillation or quantization, but tail-slice accuracy on rare/hard queries and calibration error; if compression preserves easy head queries while quietly collapsing on hard tail slices, the student lost the teacher's hardest decisions.
- **Industrial Lab & Deployed Production Evidence:**
  - **Accelerating Generative Recommendation via Simple Categorical User Sequence Compression** (WSDM 2026 [Meta], `deep_essay`)
    - *Reported outcome:* The payoff is a cheaper path to long-history recommendation. The abstract reports that, on two large-scale datasets, the approach achieves up to a sixfold reduction in computational cost compared with HSTU. It also reports up to 39 percent higher accuracy at comparable cost, desc
    - *Stated limits:* The abstract does not prove that category-based compression will work for every catalog or every user. It assumes item categorical features are available and meaningful, and that users' important interests can often be preserved at the category level. That can
  - **HyFunc: Accelerating LLM-based Function Calls for Agentic AI through Hybrid-Model Cascade and Dynamic Templating** (KDD 2026 [Microsoft], `deep_essay`)
    - *Reported outcome:* The payoff is faster function calling that enables real-time agentic systems. Agents can respond to user intents in hundreds of milliseconds instead of seconds, making interactive applications practical. Reduced latency also cuts computational cost per request substantially, allo
    - *Stated limits:* The method assumes that user intent can be reliably compressed into a soft token that a retriever can understand. If users describe functions in ways that don't align with the retriever's embedding space, relevant functions might be ranked too low. The smaller
  - **HybridSparse: An End-to-End Hybrid Framework for Efficient Large-Scale Retrieval** (SIGIR 2026 [Microsoft], `deep_essay`)
    - *Reported outcome:* In production for Bing advertising retrieval, the hybrid approach delivered +1.30% RPM (revenue per mille, measuring revenue per thousand impressions), a standard e-commerce business metric. This translates directly to higher revenue because more relevant ads are shown and users 
    - *Stated limits:* The approach assumes that sparse and dense signals can be meaningfully combined through a single model; if they measure completely different aspects of relevance that conflict fundamentally, alignment may not improve ranking. The shared backbone forces a trade
- **Academic Frontier Exemplars:**
  - **Efficient Sparse Retrieval with Lightweight Superblock Pruning** (SIGIR 2026, `deep_essay`)
    - *Approach & qualification:* Skip entire blocks of irrelevant documents before even looking at them, using a simpler, faster method than before.
  - **jina-embeddings-v5-text: Compact and Robust Text Embedding Models using Task-Targeted Distillation** (SIGIR 2026, `deep_essay`)
    - *Approach & qualification:* Shrink a large working model down to a small one while keeping its smarts intact, and make it robust against compression for storage efficiency.
  - **Layer-wise Token Compression for Efficient Document Reranking** (SIGIR 2026, `deep_essay`)
    - *Approach & qualification:* Combine smaller groups of words at middle stages of processing rather than at the start, so the system can skip unnecessary details.

### Low-Latency GPU, Cloud & Edge Serving (`low-latency-gpu-edge-serving`)

- **Definition:** Inference serving, caching, on-device/edge deployment, and hardware-aware kernels.
- **Counts & Trajectory:** **165** records (119 academia, 12 industry track, 14 industrial lab, 20 engineering blog) · Share: **1.46% → 2.13%** (1.44x) · **Scaling / Productionizing** · **Industry-Led**
- **Fundamental Limit (`waiting_or_movement`):** Interactive apps hit a waiting_or_movement limit: network round-trips, CPU-GPU memory copies, and queueing collisions at traffic peaks directly breach p99 latency budgets and degrade user experience.
- **Plain-Language Mechanism:** In live traffic, copying data back and forth and waiting in crowded queues during traffic peaks eats up the time budget. Keeping hot work close to the hardware and separating fast paths from slow control loops keeps replies fast under rush loads. *Custom hardware paths and caching pay off under heavy rush traffic and strict millisecond targets. Under light traffic, simple standard servers are easier to maintain and debug.*
- **What Changed:** Production stacks use GPU-fused kernels, hierarchical caching, eBPF/demand-aware network QoS, and on-device/edge execution instead of generic CPU-only request-response serving.
- **Simple Picture:** Placing the most-used tools right on the workbench instead of walking to a basement storage room for every screw keeps work flowing smoothly even during a rush.
- **Disproof Test:** Benchmark tail latency (p99/p99.9), throughput-per-watt, and tenant isolation under realistic bursty and adversarial traffic (not just steady average QPS); if caching stale results hurts freshness or priority controls starve lower-priority tenants, the serving trade-off is misconfigured.
- **Industrial Lab & Deployed Production Evidence:**
  - **NVIDIA Merlin, HugeCTR & GPU-Accelerated Vector/Embedding Serving for RecSys** (EngineeringBlog 2024 [NVIDIA], `deployed_system`)
    - *Reported outcome:* Demonstrated order-of-magnitude throughput-per-watt gains over CPU serving on DLRM and transformer recsys benchmarks.
    - *Stated limits:* Requires hardware-specific engineering and careful memory-tier tuning to prevent tail-latency spikes.
  - **Camel: Frame-Level Bandwidth Estimation for Low-Latency Live Streaming under Video Bitrate Undershooting** (WWW 2026 [Microsoft], `deep_essay`)
    - *Reported outcome:* The payoff is a better live-streaming control loop for real deployments. In the full repo record, Camel is evaluated on a real-world platform with 250M users and 2B sessions across more than 150 countries, plus controlled simulations. The reported gains are practical viewing outc
    - *Stated limits:* The method assumes frame-level feedback is available quickly enough to guide live sending decisions and that it reflects path capacity better than packet-level signals in the studied setting. It also assumes the sender can control burst length without violatin
  - **DTransKT: A Dual Transferable Knowledge Tracing Framework for Cross-Disciplinary Self-Adaptation** (WWW 2026 [Meta], `deep_essay`)
    - *Reported outcome:* The payoff is a more portable tutoring signal. Instead of needing a fully mature knowledge tracing model and abundant student data for every discipline, DTransKT aims to make existing models adapt under direct transfer settings. The abstract reports that it consistently enhances 
    - *Stated limits:* Several assumptions must hold. The meta-skill graph must capture learning structure that actually transfers across disciplines; if the matched nodes only look similar by accident, evidence will be moved to the wrong place. The textual content must contain enou
- **Academic Frontier Exemplars:**
  - **LaTune: Lightweight and Adaptive Configuration Tuning for LLM Inference on Edge Devices** (WWW 2026, `deep_essay`)
    - *Approach & qualification:* Find the most impactful settings, borrow what worked on similar devices before, and pick the best one dynamically based on what resources are available right now.
  - **Blind-QEM: A Privacy-Preserving Framework for Quantum Error Mitigation via Zero-Knowledge Proofs** (WWW 2026, `deep_essay`)
    - *Approach & qualification:* Use cryptographic proofs to let the service fix errors using only aggregate statistics without ever seeing the full circuit itself.
  - **Causality with Knowledge Graphs: Semantics and Inference** (WSDM 2026, `deep_essay`)
    - *Approach & qualification:* Extend causal reasoning frameworks to work directly with organized fact webs, respecting their structure, incompleteness, and semantic rules.

### Continuous Training, Freshness & Feedback Loops (`continuous-training-freshness-feedback`)

- **Definition:** Real-time model updates, online streaming training, feature freshness, and feedback-loop control.
- **Counts & Trajectory:** **13** records (9 academia, 2 industry track, 2 industrial lab, 0 engineering blog) · Share: **0.29% → 0.17%** (0.65x) · **Scaling / Productionizing** · **Industry-Led**
- **Fundamental Limit (`feedback_or_delay`):** Fast-moving platforms hit a feedback_or_delay limit: waiting 24 hours to retrain misses short-lived trends, yet continuous retraining on live logs tightly couples the model to its own serving decisions, which can neutralize diversity tweaks or amplify runaway loops.
- **Plain-Language Mechanism:** Minute-by-minute updates catch fresh trends before they fade. Because each update immediately learns from what the app just showed, that tight loop can quickly amplify hits and undo serving tweaks meant to keep variety alive. *Minute-level updates pay off when items go stale in hours, like short video or news. For slow-changing catalogs like books or appliances, daily updates avoid tight feedback loops for much less work.*
- **What Changed:** Large feeds run minute-level streaming/online training (e.g., ByteDance Monolith, YouTube Music continuous training) with explicit freshness and feedback-loop monitoring instead of daily or weekly batch retrains.
- **Simple Picture:** Steering a speedboat with instant rudder feedback lets you dodge sudden waves, but over-correcting every ripple makes the boat fishtail unless you damp the feedback.
- **Disproof Test:** Measure both immediate engagement and multi-week discovery/diversity under continuous retraining vs. periodic holdout snapshots (as in the YouTube Music industry study); if continuous retraining erodes discovery or neutralizes serving interventions within days, feedback-loop controls are missing.
- **Industrial Lab & Deployed Production Evidence:**
  - **Continuous Training Neutralizes Serving Diversity Interventions on YouTube Music** (RecSys 2026 [Google], `deployed_system`)
    - *Reported outcome:* YouTube Music reported that continuous retraining can neutralize serving interventions and that reducing popularity dominance does not automatically yield true discovery.
    - *Stated limits:* Single-platform music domain; exact retraining cadence and counterfactual controls determine effect magnitude.
  - **Adaptive Continual Learning with User-Incremental Forward Compatibility for Meta-Augmented Cold-Start Recommenders** (WSDM 2026 [Meta], `deep_essay`)
    - *Reported outcome:* The payoff is a cold-start recommender that is meant for dynamic streaming environments rather than a static training snapshot. It can assimilate novel preferences from new users arriving over continual periods while preserving common preference patterns extracted for cold-start 
    - *Stated limits:* Several assumptions have to hold. The few-shot interaction records must contain enough signal to reveal preference rather than accidental exposure, promotion effects, or noise from the recommender's previous choices. The selected prototypes must truly represen
  - **Beyond Existing Retrievals: Cross-Scenario Incremental Sample Learning Framework** (WSDM 2026 [Alibaba], `deep_essay`)
    - *Reported outcome:* The payoff is a retrieval system that treats additional cross-scenario data as a way to expand coverage, not just as more examples to memorize. The abstract reports that IncRec is validated through offline tests and online A/B tests, then deployed in Taobao homepage recommendatio
    - *Stated limits:* The claim depends on the current retrieval system having measurable redundancy. If existing models already cover mostly distinct candidate regions, the incremental target may be smaller. It also depends on correctly identifying which samples are not retrieved 
- **Academic Frontier Exemplars:**
  - **Full Retraining, Incremental Fine-tuning, and Hybrid Serving: Model Updating and Serving for Industrial Generative Recommender Systems** (SIGIR 2026, `deep_essay`)
    - *Approach & qualification:* Keep a stable older model trained on long history, lightly update it on recent data, then route newly-active users to the updated model at serving time.
  - **Incremental Multi-Behavior Recommendation** (SIGIR 2026, `deep_essay`)
    - *Approach & qualification:* Learn from many types of actions at once and update gradually, remembering behaviors from before while adapting to what people do now.
  - **E2PL: Effective and Efficient Prompt Learning for Incomplete Multi-view Multi-Label Class Incremental Learning** (WWW 2026, `deep_essay`)
    - *Approach & qualification:* Built a system that learns flexible patterns that work when views are missing and adapts to new classes without exploding in size, by compressing the learned patterns into atomic pieces.

## 3. Curated Deployed Industrial Systems

### Monolith: Real Time Recommendation System With Collisionless Embedding Table (ByteDance · RecSys 2022)
- **Problem:** Short-video feeds exhibit extreme non-stationarity where batch-trained models go stale within hours, while hashed embedding tables suffer from ID collisions.
- **Approach:** Uses Cuckoo-hash collisionless embedding tables with frequency filtering and minute-level online streaming parameter synchronization.
- **Author-Reported Production Outcome:** ByteDance reported significant online engagement gains from minute-level freshness over multi-hour batch sync.
- **Operational & Transfer Limits:** High operational complexity for fault-tolerant parameter snapshots and risk of rapid feedback-loop amplification.

### Continuous Training Neutralizes Serving Diversity Interventions on YouTube Music (Google · RecSys 2026)
- **Problem:** Serving-time diversity and freshness boosts often look effective in short A/B tests but decay over longer horizons.
- **Approach:** Evaluates serving-time popularity/freshness interventions under live continuous training while holding candidate generation fixed.
- **Author-Reported Production Outcome:** YouTube Music reported that continuous retraining can neutralize serving interventions and that reducing popularity dominance does not automatically yield true discovery.
- **Operational & Transfer Limits:** Single-platform music domain; exact retraining cadence and counterfactual controls determine effect magnitude.

### LinkedIn Feed & Job Search: Multi-Stakeholder Fairness, Graph Retrieval & LLM Reranking (LinkedIn · KDD 2025)
- **Problem:** Professional search and job matching must balance seeker relevance, recruiter response rates, and representative exposure across demographic groups.
- **Approach:** Applies post-processing fairness re-ranking and dual-encoder/LLM retrieval tuned for qualified applications rather than raw clicks.
- **Author-Reported Production Outcome:** LinkedIn reported improved qualified-applicant rates while maintaining fairness parity constraints in production.
- **Operational & Transfer Limits:** Trade-offs between short-term click metrics and long-term hiring outcomes require explicit executive guardrails.

### NVIDIA Merlin, HugeCTR & GPU-Accelerated Vector/Embedding Serving for RecSys (NVIDIA · EngineeringBlog 2024)
- **Problem:** Terabyte-scale embedding tables and sub-20ms ranking SLAs bottleneck CPU-bound inference clusters.
- **Approach:** Uses hierarchical GPU/host parameter servers, FP8/INT8 quantization, and fused CUDA kernels for embedding lookup and attention.
- **Author-Reported Production Outcome:** Demonstrated order-of-magnitude throughput-per-watt gains over CPU serving on DLRM and transformer recsys benchmarks.
- **Operational & Transfer Limits:** Requires hardware-specific engineering and careful memory-tier tuning to prevent tail-latency spikes.

### Snap Spotlight & Real-Time On-Device / Cloud Personalization Under Trust Constraints (Snap · UMAP 2025)
- **Problem:** Mobile social feeds must personalize rapidly while respecting user privacy expectations, trust signals, and device/network limits.
- **Approach:** Blends privacy-preserving user signals, on-device context, and fast server-side candidate ranking with explicit trust studies.
- **Author-Reported Production Outcome:** Informed production feed personalization and trust-calibration design on mobile social surfaces.
- **Operational & Transfer Limits:** User trust perceptions vary widely by transparency framing and cannot be inferred from engagement clicks alone.

## 4. Audited Full-Paper Reviews & Methodological Qualifications

### Popularity Bias Mitigation: A User-Centric Music Study (RecSys 2024)
- **Source:** `../recsys-kdd-research/papers/popularity-user-study-review.md` (SHA-256 `408893b235ef`) · **Limit:** `sample_support`
- **Plain Takeaway:** No. A small test of 40 people with no mainstream listeners cannot prove there is no harm. In fact, less-known songs still felt less satisfying in the same study, so absence of proof is not proof of safety. *A null difference only becomes reassuring when the study is large enough to catch real drops and actually includes every listener group affected.*
- **What Changed:** A 40-participant user study compared RankALS, Calibrated Popularity, and FA*IR across three randomly ordered playlist tasks, finding no statistically significant direct satisfaction difference (p=0.687–0.756) while linking lower familiarity to lower satisfaction.
- **Disproof / Qualification Test:** Replicate with a larger powered sample that explicitly includes mainstream listeners and tracks 14-day voluntary return plus artist discovery; if mainstream listeners drop satisfaction when familiarity falls, the null result was underpowered and sample-skewed.

### OD-LLM: Task-Adaptive Compression for On-Device LLM Recommendation (WSDM 2026)
- **Source:** `../recsys-kdd-research/papers/od-llm-review.md` (SHA-256 `45250375f7ce`) · **Limit:** `waiting_or_movement`
- **Plain Takeaway:** Trim away the parts of the model that matter least for recommendation so it takes far less memory and runs faster. That gives good quality-speed trade-offs on static test collections, though full live phone use is still not proven. *Task-focused trimming works when the model only needs one narrow job. Real phone use still faces battery, heat, and live catalog update limits not tested in static lab tests.*
- **What Changed:** OD-LLM applies task-adaptive low-rank compression to a recommendation-tuned LLaMA-7B model (LC-Rec with RQ-VAE codes) to shrink memory and runtime across three Amazon benchmarks.
- **Disproof / Qualification Test:** Measure real phone memory, thermal throttling, battery drain, and live catalog updates on actual mobile hardware; if latency or heat spikes fail on a real phone, server-simulated Amazon runtime gains do not prove live mobile readiness.

### ULTRA-HSTU: Bending the Scaling Law Curve in Large-Scale RecSys (KDD 2026 ADS)
- **Source:** `../recsys-kdd-research/papers/ultra-hstu-review.md` (SHA-256 `d21c42e773ad`) · **Limit:** `waiting_or_movement`
- **Plain Takeaway:** Merge each item and action onto one slot to cut list length in half. Scan nearby moments plus fixed highlights instead of comparing every pair so cost grows steadily. *Steady linear cost holds only while the local and global window sizes stay fixed. Also, faster quality slopes on offline logs must still be checked separately against live serving gains.*
- **What Changed:** ULTRA-HSTU halves sequence length by adding item and action vectors rather than interleaving them, replaces full quadratic attention with fixed-window semi-local attention `O((K1+K2)L)`, and allocates compute selectively across ranking stages.
- **Disproof / Qualification Test:** Scale window sizes `K1, K2` proportionally with history length `L` or compare offline scaling slope against live online engagement lift; if cost turns quadratic when windows grow or live gains lag offline slopes, linear scaling claims are bounded.

## 5. Zero-GPU Verification Lab (Deterministic Reproducible Proof)

- **Lab ID:** `lab08_trust_safety_scaling_production` (`labs/lab08_trust_safety_scaling_production.py`, `passed: True`)
- **Fundamental Limit Tested:** `feedback_or_delay`
- **Measured Metrics (Seed 42):** `{"day_1_niche_share_pct": 28.6, "day_7_niche_share_pct": 23.0, "day_28_niche_share_pct": 23.2}`
- **Verified Takeaway:** Continuous daily retraining pushed a +0.25 serving variety boost from 28.6% niche share on Day 1 down to 23.0% by Day 7 and 23.2% by Day 28.

## 6. Synthesis Boundaries & What Evidence Does Not Establish

- **Counterexample / Boundary:** Trillion-parameter scaling and minute-level streaming sync do not pay off on small or slow-changing catalogs; RecSys 2024's 40-listener music study (p=0.687–0.756, zero mainstream listeners) proves 'no detected difference' is not proof of 'no harm'.
- **What local evidence does not establish:** OD-LLM's offline Amazon compression benchmarks do not prove live mobile thermal/battery readiness; FAccT 2026 participatory ranking highlights adversarial manipulation risks in transparent controls.
- **Falsification / Disproof Test:** Measure multi-week discovery under live continuous retraining (21+ days), run gradient-inversion attacks on federated adapters, and benchmark p99.9 latency under viral cache misses; if day-2 diversity fades by day 14 or adapters leak text, static lab assurances failed.

---

# Why do live training loops, privacy limits, and hardware bottlenecks reshape every real system?

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** loop, undo, fast, trust, choke, safe

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** Why can a model that looks great in a lab lose user trust, stall on hardware, or undo its own fairness and variety rules once running live?

Live systems run inside tight loops and real limits. Minute-by-minute updates catch fresh hits yet can quietly undo serving variety tweaks, giant ID tables choke hardware until reshaped, and privacy or fairness rules set hard boundaries that click counts never measure.

## 5-Rung Why-Ladder (Fundamental Limit: `feedback_or_delay`)
1. **What changed:** Production stacks pair hardware-scalable sequence ranking (Meta HSTU, ULTRA-HSTU linear semi-local attention, NVIDIA Merlin GPU serving, OD-LLM compression), collisionless streaming tables (ByteDance Monolith), continuous-training audits (YouTube Music), multi-stakeholder fairness (LinkedIn, FAccT participatory ranking), and privacy/trust controls (Snap, federated unlearning, adversarial red-teaming).
2. **Why it helps:** Separating compute-bound layers from memory bottlenecks restores serving speed, auditing multi-week loops catches adaptation neutralization, and explicit privacy/fairness guardrails protect users and minority providers.
3. **Why that matters:** Real deployment hits intertwined feedback_or_delay, waiting_or_movement, and boundary_constraint limits: continuous retraining adapts around static serving tweaks, memory buses choke sparse tables, and legal/privacy/adversarial rules hold against worst-case attacks rather than average clicks.
4. **Simple picture:** Turning down a thermostat by hand while an automatic heater immediately cranks back up to its old setting leaves the room just as hot an hour later.
5. **What would disprove it:** Measure multi-week discovery under live continuous retraining (21+ days), run gradient-inversion attacks on federated adapters, and benchmark p99.9 latency under viral cache misses; if day-2 diversity fades by day 14 or adapters leak text, static lab assurances failed.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** A speedboat with instant rudder feedback that dodges sudden waves yet fishtails unless you damp the tight steering loop.
- **Where the analogy breaks:** A boat fishtailing is obvious in one second, whereas continuous-training drift, privacy gradient leakage, or tail-slice compression collapse happen quietly while aggregate click averages still look healthy.
- **Boundary / counterexample:** Trillion-parameter scaling and minute-level streaming sync do not pay off on small or slow-changing catalogs; RecSys 2024's 40-listener music study (p=0.687–0.756, zero mainstream listeners) proves 'no detected difference' is not proof of 'no harm'.
- **Transfer puzzle:** A short-video platform switches from daily to 5-minute streaming updates; day-1 watch time rises 3%, yet by day 14 new-creator discovery drops 18% even though a serving-time diversity boost stays on. *Why did discovery drop with the diversity boost still active, and what measurement fix catches this?*
  - *Strong answer:* 5-minute continuous updates tighten the model-serving feedback loop (feedback_or_delay), letting weights adapt around and neutralize the static serving boost; measure sustained 14–28 day discovery and popularity separately under live retraining.
  - *Common misconception:* Assumes faster continuous retraining is strictly better for both engagement and long-term discovery.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **Continuous-Training Neutralization** (daily updates undoing serving-time variety rules), **Semi-Local Attention (ULTRA-HSTU)** (scanning nearby events plus fixed highlights for linear cost), **Multi-Stakeholder Fairness & Situated Trust** (protecting providers, privacy, and user comfort beyond clicks)
- **Source:** `research/deep-surveys/trust-safety-scaling-production.md` (SHA-256: `cb6d830b180b05f8…`)
- **What proof does not establish:** OD-LLM's offline Amazon compression benchmarks do not prove live mobile thermal/battery readiness; FAccT 2026 participatory ranking highlights adversarial manipulation risks in transparent controls.
