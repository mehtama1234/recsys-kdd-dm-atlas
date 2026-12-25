# Heterogeneous & Dynamic Graphs

> **Status:** `draft_awaiting_meaning_review` · **Claims allowed:** `false` · **Kind:** `conference_topic` · **ID:** `conference_topic:heterogeneous-dynamic-graphs`

## Provenance

- **Source:** `reports/pillars/data-graphs-representations.md`
- **SHA-256:** `55a80e368b11dbf1587f9974174c5be27f5e227a6ad1fb6506d4dfdfe193bc8d`
- **Inspection scope:** `selected_sections_read`
- **Sections inspected:** Pillar overview and 'Heterogeneous & Dynamic Graphs' section in reports/pillars/data-graphs-representations.md (640 records, Mature, Academia-Led).

## 5-Rung Why-Ladder

1. **What changed.** Graph learners explicitly model multiple node/edge types and time-stamped edge streams rather than flattening a network into one static, single-type adjacency snapshot.
2. **Why it helps.** Separating edge types and timestamps stops different behaviors from canceling each other out (e.g., clicks vs. purchases, or old vs. recent links). It also stops future edges from leaking into past state.
3. **Why that matters (feedback or delay).** Real networks hit a limit of feedback or delay. Edges arrive continuously over time, so static snapshots mix stale relationships with fresh shifts and blur causal order.
4. **Where you see it.** A shopping site records clicks, cart adds, and purchases as links between users and products, each with a time stamp. An older model merges them into one static snapshot. A click from last year then counts the same as a purchase from this morning. A time-aware model keeps link types separate and processes links in time order. It also never uses a future link to explain a past choice.
5. **Disproof test.** Evaluate on a slowly changing single-type network, such as a static road grid. If a time-aware multi-type graph model adds overhead without beating a static GNN, mixed and changing link types are not the bottleneck.

## MML Layer 1 — Everyday Words First

- **Declared everyday words (6).** `time`, `links`, `types`, `fresh`, `stale`, `order`

**Question & purpose.** Why does a frozen snapshot of a network mislead when people and links change every hour?

**Plain answer.** A frozen snapshot mixes stale links with fresh ones. It also lumps different link types together. Tracking the exact time and type of each link keeps the order straight. Recent shifts then stand out instead of getting lost.

**Answer-changing condition.** This matters when links change quickly or mean different things. On a network that barely changes, a simple static view works equally well.

## MML Layer 2 — Real Example, Limits & Transfer

**Where you see it.** A person bought a tent yesterday after months of browsing books. Their shopping app now shows camping gear first. It weighs the fresh purchase above old book clicks.

**What this example does not show.** Social and shopping networks constantly add brand-new users and items. Links arrive in sudden bursts. No fixed schedule tells the system what comes next.

**Transfer puzzle.** A bank tracks transfers, logins, and device changes as one static monthly network and misses fast account takeovers. How does adding time and link types fix this, and when would it not help?

- **Strong.** Separating link types and keeping event timestamps stops stale monthly activity from hiding a rapid login-to-transfer takeover (a limit of feedback or delay). If fraud happens slowly across months with uniform links, static snapshots are enough.
- **Partial.** Mentions updating the graph faster, without explaining link-type mixing or causal time order.
- **Misconception.** Thinks averaging more months of historical links into a bigger static graph will expose sudden takeovers.

## MML Layer 3 — Precise Terms & Evidence Boundaries

### Precise Terms Anchored to Plain Meanings

- **Heterogeneous Graph** — *network with multiple node and link types*. A graph containing distinct entity classes (users, items, merchants) and typed relations.
- **Dynamic / Temporal Graph** — *time-stamped evolving network*. A graph represented as an ordered stream of timestamped edge events rather than a static snapshot.
- **Hypergraph** — *group links connecting more than two nodes*. A generalized graph where a single hyperedge joins an arbitrary set of nodes simultaneously (e.g., a shopping basket).

### Supported Evidence (Pinned to Source)

- The unified 2022–2026 atlas counts 640 records for Heterogeneous & Dynamic Graphs. Of these, 585 are from academia, 17 from industry tracks, 38 from industrial labs and 0 from engineering blogs. The topic's share moved from 9.93% (2022–23) to 8.19% (2025–26). Velocity is 0.83x and the industry share is 8.6% (stage: Mature; lead: Academia-Led).

### Exemplar papers, as recorded

- Industrial-lab & industry-track exemplars in source dossier: IACLR: Intention Alignment via Contrastive Learning for Bipartite Graph Recommendation (WWW 2026, deep_essay); DIGEST: Dynamic Graph Refinement with Dual Contrastive Semantic Transfer for Multimodal Recommendation (SIGIR 2026, deep_essay); Pre-training Language Model for Friend Recommendation: A Case Study of Large Social Graph (WSDM 2026, deep_essay).
- Academic frontier exemplars in source dossier: TDHGNN: A Temporal Directed Hypergraph Neural Network for Bitcoin Fraud Detection (SIGIR 2026, deep_essay); Heterophily-Agnostic Hypergraph Neural Networks with Riemannian Local Exchanger (WWW 2026, deep_essay); Invariant Learning on Heterogeneous Graphs via Subgraph Environment Inference (WWW 2026, deep_essay).

### Boundaries & Limits

- All counts come from the unified atlas corpus, not from a complete count of every proceedings paper. The corpus joins upstream 2024–2026 conference catalogs, 2022–2025 arXiv-indexed baselines and a curated industrial registry.
- Author-reported online or benchmark gains in linked papers were not independently reproduced.

### Exemplar limits, as recorded

- Recorded exemplar limit (IACLR: Intention Alignment via Contrastive Learning for Bipa): Several assumptions must hold. The added intent nodes must correspond to real shared behavioral or semantic patterns, not just convenient clusters created by the training process. The multiple data views must preserve th
- Recorded exemplar limit (DIGEST: Dynamic Graph Refinement with Dual Contrastive Seman): The method assumes that noisy edges can be identified by whether they lead to prediction errors; if an edge is noisy but still leads to correct predictions, it will not be downweighted. The approach assumes that interact
