# Feature Stores, Embeddings & Vector Indexes

> **Status:** `draft_awaiting_meaning_review` · **Claims allowed:** `false` · **Kind:** `conference_topic` · **ID:** `conference_topic:feature-stores-embeddings-vector-indexes`

## Provenance

- **Source:** `reports/pillars/systems-scaling-production-infra.md`
- **SHA-256:** `dfe2cf992f854540206106600b706c94dcbe5c16a184afc0aaf6ae53243c4115`
- **Inspection scope:** `selected_sections_read`
- **Sections inspected:** Pillar overview and 'Feature Stores, Embeddings & Vector Indexes' section in reports/pillars/systems-scaling-production-infra.md (21 records, Plateauing, Co-Evolving).

## 5-Rung Why-Ladder

1. **What changed:** Systems deploy collisionless/filtered embedding tables (e.g., ByteDance Monolith), hierarchical HNSW/IVF vector indexes, and unified online-offline feature stores instead of ad-hoc hashed tables and mismatched offline/serving feature scripts.
2. **Why it helps:** Eliminating hash collisions preserves rare-item representations, fast vector indexes cut billion-scale lookup from seconds to milliseconds, and shared feature stores prevent silent training-serving skew.
3. **Why that matters (`waiting_or_movement`):** Serving millions of entities hits a waiting_or_movement limit: moving terabytes of sparse embeddings across memory tiers or recomputing features live violates millisecond SLAs, while naive hashing corrupts tail items.
4. **Simple picture:** Organizing a warehouse with clear aisle indexes and keeping the exact same part labels on the order form and the shelf lets workers grab the right box in seconds without grabbing the wrong twin.
5. **Disproof test:** Compare collisionless/eviction-managed embedding tables and unified feature stores against simple hashed tables on memory footprint, tail-latency p99, and training-serving parity; if catalog cardinality is small (<100k IDs), simple in-memory tables achieve zero collisions with far less complexity.

## MML Layer 1 — Everyday Words First

- **Declared everyday words (6):** `shelf`, `fast`, `mix-up`, `labels`, `memory`, `match`

**Question & purpose:** How do large apps store billions of user and item numbers and fetch the right ones in a few milliseconds without mix-ups?

**Plain answer:** Cramming billions of IDs into a tiny hashed table causes mix-ups, while scanning everything live is too slow. Filtering out dead IDs, indexing nearby vectors, and using one shared feature shelf keeps lookups fast and exact.

**Answer-changing condition:** Heavy index and table engineering pays off at millions of IDs and strict millisecond deadlines. When a catalog easily fits in plain memory, simple tables avoid extra operational risk.

## MML Layer 2 — Analogy, Boundary & Transfer

**Familiar situation:** Using a clean phone directory where old disconnected numbers are cleared out and two people never get forced onto the same line.

**What the analogy does not preserve:** A phone directory only does exact name lookups, whereas vector indexes (HNSW/IVF) perform approximate geometry search where recall must be tuned against memory and latency.

**Transfer puzzle:** A team hashes 50 million product IDs into a 1-million-slot embedding table to save RAM, and notices rare niche products suddenly inherit the scores of popular unrelated items. What happened?

- **Strong:** Hash collisions force unrelated IDs to share the same embedding row under memory limits (waiting_or_movement); collisionless tables with frequency filtering/eviction (like Monolith) prevent popular items from overwriting tail items.
- **Partial:** Identifies hash collisions without suggesting frequency filtering, eviction, or collisionless tables.
- **Misconception:** Thinks training longer will allow a model to untangle two unrelated items forced into the exact same embedding slot.

## MML Layer 3 — Precise Terms & Evidence Boundaries

### Precise Terms Anchored to Plain Meanings

- **Collisionless Embedding Table** — *no two active IDs forced into one slot*: Dynamic hash tables (e.g., Cuckoo hashing with frequency filtering in Monolith) that avoid ID collision degradation.
- **ANN Vector Index (HNSW / IVF)** — *fast geometric shortcut through millions of vectors*: Graph- or partition-based indexes enabling sub-10ms approximate nearest-neighbor retrieval.
- **Training-Serving Skew** — *offline features not matching live serving features*: Silent accuracy drop caused when feature computation logic differs between offline training pipelines and online serving.

### Supported Evidence (Pinned to Source)

- Unified 2022–2026 atlas counts for Feature Stores, Embeddings & Vector Indexes: 21 records (17 academia, 2 industry track, 2 industrial lab, 0 engineering blog); share shifted from 0.44% (2022–23) to 0.26% (2025–26) (0.63x velocity, 19.0% industry share, Plateauing, Co-Evolving).
- Industrial-lab & industry-track exemplars in source dossier: Monolith: Real Time Recommendation System With Collisionless Embedding Table (RecSys 2022, deployed_system); MonacGraph: A Monadic Second-Order Logic Extended Graph Database System with Community-Aware Storage (SIGIR 2026, deep_essay); Multi-Probe Zero Collision Hash (MPZCH): Mitigating Embedding Collisions and Enhancing Model Freshness in Large-Scale Recommenders (RecSys 2026, abstract).
- Academic frontier exemplars in source dossier: Accelerating Storage-based Training for Graph Neural Networks (KDD 2026, deep_essay); Enhancing Domain-Adaptive Hashing via Evidential Learning and Progressive Alignment (WWW 2026, deep_essay); AgentSearch: Indexing, Retrieval, and Ranking of AI Agents (SIGIR 2026, deep_essay).

### Boundaries & Limits

- All counts reflect the unified atlas corpus (upstream 2024–2026 conference catalogs + 2022–2025 arXiv-indexed baselines + curated industrial registry) rather than an exhaustive proceedings census.
- Author-reported online or benchmark gains in linked papers were not independently reproduced.
- Recorded exemplar limit (Monolith: Real Time Recommendation System With Collisionless): High operational complexity for fault-tolerant parameter snapshots and risk of rapid feedback-loop amplification.
- Recorded exemplar limit (MonacGraph: A Monadic Second-Order Logic Extended Graph Data): The system depends on precomputed community structures; if the graph is constantly changing, precomputation is costly. It also assumes that set-level queries are the right abstraction for the application; if most queries
