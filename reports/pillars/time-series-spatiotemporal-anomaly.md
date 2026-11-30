# Time Series, Spatio-Temporal & Anomaly/Fraud

> Modeling temporal dynamics, geographic mobility, streaming drift, and rare adversarial anomalies.

- **Total records:** 565 · **Maturity:** Mature · **Lead signal:** Academia-Led · **Industry share:** 8.8% · **Velocity (2025–26 vs 2022–23):** 0.85x
- **Top venues:** KDD (211), WWW (106), CIKM (88), ICDM (39), CHI (35)
- **Top industrial labs:** Alibaba (9), Google (4), Meta (4), ByteDance (4), NVIDIA (3), Meituan (3)

## Subtheme Overview

| Subtheme | Records | 2022–23 Share | 2025–26 Share | Velocity | Industry % | Maturity | Lead |
|---|---:|---:|---:|---:|---:|---|---|
| Time-Series Foundation Models & Forecasting | 282 | 4.67% | 3.57% | 0.77x | 6.0% | Plateauing | Academia-Led |
| Spatio-Temporal & Mobility Mining | 109 | 1.02% | 1.43% | 1.38x | 11.9% | Mature | Academia-Led |
| Fraud, Abuse & Anomaly Detection | 68 | 1.75% | 0.78% | 0.46x | 7.4% | Plateauing | Academia-Led |
| Streaming & Concept Drift | 54 | 0.58% | 0.72% | 1.22x | 18.5% | Scaling / Productionizing | Co-Evolving |
| Industrial & AIOps Log/Trace Mining | 52 | 0.44% | 0.69% | 1.51x | 9.6% | Mature | Academia-Led |

## Time-Series Foundation Models & Forecasting

Multivariate forecasting, temporal representation learning, and pre-trained time-series models.

- **Counts:** 282 total (265 academia, 5 industry track, 11 industrial lab, 1 engineering blog)
- **Trajectory:** 4.67% (2022–23) → 3.57% (2025–26) · **Plateauing** · **Academia-Led**

### Industrial Lab & Deployed Production Evidence
- **Macro-Micro Collaborative Learning for Logical Data Center Microservice Indicators Forecasting** (WWW 2026 [Alibaba], `deep_essay`)
  - *Outcome:* The payoff is more useful forecasting for cloud operations. The abstract grounds the benefit in resource allocation, availability, and reliability: if future microservice indicators can be predicted more accurately, the system can prepare c
  - *Limits:* Several assumptions must hold. The Macro Graph must describe real service relationships; if shared-function, backup, or cooperation links are wrong or stale, message passing can spread error. The Micro Matrix must captur
- **Spatial-Temporal Inference of Indoor RSSI and CQI for 3D Coverage Mapping using Dynamic Graph Attention Networks** (WWW 2026 [Meta], `deep_essay`)
  - *Outcome:* The payoff is an indoor 5G coverage reconstruction method that can use sparse exterior UAV sensing to estimate a three-dimensional internal signal map. The abstract reports experimental validation on a multi-level 5G dataset and says the ar
  - *Limits:* The claims depend on the multi-level 5G dataset representing the kinds of high-rise environments where the method would be used. If a new building has different materials, layouts, antenna placements, or exterior sensing
- **Aura: Universal Multi-dimensional Exogenous Integration for Aviation Time Series** (KDD 2026, `abstract`)
- **TS-Memory: Plug-and-Play Memory for Time Series Foundation Models** (KDD 2026 [Tencent], `abstract`)

### Academic Frontier Exemplars
- **QuiZSF: A Retrieval-Augmented Framework for Zero-Shot Time Series Forecasting** (WWW 2026, `full_paper_review`)
  - *Approach:* Full review in papers/quizsf-review.md. Separates source-trained multi-source and single-source zero-shot protocols; identifies transfer/horizon counterexamples and no-RAG LLMTime/TimeLLM inconsistency. Target-informed t
- **Stationarity-Aware Retrieval-Augmented Time Series Forecasting** (KDD 2026, `full_paper_review`)
  - *Approach:* The contribution is a testable conditional retrieval policy, not a general rule that diversity or retrieval always improves forecasting. Dataset-global stationarity, dense storage, and similarity aggregated across channe
- **GFMixer: Decoupled Temporal Gradient and Fourier-Aware Attention for Time Series Forecasting** (WWW 2026, `deep_essay`)
  - *Approach:* Split the job: one path focuses on small signals using adaptive methods, another preserves strong repeating patterns, then merge both results.
- **Automated Model Selection for Multivariate Time Series Forecasting** (WWW 2026, `deep_essay`)
  - *Approach:* Extract patterns from the time series and match it against 41 known datasets to quickly recommend which algorithm will work best for this specific problem.

## Spatio-Temporal & Mobility Mining

Trajectory modeling, urban computing, traffic prediction, and geospatial data mining.

- **Counts:** 109 total (96 academia, 10 industry track, 3 industrial lab, 0 engineering blog)
- **Trajectory:** 1.02% (2022–23) → 1.43% (2025–26) · **Mature** · **Academia-Led**

### Industrial Lab & Deployed Production Evidence
- **MixTTE: Multi-Level Mixture-of-Experts for Scalable and Adaptive Travel Time Estimation** (KDD 2026, `deep_essay`)
  - *Outcome:* The payoff is significantly reduced travel time prediction errors across urban networks, improving user experience and platform efficiency. For Didi (where MixTTE is deployed), better TTE means more accurate ride quotes, reduced no-shows fr
  - *Limits:* The method assumes that expert specialization by road type captures the main sources of heterogeneity. If traffic dynamics are determined by other factors (weather, special events, construction), the expert design may no
- **Towards Rare Social Event Prediction via Mediator Learning** (WWW 2026 [Microsoft], `deep_essay`)
  - *Outcome:* The payoff is a rare-event predictor that looks for structured warning evidence instead of only fighting class imbalance. According to the abstract, existing static rebalancing methods are limited because they ignore cross-stream precursors
  - *Limits:* The claim depends on the event streams containing real precursor structure. If rare social events occur because of outside shocks not visible in the web-based streams, the router may find weak or misleading mediators. It
- **Language Disparities in Moderation Workforce Allocation by Social Media Platforms** (FAccT 2026 [Google, Meta], `abstract`)
- **MoR: An Adaptive Retrieval Allocation Balancing Long-Term Interest and Short-Term Evidence** (RecSys 2026, `abstract`)

### Academic Frontier Exemplars
- **TRACE: Trajectory Recovery with State Propagation Diffusion for Urban Mobility** (WWW 2026, `deep_essay`)
  - *Approach:* Use a generative model that remembers earlier steps while filling in gaps, so it can reconstruct full, smooth paths from scattered GPS pings without losing realism.
- **LLM-Enhanced Web-Centric Spatio-Temporal Intelligence: Methods, Applications, and Frontier Research** (WWW 2026, `deep_essay`)
  - *Approach:* Survey how modern AI systems can read and explain location data at three levels: individual places, individual people's paths, and whole-city traffic patterns.
- **Incident-Guided Spatiotemporal Traffic Forecasting** (KDD 2026, `deep_essay`)
  - *Approach:* Incident-Guided Spatiotemporal GNN with modules for heterogeneous incident impact and decay dynamics.
- **Accurate Trajectory Recovery in Underserved Areas via Location Inference from Web Crowdsourced Data** (WWW 2026, `deep_essay`)
  - *Approach:* Use web data that volunteers share to fill gaps in location history, starting with rough patterns from far away, then zooming into local details.

## Fraud, Abuse & Anomaly Detection

Financial fraud, bot/spam/fake-review detection, and out-of-distribution anomaly mining.

- **Counts:** 68 total (63 academia, 1 industry track, 4 industrial lab, 0 engineering blog)
- **Trajectory:** 1.75% (2022–23) → 0.78% (2025–26) · **Plateauing** · **Academia-Led**

### Industrial Lab & Deployed Production Evidence
- **Real or Rogue? Detecting Malicious Miniapps with Deceptive Reporting Interface** (WWW 2026 [Tencent], `deep_essay`)
  - *Outcome:* The payoff is a concrete security warning and a reusable evidence base for mobile super app platforms. The abstract reports 3,587 malware cases with detailed information, found among 135,274 official-alike reporting interfaces across more t
  - *Limits:* The abstract supports the existence and scale of the threat, but it does not describe every detection rule, labeling procedure, or error rate. The claims depend on the collected miniapps being representative of the super
- **Unveiling the Underground Phishing Ecosystem: A 12-Year Longitudinal Study of Deep and Dark Web Forums** (WWW 2026 [Netflix], `deep_essay`)
  - *Outcome:* The payoff is earlier and broader visibility into phishing than post-attack datasets can provide. The paper offers a macro-level view of the attacker side of the ecosystem: 70,055 phishing-related posts, extracted components, target service
  - *Limits:* The claims depend on the forums being a useful window into the phishing market. If important activity moved to private chats, closed groups, or platforms outside the 13 forums, the picture may miss parts of the ecosystem
- **Rethinking Weak Supervision in Anomaly Detection: A Comprehensive Benchmark** (KDD 2026 [Alibaba], `abstract`)
- **Data-Centric Dual-Layer Adversarial Learning for Fraud Detection under Label Delay and Concept Drift** (KDD 2026, `title`)

### Academic Frontier Exemplars
- **Netting Phish in the IPFS Ocean: Real-Time Monitoring and Characterization of Decentralized Phishing Campaigns** (WWW 2026, `deep_essay`)
  - *Approach:* Monitor the decentralized network across multiple sources of data to find and map phishing campaigns, then identify which public gateways amplify attacks.
- **Revisiting Graph-Level Anomaly Detection: From Partially to Fully Unsupervised Learning** (WWW 2026, `deep_essay`)
  - *Approach:* Model uncertainty as a distribution over predictions so anomalies have less influence during training, and iteratively separate normal from abnormal without expert filtering.
- **Collusion-Aware Set-level Learning Framework for Detecting Spamming Activities** (WWW 2026, `deep_essay`)
  - *Approach:* They treat spam as a group problem, not individual behavior, and use a single learning process to catch the coordinated patterns.
- **F2-Gen: An Open-Source Web Platform for Scenario-Driven Financial Fraud Data Simulation** (SIGIR 2026, `deep_essay`)
  - *Approach:* Create an open web tool that generates realistic synthetic fraud scenarios and fake transaction data so researchers can safely practice building fraud detection systems.

## Streaming & Concept Drift

Online learning, streaming sketches, distribution shift, and non-stationary environments.

- **Counts:** 54 total (44 academia, 6 industry track, 4 industrial lab, 0 engineering blog)
- **Trajectory:** 0.58% (2022–23) → 0.72% (2025–26) · **Scaling / Productionizing** · **Co-Evolving**

### Industrial Lab & Deployed Production Evidence
- **Live or Lie: Action-Aware Capsule Multiple Instance Learning for Risk Assessment in Live Streaming Platforms** (KDD 2026 [ByteDance], `deep_essay`)
  - *Outcome:* The concrete payoff is a deployed risk detection system that identifies high-risk live streams and routes alerts to moderators. On real Douyin data, AC-MIL detects more actual attacks with fewer false alarms compared to baselines. For the p
  - *Limits:* The method assumes room-level labels are accurate; if the labeling process is noisy (risky rooms mislabeled as safe, safe rooms mislabeled as risky), the learned model inherits and propagates that noise. The paper is eva
- **Multi-Objective Ranking for Live-Streaming: Balancing Fresh and Delayed Signals with Segment-Aware Targeting** (RecSys 2026, `abstract`)
- **TubiFM: Unified Item, Carousel, and Search Ranking for Streaming Discovery** (RecSys 2026, `abstract`)
- **Kwai Summary Attention V2 Technical Report** (arXiv 2026 [Kuaishou], `abstract`)

### Academic Frontier Exemplars
- **Anomaly Detection of Interaction Behaviors in Streaming Graphs** (WWW 2026, `deep_essay`)
  - *Approach:* Track how surprising each new interaction is compared to normal behavior using a memory-efficient sketch, giving clear alerts with reasons why something looks wrong.
- **JitterSketch: Finding Jittery Flows in Network Streams** (WWW 2026, `deep_essay`)
  - *Approach:* Use a compact algorithm that flags jittery internet flows by filtering out stable ones first, so we catch only the problematic traffic fast.
- **CREAM: Continual Retrieval on Dynamic Streaming Corpora with Adaptive Soft Memory** (KDD 2026, `deep_essay`)
  - *Approach:* Self-supervised continual learning framework with dynamic soft memory and clustering.
- **HomeRun: Performing Curveball Trades quasi in Streaming for Fast Null Modeling of Graphs, Hypergraphs, and Binary Matrices** (WWW 2026, `deep_essay`)
  - *Approach:* Scan the data just once by treating the random shuffling as a sampling problem and using statistical bounds to avoid calculating exact counts upfront.

## Industrial & AIOps Log/Trace Mining

Root-cause analysis, distributed trace mining, cloud QoS, and telemetry monitoring.

- **Counts:** 52 total (47 academia, 1 industry track, 2 industrial lab, 2 engineering blog)
- **Trajectory:** 0.44% (2022–23) → 0.69% (2025–26) · **Mature** · **Academia-Led**

### Industrial Lab & Deployed Production Evidence
- **A Taxonomy and Catalog of SERP Elements Across Web Search Engines** (SIGIR 2026 [Baidu, Google, Microsoft], `deep_essay`)
  - *Outcome:* The payoff is that future research on search interfaces can reference a shared vocabulary. A paper on knowledge panels now refers to a standardized definition that other researchers recognize. Studies can compare how users interact with kno
  - *Limits:* The taxonomy is based on six major search engines but may not cover all engines or search-adjacent interfaces (e.g., internal company search, social media search). The definition of element is somewhat subjective: when d
- **Agent Substrate: Advancing Kubernetes for Agents at Scale** (EngineeringBlog 2026 [NVIDIA], `abstract`)
  - *Limits:* Engineering blog post; metrics and architectures are company-reported without independent replication.
- **Manage Kubernetes Clusters for GPU Infrastructure with NVIDIA Kubernetes Engine** (EngineeringBlog 2026 [NVIDIA], `abstract`)
  - *Limits:* Engineering blog post; metrics and architectures are company-reported without independent replication.
- **From Vulnerable Data Subjects to Vulnerabilizing Data Practices: Navigating the Protection Paradox in AI-Based Analyses of Platformized Lives** (FAccT 2026 [Google], `abstract`)

### Academic Frontier Exemplars
- **BeeQoS: A Cloud-Native QoS System for Adaptive and Scalable Multi-Priority Bandwidth Guarantees** (WWW 2026, `deep_essay`)
  - *Approach:* Build a system that watches which tasks need bandwidth most right now and splits it intelligently between high-priority and regular traffic.
- **Fine-Grained Traceability for Transparent ML Pipelines** (WWW 2026, `deep_essay`)
  - *Approach:* Create a detailed record of every piece of data's journey through the system, locked with cryptography so it can't be forged, without slowing down the AI.
- **Glasses: Enabling Fast Environment-aware Few-Shot Learning via Device-Cloud Collaboration** (WWW 2026, `deep_essay`)
  - *Approach:* Use one photo of the new place plus cloud computing power to tweak the phone's camera AI in seconds, so it adapts to that specific room without moving lots of data around.
- **SemaReg: Semantic Service Registry for Resilient IoTWorkflow Orchestration in Edge Computing Environments** (WWW 2026, `deep_essay`)
  - *Approach:* Built a resilient registry system where each device acts as an intelligent agent that learns which services are similar, shares that knowledge locally, and recovers gracefully when connections drop.
