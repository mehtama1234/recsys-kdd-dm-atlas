# recsys-kdd-dm-atlas — Why do yesterday's patterns fail when traffic, weather, or fraudsters shift?

# Deep First-Principles Survey: Why do yesterday's patterns fail when traffic, weather, or fraudsters shift?

> **Wave:** 2 · **Topic Slug:** `time-series-mobility-fraud` · **Domain:** `recsys-kdd-dm-atlas` · **Fundamental Limit:** `feedback_or_delay` · **Verified Corpus Records:** 565
> **Pinned Local Sources:** `reports/pillars/time-series-spatiotemporal-anomaly.md`, `data/dossiers.json`, `data/trends.json`, `data/industrial_production_registry.json`, `data/exports/lab-verification-results.json`, `packets/**/*.json`

## 1. Executive Framing & 2022–2026 Landscape

**Everyday puzzle:** How can forecasting, mobility, fraud, and cloud-monitoring systems stay accurate when the world shifts faster than confirmed labels arrive?

Frozen patterns go stale when habits, routes, or scammers shift while true outcomes arrive days or weeks late. Adapting historical lookup to how steady a series is, tracing real links across accounts or services, and watching live streams for shifts keeps decisions aligned with today.

| Subtheme | Records | 2022–23 Share | 2025–26 Share | Velocity | Industry % | Maturity | Lead |
| --- | ---: | ---: | ---: | ---: | ---: | --- | --- |
| Time-Series Foundation Models & Forecasting | 282 | 4.67% | 3.57% | 0.77x | 6.0% | Plateauing | Academia-Led |
| Spatio-Temporal & Mobility Mining | 109 | 1.02% | 1.43% | 1.38x | 11.9% | Mature | Academia-Led |
| Fraud, Abuse & Anomaly Detection | 68 | 1.75% | 0.78% | 0.46x | 7.4% | Plateauing | Academia-Led |
| Streaming & Concept Drift | 54 | 0.58% | 0.72% | 1.22x | 18.5% | Scaling / Productionizing | Co-Evolving |
| Industrial & AIOps Log/Trace Mining | 52 | 0.44% | 0.69% | 1.51x | 9.6% | Mature | Academia-Led |

## 2. Subtheme-by-Subtheme Deep Dive (Academia vs. Industrial Labs vs. Production)

### Time-Series Foundation Models & Forecasting (`time-series-foundation-forecasting`)

- **Definition:** Multivariate forecasting, temporal representation learning, and pre-trained time-series models.
- **Counts & Trajectory:** **282** records (265 academia, 5 industry track, 11 industrial lab, 1 engineering blog) · Share: **4.67% → 3.57%** (0.77x) · **Plateauing** · **Academia-Led**
- **Fundamental Limit (`feedback_or_delay`):** Forecasting hits a feedback_or_delay limit: future outcomes are only observed after time passes, and short series cannot reveal annual cycles or rare regime shifts on their own.
- **Plain-Language Mechanism:** Two weeks of numbers cannot show yearly seasons or holiday jumps on their own. Borrowing shared wave shapes learned from thousands of older series fills in the missing pattern right away. *Borrowing shapes works when the new series follows similar calendar cycles. If a sudden shock or policy change breaks past cycles, no past shape can predict it alone.*
- **What Changed:** Forecasting shifts from per-series ARIMA/ETS fitting to patched transformers and zero-shot time-series foundation models trained across thousands of diverse series with explicit seasonal and exogenous signals.
- **Simple Picture:** A new ice-cream shop with only three weeks of receipts borrows seasonal summer-and-winter curves from hundreds of older shops instead of guessing that July sales will last into January.
- **Disproof Test:** Compare a time-series foundation model against a simple seasonal-naive or linear baseline (DLinear) on rolling-origin out-of-sample windows; if simple seasonal persistence matches it on stable series, heavy foundation inference is unnecessary.
- **Industrial Lab & Deployed Production Evidence:**
  - **Macro-Micro Collaborative Learning for Logical Data Center Microservice Indicators Forecasting** (WWW 2026 [Alibaba], `deep_essay`)
    - *Reported outcome:* The payoff is more useful forecasting for cloud operations. The abstract grounds the benefit in resource allocation, availability, and reliability: if future microservice indicators can be predicted more accurately, the system can prepare capacity before pressure turns into user-
    - *Stated limits:* Several assumptions must hold. The Macro Graph must describe real service relationships; if shared-function, backup, or cooperation links are wrong or stale, message passing can spread error. The Micro Matrix must capture useful indicator direction; if workloa
  - **Spatial-Temporal Inference of Indoor RSSI and CQI for 3D Coverage Mapping using Dynamic Graph Attention Networks** (WWW 2026 [Meta], `deep_essay`)
    - *Reported outcome:* The payoff is an indoor 5G coverage reconstruction method that can use sparse exterior UAV sensing to estimate a three-dimensional internal signal map. The abstract reports experimental validation on a multi-level 5G dataset and says the architecture outperforms existing location
    - *Stated limits:* The claims depend on the multi-level 5G dataset representing the kinds of high-rise environments where the method would be used. If a new building has different materials, layouts, antenna placements, or exterior sensing paths, the learned feature-affinity top
  - **Aura: Universal Multi-dimensional Exogenous Integration for Aviation Time Series** (KDD 2026, `abstract`)
- **Academic Frontier Exemplars:**
  - **QuiZSF: A Retrieval-Augmented Framework for Zero-Shot Time Series Forecasting** (WWW 2026, `full_paper_review`)
    - *Approach & qualification:* Full review in papers/quizsf-review.md. Separates source-trained multi-source and single-source zero-shot protocols; identifies transfer/horizon counterexamples and no-RAG LLMTime/TimeLLM inconsistency. Target-informed tuning, source lineage, numeric regulariz
  - **Stationarity-Aware Retrieval-Augmented Time Series Forecasting** (KDD 2026, `full_paper_review`)
    - *Approach & qualification:* The contribution is a testable conditional retrieval policy, not a general rule that diversity or retrieval always improves forecasting. Dataset-global stationarity, dense storage, and similarity aggregated across channels limit transfer to localized drift. A 
  - **GFMixer: Decoupled Temporal Gradient and Fourier-Aware Attention for Time Series Forecasting** (WWW 2026, `deep_essay`)
    - *Approach & qualification:* Split the job: one path focuses on small signals using adaptive methods, another preserves strong repeating patterns, then merge both results.

### Spatio-Temporal & Mobility Mining (`spatiotemporal-mobility-mining`)

- **Definition:** Trajectory modeling, urban computing, traffic prediction, and geospatial data mining.
- **Counts & Trajectory:** **109** records (96 academia, 10 industry track, 3 industrial lab, 0 engineering blog) · Share: **1.02% → 1.43%** (1.38x) · **Mature** · **Academia-Led**
- **Fundamental Limit (`information`):** Geospatial data hits an information limit: GPS traces drop out in tunnels, rural areas, or disasters, and straight-line distance ignores actual road networks, bridges, and rush-hour bottlenecks.
- **Plain-Language Mechanism:** Raw map dots ignore real roads, bridges, and rush-hour jams. Reading the road layout and time of day together lets the system fill gaps along real paths instead of guessing straight lines. *This relies on maps and normal traffic patterns staying valid. During a flood or road closure that breaks the normal map, past patterns can route people into blocked streets.*
- **What Changed:** Mobility and urban models jointly encode road/region topology, multi-scale spatial hierarchies, and time-of-day dynamics (including volunteer/web signals when GPS is sparse) instead of treating coordinates as isolated points.
- **Simple Picture:** If a delivery van's GPS blinks out for five minutes, knowing the one-way street map and rush-hour pattern lets you trace its exact route instead of drawing a straight line through buildings.
- **Disproof Test:** Test trajectory recovery on real unseen emergency or cross-region deployments with independent sensor ground truth (not just simulated masking on clean urban datasets); if recovered paths violate physical road constraints or fail across travel modes, the model overfit urban regularity.
- **Industrial Lab & Deployed Production Evidence:**
  - **MixTTE: Multi-Level Mixture-of-Experts for Scalable and Adaptive Travel Time Estimation** (KDD 2026, `deep_essay`)
    - *Reported outcome:* The payoff is significantly reduced travel time prediction errors across urban networks, improving user experience and platform efficiency. For Didi (where MixTTE is deployed), better TTE means more accurate ride quotes, reduced no-shows from pessimistic estimates, and better dri
    - *Stated limits:* The method assumes that expert specialization by road type captures the main sources of heterogeneity. If traffic dynamics are determined by other factors (weather, special events, construction), the expert design may not help. Incremental learning can suffer 
  - **Towards Rare Social Event Prediction via Mediator Learning** (WWW 2026 [Microsoft], `deep_essay`)
    - *Reported outcome:* The payoff is a rare-event predictor that looks for structured warning evidence instead of only fighting class imbalance. According to the abstract, existing static rebalancing methods are limited because they ignore cross-stream precursors and within-stream temporal shifts. This
    - *Stated limits:* The claim depends on the event streams containing real precursor structure. If rare social events occur because of outside shocks not visible in the web-based streams, the router may find weak or misleading mediators. It also depends on the selected mediators 
  - **Language Disparities in Moderation Workforce Allocation by Social Media Platforms** (FAccT 2026 [Google, Meta], `abstract`)
- **Academic Frontier Exemplars:**
  - **TRACE: Trajectory Recovery with State Propagation Diffusion for Urban Mobility** (WWW 2026, `deep_essay`)
    - *Approach & qualification:* Use a generative model that remembers earlier steps while filling in gaps, so it can reconstruct full, smooth paths from scattered GPS pings without losing realism.
  - **LLM-Enhanced Web-Centric Spatio-Temporal Intelligence: Methods, Applications, and Frontier Research** (WWW 2026, `deep_essay`)
    - *Approach & qualification:* Survey how modern AI systems can read and explain location data at three levels: individual places, individual people's paths, and whole-city traffic patterns.
  - **Incident-Guided Spatiotemporal Traffic Forecasting** (KDD 2026, `deep_essay`)
    - *Approach & qualification:* Incident-Guided Spatiotemporal GNN with modules for heterogeneous incident impact and decay dynamics.

### Fraud, Abuse & Anomaly Detection (`fraud-abuse-anomaly-detection`)

- **Definition:** Financial fraud, bot/spam/fake-review detection, and out-of-distribution anomaly mining.
- **Counts & Trajectory:** **68** records (63 academia, 1 industry track, 4 industrial lab, 0 engineering blog) · Share: **1.75% → 0.78%** (0.46x) · **Plateauing** · **Academia-Led**
- **Fundamental Limit (`sample_support`):** Abuse detection hits a sample_support limit: true fraud is rare (<1%), confirmed chargebacks arrive weeks late, and adversaries actively mutate tactics so yesterday's exact signature stops matching.
- **Plain-Language Mechanism:** Waiting for thousands of labeled copies of each new scam is too slow. Looking for unusual links — like many fresh accounts sharing one phone or payout path — flags new rings early. *Flagging odd clusters works only if false alarms stay low. If strict flags block normal families or travelers, users leave even if fraud drops.*
- **What Changed:** Fraud and abuse detectors combine graph/relational context, multi-instance or weakly supervised anomaly scoring, and cross-domain transfer instead of waiting for thousands of labeled examples of every new scam.
- **Simple Picture:** A bank teller might not recognize a brand-new scam script, but seeing 40 brand-new accounts all sending money to the exact same phone number in ten minutes immediately flags a ring.
- **Disproof Test:** Evaluate on chronologically later fraud waves (strict out-of-time split) measuring false-positive friction on legitimate users alongside recall; if precision collapses when attackers change one feature, the detector memorized static surface artifacts.
- **Industrial Lab & Deployed Production Evidence:**
  - **Real or Rogue? Detecting Malicious Miniapps with Deceptive Reporting Interface** (WWW 2026 [Tencent], `deep_essay`)
    - *Reported outcome:* The payoff is a concrete security warning and a reusable evidence base for mobile super app platforms. The abstract reports 3,587 malware cases with detailed information, found among 135,274 official-alike reporting interfaces across more than four million miniapps. That scale ch
    - *Stated limits:* The abstract supports the existence and scale of the threat, but it does not describe every detection rule, labeling procedure, or error rate. The claims depend on the collected miniapps being representative of the super app ecosystem studied and on the resear
  - **Unveiling the Underground Phishing Ecosystem: A 12-Year Longitudinal Study of Deep and Dark Web Forums** (WWW 2026 [Netflix], `deep_essay`)
    - *Reported outcome:* The payoff is earlier and broader visibility into phishing than post-attack datasets can provide. The paper offers a macro-level view of the attacker side of the ecosystem: 70,055 phishing-related posts, extracted components, target services, component authors, post-type changes,
    - *Stated limits:* The claims depend on the forums being a useful window into the phishing market. If important activity moved to private chats, closed groups, or platforms outside the 13 forums, the picture may miss parts of the ecosystem. The language-model extraction also has
  - **Rethinking Weak Supervision in Anomaly Detection: A Comprehensive Benchmark** (KDD 2026 [Alibaba], `abstract`)
- **Academic Frontier Exemplars:**
  - **Netting Phish in the IPFS Ocean: Real-Time Monitoring and Characterization of Decentralized Phishing Campaigns** (WWW 2026, `deep_essay`)
    - *Approach & qualification:* Monitor the decentralized network across multiple sources of data to find and map phishing campaigns, then identify which public gateways amplify attacks.
  - **Revisiting Graph-Level Anomaly Detection: From Partially to Fully Unsupervised Learning** (WWW 2026, `deep_essay`)
    - *Approach & qualification:* Model uncertainty as a distribution over predictions so anomalies have less influence during training, and iteratively separate normal from abnormal without expert filtering.
  - **Collusion-Aware Set-level Learning Framework for Detecting Spamming Activities** (WWW 2026, `deep_essay`)
    - *Approach & qualification:* They treat spam as a group problem, not individual behavior, and use a single learning process to catch the coordinated patterns.

### Streaming & Concept Drift (`streaming-drift-detection`)

- **Definition:** Online learning, streaming sketches, distribution shift, and non-stationary environments.
- **Counts & Trajectory:** **54** records (44 academia, 6 industry track, 4 industrial lab, 0 engineering blog) · Share: **0.58% → 0.72%** (1.22x) · **Scaling / Productionizing** · **Co-Evolving**
- **Fundamental Limit (`feedback_or_delay`):** Live streams hit a feedback_or_delay limit: the world changes continuously while ground-truth labels arrive late, so static batch models steadily drift out of alignment with current reality.
- **Plain-Language Mechanism:** Live habits and events keep shifting while a frozen model stays stuck in the past. Watching the stream for real shifts and updating bit by bit keeps predictions lined up with today. *Fast updates help when true habits shift. If updates react to brief random noise, the model wobbles and performs worse than steady periodic updates.*
- **What Changed:** Streaming learners maintain compact sketches, sliding-window drift detectors, and incremental updates rather than training once on a static batch and re-running monthly.
- **Simple Picture:** A sailor checking wind direction every minute adjusts the sail right away instead of locking the rudder based on yesterday morning's forecast.
- **Disproof Test:** Inject sudden and gradual distribution shifts into a live stream and compare drift-triggered adaptation against periodic fixed retraining; if noisy drift alarms cause constant thrashing that hurts stability, the detector threshold is miscalibrated.
- **Industrial Lab & Deployed Production Evidence:**
  - **Live or Lie: Action-Aware Capsule Multiple Instance Learning for Risk Assessment in Live Streaming Platforms** (KDD 2026 [ByteDance], `deep_essay`)
    - *Reported outcome:* The concrete payoff is a deployed risk detection system that identifies high-risk live streams and routes alerts to moderators. On real Douyin data, AC-MIL detects more actual attacks with fewer false alarms compared to baselines. For the platform, this means malicious actors are
    - *Stated limits:* The method assumes room-level labels are accurate; if the labeling process is noisy (risky rooms mislabeled as safe, safe rooms mislabeled as risky), the learned model inherits and propagates that noise. The paper is evaluated on Douyin data but doesn't clarif
  - **Multi-Objective Ranking for Live-Streaming: Balancing Fresh and Delayed Signals with Segment-Aware Targeting** (RecSys 2026, `abstract`)
  - **TubiFM: Unified Item, Carousel, and Search Ranking for Streaming Discovery** (RecSys 2026, `abstract`)
- **Academic Frontier Exemplars:**
  - **Anomaly Detection of Interaction Behaviors in Streaming Graphs** (WWW 2026, `deep_essay`)
    - *Approach & qualification:* Track how surprising each new interaction is compared to normal behavior using a memory-efficient sketch, giving clear alerts with reasons why something looks wrong.
  - **JitterSketch: Finding Jittery Flows in Network Streams** (WWW 2026, `deep_essay`)
    - *Approach & qualification:* Use a compact algorithm that flags jittery internet flows by filtering out stable ones first, so we catch only the problematic traffic fast.
  - **CREAM: Continual Retrieval on Dynamic Streaming Corpora with Adaptive Soft Memory** (KDD 2026, `deep_essay`)
    - *Approach & qualification:* Self-supervised continual learning framework with dynamic soft memory and clustering.

### Industrial & AIOps Log/Trace Mining (`industrial-aiops-log-trace`)

- **Definition:** Root-cause analysis, distributed trace mining, cloud QoS, and telemetry monitoring.
- **Counts & Trajectory:** **52** records (47 academia, 1 industry track, 2 industrial lab, 2 engineering blog) · Share: **0.44% → 0.69%** (1.51x) · **Mature** · **Academia-Led**
- **Fundamental Limit (`information`):** Modern cloud systems hit an information limit: one failing database triggers thousands of noisy downstream timeouts across microservices, hiding the true root cause inside raw log volume.
- **Plain-Language Mechanism:** One broken part causes a chain of alarms across every service that calls it. Following the call trace back through the noise points straight to the first failing piece instead of chasing symptoms. *Tracing works only when services actually log linked trace markers. If key services drop trace notes or change formats without notice, the trail breaks.*
- **What Changed:** AIOps pipelines parse unstructured system logs, distributed microservice traces, and metrics jointly (often with LLM-assisted root-cause localization) instead of relying on brittle hand-written regex alerts.
- **Simple Picture:** When one circuit breaker trips in a house, ten appliances turn off at once; tracing the wiring diagram leads you straight to the breaker box instead of repairing ten working lamps.
- **Disproof Test:** Inject novel fault types (unseen latency spikes, partial packet loss) into a microservice testbed and measure time-to-root-cause against simple service-dependency rule alerts; if the model only spots previously seen log templates, it has memorized past outages rather than causal traces.
- **Industrial Lab & Deployed Production Evidence:**
  - **A Taxonomy and Catalog of SERP Elements Across Web Search Engines** (SIGIR 2026 [Baidu, Google, Microsoft], `deep_essay`)
    - *Reported outcome:* The payoff is that future research on search interfaces can reference a shared vocabulary. A paper on knowledge panels now refers to a standardized definition that other researchers recognize. Studies can compare how users interact with knowledge panels across engines, knowing th
    - *Stated limits:* The taxonomy is based on six major search engines but may not cover all engines or search-adjacent interfaces (e.g., internal company search, social media search). The definition of element is somewhat subjective: when does a component become distinct enough t
  - **Agent Substrate: Advancing Kubernetes for Agents at Scale** (EngineeringBlog 2026 [NVIDIA], `abstract`)
    - *Stated limits:* Engineering blog post; metrics and architectures are company-reported without independent replication.
  - **Manage Kubernetes Clusters for GPU Infrastructure with NVIDIA Kubernetes Engine** (EngineeringBlog 2026 [NVIDIA], `abstract`)
    - *Stated limits:* Engineering blog post; metrics and architectures are company-reported without independent replication.
- **Academic Frontier Exemplars:**
  - **BeeQoS: A Cloud-Native QoS System for Adaptive and Scalable Multi-Priority Bandwidth Guarantees** (WWW 2026, `deep_essay`)
    - *Approach & qualification:* Build a system that watches which tasks need bandwidth most right now and splits it intelligently between high-priority and regular traffic.
  - **Fine-Grained Traceability for Transparent ML Pipelines** (WWW 2026, `deep_essay`)
    - *Approach & qualification:* Create a detailed record of every piece of data's journey through the system, locked with cryptography so it can't be forged, without slowing down the AI.
  - **Glasses: Enabling Fast Environment-aware Few-Shot Learning via Device-Cloud Collaboration** (WWW 2026, `deep_essay`)
    - *Approach & qualification:* Use one photo of the new place plus cloud computing power to tweak the phone's camera AI in seconds, so it adapts to that specific room without moving lots of data around.

## 4. Audited Full-Paper Reviews & Methodological Qualifications

### SARAF: Stationarity-Aware Retrieval for Time-Series Forecasting (KDD 2026)
- **Source:** `../recsys-kdd-research/papers/saraf-review.md` (SHA-256 `07542054facd`) · **Limit:** `feedback_or_delay`
- **Plain Takeaway:** When a pattern is steady, copying the closest past windows works well. When the pattern is shifting, pulling a wider mix of past windows avoids getting trapped by one stale match. *Balancing match and mix helps when the training history actually contains varied past regimes. It still cannot anticipate a brand-new shock never seen in training.*
- **What Changed:** SARAF estimates how stationary a time series is and adapts retrieval from training windows to trade off similarity against diversity across 8 datasets and 4 horizons.
- **Disproof / Qualification Test:** Compare SARAF's similarity-score closeness redundancy proxy against direct candidate-to-candidate diversity measurement; if direct diversity behaves differently, the redundancy approximation needs careful interpretation.

### QuiZSF: External Retrieval Under Two Zero-Shot Forecasting Protocols (WWW 2026)
- **Source:** `../recsys-kdd-research/papers/quizsf-review.md` (SHA-256 `4c5aff8e82db`) · **Limit:** `sample_support`
- **Plain Takeaway:** It searches a huge outside library of past time series to find matching wave shapes and borrows them for the new series. That means predicting without local training still depends heavily on what sits inside that outside library. *External lookup helps when the library holds similar wave shapes from related fields. If the new series behaves unlike anything in the library, lookup cannot rescue it.*
- **What Changed:** QuiZSF pairs a numerical time-series backbone (TTM-Base trained on 38.7M points) with an external retrieval base of 27 datasets (34M–143M points across 7 domains) under two distinct zero-shot protocols.
- **Disproof / Qualification Test:** Test QuiZSF on a held-out domain completely absent from its 7-domain retrieval library and inspect unresolved windowing/retrieval choices; if gains vanish when the library lacks domain neighbors, zero-shot strength came from library overlap.

## 5. Zero-GPU Verification Lab (Deterministic Reproducible Proof)

- **Lab ID:** `lab05_time_series_mobility_fraud` (`labs/lab05_time_series_mobility_fraud.py`, `passed: True`)
- **Fundamental Limit Tested:** `feedback_or_delay`
- **Measured Metrics (Seed 42):** `{"frozen_static_fraud_recall_pct": 25.0, "relational_graph_ring_recall_pct": 90.0}`
- **Verified Takeaway:** After an adversarial scam shift, a frozen static classifier caught only 25.0% of new fraud, while shared-hub relational graph detection caught 90.0%.

## 6. Synthesis Boundaries & What Evidence Does Not Establish

- **Counterexample / Boundary:** Purely historical time-series shapes cannot foresee unannounced external shocks without exogenous event inputs; aggressive streaming updates faster than label delay can over-react to noisy short-term clicks.
- **What local evidence does not establish:** Simulated GPS-masking trajectory benchmarks do not prove safety during real physical disasters without independent local map and sensor validation.
- **Falsification / Disproof Test:** Test forecasters and fraud detectors strictly forward in time (rolling-origin / out-of-time splits) across an external shock or novel scam wave; if performance collapses compared to a random historical split, the model memorized stationary past noise.

---

# Why do yesterday's patterns fail when traffic, weather, or fraudsters shift?

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** past, shift, late, ring, trace, fresh

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** How can forecasting, mobility, fraud, and cloud-monitoring systems stay accurate when the world shifts faster than confirmed labels arrive?

Frozen patterns go stale when habits, routes, or scammers shift while true outcomes arrive days or weeks late. Adapting historical lookup to how steady a series is, tracing real links across accounts or services, and watching live streams for shifts keeps decisions aligned with today.

## 5-Rung Why-Ladder (Fundamental Limit: `feedback_or_delay`)
1. **What changed:** Temporal mining combines stationarity-aware retrieval (SARAF), external multi-domain forecasting libraries (QuiZSF), streaming drift detectors, relational fraud-ring graphs, and distributed trace+log AIOps root-cause analysis.
2. **Why it helps:** Adapting retrieval diversity to stationarity avoids repeating stale windows during regime shifts, while shared device/payment graphs and call traces localize novel fraud rings and upstream cloud faults before labeled examples accumulate.
3. **Why that matters:** Temporal and adversarial domains hit a feedback_or_delay limit: future demand, confirmed chargebacks, and cascading outages reveal ground truth late, while adversaries and external shocks constantly break past stationary assumptions.
4. **Simple picture:** When one house circuit breaker trips and ten lamps go dark, tracing the wiring back to the breaker box finds the single fault instead of repairing ten working lamps.
5. **What would disprove it:** Test forecasters and fraud detectors strictly forward in time (rolling-origin / out-of-time splits) across an external shock or novel scam wave; if performance collapses compared to a random historical split, the model memorized stationary past noise.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** A sailor checking wind shifts every minute to trim the sail, without over-steering on every random two-second ripple.
- **Where the analogy breaks:** A sailor feels wind immediately, whereas confirmed fraud chargebacks or 30-day churn labels arrive weeks after a shift starts, and destroyed roads during real disasters break normal spatial maps.
- **Boundary / counterexample:** Purely historical time-series shapes cannot foresee unannounced external shocks without exogenous event inputs; aggressive streaming updates faster than label delay can over-react to noisy short-term clicks.
- **Transfer puzzle:** A cloud team trains a crash classifier only on last year's error messages, and when a new database memory leak slows down the site, the classifier blames the healthy frontend gateway that logged timeout errors. *Why did log-only classification fail, and what structural signal fixes it?*
  - *Strong answer:* Cascading timeouts create noisy downstream symptoms while novel faults lack past labels (feedback_or_delay + information limits); combining distributed call-trace topology with logs localizes the upstream database leak.
  - *Common misconception:* Believes training on more historical frontend timeout logs will teach a classifier to catch unseen backend leaks.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **Stationarity-Aware Retrieval (SARAF)** (adjusting match-vs-mix based on how steady a series is), **External Zero-Shot Retrieval Base (QuiZSF)** (borrowing wave shapes from a 27-dataset outside library), **Distributed Trace Root-Cause Analysis** (following the call chain past cascading alarms to the first fault)
- **Source:** `research/deep-surveys/time-series-mobility-fraud.md` (SHA-256: `146f6fb2f942ec0c…`)
- **What proof does not establish:** Simulated GPS-masking trajectory benchmarks do not prove safety during real physical disasters without independent local map and sensor validation.
