# Trust, Safety, Privacy, Fairness & Governance

> Protecting users, providers, and data against bias, manipulation, leakage, and societal harms.

- **Total records:** 1073 · **Maturity:** Breakout · **Lead signal:** Industry-Led · **Industry share:** 3.7% · **Velocity (2025–26 vs 2022–23):** 1.63x
- **Top venues:** CHI (459), WWW (166), FAccT (124), KDD (86), CIKM (74)
- **Top industrial labs:** Meta (10), Google (7), ByteDance (7), Microsoft (4), Huawei (3), Alibaba (3)

## Subtheme Overview

| Subtheme | Records | 2022–23 Share | 2025–26 Share | Velocity | Industry % | Maturity | Lead |
|---|---:|---:|---:|---:|---:|---|---|
| Popularity, Exposure & Position Bias | 30 | 1.02% | 0.32% | 0.35x | 10.0% | Plateauing | Academia-Led |
| Fairness & Multi-Stakeholder Accountability | 704 | 2.63% | 10.18% | 3.82x | 2.8% | Breakout | Co-Evolving |
| Privacy, Federated Learning & Unlearning | 136 | 1.75% | 1.8% | 1.03x | 3.7% | Mature | Co-Evolving |
| Misinformation, Manipulation & Social Dynamics | 45 | 1.61% | 0.45% | 0.3x | 4.4% | Plateauing | Academia-Led |
| Adversarial Robustness & Security | 158 | 2.04% | 2.06% | 1.01x | 6.3% | Mature | Academia-Led |

## Popularity, Exposure & Position Bias

Diagnosing and mitigating popularity amplification, filter bubbles, drift, and exposure skew.

- **Counts:** 30 total (27 academia, 1 industry track, 2 industrial lab, 0 engineering blog)
- **Trajectory:** 1.02% (2022–23) → 0.32% (2025–26) · **Plateauing** · **Academia-Led**

### Industrial Lab & Deployed Production Evidence
- **Learning to Alleviate Familiarity Bias in Video Recommendation** (WWW 2026 [Google], `deep_essay`)
  - *Outcome:* The abstract reports offline evaluation and online A/B testing in a real recommendation system. It says LAFB increases novel watch-time share, exposure for emerging creators, and overall content diversity while keeping overall watch time an
  - *Limits:* The available abstract does not specify the familiarity features, correction formula, candidate-set coverage, experiment duration, user and creator definitions, or statistical uncertainty. Familiarity can reflect real pr
- **Baseline and Incremental: User, Item, and Request Debiasing in Instagram Feed Ranking** (arXiv 2026 [Meta], `abstract`)
- **USD: A User-Intent-Driven Sampling and Dual-Debiasing Framework for Large-Scale Homepage Recommendations** (RecSys 2025 [Alibaba], `abstract`)

### Academic Frontier Exemplars
- **Cross-Category Basket Recommendation via Transactional Debiasing and Graph Propagation** (SIGIR 2026, `deep_essay`)
  - *Approach:* Learn true complementarity from purchase patterns while filtering out false signals from bestsellers, then spread those connections to rare and new items.
- **SAGERec: Sampling and Gating for Enhanced Long-Tail Item Recommendations** (WSDM 2026, `deep_essay`)
  - *Approach:* Identify which unpopular items matter to each user, then use two specialized models plus a learned selector to recommend better choices.
- **Long-Tailed Recognition of Evidential Experts for Graph-level Classification** (WWW 2026, `deep_essay`)
  - *Approach:* Use multiple experts with evidence-based beliefs (modeled as probability distributions) and uncertainty estimates, so the system combines their views robustly for both common and rare categories.
- **GTP: Mitigating Popularity Bias in PLM-based Sequential Recommendation via Group-Aware Token Pruning** (RecSys 2026, `abstract`)
  - *Approach:* GTP separates popular-unique, tail-unique, and shared text tokens and learns selective pruning. It links representation design to exposure. Check whether pruning removes rare but useful attributes and whether item-popula

## Fairness & Multi-Stakeholder Accountability

Algorithmic fairness, participatory design, transparency, explainability, and governance.

- **Counts:** 704 total (684 academia, 3 industry track, 17 industrial lab, 0 engineering blog)
- **Trajectory:** 2.63% (2022–23) → 10.18% (2025–26) · **Breakout** · **Co-Evolving**

### Industrial Lab & Deployed Production Evidence
- **LinkedIn Feed & Job Search: Multi-Stakeholder Fairness, Graph Retrieval & LLM Reranking** (KDD 2025 [LinkedIn], `deployed_system`)
  - *Outcome:* LinkedIn reported improved qualified-applicant rates while maintaining fairness parity constraints in production.
  - *Limits:* Trade-offs between short-term click metrics and long-term hiring outcomes require explicit executive guardrails.
- **Long Story Short: Auditing U.S. Political Polarization in Recommendations for Long- vs. Short-form Videos on YouTube** (WWW 2026 [Google], `deep_essay`)
  - *Outcome:* The payoff is a concrete audit of a growing part of YouTube that the abstract says had been understudied: Shorts recommendations. The study provides a matched large-scale comparison between short-form and long-form recommendation behavior, 
  - *Limits:* Several assumptions must hold for the audit to be trusted. The matched short and long videos need to be similar enough that the format comparison is meaningful; if the short version edits the story into a different messa
- **Audit?of?Audits for the Web: Bayesian Meta?Evaluation that Yields Interval?Valued, Threshold?Aligned Fairness Claims** (WWW 2026 [Meta], `deep_essay`)
  - *Outcome:* The payoff is a more defensible fairness claim for web governance. The abstract reports that, across a synthetic Audit Zoo, a CivilComments-WILDS content moderation case study, and an ad delivery simulation, the meta-evaluator reaches near-
  - *Limits:* The claims depend on the audits being related enough to pool. If the audits measure incompatible harms, come from badly shifted data, or omit important groups, the combined interval can still be misleading. The soft cohe
- **Does This Button Work? Investigating YouTube's Ineffective User Controls** (WWW 2026 [Google], `deep_essay`)
  - *Outcome:* The payoff is an empirical account of whether YouTube's user controls deliver the agency they appear to promise. Grounded in the abstract, the answer is largely negative: the feedback mechanisms are reported as ineffective, and even the str
  - *Limits:* The study depends on the extension users being informative about YouTube users more broadly; crowdsourced participants may not represent every region, device, account type, or viewing habit. It also depends on the traine

### Academic Frontier Exemplars
- **Putting Popularity Bias Mitigation to the Test: A User-Centric Evaluation in Music Recommenders** (RecSys 2024, `full_paper_review`)
  - *Approach:* Full review in papers/popularity-user-study-review.md.40-person randomized-order music task with five forced choices per list; Spotify-expanded profiles and no mainstream users. No significant satisfaction difference is 
- **Trustworthy Personalized Retrieval in the LLM Era: Fairness, Bias Awareness, Privacy, and Multimodality** (SIGIR 2026, `deep_essay`)
  - *Approach:* Measure hidden bias in rankings, design systems that show users the bias, and audit the whole pipeline for fairness.
- **Fairness at a Glance: Can We Audit Model Fairness Before Training Completes?** (WWW 2026, `deep_essay`)
  - *Approach:* Fairness patterns emerge early in training; stopping unfair models at the 25% mark cuts total training cost by 74% while keeping fair ones running.
- **LLM-Enabled Participatory Platforms for People-Centric Smart Cities** (WWW 2026, `deep_essay`)
  - *Approach:* Design an AI system where humans stay in charge by drawing clear boundaries—AI helps draft ideas and summarize input, but people decide final proposals and policy outcomes.

## Privacy, Federated Learning & Unlearning

Differential privacy, federated recsys/DM, machine unlearning, and membership inference defense.

- **Counts:** 136 total (131 academia, 1 industry track, 4 industrial lab, 0 engineering blog)
- **Trajectory:** 1.75% (2022–23) → 1.8% (2025–26) · **Mature** · **Co-Evolving**

### Industrial Lab & Deployed Production Evidence
- **Snap Spotlight & Real-Time On-Device / Cloud Personalization Under Trust Constraints** (UMAP 2025 [Snap], `deployed_system`)
  - *Outcome:* Informed production feed personalization and trust-calibration design on mobile social surfaces.
  - *Limits:* User trust perceptions vary widely by transparency framing and cannot be inferred from engagement clicks alone.
- **FedUMM: A General Framework for Federated Learning with Unified Multimodal Models** (WWW 2026 [NVIDIA], `deep_essay`)
  - *Outcome:* The payoff is a practical recipe for training unified multimodal models when central data collection is undesirable or impossible. The abstract reports that FedUMM remains competitive with centralized training on VQA v2 and GenEval, with on
  - *Limits:* The abstract supports an empirical experience report, not a universal guarantee. The method assumes the frozen BLIP3o backbone already has enough broad capability that small adapters can express the needed changes. It al
- **Does Ad-Free Mean Less Data Collection? An Empirical Study of Platform Data Practices and User Expectations** (WWW 2026 [Meta], `deep_essay`)
  - *Outcome:* The payoff is a clearer way to evaluate paid ad-free subscriptions as privacy products, not just advertising products. The paper shows that removing visible ads does not necessarily mean removing ad-related data collection or retention. It 
  - *Limits:* The abstract supports a careful empirical claim, not a complete audit of every internal database or every platform. Data exports show what is exposed through export tools, which may not equal all retained data or all bac
- **FedMM: Federated Collaborative Signal Quantization for Multi-Market CTR Prediction** (SIGIR 2026 [Netflix], `abstract`)

### Academic Frontier Exemplars
- **DIARY: Differentially Private Recovery with Adaptive Privacy Budgets in Federated Unlearning** (WWW 2026, `deep_essay`)
  - *Approach:* Carefully split privacy protection across training and recovery steps so the system can forget someone's data without breaking down.
- **WinFLoRA: Incentivizing Client-Adaptive Aggregation in Federated LoRA under Privacy Heterogeneity** (WWW 2026, `deep_essay`)
  - *Approach:* Give more influence to people who protect their privacy less, rewarding them for helping the shared model improve while letting everyone choose their own privacy level.
- **CelebCaption: A Benchmark Dataset for Identity-Sensitive Unlearning in Image Captioning** (WSDM 2026, `deep_essay`)
  - *Approach:* Build a test dataset with famous faces and varied captions to measure whether unlearning actually removes a person's influence from image descriptions.
- **Federated Latent Factor Learning for Privacy-Preserving Spatio-Temporal Signal Recovery** (WWW 2026, `deep_essay`)
  - *Approach:* Learn a recovery model where each sensor sends only changed numbers, not raw measurements, and the model learns patterns across space and time without centralizing data.

## Misinformation, Manipulation & Social Dynamics

Fact verification, rumor/fake-news detection, influence maximization, and social network dynamics.

- **Counts:** 45 total (43 academia, 1 industry track, 1 industrial lab, 0 engineering blog)
- **Trajectory:** 1.61% (2022–23) → 0.45% (2025–26) · **Plateauing** · **Academia-Led**

### Industrial Lab & Deployed Production Evidence
- **MUSER: A MUlti-Step Evidence Retrieval Enhancement Framework for Fake News Detection** (KDD 2023, `abstract`)
- **Expert-led Debunking of Health Misinformation on TikTok** (CHI 2026 [ByteDance], `title`)

### Academic Frontier Exemplars
- **Fact-Checking Strategies in Web: Lateral Navigation in the Browser Boosts Health Misinformation Detection Even Under Confirmation Bias** (WWW 2026, `deep_essay`)
  - *Approach:* Test real people fact-checking health rumors and measure how tab-switching and time off-site predict accuracy, finding that checking multiple sources cuts through bias.
- **A Fact-Checking Framework with Denoising Evidence Retrieval and LLM-Based Debate Verification** (WWW 2026, `deep_essay`)
  - *Approach:* Filter out bad evidence before checking, then have an AI system debate both sides of a claim and teach a smaller model to decide if it's true.
- **DHOW-MiLLA: Joint Workshop on Diffusion of Harmful Content on Online Web and Countering Misinformation in the Age of LLMs and Agents** (WWW 2026, `deep_essay`)
  - *Approach:* Bring together experts who study different kinds of harmful content across platforms and languages to share methods and find common patterns.
- **Nip Rumors in the Bud: Retrieval-Guided Topic-Level Adaptation for Test-Time Fake News Video Detection** (KDD 2026, `deep_essay`)
  - *Approach:* Leverage stable source-domain reference videos to guide test-time adaptation of unstable target-domain instances.

## Adversarial Robustness & Security

Data poisoning, shilling attacks, jailbreaks, prompt injection, and watermarking/provenance.

- **Counts:** 158 total (148 academia, 0 industry track, 10 industrial lab, 0 engineering blog)
- **Trajectory:** 2.04% (2022–23) → 2.06% (2025–26) · **Mature** · **Academia-Led**

### Industrial Lab & Deployed Production Evidence
- **SEW: Strengthening Robustness of Black-box DNN Watermarking via Specificity Enhancement** (KDD 2026 [Alibaba], `deep_essay`)
  - *Outcome:* In practice: SEW defends against all six tested removal attacks—fine-tuning, model pruning, distillation, quantization, sparsification, and more—with watermarks remaining verifiable and usable. The model still works normally on real downstr
  - *Limits:* The paper does not claim this approach works in every possible setting. It works when certain assumptions hold: perhaps when data has specific structure, when you have sufficient labeled examples, or when certain simplif
- **The Devil Within, The Cure Without: Securing Locally Private Graph Learning under Poisoning** (WWW 2026 [Meta], `deep_essay`)
  - *Outcome:* The payoff is a more realistic version of private graph learning. The paper does not only ask whether local differential privacy can hide user features and edges; it asks whether the resulting system can survive coordinated poisoning while 
  - *Limits:* The abstract leaves several assumptions open. CureNet must rely on poisoned submissions being detectable after local perturbation, either because they are abnormal, structurally suspicious, or harmful in ways pruning can
- **ARuleCon: Agentic Security Rule Conversion** (WWW 2026 [Google, Microsoft], `deep_essay`)
  - *Outcome:* The payoff is portable security detection knowledge. A team can provide a source rule and target-vendor documentation, then use ARuleCon to produce a converted rule with less manual distillation and remapping. The abstract reports better fi
  - *Limits:* The claims depend on the intermediate representation capturing the full detection logic of the source rule. If the source uses behavior that the neutral layer cannot express, conversion may lose meaning before target gen
- **Improving the Shortest Plank: Vulnerability-Aware Adversarial Training for Robust Recommender System** (RecSys 2024 [Huawei], `abstract`)

### Academic Frontier Exemplars
- **A2GBD: Attack-Agnostic Graph Backdoor Defense** (WWW 2026, `deep_essay`)
  - *Approach:* Spot suspicious nodes in the network first, then automatically pick defense strategies without knowing what attack was used.
- **Graph Adversarial Defense via Hilbert-Schmidt Independence Criterion against Influence Maximization Attacks** (WWW 2026, `deep_essay`)
  - *Approach:* They designed a defense that watches if input features still carry the information needed for correct answers, filtering out junk while keeping the signal, and tested it on many attack types.
- **SJBP: A Platform to Launch a Novel Jailbreak Attack on Large Language Models Based on Content's Spatial Distribution** (WWW 2026, `deep_essay`)
  - *Approach:* They found that spreading harmful instructions across many separate pieces bypasses AI safety checks 95% of the time, and built a new defense to spot this trick.
- **The Asymmetric Vulnerability: Bypassing LLM Defenses via Guardrail-Model Mismatch** (WWW 2026, `deep_essay`)
  - *Approach:* Use typos and unusual phrasings to slip past filters while the AI still understands you, showing a mismatch between filter security and AI resilience.
