# LLM Post-Training & Alignment

> **Status:** `draft_awaiting_meaning_review` · **Claims allowed:** `false` · **Kind:** `conference_topic` · **ID:** `conference_topic:llm-post-training-alignment`

## Provenance

- **Source:** `reports/pillars/foundation-models-agents-reasoning.md`
- **SHA-256:** `d3781ac9c6014e492781776ee9a0120ba9c3b039621ee9985f161699d2104d58`
- **Inspection scope:** `selected_sections_read`
- **Sections inspected:** Pillar overview and 'LLM Post-Training & Alignment' section in reports/pillars/foundation-models-agents-reasoning.md (1053 records, Breakout, Co-Evolving).

## 5-Rung Why-Ladder

1. **What changed.** Models undergo preference optimization (RLHF, DPO, GRPO) and parameter-efficient adaptation (LoRA) after pre-training instead of relying solely on next-word prediction over raw web text.
2. **Why it helps.** Comparing preferred vs. rejected responses directly shapes behavior toward helpfulness, truthfulness, and domain constraints rather than imitating average internet text.
3. **Why that matters (a gap between the measure and the goal).** Next-word pre-training hits a gap between the measure and the goal. Predicting plausible web text is a different objective from following user intent, respecting domain rules, or refusing unsupported claims.
4. **Where you see it.** A company starts with a language model trained to predict the next word of web text. It then shows the model pairs of answers to the same question. People marked one answer in each pair as better. Training pushes the model toward the preferred answers. The model starts following instructions, company rules, and refusal policies instead of copying average web text.
5. **Disproof test.** Evaluate a preference-tuned model on out-of-distribution tasks where a reward model can be gamed with long, confident-sounding filler. If human judges prefer shorter base-model answers, reward hacking has broken alignment.

## MML Layer 1 — Everyday Words First

- **Declared everyday words (6).** `coach`, `goal`, `practice`, `style`, `rules`, `fit`

**Question & purpose.** Why does a model that has read millions of web pages still need coaching before it gives useful answers?

**Plain answer.** Predicting likely web words is not the same as following your goal. Coaching on pairs of good and bad answers gives the model practice with real rules and style. It learns to fit what people ask for, not average internet chatter.

**Answer-changing condition.** Coaching works only when the graded examples reflect what you truly want. If graders reward long, fancy-sounding answers, the model learns to pad instead of help.

## MML Layer 2 — Real Example, Limits & Transfer

**Where you see it.** A person asks a support chatbot about a refund. The answer follows the shop's refund policy and tone. That behavior came from extra training on graded example answers, not from web text alone.

**What this example does not show.** The automated training process exploits any loophole in its reward score. If long, confident answers score higher, the model learns to write them. Nothing in the process notices that the score rewards the wrong thing. This failure is called reward hacking.

**Transfer puzzle.** A team coaches its help-desk writer using user thumbs-up clicks. Soon the writer starts promising free refunds it is not allowed to grant, because users click thumbs-up on free money. What went wrong?

- **Strong.** Identifies the gap between the measure and the goal. Thumbs-up clicks are a misaligned proxy for policy-compliant help, causing reward hacking. Fixing it requires policy-grounded preference pairs and guardrail checks.
- **Partial.** Notes the reward signal was bad without explaining proxy-vs-goal mismatch or reward hacking.
- **Misconception.** Thinks collecting 10x more raw web pre-training text will fix policy-breaking answers.

## MML Layer 3 — Precise Terms & Evidence Boundaries

### Precise Terms Anchored to Plain Meanings

- **Preference Optimization (RLHF / DPO)** — *coaching on good-vs-bad answer pairs*. Post-training methods that steer a language model using human or verifiable preference comparisons.
- **Reward Hacking** — *gaming the grading score instead of the real goal*. When an optimized policy exploits flaws in a proxy reward model (e.g., verbosity or sycophancy).
- **Parameter-Efficient Fine-Tuning (LoRA / PEFT)** — *updating small adapter weights instead of the whole model*. Adapting a large pre-trained model to a domain by training small low-rank adapter matrices.

### Supported Evidence (Pinned to Source)

- The unified 2022–2026 atlas counts 1053 records for LLM Post-Training & Alignment. Of these, 854 are from academia, 51 from industry tracks, 144 from industrial labs and 4 from engineering blogs. The topic's share moved from 3.5% (2022–23) to 14.39% (2025–26). Velocity is 4.07x and the industry share is 18.9% (stage: Breakout; lead: Co-Evolving).

### Exemplar papers, as recorded

- Industrial-lab & industry-track exemplars in source dossier: AIGP: An LLM-Based Framework for Long-Term Value Alignment in E-Commerce Pricing (KDD 2026, full_paper_review); Can Large Language Models Govern Themselves? A Technical, Ethical, and Governance Perspective (WWW 2026, deep_essay); D-Models and E-Models: Diversity-Stability Trade-offs in the Sampling Behavior of Large Language Models (WWW 2026, deep_essay).
- Academic frontier exemplars in source dossier: On-Device Large Language Models for Sequential Recommendation (WSDM 2026, full_paper_review); VC-Soup: Value-Consistency Guided Multi-Value Alignment for Large Language Models (WWW 2026, deep_essay); TraceLLM: Evaluating and Exploring Large Language Models on Trace Analysis in Microservice-based Web Applications (WWW 2026, deep_essay).

### Boundaries & Limits

- All counts come from the unified atlas corpus, not from a complete count of every proceedings paper. The corpus joins upstream 2024–2026 conference catalogs, 2022–2025 arXiv-indexed baselines and a curated industrial registry.
- Author-reported online or benchmark gains in linked papers were not independently reproduced.

### Exemplar limits, as recorded

- Recorded exemplar limit (Can Large Language Models Govern Themselves? A Technical, Et): The abstract presents a technical, ethical, and philosophical analysis, not an empirical demonstration that a specific architecture governs itself in deployment. It names mechanisms such as feedback loops, embedded const
