# Multi-Agent Coordination & Simulation

> **Status:** `draft_awaiting_meaning_review` · **Claims allowed:** `false` · **Kind:** `conference_topic` · **ID:** `conference_topic:multi-agent-simulation-coordination`

## Provenance

- **Source:** `reports/pillars/foundation-models-agents-reasoning.md`
- **SHA-256:** `85db899e9f3457e1df198745daf3566a20e15371d012de3bfe823f7e792a4e1d`
- **Inspection scope:** `selected_sections_read`
- **Sections inspected:** Pillar overview and 'Multi-Agent Coordination & Simulation' section in reports/pillars/foundation-models-agents-reasoning.md (42 records, Mature, Academia-Led).

## 5-Rung Why-Ladder

1. **What changed:** Systems split complex tasks across specialized or opposing agent roles (e.g., proposer vs. critic debate, or simulated multi-actor populations) instead of relying on a single monolithic pass.
2. **Why it helps:** Forcing separate roles to challenge assumptions or simulate distinct stakeholder incentives surfaces blind spots and failure modes that one self-consistent prompt tends to gloss over.
3. **Why that matters (`information`):** Single-pass reasoning hits an information limit: once a single text stream commits to an early assumption, subsequent tokens condition on that commitment and rarely self-correct without an opposing signal.
4. **Simple picture:** A courtroom uses both a prosecutor and a defense lawyer before a judge instead of asking one person to argue both sides in a single monologue.
5. **Disproof test:** Compare a multi-agent debate setup against a single model given the same total token budget (e.g., best-of-N sampling or a single self-critique pass); if matched-budget single-model sampling equals or beats multi-agent debate, the extra orchestration adds cost without genuine diversity.

## MML Layer 1 — Everyday Words First

- **Declared everyday words (6):** `roles`, `debate`, `blind`, `check`, `split`, `views`

**Question & purpose:** When does splitting a task across two or more arguing helpers beat asking one helper to do everything?

**Plain answer:** One writer quickly locks onto its first guess and rarely spots its own blind spots. Splitting roles so a second voice challenges the first brings hidden flaws into the open.

**Answer-changing condition:** Splitting roles only helps when the voices truly see different angles or rules. If both copies share the same blind spot, they just agree louder while costing more time.

## MML Layer 2 — Analogy, Boundary & Transfer

**Familiar situation:** Two editors reviewing a risky news story — one checks the story flow while a separate fact-checker tries to poke holes in every claim.

**What the analogy does not preserve:** Human fact-checkers have independent life experience and external sources, whereas two copies of the same base model share the same training biases and can reinforce shared errors.

**Transfer puzzle:** A team runs five copies of the exact same model with identical context to 'vote' on a complex legal claim, paying 5x the latency, yet all five miss the same obscure exception. Why?

- **Strong:** Multi-agent debate overcomes single-stream lock-in (information limit) only when agents have distinct evidence, tools, or adversarial roles; identical copies share the same blind spot and waste compute.
- **Partial:** Notes the five agents are too similar without proposing distinct evidence/roles or a matched-budget baseline.
- **Misconception:** Believes more agents talking to each other always produces higher truth accuracy.

## MML Layer 3 — Precise Terms & Evidence Boundaries

### Precise Terms Anchored to Plain Meanings

- **Multi-Agent Debate** — *splitting proposer and critic roles*: Structuring inference so distinct agent personas critique and refine each other's claims before a final verdict.
- **Social / Economic Agent Simulation** — *testing group dynamics with simulated actors*: Running interacting agent populations to study emergent behaviors (e.g., market bidding or information spread).
- **Matched-Budget Baseline** — *fair comparison at equal token cost*: Comparing multi-agent systems against a single agent allowed the same total compute/tokens.

### Supported Evidence (Pinned to Source)

- Unified 2022–2026 atlas counts for Multi-Agent Coordination & Simulation: 42 records (40 academia, 1 industry track, 1 industrial lab, 0 engineering blog); share shifted from 0.15% (2022–23) to 0.62% (2025–26) (3.35x velocity, 4.8% industry share, Mature, Academia-Led).
- Industrial-lab & industry-track exemplars in source dossier: StarVerus: LLM-Powered Multi-Agent Collaboration for Industrial Rust Code Verification Automation (KDD 2026, title); DECKBench: Benchmarking Multi-Agent Frameworks for Academic Slide Generation and Editing (KDD 2026, title).
- Academic frontier exemplars in source dossier: Belief-Driven Multi-Agent Collaboration via Approximate Perfect Bayesian Equilibrium for Social Simulation (WWW 2026, deep_essay); CSMAD: Hallucination Detection via Multi-Agent Debate with NLI-Verified Contradictory Statements (SIGIR 2026, deep_essay); QChunker: Learning Question-Aware Text Chunking for Domain RAG via Multi-Agent Debate (WWW 2026, deep_essay).

### Boundaries & Limits

- All counts reflect the unified atlas corpus (upstream 2024–2026 conference catalogs + 2022–2025 arXiv-indexed baselines + curated industrial registry) rather than an exhaustive proceedings census.
- Author-reported online or benchmark gains in linked papers were not independently reproduced.
