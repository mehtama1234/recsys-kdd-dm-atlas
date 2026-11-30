# Foundation Models, Agents & Reasoning

> Large language models, post-training, autonomous tool-using agents, and structured reasoning.

- **Total records:** 1552 · **Maturity:** Breakout · **Lead signal:** Co-Evolving · **Industry share:** 17.5% · **Velocity (2025–26 vs 2022–23):** 2.41x
- **Top venues:** KDD (339), WWW (306), SIGIR (226), CIKM (202), FAccT (101)
- **Top industrial labs:** Alibaba (41), Amazon (34), Meta (30), Tencent (21), Google (20), Huawei (17)

## Subtheme Overview

| Subtheme | Records | 2022–23 Share | 2025–26 Share | Velocity | Industry % | Maturity | Lead |
|---|---:|---:|---:|---:|---:|---|---|
| LLM Post-Training & Alignment | 1053 | 3.5% | 14.39% | 4.07x | 18.9% | Breakout | Co-Evolving |
| Tool-Using & Analytical Agents | 51 | 0.15% | 0.75% | 4.0x | 33.3% | Scaling / Productionizing | Industry-Led |
| Multi-Agent Coordination & Simulation | 42 | 0.15% | 0.62% | 3.35x | 4.8% | Mature | Academia-Led |
| Structured Reasoning & QA | 245 | 3.07% | 3.24% | 1.05x | 13.5% | Mature | Co-Evolving |
| Domain & Scientific Foundation Models | 161 | 1.9% | 2.16% | 1.13x | 12.4% | Mature | Co-Evolving |

## LLM Post-Training & Alignment

Fine-tuning, RLHF, DPO, preference optimization, and parameter-efficient adaptation of LLMs.

- **Counts:** 1053 total (854 academia, 51 industry track, 144 industrial lab, 4 engineering blog)
- **Trajectory:** 3.5% (2022–23) → 14.39% (2025–26) · **Breakout** · **Co-Evolving**

### Industrial Lab & Deployed Production Evidence
- **AIGP: An LLM-Based Framework for Long-Term Value Alignment in E-Commerce Pricing** (KDD 2026 [Alibaba], `full_paper_review`)
- **Can Large Language Models Govern Themselves? A Technical, Ethical, and Governance Perspective** (WWW 2026 [Meta], `deep_essay`)
  - *Outcome:* The payoff is conceptual clarity for building and regulating autonomous language-model systems. Instead of answering yes or no to whether large language models can govern themselves, the paper gives a more useful split. They can perform som
  - *Limits:* The abstract presents a technical, ethical, and philosophical analysis, not an empirical demonstration that a specific architecture governs itself in deployment. It names mechanisms such as feedback loops, embedded const
- **D-Models and E-Models: Diversity-Stability Trade-offs in the Sampling Behavior of Large Language Models** (WWW 2026 [Huawei], `deep_essay`)
  - *Outcome:* The payoff is guidance for choosing and configuring language models in systems where generation probabilities become decision signals. The primary paper names Qwen-2.5 as a D-model example and Mistral-Small as an E-model example. It reports
  - *Limits:* The abstract supports a behavioral diagnosis, not a universal rule that one model family is always better. The results depend on the controlled simulations, the chosen downstream tasks, and the specific examples named, Q
- **Data-Driven Function Calling Improvements in Large Language Model for Online Financial QA** (WWW 2026 [Tencent], `deep_essay`)
  - *Outcome:* The payoff is a more usable online financial QA system. The model can draw on private financial APIs, so answers can be grounded in timely financial analysis and information rather than only broad pretraining. The pipeline also makes the sy
  - *Limits:* Several assumptions must hold. The private API functions must be well defined, useful for the questions users ask, and safe to expose through the QA system. The collected user-query samples must represent future users; i

### Academic Frontier Exemplars
- **On-Device Large Language Models for Sequential Recommendation** (WSDM 2026, `full_paper_review`)
  - *Approach:* Full-paper card: papers/od-llm-review.md. LC-Rec/LLaMA-7B compression preserves similar overall quality but loses on some metrics. Table 4 reports 5s GPU and 200s CPU per ten prompts; relative speedups do not establish m
- **VC-Soup: Value-Consistency Guided Multi-Value Alignment for Large Language Models** (WWW 2026, `deep_essay`)
  - *Approach:* Filter out preference examples that fight across different values, train separate models, then blend them by combining weights to balance all values.
- **TraceLLM: Evaluating and Exploring Large Language Models on Trace Analysis in Microservice-based Web Applications** (WWW 2026, `deep_essay`)
  - *Approach:* Train an AI system on examples of what broken versus working logs look like, so it can automatically find and explain faults in new traces.
- **DLLM-Searcher: Adapting Diffusion Language Model for Efficient Search Agents** (SIGIR 2026, `deep_essay`)
  - *Approach:* Use a faster AI model designed for parallel generation, train it heavily on agent tasks, and reorder reasoning steps so multiple tools can run together.

## Tool-Using & Analytical Agents

LLM agents that plan, call APIs/SQL/code tools, browse the web, and analyze data.

- **Counts:** 51 total (34 academia, 5 industry track, 8 industrial lab, 4 engineering blog)
- **Trajectory:** 0.15% (2022–23) → 0.75% (2025–26) · **Scaling / Productionizing** · **Industry-Led**

### Industrial Lab & Deployed Production Evidence
- **FDABench: A Benchmark for Data Agents on Analytical Queries over Heterogeneous Data** (KDD 2026 [Huawei], `full_paper_review`)
- **SOMIN: Agentic AI for Automating Professional Visibility and Countering Content Homogenization** (SIGIR 2026 [LinkedIn], `deep_essay`)
  - *Outcome:* The payoff is that professionals can maintain a high-quality, distinctive public presence without spending hours on marketing. This matters because visibility drives career trajectory, contracts, and influence. For researchers, it means you
  - *Limits:* The system depends on finding good retrieval examples—if the corpus is all generic content, the agent learns from generic. It also assumes that the model can be steered toward distinctiveness through prompting and planni
- **ATVG: Agentic System for Factually Grounded Travel Advertisement Video Generation** (SIGIR 2026 [Google, Meta], `deep_essay`)
  - *Outcome:* Testing on real cities shows that ATVG produces more coherent multi-scene videos with better factual accuracy than a simpler baseline. The system can generate travel ads from just a city name, demonstrating that careful agentic planning can
  - *Limits:* The system depends on finding good reference images; if images are missing or low-quality, grounding fails. It also depends on the video generator being able to follow detailed prompts; if the model is stubborn or prone 
- **EvoRec: A Unified Self-Evolving Agentic Recommender with Dynamic Reflection Trees** (arXiv 2026 [Kuaishou], `abstract`)

### Academic Frontier Exemplars
- **Bridging the Language Gap in Text-to-SQL: Adapting LLMs for Chichewa in a Low-Resource Setting** (SIGIR 2026, `deep_essay`)
  - *Approach:* Add efficient training on 400 hand-made Chichewa question examples, then combine it with the look-up-facts-first trick to lift accuracy from 42% to 53%.
- **Tool-Star: Empowering Multi-Tool Collaborative Web Agent via Reinforcement Learning** (SIGIR 2026, `deep_essay`)
  - *Approach:* Teach the AI agent by learning from examples of good tool chains, then reward it for picking smart sequences of tools.
- **SQL-Checker: Error Detection and Labeling for Text-to-SQL with Interpretability Analysis** (WWW 2026, `deep_essay`)
  - *Approach:* Build a specialized error-spotter trained on synthetic mistakes, then teach it to identify and label what went wrong so problems can be fixed automatically.
- **WebMall - A Multi-Shop Benchmark for Evaluating Web Agents** (SIGIR 2026, `deep_essay`)
  - *Approach:* Created a sandbox with four simulated online shops filled with real product data, then asked AI agents to do complex tasks like comparing prices across stores and finding substitute items.

## Multi-Agent Coordination & Simulation

Multi-agent debate, collaboration, role-playing, and emergent social/economic simulation.

- **Counts:** 42 total (40 academia, 1 industry track, 1 industrial lab, 0 engineering blog)
- **Trajectory:** 0.15% (2022–23) → 0.62% (2025–26) · **Mature** · **Academia-Led**

### Industrial Lab & Deployed Production Evidence
- **StarVerus: LLM-Powered Multi-Agent Collaboration for Industrial Rust Code Verification Automation** (KDD 2026 [Alibaba], `title`)
- **DECKBench: Benchmarking Multi-Agent Frameworks for Academic Slide Generation and Editing** (KDD 2026 [Huawei], `title`)

### Academic Frontier Exemplars
- **Belief-Driven Multi-Agent Collaboration via Approximate Perfect Bayesian Equilibrium for Social Simulation** (WWW 2026, `deep_essay`)
  - *Approach:* Agents track changing beliefs about each other's skills and automatically switch between teamwork and critical challenge, using game theory to make choices that don't lead to stuck conversations.
- **CSMAD: Hallucination Detection via Multi-Agent Debate with NLI-Verified Contradictory Statements** (SIGIR 2026, `deep_essay`)
  - *Approach:* Have multiple AI judges evaluate both a claim and its opposite, swapping reasoning when they disagree, so they catch false statements through genuine disagreement instead of fake conflict.
- **QChunker: Learning Question-Aware Text Chunking for Domain RAG via Multi-Agent Debate** (WWW 2026, `deep_essay`)
  - *Approach:* Treat breaking text into chunks as a puzzle: ask questions first to decide where to cut, check if cuts make logical sense, and fill in missing links between pieces.
- **MACA: A Multi-Agent Cognitive Adaptation Framework for Human–Agent Collaborative Decision Making** (WWW 2026, `deep_essay`)
  - *Approach:* Watch your facial expressions and eyes to detect confusion in real time, then have AI assistants slow down, simplify, or give different kinds of help.

## Structured Reasoning & QA

Chain-of-thought, mathematical/logical reasoning, complex QA, and hallucination reduction.

- **Counts:** 245 total (212 academia, 7 industry track, 21 industrial lab, 5 engineering blog)
- **Trajectory:** 3.07% (2022–23) → 3.24% (2025–26) · **Mature** · **Co-Evolving**

### Industrial Lab & Deployed Production Evidence
- **Retain to Refine: Adaptive Online Question Answering via Query Routing and Long-Short Memory** (KDD 2026 [Baidu], `deep_essay`)
  - *Outcome:* Production QA systems can answer simple queries with minimal latency (seconds or less) while still reasoning carefully on complex queries. Noisy or outdated retrieval results have less impact because validation catches most errors. Users re
  - *Limits:* The approach assumes that query difficulty can be predicted accurately from the question alone; truly adversarial queries designed to mislead the classifier could evade routing. Long-term and short-term memory separation
- **Click-to-Ask: An AI Live Streaming Assistant with Offline Copywriting and Online Interactive QA** (WWW 2026 [ByteDance, Google], `deep_essay`)
  - *Outcome:* The payoff is a more usable live-selling workflow. Before the show, streamers spend less time turning scattered product material into promotional language. During the show, they can answer viewer questions promptly by clicking on them, inst
  - *Limits:* Several assumptions must hold. The offline product information has to be accurate and complete enough that structured data can support trustworthy answers. Compliance rules must be represented well; otherwise generated p
- **Peerispect: Claim Verification in Scientific Peer Reviews** (SIGIR 2026 [Google], `deep_essay`)
  - *Outcome:* The payoff is fairer and more rigorous peer review. Reviewers are more likely to be held accountable for claims unsupported by the work. Authors can quickly identify and respond to unfounded objections with specific evidence. Program commit
  - *Limits:* The system depends on the claims being explicitly stated in the review; if a reviewer makes an implicit assumption, the system may miss it. It also depends on the paper being clear and the evidence being retrievable; if 
- **Answer First, Evidence Second? Uncovering Hidden Risks in Well-Structured AI Search Summaries** (SIGIR 2026 [Google], `deep_essay`)
  - *Outcome:* One in three summaries are factually wrong. Among errors most occur even when correct sources were right there to cite. Citations contradict each other in one-third of summaries and this problem worsens as more sources are piled on. This re
  - *Limits:* The abstract does not explain how factual correctness was determined or who judged whether sources support claims, raising questions about inter-rater reliability. The evaluation is on MS MARCO; generalization to other s

### Academic Frontier Exemplars
- **Matrix as Plan: Structured Logical Reasoning with Feedback-Driven Replanning** (WWW 2026, `deep_essay`)
  - *Approach:* Organize reasoning as a matrix of steps with explicit links, verify the whole plan at once, and automatically fix broken steps rather than restarting.
- **Reasoning in Trees: Improving Retrieval-Augmented Generation for Multi-Hop Question Answering** (WWW 2026, `deep_essay`)
  - *Approach:* Build a logical tree of the question's structure first to identify core queries and known facts, then search systematically to prevent error buildup.
- **SciCheck: Reasoning Distillation for Biomedical Claim Verification** (SIGIR 2026, `deep_essay`)
  - *Approach:* Train a small AI on reasoning steps from a bigger AI, mixing web evidence with perfect data, so it fact-checks without huge compute.
- **Resisting Manipulative Bots in Meme Coin Copy Trading: A Multi-Agent Approach with Chain-of-Thought Reasoning** (WWW 2026, `deep_essay`)
  - *Approach:* Use an AI with reasoning skills to spot fake trading signals and choose which trades are real, so followers copy winners instead of schemes.

## Domain & Scientific Foundation Models

Foundation models specialized for science, healthcare, finance, code, and web ecosystems.

- **Counts:** 161 total (141 academia, 3 industry track, 15 industrial lab, 2 engineering blog)
- **Trajectory:** 1.9% (2022–23) → 2.16% (2025–26) · **Mature** · **Co-Evolving**

### Industrial Lab & Deployed Production Evidence
- **Balanced Anomaly-guided Ego-graph Diffusion Model for Inductive Graph Anomaly Detection** (KDD 2026 [Microsoft], `deep_essay`)
  - *Outcome:* Fraud detection systems can now reliably identify novel fraud patterns on dynamic networks without retraining. Banks can detect money laundering rings as they form. Social platforms can detect coordinated inauthentic behavior as it spreads.
  - *Limits:* The ego-graph diffusion model assumes anomalous nodes have consistent local structure; if anomalies are heterogeneous or context-dependent, the model cannot generalize. Curriculum learning introduces hyperparameters—when
- **Mapping Emerging Climate Misinformation Playbooks in the Global South** (FAccT 2026 [Google], `abstract`)
- **Can Open-Weight Models Compete on Financial Text Comprehension?** (arXiv 2026 [Alibaba], `abstract`)
- **Connecting Energy Use to Scientific Output with Science per Joule** (EngineeringBlog 2026 [NVIDIA], `abstract`)
  - *Limits:* Engineering blog post; metrics and architectures are company-reported without independent replication.

### Academic Frontier Exemplars
- **BeLink: Biomedical Entity Linking meets Generative Re-Ranking** (SIGIR 2026, `deep_essay`)
  - *Approach:* Retrain smaller open-source models to quickly rank and pick the right candidate from a shortlist instead of searching from scratch.
- **BioCLEAR Benchmark for Biomedical Text Simplification** (SIGIR 2026, `deep_essay`)
  - *Approach:* Build a collection of scientific abstracts paired with their plain-language versions so AI systems can learn to translate jargon into everyday explanations anyone can understand.
- **Communication-efficient Federated Graph Classification via Generative Diffusion Modeling** (KDD 2026, `deep_essay`)
  - *Approach:* Generative diffusion models on each client capture local graph distributions, shared with server, then generate synthetic graphs.
- **ReToP: Learning to Rewrite Electronic Health Records for Clinical Prediction** (WSDM 2026, `deep_essay`)
  - *Approach:* Train an AI system to rewrite messy records into cleaner versions, aligned with what doctors care about, using generated examples to guide the rewriting.
