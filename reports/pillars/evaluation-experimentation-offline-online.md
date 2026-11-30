# Evaluation, Experimentation & Offline-to-Online

> Measuring real impact reliably across offline benchmarks, causal estimators, and live A/B tests.

- **Total records:** 459 · **Maturity:** Mature · **Lead signal:** Co-Evolving · **Industry share:** 13.5% · **Velocity (2025–26 vs 2022–23):** 0.95x
- **Top venues:** KDD (104), SIGIR (78), RecSys (72), CIKM (43), WWW (36)
- **Top industrial labs:** Amazon (15), Meta (8), Alibaba (4), NVIDIA (3), Pinterest (3), LinkedIn (3)

## Subtheme Overview

| Subtheme | Records | 2022–23 Share | 2025–26 Share | Velocity | Industry % | Maturity | Lead |
|---|---:|---:|---:|---:|---:|---|---|
| Online A/B Testing & Variance Reduction | 12 | 0.0% | 0.18% | 4.6x | 50.0% | Scaling / Productionizing | Industry-Led |
| Off-Policy Evaluation (OPE) & Debiasing | 104 | 2.48% | 1.25% | 0.51x | 12.5% | Plateauing | Co-Evolving |
| LLM-as-a-Judge & Automated Evaluation | 16 | 0.0% | 0.23% | 5.6x | 12.5% | Mature | Co-Evolving |
| User Simulators & Synthetic Environments | 20 | 0.29% | 0.27% | 0.94x | 10.0% | Mature | Academia-Led |
| Benchmark Validity & Metric Alignment | 307 | 3.36% | 3.93% | 1.17x | 12.7% | Mature | Co-Evolving |

## Online A/B Testing & Variance Reduction

Controlled online experiments, interference/network A/B tests, CUPED, and switchback designs.

- **Counts:** 12 total (6 academia, 2 industry track, 3 industrial lab, 1 engineering blog)
- **Trajectory:** 0.0% (2022–23) → 0.18% (2025–26) · **Scaling / Productionizing** · **Industry-Led**

### Industrial Lab & Deployed Production Evidence
- **Precision at Scale: An End-to-End Graph-based Framework for Mitigating Network Interference in TikTok A/B Tests** (SIGIR 2026 [ByteDance], `deep_essay`)
  - *Outcome:* Corrected treatment effect measurement: the true effect is plus 2.08 percent, not the biased plus 1.44 percent. This leads to better decision-making; features that seemed to help actually help at the level claimed, and features that seemed 
  - *Limits:* The Learned Interference Graph depends on having rich interaction data; if interaction data is sparse (e.g., new users with few connections), the learned graph will have high uncertainty. Community partitioning is not pe
- **Towards Reliable Social A/B Testing: Spillover-Contained Clustering with Robust Post-Experiment Analysis** (RecSys 2026 [Kuaishou], `abstract`)
- **When Can You Ship on Offline Evals Alone?** (EngineeringBlog 2026 [Spotify], `abstract`)
  - *Limits:* Engineering blog post; metrics and architectures are company-reported without independent replication.
- **Experimentation Accelerator: Interpretable Insights and Creative Recommendations for A/B Testing with Content-Aware ranking** (KDD 2026, `title`)

### Academic Frontier Exemplars
- **Variance Reduction for Heavy-Tailed Monetization Metrics in Ranking Experiments via Post-Stratification** (SIGIR 2026, `deep_essay`)
  - *Approach:* Split sellers into groups before measuring results, then use past data to reduce noise, so you can reach firm conclusions with far fewer test users.
- **How Trendyol Enables Trustworthy A/B Testing at E-Commerce Scale Through Integrated Statistical Methodologies** (SIGIR 2026, `deep_essay`)
  - *Approach:* Divide users into similar groups first, watch if the test has enough power to see real effects, and separate concurrent tests to avoid interference.
- **Efficient Multi-Cohort Inference for Long-Term Effects and Lifetime Value in A/B Testing with User Learning** (SIGIR 2026, `title`)
- **Experimentation for Different Scheduling Policies on Queues: Mixed Differences-in-Q Estimators Based on Little’s Law** (KDD 2026, `title`)

## Off-Policy Evaluation (OPE) & Debiasing

IPS, doubly robust estimators, and unbiased offline evaluation from logged interaction data.

- **Counts:** 104 total (91 academia, 4 industry track, 6 industrial lab, 3 engineering blog)
- **Trajectory:** 2.48% (2022–23) → 1.25% (2025–26) · **Plateauing** · **Co-Evolving**

### Industrial Lab & Deployed Production Evidence
- **Debiased Recommendation Beyond the Positive Propensity Assumption** (SIGIR 2026 [Microsoft], `deep_essay`)
  - *Outcome:* The payoff is unbiased conversion rate prediction even when recommendation policies exclude certain user-item pairs. For recommendation systems, this means the model learns true user preferences, not just which items were recommended and cl
  - *Limits:* The method assumes that the propensity model can accurately distinguish between low-propensity and zero-propensity samples, which may be difficult if propensity estimates are noisy. It assumes that the pseudo-label inter
- **AHA: Scalable Alternative History Analysis for Operational Timeseries Applications** (KDD 2026, `deep_essay`)
  - *Outcome:* Operators can experiment with alert thresholds, new anomaly detectors, and configuration changes at negligible computational cost, enabling rapid debugging and what-if analysis on production data. Data analysts can answer questions like doe
  - *Limits:* The approach assumes that statistics are decomposable—not all measures are (e.g., certain percentile operations or median computations require more care). The sparsity benefit depends on the data having low-entropy metad
- **OpenDigger: A Practical Framework for Assessing Community Health and Sustainability in Open Source Collaboration Platforms** (WWW 2026 [Alibaba], `deep_essay`)
  - *Outcome:* The payoff is a practical measurement framework for open source ecosystems. Instead of relying only on issue response time, pull request response time, or new stars, users can collect customized fine-grained data and compute a broader set o
  - *Limits:* Several limits follow from the abstract. The input text is truncated after mentioning empirical analysis, so it does not show the full evaluation, datasets, metric definitions, or evidence that the measures predict long-
- **Building a User Foundation Model for the Open Web** (RecSys 2026, `abstract`)

### Academic Frontier Exemplars
- **Breaking Determinism: Stochastic Modeling for Reliable Off-Policy Evaluation in Ad Auctions** (WSDM 2026, `full_paper_review`)
  - *Approach:* Full review in papers/auction-ope-review.md. Hazard APS is not automatically an action propensity; context omitted. Parametric CDF versus discrete hazard confounds model-family comparison. Online92.9% is daily agreement 
- **Concordia: Enabling Low-Conflict Distributed Transaction Scheduling in Sharding Blockchain via Cooperative Perception** (WWW 2026, `deep_essay`)
  - *Approach:* Each shard predicts which other shards it will interact with soon and shares simple hints, so all shards can schedule their work together.
- **Hyena Operator for Fast Sequential Recommendation** (WWW 2026, `deep_essay`)
  - *Approach:* Use a faster mathematical method (polynomial-based) that processes the full history once without comparing all pairs, while adding gates to catch sudden interest spikes.
- **Off-Policy Learning with Limited Supply** (WWW 2026, `deep_essay`)
  - *Approach:* Pick items that give good value to current customers while saving the best items for future customers who might be willing to spend more.

## LLM-as-a-Judge & Automated Evaluation

Using LLMs/VLMs as relevance assessors, judge calibration, and bias/reliability audits.

- **Counts:** 16 total (14 academia, 0 industry track, 1 industrial lab, 1 engineering blog)
- **Trajectory:** 0.0% (2022–23) → 0.23% (2025–26) · **Mature** · **Co-Evolving**

### Industrial Lab & Deployed Production Evidence
- **Auto-Judge: A Cross-Task Benchmark for Comparing LLM Judges for Citation-Grounded RAG Systems** (SIGIR 2026 [Meta], `deep_essay`)
  - *Outcome:* Researchers can now measure whether an LLM judge is actually reliable or just appears reliable on a particular test. The resource supports designing better judges by revealing which vulnerabilities matter most in practice and which matter r
  - *Limits:* The ground truth depends on human raters who may themselves have biases, disagreements, or inconsistent judgment criteria. Correlation on one dataset does not guarantee performance on others; judges trained or calibrated
- **When LLM judges agree, should we believe them?** (EngineeringBlog 2026 [Amazon], `abstract`)
  - *Limits:* Engineering blog post; metrics and architectures are company-reported without independent replication.

### Academic Frontier Exemplars
- **Formalized Information Needs Improve Large-Language-Model Relevance Judgments** (SIGIR 2026, `deep_essay`)
  - *Approach:* Give AI systems a full written description of what the person is looking for, not just keywords, which makes their judgments match human experts much better.
- **How Variability Influences Podcast Search: Queries, Transcriptions, and Judges** (SIGIR 2026, `deep_essay`)
  - *Approach:* Test 1.8M search-and-podcast pairs using AI judges and five different AI search engines to see which variations actually break podcast search.
- **LLM-as-a-Judge for Evaluating System Responses in Conversational Music Recommendation** (RecSys 2026, `abstract`)
  - *Approach:* Uses 20 music sessions and 400 ratings from 20 expert annotators, separating personalization and explanation quality. LLM judges outperform reference-based baselines in the reported correlation analysis. This is a scoped
- **Intent-Description Anchoring Bias in LLM-as-a-Judge Evaluation of Recommendation Systems** (RecSys 2026, `abstract`)

## User Simulators & Synthetic Environments

Simulated users and interactive environments for testing search, recsys, and agents.

- **Counts:** 20 total (18 academia, 0 industry track, 2 industrial lab, 0 engineering blog)
- **Trajectory:** 0.29% (2022–23) → 0.27% (2025–26) · **Mature** · **Academia-Led**

### Industrial Lab & Deployed Production Evidence
- **Beyond Action Imitation: Learning a Decision-Aware User Simulator for Online Advertising** (arXiv 2026 [Tencent], `abstract`)
- **Variety Is the Spice of Life: Detecting Misinformation with Dynamic Environmental Representations** (CIKM 2025 [Microsoft], `title`)

### Academic Frontier Exemplars
- **Verifiable User Simulation for Search and Recommendation Systems** (SIGIR 2026, `deep_essay`)
  - *Approach:* Break the simulation into seven clear parts you can inspect: profile, rules, behavior, trace, checks, feedback, and improvements.
- **IIRSim Studio: A Dashboard for User Simulation** (SIGIR 2026, `deep_essay`)
  - *Approach:* Built a web interface where you design and run user simulations visually, without writing code, storing experiments as reusable templates.
- **Sim.API: A Middleware to Simplify the Use of User Simulators for Shared Tasks in Conversational Search** (SIGIR 2026, `deep_essay`)
  - *Approach:* Release a middleware tool that exposes the user simulator through simple web endpoints so researchers can easily test their chatbots without managing complicated back-and-forth plumbing.
- **Characterising the Effects of Social Conformity on Information Seeking in Mixed Human-AI Environments** (SIGIR 2026, `deep_essay`)
  - *Approach:* Test how people's trust in information shifts when AI agents are present in group discussions, examining whether they herd toward AI opinions or maintain independence.

## Benchmark Validity & Metric Alignment

Evaluation methodology, reproducibility, leakage audits, and offline-to-online metric gaps.

- **Counts:** 307 total (268 academia, 11 industry track, 22 industrial lab, 6 engineering blog)
- **Trajectory:** 3.36% (2022–23) → 3.93% (2025–26) · **Mature** · **Co-Evolving**

### Industrial Lab & Deployed Production Evidence
- **Delayed Feedback Modeling for Post-Click Gross Merchandise Volume Prediction: Benchmark, Insights and Approaches** (WWW 2026 [Alibaba], `deep_essay`)
  - *Outcome:* The payoff is a more faithful target for online advertisement ranking. TRACE gives researchers a benchmark where delayed GMV can be studied with complete transaction sequences rather than improvised labels. READER gives the ranking model a 
  - *Limits:* The abstract supports the mechanism but does not prove every deployment condition. READER depends on the repurchase router being good enough; if repurchase predictions are noisy, examples may be sent to the wrong branch.
- **scikit-rec: A Unified, Extensible Recommendation Library with scikit-rec-agent, a Conversational Interface** (RecSys 2026 [Amazon], `abstract`)
- **KuaiRecV2: Benchmarking Large-Scale Continual Learning for Diversified and Multi-task Recommendation** (arXiv 2026 [Kuaishou], `abstract`)
- **A Framework for Value-Aligned Modeling and Robust Experimentation** (RecSys 2026, `abstract`)

### Academic Frontier Exemplars
- **On the Convergent Validity of Offline Evaluation Designs for Recommender Systems** (RecSys 2026, `full_paper_review`)
  - *Approach:* Full-paper card: papers/convergent-validity-review.md. Sparse/dense model rankings agree weakly in MovieLens and negatively in KuaiRec under tested procedures. Reference targets, training sets and populations differ; den
- **A Standardized Re-evaluation of Conversational Recommender Systems on the ReDial Dataset** (SIGIR 2026, `full_paper_review`)
  - *Approach:* Standardizes seven ReDial systems, preserving unavailable targets and separating repeated from novel targets. ReFICR loses its Recall@1 lead after deduplication but retains higher-cutoff recall and RDL advantages. Backbo
- **How to Correctly Report LLM-as-a-Judge Evaluations** (ICML 2026, `full_paper_review`)
  - *Approach:* Full review in papers/judge-reporting-review.md. Rogan–Gladen inverse correction and calibration-aware intervals; finite-sample plug-in bias and near-singular conditioning remain. Shift robustness requires invariant cond
- **TRUE: A Reproducible Framework for LLM-Driven Relevance Judgment in Information Retrieval** (WSDM 2026, `full_paper_review`)
  - *Approach:* Full review in papers/true-review.md. Rubrics induced from labeled samples of evaluation datasets; held-out topic/sample boundary unclear. Strong NDCG system correlation coexists with weak MRR and low individual-label ka
