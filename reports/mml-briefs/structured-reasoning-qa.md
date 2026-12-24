# Structured Reasoning & QA

> **Status:** `draft_awaiting_meaning_review` · **Claims allowed:** `false` · **Kind:** `conference_topic` · **ID:** `conference_topic:structured-reasoning-qa`

## Provenance

- **Source:** `reports/pillars/foundation-models-agents-reasoning.md`
- **SHA-256:** `d3781ac9c6014e492781776ee9a0120ba9c3b039621ee9985f161699d2104d58`
- **Inspection scope:** `selected_sections_read`
- **Sections inspected:** Pillar overview and 'Structured Reasoning & QA' section in reports/pillars/foundation-models-agents-reasoning.md (245 records, Mature, Co-Evolving).

## 5-Rung Why-Ladder

1. **What changed:** Models decompose multi-step logic, math, and complex QA into explicit intermediate verification steps (chain-of-thought, programmatic checks, evidence filtering) rather than jumping directly to a final answer token.
2. **Why it helps:** Allocating intermediate scratchpad steps breaks deep compositional problems into small verifiable sub-steps that fit within a single forward pass's computational depth.
3. **Why that matters (`boundary_constraint`):** Direct one-step answering hits a boundary_constraint limit: a fixed-depth forward pass has bounded sequential computation per token, so multi-step logic fails unless expanded into intermediate steps.
4. **Where you see it:** A user asks a chat assistant a math word problem. The model writes out each step: what is known, each calculation, and a check of the result. Each step is small enough for one pass of the model. Some systems also run a short program to check the arithmetic. The final answer is built from those checked steps.
5. **Disproof test:** Test whether the model's printed reasoning steps actually determine its final answer by perturbing an intermediate step; if the final answer stays unchanged despite a broken middle step, the explanation is post-hoc rationalization rather than genuine reasoning.

## MML Layer 1 — Everyday Words First

- **Declared everyday words (6):** `steps`, `scratch`, `paper`, `check`, `small`, `jump`

**Question & purpose:** Why does writing out middle steps help a system solve hard puzzles it misses when made to answer at once?

**Plain answer:** Jumping straight to a final answer packs too much work into one move. Writing small middle steps out first keeps each step simple. Each step can then be checked before the next one.

**Answer-changing condition:** Middle steps help only if each step is checked and actually drives the final answer. Long, unchecked rambling can still end in a wrong guess.

## MML Layer 2 — Real Example, Limits & Transfer

**Where you see it:** You ask a chat assistant how much you will pay on a loan. It shows its working line by line. You can follow each step and spot an error yourself.

**What this example does not show:** The written steps do not always cause the final answer. A language model can write steps that look right but that its answer does not use. Checking the steps does not prove the answer came from them.

**Transfer puzzle:** An automated grading assistant prints five neat math steps and a correct final answer, but when an auditor intentionally swaps a plus to a minus in step 2, it still prints the old final answer. What does that reveal?

- **Strong:** Intermediate steps overcome fixed-pass computational depth (boundary_constraint), but invariance to broken middle steps proves the printed steps are unfaithful rationalization rather than causal computation.
- **Partial:** Notes the steps don't match the answer without identifying unfaithful rationalization or the perturbation test.
- **Misconception:** Assumes a neat step-by-step explanation guarantees the model followed those steps to reach its answer.

## MML Layer 3 — Precise Terms & Evidence Boundaries

### Precise Terms Anchored to Plain Meanings

- **Chain-of-Thought (CoT) Decomposition** — *showing scratch-paper steps before answering*: Generating intermediate reasoning tokens so multi-step computation is spread across sequential forward passes.
- **Reasoning Faithfulness** — *whether the printed steps actually caused the answer*: The degree to which a model's stated intermediate steps causally determine its final output.
- **Fact Verification / Entailment** — *checking each sub-claim against evidence*: Decomposing a complex claim into atomic statements and verifying each against retrieved sources.

### Supported Evidence (Pinned to Source)

- Unified 2022–2026 atlas counts for Structured Reasoning & QA: 245 records (212 academia, 7 industry track, 21 industrial lab, 5 engineering blog); share shifted from 3.07% (2022–23) to 3.24% (2025–26) (1.05x velocity, 13.5% industry share, Mature, Co-Evolving).
- Industrial-lab & industry-track exemplars in source dossier: Retain to Refine: Adaptive Online Question Answering via Query Routing and Long-Short Memory (KDD 2026, deep_essay); Click-to-Ask: An AI Live Streaming Assistant with Offline Copywriting and Online Interactive QA (WWW 2026, deep_essay); Peerispect: Claim Verification in Scientific Peer Reviews (SIGIR 2026, deep_essay).
- Academic frontier exemplars in source dossier: Matrix as Plan: Structured Logical Reasoning with Feedback-Driven Replanning (WWW 2026, deep_essay); Reasoning in Trees: Improving Retrieval-Augmented Generation for Multi-Hop Question Answering (WWW 2026, deep_essay); SciCheck: Reasoning Distillation for Biomedical Claim Verification (SIGIR 2026, deep_essay).

### Boundaries & Limits

- All counts reflect the unified atlas corpus (upstream 2024–2026 conference catalogs + 2022–2025 arXiv-indexed baselines + curated industrial registry) rather than an exhaustive proceedings census.
- Author-reported online or benchmark gains in linked papers were not independently reproduced.
- Recorded exemplar limit (Retain to Refine: Adaptive Online Question Answering via Que): The approach assumes that query difficulty can be predicted accurately from the question alone; truly adversarial queries designed to mislead the classifier could evade routing. Long-term and short-term memory separation
- Recorded exemplar limit (Click-to-Ask: An AI Live Streaming Assistant with Offline Co): Several assumptions must hold. The offline product information has to be accurate and complete enough that structured data can support trustworthy answers. Compliance rules must be represented well; otherwise generated p
