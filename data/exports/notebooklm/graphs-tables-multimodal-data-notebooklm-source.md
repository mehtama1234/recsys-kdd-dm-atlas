# recsys-kdd-dm-atlas — Why do messy tables, links, and photos break plain text readers?

# Deep First-Principles Survey: Why do messy tables, links, and photos break plain text readers?

> **Wave:** 1 · **Topic Slug:** `graphs-tables-multimodal-data` · **Domain:** `recsys-kdd-dm-atlas` · **Fundamental Limit:** `sample_support` · **Verified Corpus Records:** 1,308
> **Pinned Local Sources:** `reports/pillars/data-graphs-representations.md`, `data/dossiers.json`, `data/trends.json`, `data/industrial_production_registry.json`, `data/exports/lab-verification-results.json`, `packets/**/*.json`

## 1. Executive Framing & 2022–2026 Landscape

**Everyday puzzle:** Why can't a plain text reader handle spreadsheets, evolving networks, and product photos on its own when local labels are scarce?

Spreadsheets hide meaning in sharp column cutoffs, networks hide meaning in multi-step links, and photos show style that short titles omit. When local labels are scarce, sharing pre-trained graph, table, and visual structures supplies signal right away — provided messy duplicates are cleaned first.

| Subtheme | Records | 2022–23 Share | 2025–26 Share | Velocity | Industry % | Maturity | Lead |
| --- | ---: | ---: | ---: | ---: | ---: | --- | --- |
| Graph Foundation Models | 29 | 0.29% | 0.36% | 1.21x | 3.4% | Mature | Academia-Led |
| Knowledge Graphs & Reasoning | 116 | 1.75% | 1.5% | 0.86x | 5.2% | Mature | Academia-Led |
| Heterogeneous & Dynamic Graphs | 640 | 9.93% | 8.19% | 0.83x | 8.6% | Mature | Academia-Led |
| Tabular Learning & Foundation Models | 81 | 2.04% | 0.87% | 0.44x | 19.8% | Plateauing | Co-Evolving |
| Entity Resolution & Data Quality | 55 | 1.46% | 0.63% | 0.45x | 9.1% | Plateauing | Academia-Led |
| Multimodal & Cross-Modal Representations | 387 | 4.09% | 5.21% | 1.27x | 14.5% | Scaling / Productionizing | Co-Evolving |

## 2. Subtheme-by-Subtheme Deep Dive (Academia vs. Industrial Labs vs. Production)

### Graph Foundation Models (`graph-foundation-models`)

- **Definition:** Pre-trained or transferable graph neural architectures generalizing across tasks and graph domains.
- **Counts & Trajectory:** **29** records (28 academia, 0 industry track, 1 industrial lab, 0 engineering blog) · Share: **0.29% → 0.36%** (1.21x) · **Mature** · **Academia-Led**
- **Fundamental Limit (`sample_support`):** Training per-graph hits a sample_support limit: small or newly launched networks lack enough labeled nodes to separate real community structure from noise.
- **Plain-Language Mechanism:** Train one reader on many past maps first so it learns common shapes and text hints. When a new map arrives with few labels, it reuses those shared patterns instead of starting blind. *This helps when the new map obeys similar link rules and has readable labels. If the new map uses secret codes or totally different link rules, starting fresh can match it.*
- **What Changed:** Graph models pre-train across many networks using shared text-attributed node encoders and prompt templates instead of training a separate GNN from scratch for every new graph.
- **Simple Picture:** An experienced city planner arriving in a new town recognizes bottlenecks and neighborhoods from street shapes right away, instead of waiting years to count traffic on every corner.
- **Disproof Test:** Compare a pre-trained graph foundation model against a small task-specific GNN on a graph whose node features have no text meaning and whose edge rules differ sharply from pre-training graphs; if transfer gives zero lift or negative transfer, the shared-structure assumption fails.
- **Industrial Lab & Deployed Production Evidence:**
  - **Neighbor-enhanced Graph Pre-training and Prompt Learning Framework for Fraud Detection** (CIKM 2025 [Tencent], `title`)
- **Academic Frontier Exemplars:**
  - **Text-attributed Graph Condensation via Text Selection and Attribute Matching** (WWW 2026, `deep_essay`)
    - *Approach & qualification:* Compress both the text and connections by picking key text pieces and matching similar connections, shrinking datasets to 1% size without losing learning accuracy.
  - **Towards Graph Foundation Model: Node Feature Transfer Invariant Modeling on General Graphs** (WWW 2026, `deep_essay`)
    - *Approach & qualification:* They identified what stays the same about node features across all graphs and trained a foundation model that transforms any graph into a shared format for knowledge transfer.
  - **ParaFormer: A Generalized PageRank Graph Transformer for Graph Representation Learning** (WSDM 2025, `abstract`)

### Knowledge Graphs & Reasoning (`knowledge-graphs-reasoning`)

- **Definition:** Knowledge graph completion, multi-hop reasoning, schema induction, and KG-grounded inference.
- **Counts & Trajectory:** **116** records (110 academia, 1 industry track, 4 industrial lab, 1 engineering blog) · Share: **1.75% → 1.5%** (0.86x) · **Mature** · **Academia-Led**
- **Fundamental Limit (`information`):** Unstructured text hits an information limit: rare facts separated across different documents lose their exact relational chain inside compressed model weights.
- **Plain-Language Mechanism:** Store key facts as named links in a web so the system can walk a clear path from clue to clue. Walking explicit links lets it check every step instead of guessing from memory. *This works when the important links are actually recorded and kept current. If key links are missing or outdated, the path breaks before reaching the answer.*
- **What Changed:** Systems store facts as typed entity-relation triples and traverse multi-hop paths (often paired with language models) instead of relying solely on unstructured text memorization.
- **Simple Picture:** Instead of trying to remember every family tie from scattered stories, you draw a family tree so anyone can trace who is whose cousin in three steps and check every link.
- **Disproof Test:** Test on queries where the needed relation is missing or mislabeled in the graph; if incomplete edges block valid answers more often than text retrieval misses them, graph structure alone is insufficient.
- **Industrial Lab & Deployed Production Evidence:**
  - **Improving Enzyme Prediction with Chemical Reaction Equations by Hypergraph-Enhanced Knowledge Graph Embeddings** (KDD 2026 [Amazon, Meituan], `deep_essay`)
    - *Reported outcome:* The payoff is accurate prediction of enzyme-substrate interactions for new reactions. Metabolic engineers can screen computationally-predicted pairs before expensive wet-lab experiments, prioritizing high-confidence candidates and reducing costs. This accelerates the design of ce
    - *Stated limits:* The method assumes hypergraph structure (reactions with multiple participants) is present in the data. For reactions involving only one substrate and one product, hypergraph advantages over pairwise models diminish. The paper is trained on curated reaction dat
  - **Ontology-Driven Observability: Building an End-to-End Knowledge Graph at Netflix Scale** (EngineeringBlog 2026 [Netflix], `title`)
    - *Stated limits:* Engineering blog post; metrics and architectures are company-reported without independent replication.
  - **GraTAG: Production AI Search via Graph-Based Query Decomposition and Triplet Aligned Generation with Rich Multimodal Representations** (KDD 2026, `title`)
- **Academic Frontier Exemplars:**
  - **CompTox Ontology: Leveraging Knowledge Graphs for PFAS Monitoring and Decision-Making** (WWW 2026, `deep_essay`)
    - *Approach & qualification:* Build a structured catalog of these chemicals with their properties, names in multiple languages, and links to safety data so anyone can search and compare.
  - **DSTAG: A Semantic Tag-Enhanced Dual-Graph Convolutional Network for Temporal Knowledge Graph Completion** (WWW 2026, `deep_essay`)
    - *Approach & qualification:* Add descriptive labels to facts using an AI system that reads text, then build a double system—one tracks how relations change, and feeds that into another that tracks how items change, together.
  - **OntoEL: Neuro-Symbolic Biomedical Entity Linking with Differentiable Fuzzy EL&#8869; Reasoning** (SIGIR 2026, `deep_essay`)
    - *Approach & qualification:* Add medical rules into the AI's thinking so it can say 'No, that's the wrong disease' when similar words could match multiple diseases.

### Heterogeneous & Dynamic Graphs (`heterogeneous-dynamic-graphs`)

- **Definition:** Graph mining, GNNs, hypergraphs, clustering, and representation learning on evolving or multi-typed networks.
- **Counts & Trajectory:** **640** records (585 academia, 17 industry track, 38 industrial lab, 0 engineering blog) · Share: **9.93% → 8.19%** (0.83x) · **Mature** · **Academia-Led**
- **Fundamental Limit (`feedback_or_delay`):** Real networks hit a feedback_or_delay limit: edges arrive continuously over time, so static snapshots mix stale relationships with fresh shifts and blur causal order.
- **Plain-Language Mechanism:** A frozen map mixes stale links with fresh ones and lumps different link types together. Tracking the exact time and type of each link keeps the order straight so recent shifts are not drowned out. *This matters when links change quickly or mean different things. On a network that barely changes, a simple static map works just as well.*
- **What Changed:** Graph learners explicitly model multiple node/edge types and time-stamped edge streams rather than flattening a network into one static, single-type adjacency snapshot.
- **Simple Picture:** A traffic map that averages rush hour and midnight together into one picture hides every jam; keeping time stamps and separating cars from trains shows what is actually moving right now.
- **Disproof Test:** Evaluate on a slowly changing single-type network (such as a static road grid): if a time-aware multi-type graph model adds overhead without beating a static GNN, dynamic heterogeneity is not the bottleneck.
- **Industrial Lab & Deployed Production Evidence:**
  - **IACLR: Intention Alignment via Contrastive Learning for Bipartite Graph Recommendation** (WWW 2026 [Amazon], `deep_essay`)
    - *Reported outcome:* The payoff is a recommender that is less dependent on direct observed edges. The abstract reports that IACLR outperforms strong graph-based methods on benchmark datasets including Amazon-books and Yelp, and presents the method as useful for academic paper recommendations, e-comme
    - *Stated limits:* Several assumptions must hold. The added intent nodes must correspond to real shared behavioral or semantic patterns, not just convenient clusters created by the training process. The multiple data views must preserve the same underlying interests; if a view d
  - **DIGEST: Dynamic Graph Refinement with Dual Contrastive Semantic Transfer for Multimodal Recommendation** (SIGIR 2026 [Amazon], `deep_essay`)
    - *Reported outcome:* The payoff is more accurate recommendations because the system uses multiple information sources while filtering out noise. For an e-commerce platform, this means users see items they are more likely to purchase. The system is also more robust to sparse interaction data: new item
    - *Stated limits:* The method assumes that noisy edges can be identified by whether they lead to prediction errors; if an edge is noisy but still leads to correct predictions, it will not be downweighted. The approach assumes that interaction-based and modality-based similarity 
  - **Pre-training Language Model for Friend Recommendation: A Case Study of Large Social Graph** (WSDM 2026 [Meta], `deep_essay`)
    - *Reported outcome:* The payoff is a friend recommendation system that can use richer evidence inside a massive social network while staying close to production needs. The abstract says the model captures both local structure and semantic content within second-degree connections, uses pre-trained tra
    - *Stated limits:* The abstract leaves several assumptions open. It does not specify which PYMK features are used, how candidates are sampled, what labels define successful training, or how much of the gain comes from semantic content versus local graph structure. The method ass
- **Academic Frontier Exemplars:**
  - **TDHGNN: A Temporal Directed Hypergraph Neural Network for Bitcoin Fraud Detection** (SIGIR 2026, `deep_essay`)
    - *Approach & qualification:* Build a system that learns patterns from how accounts interact over time, treating each interaction as part of a larger web of connections.
  - **Heterophily-Agnostic Hypergraph Neural Networks with Riemannian Local Exchanger** (WWW 2026, `deep_essay`)
    - *Approach & qualification:* Use curved geometry to let the system adjust its learning method depending on the local area, working equally well whether similar or dissimilar things sit next to each other.
  - **Invariant Learning on Heterogeneous Graphs via Subgraph Environment Inference** (WWW 2026, `deep_essay`)
    - *Approach & qualification:* Spot hidden sub-patterns within the graph that cause false correlations, then blend multiple experts to find rules that hold true across different situations and data sources.

### Tabular Learning & Foundation Models (`tabular-learning-foundation-models`)

- **Definition:** Supervised, in-context, and foundation models for structured relational and tabular datasets.
- **Counts & Trajectory:** **81** records (65 academia, 5 industry track, 11 industrial lab, 0 engineering blog) · Share: **2.04% → 0.87%** (0.44x) · **Plateauing** · **Co-Evolving**
- **Fundamental Limit (`information`):** Structured tables hit an information limit: crucial meaning lives in sharp column boundaries and joint combinations across columns that vanish when columns are read independently.
- **Plain-Language Mechanism:** Spreadsheets hide their meaning in sharp cutoffs and pairs of columns read together. Models built for tables check exact column pairs and cutoffs directly instead of blurring rows into loose text. *This matters most when a table has strict numeric cutoffs or small row counts. When columns are mostly free-form text, a plain text reader can match it.*
- **What Changed:** Tabular foundation models and structured cross-feature networks learn explicit feature interactions and in-context table priors rather than treating table rows as plain text or independent flat numbers.
- **Simple Picture:** Checking whether a loan is safe requires reading income and debt together at an exact cutoff, not skimming each column alone as a fuzzy paragraph.
- **Disproof Test:** Compare a tabular foundation model against gradient-boosted trees on large high-cardinality tables with shifting schemas; if boosted trees match or beat it at a fraction of serving cost, tabular pre-training adds no net value there.
- **Industrial Lab & Deployed Production Evidence:**
  - **Deep Situation-Aware Interaction Network for Click-Through Rate Prediction** (arXiv 2026 [Meituan], `abstract`)
  - **Topology-Masked Unified Backbone for Joint Feature Interaction and Multi-Domain Sequence Modeling** (arXiv 2026 [Tencent], `abstract`)
  - **UniCon: A Unified Context-Centric Modeling Paradigm for CTR Prediction** (arXiv 2026 [Meituan], `abstract`)
- **Academic Frontier Exemplars:**
  - **MultiTab: A Comprehensive Benchmark Suite for Multi-Dimensional Evaluation in Tabular Domains** (KDD 2026, `full_paper_review`)
    - *Approach & qualification:* MultiTab supports regime-aware benchmarking, with limits from data selection, preprocessing, heuristic subgroup thresholds, HPO choices, and model vintage. Appendix F acknowledges missing dimensions including temporal drift and label noise. A useful extension 
  - **HE-DeepFM: An FHE Inference System for CTR Prediction with Efficient FM Interactions** (SIGIR 2026, `deep_essay`)
    - *Approach & qualification:* Use mathematical encryption so predictions happen on secret encrypted data, with no one able to read the user information—keeping both accuracy and privacy.
  - **Multi-Branch Cooperation Networks for Enhanced Click-Through Rate Prediction in Large-Scale E-Commerce Search** (WWW 2026, `deep_essay`)
    - *Approach & qualification:* Use multiple separate neural networks that each learn different patterns, then have them teach and correct each other to work together and predict clicks better.

### Entity Resolution & Data Quality (`entity-resolution-data-quality`)

- **Definition:** Data cleaning, deduplication, entity alignment, missing-data imputation, and dataset curation.
- **Counts & Trajectory:** **55** records (50 academia, 1 industry track, 4 industrial lab, 0 engineering blog) · Share: **1.46% → 0.63%** (0.45x) · **Plateauing** · **Academia-Led**
- **Fundamental Limit (`information`):** Raw enterprise and web data hits an information limit: when the same person, store, or product appears under five spellings with missing fields, downstream learners receive fractured, contradictory evidence.
- **Plain-Language Mechanism:** When one person is split across three messy records, each record looks incomplete and sends mixed signals. Checking and merging matching records first gives every later step one clean history. *This pays off whenever data comes from many messy feeds. If every record already shares one strict ID, merging adds risk of wrong matches for no gain.*
- **What Changed:** Pipelines pair blocking, schema matching, and learned entity alignment (including LLM-assisted verification) to merge duplicate records and repair missing fields before downstream modeling.
- **Simple Picture:** If a doctor keeps three separate folders for 'J. Smith', 'John Smith', and 'Johnny Smith', nobody sees the full allergy history until the folders are merged into one chart.
- **Disproof Test:** Measure downstream ranking or forecasting metrics before and after entity deduplication on a clean, single-ID dataset; if duplicate rates are near zero, extra resolution steps add latency and false-merge risk without lifting downstream quality.
- **Industrial Lab & Deployed Production Evidence:**
  - **Shift-Resilient Diffusive Imputation for Variable Subset Forecasting** (WWW 2026 [Meta], `deep_essay`)
    - *Reported outcome:* The payoff is a forecasting system that can operate when real web-scale data collection is incomplete and changing. The abstract reports experiments on four datasets and says SRDI outperforms existing methods. The practical capability is more specific than general accuracy: it ca
    - *Stated limits:* The claims depend on the decomposition being meaningful: there must be some stable pattern to reuse and some variant pattern that can be learned from the available window. If every relationship among variables changes unpredictably, invariant structure may be 
  - **A Deployed Cohort-Aware Counterfactual Imputation Pipeline for Measuring Staggered Rollouts Under Extreme Seasonality: Evidence from Affirm's BNPL Platform** (KDD 2026, `title`)
  - **Causal Effect Estimation under Informative Censoring: A Multiple-Imputation Approach with Shadow Calibration** (KDD 2026 [Alibaba], `title`)
- **Academic Frontier Exemplars:**
  - **Not All Imputations are Trustworthy: An Uncertainty-aware Multi-modal Entity Alignment Framework** (SIGIR 2026, `deep_essay`)
    - *Approach & qualification:* Estimate how trustworthy each guess is, then use that confidence to weight the guess—ignoring dubious guesses and trusting obvious ones when matching people.
  - **SynSym: A Synthetic Data Generation Framework for Psychiatric Symptom Identification** (KDD 2026, `deep_essay`)
    - *Approach & qualification:* Use LLMs to generate synthetic training data with clinical plausibility: expand symptoms into sub-concepts, vary linguistic style, and respect co-occurrence patterns.
  - **FSDI: Frequency-Shaped Diffusion For Time-Series Imputation** (WWW 2026, `deep_essay`)
    - *Approach & qualification:* Instead of injecting noise uniformly, we adjust the noise strength separately for each frequency so it matches how energy is actually distributed in the real data.

### Multimodal & Cross-Modal Representations (`multimodal-cross-modal-representations`)

- **Definition:** Joint text, image, video, audio, and structured-item encoders and contrastive alignment.
- **Counts & Trajectory:** **387** records (331 academia, 11 industry track, 45 industrial lab, 0 engineering blog) · Share: **4.09% → 5.21%** (1.27x) · **Scaling / Productionizing** · **Co-Evolving**
- **Fundamental Limit (`information`):** Text-only or ID-only pipelines hit an information limit: a photo or short video contains decisive taste signals that are never written down in a five-word title.
- **Plain-Language Mechanism:** Short titles leave out visual style, color, and mood clues that people notice right away. Putting photos, sound, and words onto one shared map lets the system match what people actually see. *This helps when look or sound drives the choice, such as clothes, videos, or music. For plain technical parts defined by exact specs, photos add cost without useful clues.*
- **What Changed:** Models align images, video, audio, text, and interaction signals into a shared representation space via contrastive or vision-language pre-training instead of relying on text titles or item IDs alone.
- **Simple Picture:** Trying to buy a jacket from a five-word receipt line ('blue coat size M') hides the fabric, cut, and color shade that you see in one glance at a photo.
- **Disproof Test:** Test multimodal features against text-plus-ID baselines on items whose visual packaging carries little preference signal (e.g., standardized industrial parts or pure code snippets); if visual encoders add serving cost without lifting recall, multimodal fusion is unnecessary there.
- **Industrial Lab & Deployed Production Evidence:**
  - **PinSage & Visual-Language Multimodal Representation Learning at Pinterest** (KDD 2024 [Pinterest], `deployed_system`)
    - *Reported outcome:* Pinterest reported improved retrieval recall, cold-start coverage, and lower minimum detectable effects using VLM-augmented evaluation.
    - *Stated limits:* Embedding refresh cost and judge-calibration drift require periodic human-labeled anchor audits.
  - **Structural and Disentangled Adaptation of Large Vision Language Models for Multimodal Recommendation** (SIGIR 2026 [Amazon], `deep_essay`)
    - *Reported outcome:* On real recommendation benchmarks, the method improves hit rate (whether the correct item appears in the top-k results) by 6.15% and ranking quality (NDCG, discounted cumulative gain normalized) by 8.64% compared to baselines. On long-tail items—products with few ratings, often i
    - *Stated limits:* The method assumes intra-modal structure is stable and predictive of ranking quality. If images and text communicate different signals (e.g., an image is misleading while text is accurate), using intra-modal structure as a teacher may reinforce the wrong align
  - **1st Workshop on Applied AI and Multimodal Visualization Technologies (AAIMVT 2026)** (WWW 2026 [Google], `deep_essay`)
    - *Reported outcome:* The payoff is a clearer research agenda for applied AI systems that must be used through the web and understood by humans. The abstract reports six concrete contribution areas: privacy-preserving speech synthesis, cybersecurity ontology visualization, harmful-meme detection with 
    - *Stated limits:* The abstract supports the workshop's scope and examples, but it does not prove that any individual system is accurate, private, usable, or reliable in deployment. Because this is a workshop paper, many details remain outside the summary: datasets, user studies
- **Academic Frontier Exemplars:**
  - **Label-Free Contrastive Learning for Open-World Multimodal Social Event Detection** (WSDM 2026, `deep_essay`)
    - *Approach & qualification:* Build stronger photo-text pairs from raw social media by describing what the photos show and what events they depict, then learn without labels.
  - **Breaking Cross-modal Alignment in Embodied Intelligence: A Multimodal Adversarial Attack Framework for Vision-Language-Action Models** (WWW 2026, `deep_essay`)
    - *Approach & qualification:* Inject careful, hard-to-spot changes into images that break how the AI links vision to instructions, while keeping the tampering invisible to humans.
  - **MCRec: Few-Shot Multimodal Cover Recommendation via User Interest Profiles** (WWW 2026, `deep_essay`)
    - *Approach & qualification:* Use vision and language systems together to understand what pictures appeal to each person, then pick covers that fit their taste.

## 3. Curated Deployed Industrial Systems

### PinSage & Visual-Language Multimodal Representation Learning at Pinterest (Pinterest · KDD 2024)
- **Problem:** Billion-scale visual discovery graphs combine rich imagery, user boards, and sparse text that pure ID models cannot generalize across.
- **Approach:** Combines web-scale random-walk GNNs (PinSage/ItemSage) with unified multimodal vision-language embeddings and VLM-assisted evaluation.
- **Author-Reported Production Outcome:** Pinterest reported improved retrieval recall, cold-start coverage, and lower minimum detectable effects using VLM-augmented evaluation.
- **Operational & Transfer Limits:** Embedding refresh cost and judge-calibration drift require periodic human-labeled anchor audits.

## 4. Audited Full-Paper Reviews & Methodological Qualifications

### MultiTab: Conditional Evidence for Tabular Model Selection (KDD 2026)
- **Source:** `../recsys-kdd-research/papers/multitab-review.md` (SHA-256 `f30f7c4a3407`) · **Limit:** `sample_support`
- **Plain Takeaway:** No single model wins on every table. Grouping results by table traits shows which model fits which kind of data, while reminding you that cleaning steps and which rivals are included can shift the ranks. *Test-suite lessons carry over only when your real table matches the cleaned test setup. If your table has heavy missing entries that the test suite dropped, test on your raw data directly.*
- **What Changed:** MultiTab benchmarked 13 tabular models across 196 datasets grouped by seven dataset-characteristic axes, distinguishing feature-interaction models from sample-similarity models after cleaning missing columns.
- **Disproof / Qualification Test:** Add or remove one strong comparator or retain heavily missing raw columns without quantile preprocessing; if normalized relative rankings shift, model selection is strictly conditional on preprocessing and comparator set.

## 5. Zero-GPU Verification Lab (Deterministic Reproducible Proof)

- **Lab ID:** `lab03_graphs_tables_multimodal_data` (`labs/lab03_graphs_tables_multimodal_data.py`, `passed: True`)
- **Fundamental Limit Tested:** `sample_support`
- **Measured Metrics (Seed 42):** `{"dirty_split_id_top50_recall_pct": 16.0, "dedup_plus_visual_prior_top50_recall_pct": 44.0}`
- **Verified Takeaway:** Merging 3x split duplicate records and fusing a visual prior lifted Top-50 scarce-label recall from 16.0% to 44.0%.

## 6. Synthesis Boundaries & What Evidence Does Not Establish

- **Counterexample / Boundary:** MultiTab's 196-dataset audit shows no single tabular model wins everywhere, and normalized scores shift with comparator lists and missing-column removal; visual encoders add cost without value on standardized industrial parts.
- **What local evidence does not establish:** MultiTab's conditional rankings depend on removing heavily missing columns and applying quantile preprocessing; performance on dirty uncleaned tables must be verified locally.
- **Falsification / Disproof Test:** Compare a pre-trained graph or tabular foundation model against tuned gradient-boosted trees on messy raw tables with 40% missing entries or graphs whose link rules invert pre-training norms; if simple trees win or transfer turns negative, pre-training assumptions failed.

---

# Why do messy tables, links, and photos break plain text readers?

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** table, links, photo, clean, scarce, shared

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** Why can't a plain text reader handle spreadsheets, evolving networks, and product photos on its own when local labels are scarce?

Spreadsheets hide meaning in sharp column cutoffs, networks hide meaning in multi-step links, and photos show style that short titles omit. When local labels are scarce, sharing pre-trained graph, table, and visual structures supplies signal right away — provided messy duplicates are cleaned first.

## 5-Rung Why-Ladder (Fundamental Limit: `sample_support`)
1. **What changed:** Data representation pipelines combine pre-trained graph foundation models, typed dynamic/knowledge graphs, structured tabular cross-feature networks (MultiTab), entity resolution, and multimodal vision-language encoders (Pinterest PinSage/VLM).
2. **Why it helps:** Pre-trained graph and visual representations transfer structural and aesthetic cues to newly launched domains with few local labels, while structured table models preserve sharp numeric cutoffs and cross-column pairs.
3. **Why that matters:** Real enterprise data hits a sample_support limit: newly launched networks, rare entities, and niche visual catalogs lack enough local labeled examples to learn from scratch, while dirty duplicate records fracture available counts.
4. **Simple picture:** Trying to judge a house from three scattered, half-empty index cards without a photo, street map, or combined price-per-square-foot table hides what matters most.
5. **What would disprove it:** Compare a pre-trained graph or tabular foundation model against tuned gradient-boosted trees on messy raw tables with 40% missing entries or graphs whose link rules invert pre-training norms; if simple trees win or transfer turns negative, pre-training assumptions failed.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** A seasoned doctor arriving at a small rural clinic recognizes rare patterns immediately from thousands of past charts and X-rays despite scarce local records.
- **Where the analogy breaks:** Human anatomy stays constant across clinics, whereas two networks (say, a citation graph and a fraud ring) can obey opposite link rules where borrowed weights mislead.
- **Boundary / counterexample:** MultiTab's 196-dataset audit shows no single tabular model wins everywhere, and normalized scores shift with comparator lists and missing-column removal; visual encoders add cost without value on standardized industrial parts.
- **Transfer puzzle:** A home-goods marketplace expands into a new country with almost no past sales labels, duplicate seller listings, and generic two-word titles like 'wood lamp'. *Which three representation steps unlock cold-start matching, and what could still cause transfer to fail?*
  - *Strong answer:* Deduplicate split seller listings, apply multimodal image-text alignment to capture visual style omitted by generic titles, and transfer cross-country priors to overcome scarce local labels (sample_support) — while guarding against negative transfer if local tastes/sizes differ.
  - *Common misconception:* Assumes waiting for more clicks or using a bigger text-only model on two-word titles solves scarce local labels.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **Graph Foundation Model / Text-Attributed Graph** (shared map reader trained across many networks), **Entity Resolution** (merging duplicate records into one clean history), **Cross-Modal Alignment (PinSage / VLM)** (putting photos, boards, and words on one shared map)
- **Source:** `research/deep-surveys/graphs-tables-multimodal-data.md` (SHA-256: `a1ce9021cccbefaa…`)
- **What proof does not establish:** MultiTab's conditional rankings depend on removing heavily missing columns and applying quantile preprocessing; performance on dirty uncleaned tables must be verified locally.
