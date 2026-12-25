# Knowledge Graphs & Reasoning

> **Status:** `draft_awaiting_meaning_review` · **Claims allowed:** `false` · **Kind:** `conference_topic` · **ID:** `conference_topic:knowledge-graphs-reasoning`

## Provenance

- **Source:** `reports/pillars/data-graphs-representations.md`
- **SHA-256:** `55a80e368b11dbf1587f9974174c5be27f5e227a6ad1fb6506d4dfdfe193bc8d`
- **Inspection scope:** `selected_sections_read`
- **Sections inspected:** Pillar overview and 'Knowledge Graphs & Reasoning' section in reports/pillars/data-graphs-representations.md (116 records, Mature, Academia-Led).

## 5-Rung Why-Ladder

1. **What changed.** Systems store facts as typed entity-relation triples and traverse multi-hop paths (often paired with language models) instead of relying solely on unstructured text memorization.
2. **Why it helps.** Explicit links preserve exact multi-step chains across distant facts, letting the system verify how two entities connect rather than guessing from surface word co-occurrence.
3. **Why that matters (missing information).** Unstructured text hits a limit of missing information. Rare facts separated across different documents lose their exact relational chain inside compressed model weights.
4. **Where you see it.** A search engine stores facts as named links, such as 'brand - owned by - parent company'. A user asks which country a brand's parent company is based in. The system walks two links: brand to parent company, then parent company to country. Each step is a stored fact that can be checked. The system does not guess from words that happen to appear together in text.
5. **Disproof test.** Test on queries where the needed relation is missing or mislabeled in the graph. If incomplete edges block valid answers more often than text retrieval misses them, graph structure alone is not enough.

## MML Layer 1 — Everyday Words First

- **Declared everyday words (6).** `facts`, `links`, `chain`, `tree`, `check`, `path`

**Question & purpose.** How can a system answer a multi-step question accurately when the facts sit in separate places?

**Plain answer.** Store key facts as named links so the system can walk a clear path from one fact to the next. Walking explicit links lets it check every step in the chain. It does not need to guess from memory.

**Answer-changing condition.** This works when the needed links are recorded and kept current. If key links are missing or outdated, the path breaks before it reaches the answer.

## MML Layer 2 — Real Example, Limits & Transfer

**Where you see it.** A person asks a search engine a two-step question about a film's director. The answer box shows the director and the director's birthplace together. Each part comes from a stored link between facts.

**What this example does not show.** Large fact collections are built automatically from many sources. They contain millions of noisy, conflicting, or missing links. The system has to prune bad links automatically, with no person checking each one.

**Transfer puzzle.** A corporate compliance team must check whether any supplier is indirectly owned by a sanctioned parent company four layers up. Why does a plain document search struggle, and what breaks a linked-entity approach?

- **Strong.** Explains that multi-hop ownership chains are fragmented across filings (information limit), so explicit entity-link traversal solves multi-step verification, while missing shell-company filings break the chain.
- **Partial.** Suggests building an ownership database without explaining why multi-hop links beat keyword search or how missing links fail.
- **Misconception.** Assumes a bigger text search bar will automatically connect four separate ownership filings.

## MML Layer 3 — Precise Terms & Evidence Boundaries

### Precise Terms Anchored to Plain Meanings

- **Knowledge Graph (KG)** — *web of named fact links*. A structured graph of typed entities connected by labeled semantic relations (subject, predicate, object).
- **Multi-Hop Reasoning** — *walking several links in a chain*. Inferring a conclusion by composing multiple sequential edges across intermediate entities.
- **Knowledge Graph Completion (KGC)** — *filling in missing links*. Predicting plausible missing edges from existing graph structure and entity descriptions.

### Supported Evidence (Pinned to Source)

- The unified 2022–2026 atlas counts 116 records for Knowledge Graphs & Reasoning. Of these, 110 are from academia, 1 from industry tracks, 4 from industrial labs and 1 from engineering blogs. The topic's share moved from 1.75% (2022–23) to 1.5% (2025–26). Velocity is 0.86x and the industry share is 5.2% (stage: Mature; lead: Academia-Led).

### Exemplar papers, as recorded

- Industrial-lab & industry-track exemplars in source dossier: Improving Enzyme Prediction with Chemical Reaction Equations by Hypergraph-Enhanced Knowledge Graph Embeddings (KDD 2026, deep_essay); Ontology-Driven Observability: Building an End-to-End Knowledge Graph at Netflix Scale (EngineeringBlog 2026, title); GraTAG: Production AI Search via Graph-Based Query Decomposition and Triplet Aligned Generation with Rich Multimodal Representations (KDD 2026, title).
- Academic frontier exemplars in source dossier: CompTox Ontology: Leveraging Knowledge Graphs for PFAS Monitoring and Decision-Making (WWW 2026, deep_essay); DSTAG: A Semantic Tag-Enhanced Dual-Graph Convolutional Network for Temporal Knowledge Graph Completion (WWW 2026, deep_essay); OntoEL: Neuro-Symbolic Biomedical Entity Linking with Differentiable Fuzzy EL&#8869; Reasoning (SIGIR 2026, deep_essay).

### Boundaries & Limits

- All counts come from the unified atlas corpus, not from a complete count of every proceedings paper. The corpus joins upstream 2024–2026 conference catalogs, 2022–2025 arXiv-indexed baselines and a curated industrial registry.
- Author-reported online or benchmark gains in linked papers were not independently reproduced.

### Exemplar limits, as recorded

- Recorded exemplar limit (Improving Enzyme Prediction with Chemical Reaction Equations): The method assumes hypergraph structure (reactions with multiple participants) is present in the data. For reactions involving only one substrate and one product, hypergraph advantages over pairwise models diminish. The 
- Recorded exemplar limit (Ontology-Driven Observability: Building an End-to-End Knowle): Engineering blog post; metrics and architectures are company-reported without independent replication.
