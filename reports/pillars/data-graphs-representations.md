# Data, Graphs & Representations

> How structured entities, graphs, knowledge bases, tables, and multimodal signals are represented as learnable structures.

- **Total records:** 1308 · **Maturity:** Mature · **Lead signal:** Co-Evolving · **Industry share:** 10.6% · **Velocity (2025–26 vs 2022–23):** 0.86x
- **Top venues:** KDD (476), CIKM (308), WWW (199), SIGIR (98), WSDM (80)
- **Top industrial labs:** Meta (21), Alibaba (18), Amazon (11), Tencent (10), Meituan (9), Kuaishou (8)

## Subtheme Overview

| Subtheme | Records | 2022–23 Share | 2025–26 Share | Velocity | Industry % | Maturity | Lead |
|---|---:|---:|---:|---:|---:|---|---|
| Graph Foundation Models | 29 | 0.29% | 0.36% | 1.21x | 3.4% | Mature | Academia-Led |
| Knowledge Graphs & Reasoning | 116 | 1.75% | 1.5% | 0.86x | 5.2% | Mature | Academia-Led |
| Heterogeneous & Dynamic Graphs | 640 | 9.93% | 8.19% | 0.83x | 8.6% | Mature | Academia-Led |
| Tabular Learning & Foundation Models | 81 | 2.04% | 0.87% | 0.44x | 19.8% | Plateauing | Co-Evolving |
| Entity Resolution & Data Quality | 55 | 1.46% | 0.63% | 0.45x | 9.1% | Plateauing | Academia-Led |
| Multimodal & Cross-Modal Representations | 387 | 4.09% | 5.21% | 1.27x | 14.5% | Scaling / Productionizing | Co-Evolving |

## Graph Foundation Models

Pre-trained or transferable graph neural architectures generalizing across tasks and graph domains.

- **Counts:** 29 total (28 academia, 0 industry track, 1 industrial lab, 0 engineering blog)
- **Trajectory:** 0.29% (2022–23) → 0.36% (2025–26) · **Mature** · **Academia-Led**

### Industrial Lab & Deployed Production Evidence
- **Neighbor-enhanced Graph Pre-training and Prompt Learning Framework for Fraud Detection** (CIKM 2025 [Tencent], `title`)

### Academic Frontier Exemplars
- **Text-attributed Graph Condensation via Text Selection and Attribute Matching** (WWW 2026, `deep_essay`)
  - *Approach:* Compress both the text and connections by picking key text pieces and matching similar connections, shrinking datasets to 1% size without losing learning accuracy.
- **Towards Graph Foundation Model: Node Feature Transfer Invariant Modeling on General Graphs** (WWW 2026, `deep_essay`)
  - *Approach:* They identified what stays the same about node features across all graphs and trained a foundation model that transforms any graph into a shared format for knowledge transfer.
- **ParaFormer: A Generalized PageRank Graph Transformer for Graph Representation Learning** (WSDM 2025, `abstract`)
- **Dynamic Graph Transformer with Correlated Spatial-Temporal Positional Encoding** (WSDM 2024, `abstract`)

## Knowledge Graphs & Reasoning

Knowledge graph completion, multi-hop reasoning, schema induction, and KG-grounded inference.

- **Counts:** 116 total (110 academia, 1 industry track, 4 industrial lab, 1 engineering blog)
- **Trajectory:** 1.75% (2022–23) → 1.5% (2025–26) · **Mature** · **Academia-Led**

### Industrial Lab & Deployed Production Evidence
- **Improving Enzyme Prediction with Chemical Reaction Equations by Hypergraph-Enhanced Knowledge Graph Embeddings** (KDD 2026 [Amazon, Meituan], `deep_essay`)
  - *Outcome:* The payoff is accurate prediction of enzyme-substrate interactions for new reactions. Metabolic engineers can screen computationally-predicted pairs before expensive wet-lab experiments, prioritizing high-confidence candidates and reducing 
  - *Limits:* The method assumes hypergraph structure (reactions with multiple participants) is present in the data. For reactions involving only one substrate and one product, hypergraph advantages over pairwise models diminish. The 
- **Ontology-Driven Observability: Building an End-to-End Knowledge Graph at Netflix Scale** (EngineeringBlog 2026 [Netflix], `title`)
  - *Limits:* Engineering blog post; metrics and architectures are company-reported without independent replication.
- **GraTAG: Production AI Search via Graph-Based Query Decomposition and Triplet Aligned Generation with Rich Multimodal Representations** (KDD 2026, `title`)
- **Knowledge Graph-Enhanced Long-CoT for Complex Biomolecular Reasoning** (KDD 2026 [Alibaba], `title`)

### Academic Frontier Exemplars
- **CompTox Ontology: Leveraging Knowledge Graphs for PFAS Monitoring and Decision-Making** (WWW 2026, `deep_essay`)
  - *Approach:* Build a structured catalog of these chemicals with their properties, names in multiple languages, and links to safety data so anyone can search and compare.
- **DSTAG: A Semantic Tag-Enhanced Dual-Graph Convolutional Network for Temporal Knowledge Graph Completion** (WWW 2026, `deep_essay`)
  - *Approach:* Add descriptive labels to facts using an AI system that reads text, then build a double system—one tracks how relations change, and feeds that into another that tracks how items change, together.
- **OntoEL: Neuro-Symbolic Biomedical Entity Linking with Differentiable Fuzzy EL&#8869; Reasoning** (SIGIR 2026, `deep_essay`)
  - *Approach:* Add medical rules into the AI's thinking so it can say 'No, that's the wrong disease' when similar words could match multiple diseases.
- **SSR: Structured Subgraph Retrieval for Temporal Knowledge Graph Question Answering with LLMs** (SIGIR 2026, `deep_essay`)
  - *Approach:* Parse what time span the question covers, extract a small structured subgraph of only relevant facts with their dates, then feed that cleaner input to the AI.

## Heterogeneous & Dynamic Graphs

Graph mining, GNNs, hypergraphs, clustering, and representation learning on evolving or multi-typed networks.

- **Counts:** 640 total (585 academia, 17 industry track, 38 industrial lab, 0 engineering blog)
- **Trajectory:** 9.93% (2022–23) → 8.19% (2025–26) · **Mature** · **Academia-Led**

### Industrial Lab & Deployed Production Evidence
- **IACLR: Intention Alignment via Contrastive Learning for Bipartite Graph Recommendation** (WWW 2026 [Amazon], `deep_essay`)
  - *Outcome:* The payoff is a recommender that is less dependent on direct observed edges. The abstract reports that IACLR outperforms strong graph-based methods on benchmark datasets including Amazon-books and Yelp, and presents the method as useful for
  - *Limits:* Several assumptions must hold. The added intent nodes must correspond to real shared behavioral or semantic patterns, not just convenient clusters created by the training process. The multiple data views must preserve th
- **DIGEST: Dynamic Graph Refinement with Dual Contrastive Semantic Transfer for Multimodal Recommendation** (SIGIR 2026 [Amazon], `deep_essay`)
  - *Outcome:* The payoff is more accurate recommendations because the system uses multiple information sources while filtering out noise. For an e-commerce platform, this means users see items they are more likely to purchase. The system is also more rob
  - *Limits:* The method assumes that noisy edges can be identified by whether they lead to prediction errors; if an edge is noisy but still leads to correct predictions, it will not be downweighted. The approach assumes that interact
- **Pre-training Language Model for Friend Recommendation: A Case Study of Large Social Graph** (WSDM 2026 [Meta], `deep_essay`)
  - *Outcome:* The payoff is a friend recommendation system that can use richer evidence inside a massive social network while staying close to production needs. The abstract says the model captures both local structure and semantic content within second-
  - *Limits:* The abstract leaves several assumptions open. It does not specify which PYMK features are used, how candidates are sampled, what labels define successful training, or how much of the gain comes from semantic content vers
- **Advanced Global Wildfire Activity Modeling with Hierarchical Graph ODE** (KDD 2026 [Tencent], `deep_essay`)
  - *Outcome:* The payoff is fire forecasting systems that can predict regional fire seasons two to three months ahead, long enough for resource mobilization. Fire agencies can position firefighting resources before fire season peaks. Governments can issu
  - *Limits:* The method assumes that fires follow predictable atmospheric patterns and are not substantially driven by unobserved variables like arson or logging. The paper is tested on the SeasFire Cube dataset; generalization to re

### Academic Frontier Exemplars
- **TDHGNN: A Temporal Directed Hypergraph Neural Network for Bitcoin Fraud Detection** (SIGIR 2026, `deep_essay`)
  - *Approach:* Build a system that learns patterns from how accounts interact over time, treating each interaction as part of a larger web of connections.
- **Heterophily-Agnostic Hypergraph Neural Networks with Riemannian Local Exchanger** (WWW 2026, `deep_essay`)
  - *Approach:* Use curved geometry to let the system adjust its learning method depending on the local area, working equally well whether similar or dissimilar things sit next to each other.
- **Invariant Learning on Heterogeneous Graphs via Subgraph Environment Inference** (WWW 2026, `deep_essay`)
  - *Approach:* Spot hidden sub-patterns within the graph that cause false correlations, then blend multiple experts to find rules that hold true across different situations and data sources.
- **GNN-based Anchor Embedding for Efficient Subgraph Retrieval** (SIGIR 2026, `deep_essay`)
  - *Approach:* Pre-index small pattern pieces offline, use AI to score candidates, then grow matches incrementally—trading storage for speed.

## Tabular Learning & Foundation Models

Supervised, in-context, and foundation models for structured relational and tabular datasets.

- **Counts:** 81 total (65 academia, 5 industry track, 11 industrial lab, 0 engineering blog)
- **Trajectory:** 2.04% (2022–23) → 0.87% (2025–26) · **Plateauing** · **Co-Evolving**

### Industrial Lab & Deployed Production Evidence
- **Deep Situation-Aware Interaction Network for Click-Through Rate Prediction** (arXiv 2026 [Meituan], `abstract`)
- **Topology-Masked Unified Backbone for Joint Feature Interaction and Multi-Domain Sequence Modeling** (arXiv 2026 [Tencent], `abstract`)
- **UniCon: A Unified Context-Centric Modeling Paradigm for CTR Prediction** (arXiv 2026 [Meituan], `abstract`)
- **Modeling Long-term User Behaviors with Diffusion-driven Multi-interest Network for CTR Prediction** (RecSys 2025 [Meituan], `abstract`)

### Academic Frontier Exemplars
- **MultiTab: A Comprehensive Benchmark Suite for Multi-Dimensional Evaluation in Tabular Domains** (KDD 2026, `full_paper_review`)
  - *Approach:* MultiTab supports regime-aware benchmarking, with limits from data selection, preprocessing, heuristic subgroup thresholds, HPO choices, and model vintage. Appendix F acknowledges missing dimensions including temporal dr
- **HE-DeepFM: An FHE Inference System for CTR Prediction with Efficient FM Interactions** (SIGIR 2026, `deep_essay`)
  - *Approach:* Use mathematical encryption so predictions happen on secret encrypted data, with no one able to read the user information—keeping both accuracy and privacy.
- **Multi-Branch Cooperation Networks for Enhanced Click-Through Rate Prediction in Large-Scale E-Commerce Search** (WWW 2026, `deep_essay`)
  - *Approach:* Use multiple separate neural networks that each learn different patterns, then have them teach and correct each other to work together and predict clicks better.
- **DGNet: Enhancing Parallel CTR Prediction Models via Decoupled Gated Network: Enhancing Parallel CTR Prediction Models via Decoupled Gated Network** (WSDM 2026, `deep_essay`)
  - *Approach:* Give each model its own customized features and filter noise layer-by-layer, letting them capture different signals without interfering.

## Entity Resolution & Data Quality

Data cleaning, deduplication, entity alignment, missing-data imputation, and dataset curation.

- **Counts:** 55 total (50 academia, 1 industry track, 4 industrial lab, 0 engineering blog)
- **Trajectory:** 1.46% (2022–23) → 0.63% (2025–26) · **Plateauing** · **Academia-Led**

### Industrial Lab & Deployed Production Evidence
- **Shift-Resilient Diffusive Imputation for Variable Subset Forecasting** (WWW 2026 [Meta], `deep_essay`)
  - *Outcome:* The payoff is a forecasting system that can operate when real web-scale data collection is incomplete and changing. The abstract reports experiments on four datasets and says SRDI outperforms existing methods. The practical capability is mo
  - *Limits:* The claims depend on the decomposition being meaningful: there must be some stable pattern to reuse and some variant pattern that can be learned from the available window. If every relationship among variables changes un
- **A Deployed Cohort-Aware Counterfactual Imputation Pipeline for Measuring Staggered Rollouts Under Extreme Seasonality: Evidence from Affirm's BNPL Platform** (KDD 2026, `title`)
- **Causal Effect Estimation under Informative Censoring: A Multiple-Imputation Approach with Shadow Calibration** (KDD 2026 [Alibaba], `title`)
- **MUSTANG: Multi-Variable Spatio-Temporal Meta-Learning for Water Data Imputation** (KDD 2026 [Meta], `title`)

### Academic Frontier Exemplars
- **Not All Imputations are Trustworthy: An Uncertainty-aware Multi-modal Entity Alignment Framework** (SIGIR 2026, `deep_essay`)
  - *Approach:* Estimate how trustworthy each guess is, then use that confidence to weight the guess—ignoring dubious guesses and trusting obvious ones when matching people.
- **SynSym: A Synthetic Data Generation Framework for Psychiatric Symptom Identification** (KDD 2026, `deep_essay`)
  - *Approach:* Use LLMs to generate synthetic training data with clinical plausibility: expand symptoms into sub-concepts, vary linguistic style, and respect co-occurrence patterns.
- **FSDI: Frequency-Shaped Diffusion For Time-Series Imputation** (WWW 2026, `deep_essay`)
  - *Approach:* Instead of injecting noise uniformly, we adjust the noise strength separately for each frequency so it matches how energy is actually distributed in the real data.
- **Tail-Aware Data Augmentation for Long-Tail Sequential Recommendation** (WWW 2026, `deep_essay`)
  - *Approach:* Carefully add fake interactions for rare items that relate to popular ones, boosting tail learning while keeping the system good at popular picks.

## Multimodal & Cross-Modal Representations

Joint text, image, video, audio, and structured-item encoders and contrastive alignment.

- **Counts:** 387 total (331 academia, 11 industry track, 45 industrial lab, 0 engineering blog)
- **Trajectory:** 4.09% (2022–23) → 5.21% (2025–26) · **Scaling / Productionizing** · **Co-Evolving**

### Industrial Lab & Deployed Production Evidence
- **PinSage & Visual-Language Multimodal Representation Learning at Pinterest** (KDD 2024 [Pinterest], `deployed_system`)
  - *Outcome:* Pinterest reported improved retrieval recall, cold-start coverage, and lower minimum detectable effects using VLM-augmented evaluation.
  - *Limits:* Embedding refresh cost and judge-calibration drift require periodic human-labeled anchor audits.
- **Structural and Disentangled Adaptation of Large Vision Language Models for Multimodal Recommendation** (SIGIR 2026 [Amazon], `deep_essay`)
  - *Outcome:* On real recommendation benchmarks, the method improves hit rate (whether the correct item appears in the top-k results) by 6.15% and ranking quality (NDCG, discounted cumulative gain normalized) by 8.64% compared to baselines. On long-tail 
  - *Limits:* The method assumes intra-modal structure is stable and predictive of ranking quality. If images and text communicate different signals (e.g., an image is misleading while text is accurate), using intra-modal structure as
- **1st Workshop on Applied AI and Multimodal Visualization Technologies (AAIMVT 2026)** (WWW 2026 [Google], `deep_essay`)
  - *Outcome:* The payoff is a clearer research agenda for applied AI systems that must be used through the web and understood by humans. The abstract reports six concrete contribution areas: privacy-preserving speech synthesis, cybersecurity ontology vis
  - *Limits:* The abstract supports the workshop's scope and examples, but it does not prove that any individual system is accurate, private, usable, or reliable in deployment. Because this is a workshop paper, many details remain out
- **An Interpretable Agentic Framework for Multimodal Hate Video Analysis with Explicit Evidence Attribution** (WWW 2026 [Google], `deep_essay`)
  - *Outcome:* The payoff is a hateful-video analysis system whose output can be inspected. Instead of only returning a prediction, it can expose the objects, on-screen text, transcripts, toxicity cues, named entities, retrieved context, and cross-modal a
  - *Limits:* The approach assumes the extractors are reliable enough: object detection, on-screen text reading, speech transcription, toxicity scoring, named-entity extraction, and retrieval can all make mistakes. A fixed offline cor

### Academic Frontier Exemplars
- **Label-Free Contrastive Learning for Open-World Multimodal Social Event Detection** (WSDM 2026, `deep_essay`)
  - *Approach:* Build stronger photo-text pairs from raw social media by describing what the photos show and what events they depict, then learn without labels.
- **Breaking Cross-modal Alignment in Embodied Intelligence: A Multimodal Adversarial Attack Framework for Vision-Language-Action Models** (WWW 2026, `deep_essay`)
  - *Approach:* Inject careful, hard-to-spot changes into images that break how the AI links vision to instructions, while keeping the tampering invisible to humans.
- **MCRec: Few-Shot Multimodal Cover Recommendation via User Interest Profiles** (WWW 2026, `deep_essay`)
  - *Approach:* Use vision and language systems together to understand what pictures appeal to each person, then pick covers that fit their taste.
- **Vistar: Enhancing the Perception Capability of LLMs under Imprecise IMU-Text Alignment** (KDD 2026, `deep_essay`)
  - *Approach:* Use cross-modal contrastive learning (anchored by vision) offline, then retrieval-augmented generation online to bridge IMU and language.
