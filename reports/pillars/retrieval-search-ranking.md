# Retrieval, Search & Ranking

> Finding and ordering the most relevant candidates from large corpora under strict latency budgets.

- **Total records:** 512 · **Maturity:** Mature · **Lead signal:** Industry-Led · **Industry share:** 14.8% · **Velocity (2025–26 vs 2022–23):** 0.81x
- **Top venues:** SIGIR (197), WWW (91), KDD (64), CIKM (53), WSDM (33)
- **Top industrial labs:** Meta (9), Alibaba (9), LinkedIn (6), Huawei (5), Kuaishou (5), Google (5)

## Subtheme Overview

| Subtheme | Records | 2022–23 Share | 2025–26 Share | Velocity | Industry % | Maturity | Lead |
|---|---:|---:|---:|---:|---:|---|---|
| Dense & Hybrid Retrieval | 129 | 3.5% | 1.53% | 0.45x | 10.1% | Plateauing | Academia-Led |
| Neural & LLM Reranking | 123 | 3.21% | 1.42% | 0.45x | 22.0% | Scaling / Productionizing | Industry-Led |
| Retrieval-Augmented Generation (RAG) | 176 | 0.44% | 2.52% | 5.24x | 13.6% | Breakout | Co-Evolving |
| Multi-Stage Cascade Ranking | 22 | 0.44% | 0.29% | 0.69x | 40.9% | Scaling / Productionizing | Industry-Led |
| Conversational & Interactive Search | 18 | 0.58% | 0.2% | 0.4x | 11.1% | Plateauing | Academia-Led |
| Query Understanding & Intent | 44 | 0.0% | 0.65% | 14.0x | 2.3% | Mature | Academia-Led |

## Dense & Hybrid Retrieval

Bi-encoders, learned sparse retrieval, late interaction, and hybrid lexical-dense search.

- **Counts:** 129 total (116 academia, 2 industry track, 11 industrial lab, 0 engineering blog)
- **Trajectory:** 3.5% (2022–23) → 1.53% (2025–26) · **Plateauing** · **Academia-Led**

### Industrial Lab & Deployed Production Evidence
- **Surface-Form Neural Sparse Retrieval: Robust Fuzzy Matching for Industrial Music Search** (SIGIR 2026 [Amazon], `deep_essay`)
  - *Outcome:* The payoff is very fast music search with high recall and low latency overhead. The system achieves 91.4% recall@10 (finding the right song in the top 10 results 91% of the time) on 6 million songs with zero latency overhead for encoding. T
  - *Limits:* The approach depends on having a good domain-specific tokenization strategy for music. If applied to a different domain (books, movies), the tokenization must be redesigned. The pre-computed term expansions can only expa
- **Semantic Search At LinkedIn** (arXiv 2026 [LinkedIn], `abstract`)
- **Multilingual Semantic Retrieval for Apple Music Search** (RecSys 2026, `abstract`)
- **Music Information Retrieval on Representative Mexican Folk Vocal Melodies Through MIDI Feature Extraction** (arXiv 2025 [Spotify], `abstract`)

### Academic Frontier Exemplars
- **Semantic Recall for Vector Search** (SIGIR 2026, `deep_essay`)
  - *Approach:* Measure only whether the system finds the items that truly matter semantically, ignoring false penalties for missing irrelevant neighbors.
- **Recasting Web-Scale Query Suggestion as dense retrieval: Efficient, Up-to-Date, and Context-Aware Suggestions** (SIGIR 2026, `deep_essay`)
  - *Approach:* Treat suggestions as looking up old queries most similar to the current session, updating the list whenever the search database refreshes.
- **Scalable Anomaly Detection for Temporal Web Streams via Approximate Nearest Neighbor Search** (WWW 2026, `deep_essay`)
  - *Approach:* Build a fast nearest-neighbor index and score each observation by how unlike its neighbors it is, updating the index as new patterns emerge.
- **Revisiting BM25 Feedback Models using HyDE** (SIGIR 2026, `deep_essay`)
  - *Approach:* Combine an old, fast search method with a new AI trick: the AI writes fake documents that could answer you, then the fast method learns which terms matter most in those fake answers.

## Neural & LLM Reranking

Cross-encoders, listwise/pairwise LLM rerankers, and learning-to-rank models.

- **Counts:** 123 total (96 academia, 13 industry track, 14 industrial lab, 0 engineering blog)
- **Trajectory:** 3.21% (2022–23) → 1.42% (2025–26) · **Scaling / Productionizing** · **Industry-Led**

### Industrial Lab & Deployed Production Evidence
- **Microsoft Bing & Prometheus: Hybrid Web-Scale Retrieval, LLM Reranking & Grounded Search** (SIGIR 2024 [Microsoft], `deployed_system`)
  - *Outcome:* Productionized across Bing/Copilot search surfaces with measurable gains in complex query satisfaction.
  - *Limits:* Citation faithfulness under multi-document synthesis remains an active failure mode.
- **Diagnosing Identifiability in Two-Tower Models for Unbiased Learning to Rank** (SIGIR 2026 [Baidu], `deep_essay`)
  - *Outcome:* The payoff is a diagnostic tool for practitioners who use two-tower models to correct position bias in learning to rank. It tells them which bias parameters are actually determined by their data and which can vary without hurting click pred
  - *Limits:* The method assumes that prediction loss is a meaningful test of whether a shifted parameter has damaged the model's explanation of clicks. It also depends on how retraining is done after a shift; if the retraining proced
- **A Unified Generative Re-ranking Framework with Adaptive Multi-objective Fusion** (RecSys 2026, `abstract`)
- **From M Passes to One: A MapReduce-Style Bootstrap for Pointwise Off-Policy Evaluation in Production Recommenders** (RecSys 2026 [LinkedIn], `abstract`)

### Academic Frontier Exemplars
- **LongRanker: Efficient One-Pass Document Reranking with Long-Context Large Language Models** (WWW 2026, `deep_essay`)
  - *Approach:* Build a system that reads all results at once by inventing a clever position encoding for long lists and pruning which documents the AI actually needs to pay attention to.
- **One Pass, Any Order: Position-Invariant Listwise Reranking for LLM-Based Recommendation** (SIGIR 2026, `deep_essay`)
  - *Approach:* Redesign how the AI looks at items so order becomes irrelevant; score all items together in a way that ignores position and produces the same ranking no matter how you sort the input.
- **LTRR: Learning To Rank Retrievers for LLMs** (SIGIR 2026, `deep_essay`)
  - *Approach:* Teach a system to rank fact-lookup methods by how well they'll help answer each specific question, then pick the best one automatically.
- **CRED: Calibrated Relational Enhanced Distillation for LLM-Based Pointwise Reranking** (SIGIR 2026, `deep_essay`)
  - *Approach:* Teach a small AI by learning from a large one, but fix how the large one assigns scores on hard cases and make the small one learn from the differences between good and bad documents.

## Retrieval-Augmented Generation (RAG)

Combining external retrieval with generative models for grounded, up-to-date answers.

- **Counts:** 176 total (152 academia, 6 industry track, 17 industrial lab, 1 engineering blog)
- **Trajectory:** 0.44% (2022–23) → 2.52% (2025–26) · **Breakout** · **Co-Evolving**

### Industrial Lab & Deployed Production Evidence
- **Amazon Rufus & E-Commerce Hybrid Retrieval-Augmented Shopping Assistants** (EngineeringBlog 2025 [Amazon], `deployed_system`)
  - *Outcome:* Deployed across Amazon shopping surfaces to answer product Q&A and comparative queries at retail scale.
  - *Limits:* Hallucinated compatibility claims and stale inventory/price attributes carry direct customer-trust costs.
- **Learning to Trust: Dynamic Utilization of Retrieval-Augmented Generation for E-commerce Search Relevance** (SIGIR 2026 [Alibaba], `deep_essay`)
  - *Outcome:* The payoff is better ranking at scale with maintained speed. Products that should rank high now rank higher. Improvements are most visible on noise-sensitive queries—long-tail or edge cases where external context is valuable but noisy. In A
  - *Limits:* The method assumes that comparative signals (with vs. without context) are available during training, which requires either user clicks or explicit relevance labels. It does not establish how well the policy transfers to
- **Agentic Multi-Source Grounding for Enhanced Query Intent Understanding: A DoorDash Case Study** (SIGIR 2026 [DoorDash], `deep_essay`)
  - *Outcome:* Marketplace routing becomes more accurate and never hallucinates. Users searching for ambiguous terms get sensible options, not dead ends. Real-world impact: on DoorDash, a +10.9 percentage point improvement over ungrounded LLM baselines me
  - *Limits:* The approach depends on catalog quality: if merchants or items are mislabeled or missing descriptions, retrieval fails. Cold-start queries require web search, which adds latency and depends on search engine availability.
- **The Powerless Noise: How Experimental Settings Shape the Reported Power of Noise** (SIGIR 2026 [Meta], `deep_essay`)
  - *Outcome:* For teams building RAG systems, this paper says: don't rely on models to filter noise. Invest in retrieval quality instead. Better retrieval is more reliable than hoping large models are robust. This justifies the engineering effort spent o
  - *Limits:* The study tests a specific set of models and prompts; other models or prompt styles might behave differently. The paper doesn't test on real-world questions where the answer is ambiguous or requires synthesis across mult

### Academic Frontier Exemplars
- **mKG-RAG: Leveraging Multimodal Knowledge Graphs in Retrieval-Augmented Generation for Knowledge-intensive VQA** (SIGIR 2026, `deep_essay`)
  - *Approach:* Build a structured map of image-and-text facts that shows how concepts connect, then search through that map instead of loose documents.
- **Chain of Evidence: Pixel-Level Visual Attribution for Iterative Retrieval-Augmented Generation** (SIGIR 2026, `deep_essay`)
  - *Approach:* Instead of parsing text, show visual crops from retrieved documents with precise bounding boxes so users see exactly which diagrams or text the AI relied on.
- **DA-RAG: Dynamic Attributed Community Search for Retrieval-Augmented Generation** (WWW 2026, `deep_essay`)
  - *Approach:* Dynamically find self-contained clusters of connected facts based on each question, then look up the most relevant chunk at each detail level, cutting waste.
- **EasyRAG: A Beginner-friendly and Interactive Framework for Retrieval-Augmented Generation** (SIGIR 2026, `deep_essay`)
  - *Approach:* Teach the idea layer-by-layer, starting with a simple version that borrows from search APIs, then showing three real methods that build on each other so you grasp the tradeoffs.

## Multi-Stage Cascade Ranking

Co-optimizing retrieval, pre-ranking, ranking, and reranking stages in production funnels.

- **Counts:** 22 total (13 academia, 8 industry track, 1 industrial lab, 0 engineering blog)
- **Trajectory:** 0.44% (2022–23) → 0.29% (2025–26) · **Scaling / Productionizing** · **Industry-Led**

### Industrial Lab & Deployed Production Evidence
- **Large-Scale Multi-Stage Cascade Calibration & Pre-Ranking Reward Alignment** (KDD 2025 [Alibaba, Tencent], `deployed_system`)
  - *Outcome:* Production cascade systems reported higher end-to-end recall and revenue without increasing full-ranker latency.
  - *Limits:* Calibrated proxies must be re-fit whenever retrieval or final ranking objectives change.
- **Alignment + Accuracy: The Cascade Reward Representation for Preranking** (RecSys 2026, `abstract`)
- **PinEqualizer: Full Funnel Content Exploration and Debiasing System at Pinterest** (KDD 2026 [Pinterest], `abstract`)
- **LIFT: A Lifecycle-aware Interaction Factorization Transformer for Unified Retrieval and Ranking** (arXiv 2026 [Alibaba], `abstract`)

### Academic Frontier Exemplars
- **Not All Candidates are Created Equal: A Heterogeneity-Aware Approach to Pre-ranking in Recommender Systems** (WWW 2026, `deep_essay`)
  - *Approach:* Separate easy and hard items, use lightweight ranking for obvious ones, and deploy stronger methods only where choices truly matter, balancing speed and accuracy.
- **Query-Attention Dual-Stream Framework with Cross-Category Transfer for Efficient Fine-Grained Interest Pre-Ranking** (SIGIR 2026, `deep_essay`)
  - *Approach:* Split user behavior into strong and weak signals, process them in parallel with a simpler attention method, and borrow patterns from crowded categories to help sparse ones.
- **Many Hands Make Light Work: Group-based Information Diffusion Prediction over Long-Context Cascades** (WWW 2026, `deep_essay`)
  - *Approach:* Group people by shared interests instead, then model how groups influence groups, making predictions 100x faster while handling videos and chains with tens of thousands of people.
- **Democratizing News Recommenders: Modeling Multiple Perspectives for News Candidate Generation with VQ-VAE** (FAccT 2026, `abstract`)

## Conversational & Interactive Search

Multi-turn search, clarification, exploratory search, and interactive IR interfaces.

- **Counts:** 18 total (16 academia, 0 industry track, 2 industrial lab, 0 engineering blog)
- **Trajectory:** 0.58% (2022–23) → 0.2% (2025–26) · **Plateauing** · **Academia-Led**

### Industrial Lab & Deployed Production Evidence
- **Can LLMs Really Help Query Understanding In Web Search? A Practical Perspective** (CIKM 2025 [Tencent], `title`)
- **Leveraging Generative Models for Real-Time Query-Driven Text Summarization in Large-Scale Web Search** (CIKM 2025 [Baidu], `title`)

### Academic Frontier Exemplars
- **(Everything You Never Knew You Needed To Know About) Rank-Biased Measurement For Web Search** (WWW 2026, `deep_essay`)
  - *Approach:* Use a mathematical model of how people browse results to assign weights: pages near the top matter more, and the weights follow a well-understood pattern.
- **Cognitive Style Shapes Search Behaviours: An fNIRS Study of Exploratory Search** (SIGIR 2026, `deep_essay`)
  - *Approach:* Measure how different thinking styles affect what people click and where they look, then design search pages that match each person's thinking style.
- **Evaluating Proactivity in Conversational Search through Anticipatory Retrieval** (SIGIR 2026, `deep_essay`)
  - *Approach:* Teach a conversational search system to predict what the user will want to search for next and proactively show relevant suggestions before they have to ask.
- **Orcheo: A Modular Full-Stack Platform for Conversational Search** (SIGIR 2026, `deep_essay`)
  - *Approach:* Release an open platform with 45 ready-made modules for understanding questions, ranking results, and generating answers, so researchers can quickly assemble and test full systems.

## Query Understanding & Intent

Query expansion, rewriting, classification, spell/intent modeling, and web document understanding.

- **Counts:** 44 total (43 academia, 0 industry track, 1 industrial lab, 0 engineering blog)
- **Trajectory:** 0.0% (2022–23) → 0.65% (2025–26) · **Mature** · **Academia-Led**

### Industrial Lab & Deployed Production Evidence
- **Powering Job Search at Scale: LLM-Enhanced Query Understanding in Job Matching Systems** (CIKM 2025 [LinkedIn], `title`)

### Academic Frontier Exemplars
- **AdaQE-CG: Adaptive Query Expansion for Web-Scale Generative AI Model and Data Card Generation** (WWW 2026, `deep_essay`)
  - *Approach:* Automatically hunt through papers for details by asking more specific follow-up questions, and borrow information from similar models to fill in gaps and complete the documentation.
- **Intent-Aware Neural Query Reformulation for Behavior-Aligned Product Search** (SIGIR 2025, `abstract`)
- **BOND: Bootstrapping From-Scratch Name Disambiguation with Multi-task Promoting** (WWW 2024, `abstract`)
- **From Tabs to Structures: Understanding and Supporting Web Page Management** (CHI 2026, `title`)
