# Graph Foundation Models

> **Status:** `draft_awaiting_meaning_review` · **Claims allowed:** `false` · **Kind:** `conference_topic` · **ID:** `conference_topic:graph-foundation-models`

## Provenance

- **Source:** `reports/pillars/data-graphs-representations.md`
- **SHA-256:** `55a80e368b11dbf1587f9974174c5be27f5e227a6ad1fb6506d4dfdfe193bc8d`
- **Inspection scope:** `selected_sections_read`
- **Sections inspected:** Pillar overview and 'Graph Foundation Models' section in reports/pillars/data-graphs-representations.md (29 records, Mature, Academia-Led).

## 5-Rung Why-Ladder

1. **What changed.** Graph models pre-train across many networks using shared text-attributed node encoders and prompt templates instead of training a separate GNN from scratch for every new graph.
2. **Why it helps.** New networks with sparse labels inherit structural and text patterns learned across prior graphs rather than fitting every weight from a few local examples.
3. **Why that matters (too few examples).** Training per-graph hits a limit of too few examples. Small or newly launched networks lack enough labeled nodes to separate real community structure from noise.
4. **Where you see it.** A payment company launches in a new market with a fresh network of accounts and transfers. Few accounts there carry labels such as 'fraud' or 'safe'. A graph model learns from points and the links between them. One pre-trained on many earlier networks already knows common link patterns and text clues. It applies those shared patterns to the new network right away instead of learning everything from a few local examples.
5. **Disproof test.** Compare a pre-trained graph foundation model against a small task-specific GNN. Use a graph whose node features have no text meaning, and whose edge rules differ sharply from the pre-training graphs. If transfer gives zero lift or negative transfer, the shared-structure assumption fails.

## MML Layer 1 — Everyday Words First

- **Declared everyday words (6).** `map`, `shape`, `new`, `labels`, `shared`, `hints`

**Question & purpose.** How can a system understand a new network when almost nobody has labeled what its points mean yet?

**Plain answer.** First train one model on many past networks so it learns common link shapes and text hints. When a new network arrives with few labels, the model reuses those shared patterns. It does not start blind.

**Answer-changing condition.** This helps when the new network follows similar link rules and has readable text labels. If the new network uses hidden codes or very different link rules, starting fresh matches it.

## MML Layer 2 — Real Example, Limits & Transfer

**Where you see it.** A newly launched online forum suggests groups to join from its first week. Few members have labeled their interests yet. The suggestion model reuses patterns learned on other networks.

**What this example does not show.** Links mean different things in different networks. In a citation network, a link means one paper cites another. In a payment network, a link means money moved. Shared patterns mislead when link meanings differ.

**Transfer puzzle.** A logistics company opens in a new country with almost no past delivery-delay labels, only road maps and store descriptions. How would you apply this mechanism, and when could it backfire?

- **Strong.** Pre-train a shared route-and-store reader on mature countries to make up for scarce local labels. Warn that opposite local rules (e.g., different holiday or traffic norms) can cause negative transfer.
- **Partial.** Suggests reusing models from older countries, but omits why scarce local labels are the limit or when cross-country transfer fails.
- **Misconception.** Claims adding more layers to a model trained only on the new country's tiny dataset will solve the missing-label problem.

## MML Layer 3 — Precise Terms & Evidence Boundaries

### Precise Terms Anchored to Plain Meanings

- **Graph Foundation Model** — *shared map reader trained across many networks*. A pre-trained graph architecture designed to transfer across domains and tasks with minimal fine-tuning.
- **Text-Attributed Graph (TAG)** — *a map where every spot carries readable words*. A graph whose nodes and edges carry natural-language attributes that bridge different graph schemas.
- **Graph Prompting** — *short task cues for the shared reader*. Lightweight learned prompts that steer a frozen pre-trained graph model toward a specific downstream task.

### Supported Evidence (Pinned to Source)

- The unified 2022–2026 atlas counts 29 records for Graph Foundation Models. Of these, 28 are from academia, 0 from industry tracks, 1 from industrial labs and 0 from engineering blogs. The topic's share moved from 0.29% (2022–23) to 0.36% (2025–26). Velocity is 1.21x and the industry share is 3.4% (stage: Mature; lead: Academia-Led).

### Exemplar papers, as recorded

- Industrial-lab & industry-track exemplars in source dossier: Neighbor-enhanced Graph Pre-training and Prompt Learning Framework for Fraud Detection (CIKM 2025, title).
- Academic frontier exemplars in source dossier: Text-attributed Graph Condensation via Text Selection and Attribute Matching (WWW 2026, deep_essay); Towards Graph Foundation Model: Node Feature Transfer Invariant Modeling on General Graphs (WWW 2026, deep_essay); ParaFormer: A Generalized PageRank Graph Transformer for Graph Representation Learning (WSDM 2025, abstract).

### Boundaries & Limits

- All counts come from the unified atlas corpus, not from a complete count of every proceedings paper. The corpus joins upstream 2024–2026 conference catalogs, 2022–2025 arXiv-indexed baselines and a curated industrial registry.
- Author-reported online or benchmark gains in linked papers were not independently reproduced.
