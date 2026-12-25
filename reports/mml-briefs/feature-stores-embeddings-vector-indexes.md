# Feature Stores, Embeddings & Vector Indexes

> **Status:** `draft_awaiting_meaning_review` · **Claims allowed:** `false` · **Kind:** `conference_topic` · **ID:** `conference_topic:feature-stores-embeddings-vector-indexes`

## Provenance

- **Source:** `reports/pillars/systems-scaling-production-infra.md`
- **SHA-256:** `5544943272f91ab1bad06f4ac5b1a8f68d501304c87e34eb6a48229eaf9e701b`
- **Inspection scope:** `selected_sections_read`
- **Sections inspected:** Pillar overview and 'Feature Stores, Embeddings & Vector Indexes' section in reports/pillars/systems-scaling-production-infra.md (21 records, Plateauing, Co-Evolving).

## 5-Rung Why-Ladder

1. **What changed.** Systems deploy collisionless/filtered embedding tables (e.g., ByteDance Monolith), hierarchical HNSW/IVF vector indexes, and unified online-offline feature stores. These replace ad-hoc hashed tables and mismatched offline/serving feature scripts.
2. **Why it helps.** Eliminating hash collisions preserves rare-item representations, fast vector indexes cut billion-scale lookup from seconds to milliseconds, and shared feature stores prevent silent training-serving skew.
3. **Why that matters (waiting or movement).** Serving millions of entities hits a limit of waiting or movement. Moving terabytes of sparse embeddings across memory tiers, or recomputing features live, breaks millisecond SLAs. Naive hashing, meanwhile, corrupts tail items.
4. **Where you see it.** A video app stores a list of numbers for each user and each video. A simple table forces two different videos into the same row when it runs out of slots. A rare video then gets mixed up with a popular one. A collision-free table gives each ID its own row and removes dead IDs. A shared feature store computes each input the same way for training and for live serving.
5. **Disproof test.** Compare collisionless/eviction-managed embedding tables and unified feature stores against simple hashed tables on memory footprint, tail-latency p99, and training-serving parity. If the catalog is small (<100k IDs), simple in-memory tables achieve zero collisions with far less complexity.

## MML Layer 1 — Everyday Words First

- **Declared everyday words (6).** `shelf`, `fast`, `mix-up`, `labels`, `memory`, `match`

**Question & purpose.** How do large apps store billions of user and item numbers and fetch the right ones in milliseconds without mix-ups?

**Plain answer.** Squeezing billions of IDs into a small table causes mix-ups between items. Scanning everything live is too slow. Removing dead IDs and indexing nearby entries keeps lookups fast. Computing inputs one shared way makes training inputs match live inputs.

**Answer-changing condition.** This heavy engineering pays off with millions of IDs and strict millisecond deadlines. When a catalog fits easily in plain memory, simple tables avoid extra risk.

## MML Layer 2 — Real Example, Limits & Transfer

**Where you see it.** A person opens a shopping app and the home page fills in a fraction of a second. Behind it, the app looks up stored numbers for that person and many products. A mix-up in those lookups gives wrong suggestions.

**What this example does not show.** A plain lookup by ID returns one exact entry. A vector index finds the nearest stored entries by approximate search. The team trades how many true matches it finds against memory use and speed.

**Transfer puzzle.** A team hashes 50 million product IDs into a 1-million-slot embedding table to save RAM. It notices that rare niche products suddenly inherit the scores of popular unrelated items. What happened?

- **Strong.** Hash collisions force unrelated IDs to share the same embedding row under memory limits (a limit of waiting or movement). Collisionless tables with frequency filtering/eviction (like Monolith) prevent popular items from overwriting tail items.
- **Partial.** Identifies hash collisions without suggesting frequency filtering, eviction, or collisionless tables.
- **Misconception.** Thinks training longer will allow a model to untangle two unrelated items forced into the exact same embedding slot.

## MML Layer 3 — Precise Terms & Evidence Boundaries

### Precise Terms Anchored to Plain Meanings

- **Collisionless Embedding Table** — *no two active IDs forced into one slot*. Dynamic hash tables (e.g., Cuckoo hashing with frequency filtering in Monolith) that avoid ID collision degradation.
- **ANN Vector Index (HNSW / IVF)** — *fast geometric shortcut through millions of vectors*. Graph- or partition-based indexes enabling sub-10ms approximate nearest-neighbor retrieval.
- **Training-Serving Skew** — *offline features not matching live serving features*. Silent accuracy drop caused when feature computation logic differs between offline training pipelines and online serving.

### Supported Evidence (Pinned to Source)

- The unified 2022–2026 atlas counts 21 records for Feature Stores, Embeddings & Vector Indexes. Of these, 17 are from academia, 2 from industry tracks, 2 from industrial labs and 0 from engineering blogs. The topic's share moved from 0.44% (2022–23) to 0.26% (2025–26). Velocity is 0.63x and the industry share is 19.0% (stage: Plateauing; lead: Co-Evolving).

### Exemplar papers, as recorded

- Industrial-lab & industry-track exemplars in source dossier: Monolith: Real Time Recommendation System With Collisionless Embedding Table (RecSys 2022, deployed_system); MonacGraph: A Monadic Second-Order Logic Extended Graph Database System with Community-Aware Storage (SIGIR 2026, deep_essay); Multi-Probe Zero Collision Hash (MPZCH): Mitigating Embedding Collisions and Enhancing Model Freshness in Large-Scale Recommenders (RecSys 2026, abstract).
- Academic frontier exemplars in source dossier: Accelerating Storage-based Training for Graph Neural Networks (KDD 2026, deep_essay); Enhancing Domain-Adaptive Hashing via Evidential Learning and Progressive Alignment (WWW 2026, deep_essay); AgentSearch: Indexing, Retrieval, and Ranking of AI Agents (SIGIR 2026, deep_essay).

### Boundaries & Limits

- All counts come from the unified atlas corpus, not from a complete count of every proceedings paper. The corpus joins upstream 2024–2026 conference catalogs, 2022–2025 arXiv-indexed baselines and a curated industrial registry.
- Author-reported online or benchmark gains in linked papers were not independently reproduced.

### Exemplar limits, as recorded

- Recorded exemplar limit (Monolith: Real Time Recommendation System With Collisionless): High operational complexity for fault-tolerant parameter snapshots and risk of rapid feedback-loop amplification.
- Recorded exemplar limit (MonacGraph: A Monadic Second-Order Logic Extended Graph Data): The system depends on precomputed community structures; if the graph is constantly changing, precomputation is costly. It also assumes that set-level queries are the right abstraction for the application; if most queries
