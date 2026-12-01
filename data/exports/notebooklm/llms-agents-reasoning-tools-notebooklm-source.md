# recsys-kdd-dm-atlas — Why should language agents call exact tools and check middle steps instead of guessing?

# Deep First-Principles Survey: Why should language agents call exact tools and check middle steps instead of guessing?

> **Wave:** 1 · **Topic Slug:** `llms-agents-reasoning-tools` · **Domain:** `recsys-kdd-dm-atlas` · **Fundamental Limit:** `boundary_constraint` · **Verified Corpus Records:** 1,552
> **Pinned Local Sources:** `reports/pillars/foundation-models-agents-reasoning.md`, `data/dossiers.json`, `data/trends.json`, `data/industrial_production_registry.json`, `data/exports/lab-verification-results.json`, `packets/**/*.json`

## 1. Executive Framing & 2022–2026 Landscape

**Everyday puzzle:** Why do fluent language helpers make quiet mistakes on data analysis and multi-step logic unless they use real tools and verified steps?

Doing exact math or scanning big tables in your head leads to quiet mistakes. Coaching models on real goals, writing out small checkable steps, and calling exact tools like calculators or databases keeps answers grounded — as long as tool errors are caught instead of hidden.

| Subtheme | Records | 2022–23 Share | 2025–26 Share | Velocity | Industry % | Maturity | Lead |
| --- | ---: | ---: | ---: | ---: | ---: | --- | --- |
| LLM Post-Training & Alignment | 1,053 | 3.5% | 14.39% | 4.07x | 18.9% | Breakout | Co-Evolving |
| Tool-Using & Analytical Agents | 51 | 0.15% | 0.75% | 4.0x | 33.3% | Scaling / Productionizing | Industry-Led |
| Multi-Agent Coordination & Simulation | 42 | 0.15% | 0.62% | 3.35x | 4.8% | Mature | Academia-Led |
| Structured Reasoning & QA | 245 | 3.07% | 3.24% | 1.05x | 13.5% | Mature | Co-Evolving |
| Domain & Scientific Foundation Models | 161 | 1.9% | 2.16% | 1.13x | 12.4% | Mature | Co-Evolving |

## 2. Subtheme-by-Subtheme Deep Dive (Academia vs. Industrial Labs vs. Production)

### LLM Post-Training & Alignment (`llm-post-training-alignment`)

- **Definition:** Fine-tuning, RLHF, DPO, preference optimization, and parameter-efficient adaptation of LLMs.
- **Counts & Trajectory:** **1,053** records (854 academia, 51 industry track, 144 industrial lab, 4 engineering blog) · Share: **3.5% → 14.39%** (4.07x) · **Breakout** · **Co-Evolving**
- **Fundamental Limit (`incentive_or_proxy_gap`):** Next-word pre-training hits an incentive_or_proxy_gap limit: predicting plausible web text is a different objective from following user intent, respecting domain rules, or refusing unsupported claims.
- **Plain-Language Mechanism:** Predicting likely web words is not the same as following your goal. Coaching on pairs of good and bad answers aligns the writer with real rules instead of average internet chatter. *Coaching only works when the graded examples reflect what you truly want. If graders reward long, fancy-sounding answers, the writer learns to pad instead of helping.*
- **What Changed:** Models undergo preference optimization (RLHF, DPO, GRPO) and parameter-efficient adaptation (LoRA) after pre-training instead of relying solely on next-word prediction over raw web text.
- **Simple Picture:** Reading every book in a library teaches a student how sentences sound, but coaching with graded practice answers teaches them which answer actually solves the assignment.
- **Disproof Test:** Evaluate a preference-tuned model on out-of-distribution tasks where a reward model can be gamed with verbose, confident-sounding fluff; if human judges prefer shorter base-model answers, reward hacking has broken alignment.
- **Industrial Lab & Deployed Production Evidence:**
  - **AIGP: An LLM-Based Framework for Long-Term Value Alignment in E-Commerce Pricing** (KDD 2026 [Alibaba], `full_paper_review`)
  - **Can Large Language Models Govern Themselves? A Technical, Ethical, and Governance Perspective** (WWW 2026 [Meta], `deep_essay`)
    - *Reported outcome:* The payoff is conceptual clarity for building and regulating autonomous language-model systems. Instead of answering yes or no to whether large language models can govern themselves, the paper gives a more useful split. They can perform some operational self-regulation through mo
    - *Stated limits:* The abstract presents a technical, ethical, and philosophical analysis, not an empirical demonstration that a specific architecture governs itself in deployment. It names mechanisms such as feedback loops, embedded constraints, and meta-learning, but it does n
  - **D-Models and E-Models: Diversity-Stability Trade-offs in the Sampling Behavior of Large Language Models** (WWW 2026 [Huawei], `deep_essay`)
    - *Reported outcome:* The payoff is guidance for choosing and configuring language models in systems where generation probabilities become decision signals. The primary paper names Qwen-2.5 as a D-model example and Mistral-Small as an E-model example. It reports that their different step-to-step behav
    - *Stated limits:* The abstract supports a behavioral diagnosis, not a universal rule that one model family is always better. The results depend on the controlled simulations, the chosen downstream tasks, and the specific examples named, Qwen-2.5 and Mistral-Small. The abstract 
- **Academic Frontier Exemplars:**
  - **On-Device Large Language Models for Sequential Recommendation** (WSDM 2026, `full_paper_review`)
    - *Approach & qualification:* Full-paper card: papers/od-llm-review.md. LC-Rec/LLaMA-7B compression preserves similar overall quality but loses on some metrics. Table 4 reports 5s GPU and 200s CPU per ten prompts; relative speedups do not establish mobile interactivity. Split ordering, siz
  - **VC-Soup: Value-Consistency Guided Multi-Value Alignment for Large Language Models** (WWW 2026, `deep_essay`)
    - *Approach & qualification:* Filter out preference examples that fight across different values, train separate models, then blend them by combining weights to balance all values.
  - **TraceLLM: Evaluating and Exploring Large Language Models on Trace Analysis in Microservice-based Web Applications** (WWW 2026, `deep_essay`)
    - *Approach & qualification:* Train an AI system on examples of what broken versus working logs look like, so it can automatically find and explain faults in new traces.

### Tool-Using & Analytical Agents (`tool-using-analytical-agents`)

- **Definition:** LLM agents that plan, call APIs/SQL/code tools, browse the web, and analyze data.
- **Counts & Trajectory:** **51** records (34 academia, 5 industry track, 8 industrial lab, 4 engineering blog) · Share: **0.15% → 0.75%** (4.0x) · **Scaling / Productionizing** · **Industry-Led**
- **Fundamental Limit (`boundary_constraint`):** Pure text prediction hits a boundary_constraint limit: exact database aggregation, live web state, and deterministic code execution cannot be reliably simulated inside fixed-precision next-token weights.
- **Plain-Language Mechanism:** Doing exact math or scanning huge tables in your head leads to quiet mistakes. Handing exact steps to real tools and checking each result keeps numbers right while the helper plans what to do next. *Tool use helps when answers depend on exact math or live tables. If a tool fails or schemas are messy, chained steps can snowball into wrong conclusions unless checked.*
- **What Changed:** Agents plan multi-step workflows and call external deterministic tools (SQL engines, Python, search APIs, browsers) rather than trying to compute exact answers purely inside text generation.
- **Simple Picture:** An analyst does not multiply 50,000 sales rows in their head; they write a spreadsheet formula, check the total, and then explain what it means.
- **Disproof Test:** Run an analytical agent on multi-table benchmarks (like FDABench) with strict execution checks and noisy schemas; if tool-call errors compound across steps so a single-pass SQL template beats the agent, open-ended agent planning is brittle there.
- **Industrial Lab & Deployed Production Evidence:**
  - **FDABench: A Benchmark for Data Agents on Analytical Queries over Heterogeneous Data** (KDD 2026 [Huawei], `full_paper_review`)
  - **SOMIN: Agentic AI for Automating Professional Visibility and Countering Content Homogenization** (SIGIR 2026 [LinkedIn], `deep_essay`)
    - *Reported outcome:* The payoff is that professionals can maintain a high-quality, distinctive public presence without spending hours on marketing. This matters because visibility drives career trajectory, contracts, and influence. For researchers, it means your work gets discovered. For entrepreneur
    - *Stated limits:* The system depends on finding good retrieval examples—if the corpus is all generic content, the agent learns from generic. It also assumes that the model can be steered toward distinctiveness through prompting and planning; if the model is too large or too gen
  - **ATVG: Agentic System for Factually Grounded Travel Advertisement Video Generation** (SIGIR 2026 [Google, Meta], `deep_essay`)
    - *Reported outcome:* Testing on real cities shows that ATVG produces more coherent multi-scene videos with better factual accuracy than a simpler baseline. The system can generate travel ads from just a city name, demonstrating that careful agentic planning can overcome the reliability problems that 
    - *Stated limits:* The system depends on finding good reference images; if images are missing or low-quality, grounding fails. It also depends on the video generator being able to follow detailed prompts; if the model is stubborn or prone to ignoring constraints, verification ma
- **Academic Frontier Exemplars:**
  - **Bridging the Language Gap in Text-to-SQL: Adapting LLMs for Chichewa in a Low-Resource Setting** (SIGIR 2026, `deep_essay`)
    - *Approach & qualification:* Add efficient training on 400 hand-made Chichewa question examples, then combine it with the look-up-facts-first trick to lift accuracy from 42% to 53%.
  - **Tool-Star: Empowering Multi-Tool Collaborative Web Agent via Reinforcement Learning** (SIGIR 2026, `deep_essay`)
    - *Approach & qualification:* Teach the AI agent by learning from examples of good tool chains, then reward it for picking smart sequences of tools.
  - **SQL-Checker: Error Detection and Labeling for Text-to-SQL with Interpretability Analysis** (WWW 2026, `deep_essay`)
    - *Approach & qualification:* Build a specialized error-spotter trained on synthetic mistakes, then teach it to identify and label what went wrong so problems can be fixed automatically.

### Multi-Agent Coordination & Simulation (`multi-agent-simulation-coordination`)

- **Definition:** Multi-agent debate, collaboration, role-playing, and emergent social/economic simulation.
- **Counts & Trajectory:** **42** records (40 academia, 1 industry track, 1 industrial lab, 0 engineering blog) · Share: **0.15% → 0.62%** (3.35x) · **Mature** · **Academia-Led**
- **Fundamental Limit (`information`):** Single-pass reasoning hits an information limit: once a single text stream commits to an early assumption, subsequent tokens condition on that commitment and rarely self-correct without an opposing signal.
- **Plain-Language Mechanism:** One writer quickly locks onto its first guess and rarely spots its own blind spots. Splitting roles so a second voice challenges the first brings hidden flaws into the open. *Splitting roles only helps when the voices truly see different angles or rules. If both copies share the same blind spot, they just agree louder while costing more time.*
- **What Changed:** Systems split complex tasks across specialized or opposing agent roles (e.g., proposer vs. critic debate, or simulated multi-actor populations) instead of relying on a single monolithic pass.
- **Simple Picture:** A courtroom uses both a prosecutor and a defense lawyer before a judge instead of asking one person to argue both sides in a single monologue.
- **Disproof Test:** Compare a multi-agent debate setup against a single model given the same total token budget (e.g., best-of-N sampling or a single self-critique pass); if matched-budget single-model sampling equals or beats multi-agent debate, the extra orchestration adds cost without genuine diversity.
- **Industrial Lab & Deployed Production Evidence:**
  - **StarVerus: LLM-Powered Multi-Agent Collaboration for Industrial Rust Code Verification Automation** (KDD 2026 [Alibaba], `title`)
  - **DECKBench: Benchmarking Multi-Agent Frameworks for Academic Slide Generation and Editing** (KDD 2026 [Huawei], `title`)
- **Academic Frontier Exemplars:**
  - **Belief-Driven Multi-Agent Collaboration via Approximate Perfect Bayesian Equilibrium for Social Simulation** (WWW 2026, `deep_essay`)
    - *Approach & qualification:* Agents track changing beliefs about each other's skills and automatically switch between teamwork and critical challenge, using game theory to make choices that don't lead to stuck conversations.
  - **CSMAD: Hallucination Detection via Multi-Agent Debate with NLI-Verified Contradictory Statements** (SIGIR 2026, `deep_essay`)
    - *Approach & qualification:* Have multiple AI judges evaluate both a claim and its opposite, swapping reasoning when they disagree, so they catch false statements through genuine disagreement instead of fake conflict.
  - **QChunker: Learning Question-Aware Text Chunking for Domain RAG via Multi-Agent Debate** (WWW 2026, `deep_essay`)
    - *Approach & qualification:* Treat breaking text into chunks as a puzzle: ask questions first to decide where to cut, check if cuts make logical sense, and fill in missing links between pieces.

### Structured Reasoning & QA (`structured-reasoning-qa`)

- **Definition:** Chain-of-thought, mathematical/logical reasoning, complex QA, and hallucination reduction.
- **Counts & Trajectory:** **245** records (212 academia, 7 industry track, 21 industrial lab, 5 engineering blog) · Share: **3.07% → 3.24%** (1.05x) · **Mature** · **Co-Evolving**
- **Fundamental Limit (`boundary_constraint`):** Direct one-step answering hits a boundary_constraint limit: a fixed-depth forward pass has bounded sequential computation per token, so multi-step logic fails unless expanded into intermediate steps.
- **Plain-Language Mechanism:** Jumping straight to a final answer packs too much work into one move. Writing out small middle steps on scratch paper lets each step stay simple and checkable. *Middle steps only help if each step is actually checked and drives the final answer. Long, unchecked rambling can still end in a wrong guess.*
- **What Changed:** Models decompose multi-step logic, math, and complex QA into explicit intermediate verification steps (chain-of-thought, programmatic checks, evidence filtering) rather than jumping directly to a final answer token.
- **Simple Picture:** Doing long division on scratch paper one step at a time works reliably, whereas trying to shout the six-digit quotient in one second produces random errors.
- **Disproof Test:** Test whether the model's printed reasoning steps actually determine its final answer by perturbing an intermediate step; if the final answer stays unchanged despite a broken middle step, the explanation is post-hoc rationalization rather than genuine reasoning.
- **Industrial Lab & Deployed Production Evidence:**
  - **Retain to Refine: Adaptive Online Question Answering via Query Routing and Long-Short Memory** (KDD 2026 [Baidu], `deep_essay`)
    - *Reported outcome:* Production QA systems can answer simple queries with minimal latency (seconds or less) while still reasoning carefully on complex queries. Noisy or outdated retrieval results have less impact because validation catches most errors. Users receive both faster answers on straightfor
    - *Stated limits:* The approach assumes that query difficulty can be predicted accurately from the question alone; truly adversarial queries designed to mislead the classifier could evade routing. Long-term and short-term memory separation is heuristic: no formal guarantee that 
  - **Click-to-Ask: An AI Live Streaming Assistant with Offline Copywriting and Online Interactive QA** (WWW 2026 [ByteDance, Google], `deep_essay`)
    - *Reported outcome:* The payoff is a more usable live-selling workflow. Before the show, streamers spend less time turning scattered product material into promotional language. During the show, they can answer viewer questions promptly by clicking on them, instead of manually searching product detail
    - *Stated limits:* Several assumptions must hold. The offline product information has to be accurate and complete enough that structured data can support trustworthy answers. Compliance rules must be represented well; otherwise generated promotional copy may still make unsafe or
  - **Peerispect: Claim Verification in Scientific Peer Reviews** (SIGIR 2026 [Google], `deep_essay`)
    - *Reported outcome:* The payoff is fairer and more rigorous peer review. Reviewers are more likely to be held accountable for claims unsupported by the work. Authors can quickly identify and respond to unfounded objections with specific evidence. Program committees can distinguish between substantive
    - *Stated limits:* The system depends on the claims being explicitly stated in the review; if a reviewer makes an implicit assumption, the system may miss it. It also depends on the paper being clear and the evidence being retrievable; if a paper is poorly written or the relevan
- **Academic Frontier Exemplars:**
  - **Matrix as Plan: Structured Logical Reasoning with Feedback-Driven Replanning** (WWW 2026, `deep_essay`)
    - *Approach & qualification:* Organize reasoning as a matrix of steps with explicit links, verify the whole plan at once, and automatically fix broken steps rather than restarting.
  - **Reasoning in Trees: Improving Retrieval-Augmented Generation for Multi-Hop Question Answering** (WWW 2026, `deep_essay`)
    - *Approach & qualification:* Build a logical tree of the question's structure first to identify core queries and known facts, then search systematically to prevent error buildup.
  - **SciCheck: Reasoning Distillation for Biomedical Claim Verification** (SIGIR 2026, `deep_essay`)
    - *Approach & qualification:* Train a small AI on reasoning steps from a bigger AI, mixing web evidence with perfect data, so it fact-checks without huge compute.

### Domain & Scientific Foundation Models (`domain-foundation-models`)

- **Definition:** Foundation models specialized for science, healthcare, finance, code, and web ecosystems.
- **Counts & Trajectory:** **161** records (141 academia, 3 industry track, 15 industrial lab, 2 engineering blog) · Share: **1.9% → 2.16%** (1.13x) · **Mature** · **Co-Evolving**
- **Fundamental Limit (`sample_support`):** High-stakes scientific and enterprise domains hit a sample_support limit: labeled experiments (drug trials, rare diseases, extreme weather) are costly and sparse, while generic web corpora lack domain invariants.
- **Plain-Language Mechanism:** Everyday web text rarely contains the exact rules and rare patterns of labs, clinics, or weather grids. Training directly on field data builds a shared base for scarce local problems. *Field pre-training pays off when local labeled examples are scarce and field rules stay consistent. When a simple physics formula already works well, a huge model may add cost without gain.*
- **What Changed:** Specialized foundation models pre-train on domain-native structures (molecules, clinical records, climate grids, financial filings, scientific literature) instead of applying generic web-text models out of the box.
- **Simple Picture:** A general reader can pronounce medical words, but a specialist trained on thousands of lab scans spots subtle warning signs that never appear in everyday news articles.
- **Disproof Test:** Compare a domain-specialized foundation model against a strong domain-specific physical/statistical baseline (e.g., physics simulator or XGBoost on clinical features) on prospective out-of-time splits; if the domain FM fails to beat the lightweight baseline, pre-training has not captured transferable domain laws.
- **Industrial Lab & Deployed Production Evidence:**
  - **Balanced Anomaly-guided Ego-graph Diffusion Model for Inductive Graph Anomaly Detection** (KDD 2026 [Microsoft], `deep_essay`)
    - *Reported outcome:* Fraud detection systems can now reliably identify novel fraud patterns on dynamic networks without retraining. Banks can detect money laundering rings as they form. Social platforms can detect coordinated inauthentic behavior as it spreads. Cybersecurity systems can identify comp
    - *Stated limits:* The ego-graph diffusion model assumes anomalous nodes have consistent local structure; if anomalies are heterogeneous or context-dependent, the model cannot generalize. Curriculum learning introduces hyperparameters—when to transition between difficulty levels
  - **Mapping Emerging Climate Misinformation Playbooks in the Global South** (FAccT 2026 [Google], `abstract`)
  - **Can Open-Weight Models Compete on Financial Text Comprehension?** (arXiv 2026 [Alibaba], `abstract`)
- **Academic Frontier Exemplars:**
  - **BeLink: Biomedical Entity Linking meets Generative Re-Ranking** (SIGIR 2026, `deep_essay`)
    - *Approach & qualification:* Retrain smaller open-source models to quickly rank and pick the right candidate from a shortlist instead of searching from scratch.
  - **BioCLEAR Benchmark for Biomedical Text Simplification** (SIGIR 2026, `deep_essay`)
    - *Approach & qualification:* Build a collection of scientific abstracts paired with their plain-language versions so AI systems can learn to translate jargon into everyday explanations anyone can understand.
  - **Communication-efficient Federated Graph Classification via Generative Diffusion Modeling** (KDD 2026, `deep_essay`)
    - *Approach & qualification:* Generative diffusion models on each client capture local graph distributions, shared with server, then generate synthetic graphs.

## 4. Audited Full-Paper Reviews & Methodological Qualifications

### FDABench: Evaluating Analytical Agents Across Heterogeneous Data Sources (KDD 2026)
- **Source:** `../recsys-kdd-research/papers/fdabench-review.md` (SHA-256 `e164fadc628a`) · **Limit:** `incentive_or_proxy_gap`
- **Plain Takeaway:** A smooth final summary can hide broken queries or skipped data sources along the way. Checking both the middle tool steps and the final answer shows whether the agent actually did the work right. *Process-plus-outcome checks work well where expert spot-checks validate the automated grader. Outside the tested task mix, automated graders still carry unverified uncertainty.*
- **What Changed:** FDABench evaluates analytical data agents across multi-source, multi-step tasks combining exact choice matching with process-level measures (SQL accuracy, external evidence integration, reasoning) validated against 3 experts on 200 tasks.
- **Disproof / Qualification Test:** Compare an agent's final-prose score against its intermediate SQL/tool accuracy; if plausible reports mask wrong intermediate queries, outcome-only grading is broken.

## 5. Zero-GPU Verification Lab (Deterministic Reproducible Proof)

- **Lab ID:** `lab04_llms_agents_reasoning_tools` (`labs/lab04_llms_agents_reasoning_tools.py`, `passed: True`)
- **Fundamental Limit Tested:** `boundary_constraint`
- **Measured Metrics (Seed 42):** `{"unchecked_4step_silent_error_pct": 26.5, "schema_checked_safe_rate_pct": 100.0}`
- **Verified Takeaway:** Even an 8% per-step tool/schema error compounds across 4 steps into 26.5% silent wrong reports unless process-level assertions catch failures.

## 6. Synthesis Boundaries & What Evidence Does Not Establish

- **Counterexample / Boundary:** On single-table fixed queries, a clean deterministic SQL template beats open-ended multi-turn agents in speed, cost, and reliability; multi-agent voting with identical model copies wastes compute without fixing shared blind spots.
- **What local evidence does not establish:** FDABench's automated report judge was validated against 3 experts on 200 tasks; judge reliability outside those tested task regimes remains uncertain.
- **Falsification / Disproof Test:** Perturb an intermediate reasoning step or return an empty database table from a renamed column; if the final answer ignores the broken middle step or fabricates '$0 revenue' without flagging the schema error, tool and reasoning checks are cosmetic.

---

# Why should language agents call exact tools and check middle steps instead of guessing?

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** tools, steps, check, coach, head, wrong

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** Why do fluent language helpers make quiet mistakes on data analysis and multi-step logic unless they use real tools and verified steps?

Doing exact math or scanning big tables in your head leads to quiet mistakes. Coaching models on real goals, writing out small checkable steps, and calling exact tools like calculators or databases keeps answers grounded — as long as tool errors are caught instead of hidden.

## 5-Rung Why-Ladder (Fundamental Limit: `boundary_constraint`)
1. **What changed:** AI workflows combine preference post-training (RLHF/DPO), step-by-step decomposition, multi-agent critique roles, and tool-using analytical agents evaluated on both process and outcome (FDABench).
2. **Why it helps:** Delegating database joins and arithmetic to deterministic tools eliminates mental calculation errors, while intermediate scratchpads spread multi-step logic across sequential passes.
3. **Why that matters:** Pure next-word prediction hits a boundary_constraint limit: fixed-depth forward passes cannot reliably simulate exact database aggregation, live external state, or deep multi-step logic without external tools and verified intermediate steps.
4. **Simple picture:** An accountant uses a spreadsheet and checks each column total before writing a summary instead of multiplying 50,000 receipts in their head.
5. **What would disprove it:** Perturb an intermediate reasoning step or return an empty database table from a renamed column; if the final answer ignores the broken middle step or fabricates '$0 revenue' without flagging the schema error, tool and reasoning checks are cosmetic.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** A carpenter measuring with a tape measure and cutting with a saw instead of eyeballing every board length.
- **Where the analogy breaks:** A carpenter sees a slipped saw immediately, whereas an automated agent can misread a silent empty query result as 'zero sales' and write a confident report around it.
- **Boundary / counterexample:** On single-table fixed queries, a clean deterministic SQL template beats open-ended multi-turn agents in speed, cost, and reliability; multi-agent voting with identical model copies wastes compute without fixing shared blind spots.
- **Transfer puzzle:** A BI agent queries a warehouse for quarterly profit, hits a renamed column that returns an empty table, and emails executives a polished report announcing '$0 profit'. *Where did the design fail, and what process check prevents this?*
  - *Strong answer:* Tools solve the calculation boundary_constraint, but multi-step agents need schema/empty-result assertions and process-level verification (like FDABench) so silent tool failures halt instead of becoming fabricated summaries.
  - *Common misconception:* Assumes connecting an LLM to a live SQL engine guarantees truthful financial reports.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **Tool-Using Analytical Agent (FDABench)** (planner calling real databases and calculators), **Preference Alignment (RLHF / DPO)** (coaching on good-vs-bad answer pairs), **Reasoning Faithfulness** (whether printed steps actually caused the final answer)
- **Source:** `research/deep-surveys/llms-agents-reasoning-tools.md` (SHA-256: `5a09ffb04fdb950b…`)
- **What proof does not establish:** FDABench's automated report judge was validated against 3 experts on 200 tasks; judge reliability outside those tested task regimes remains uncertain.
