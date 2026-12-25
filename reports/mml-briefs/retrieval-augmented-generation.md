# Retrieval-Augmented Generation (RAG)

> **Status:** `draft_awaiting_meaning_review` · **Claims allowed:** `false` · **Kind:** `conference_topic` · **ID:** `conference_topic:retrieval-augmented-generation`

## Provenance

- **Source:** `reports/pillars/retrieval-search-ranking.md`
- **SHA-256:** `956ca2a3e69356d74a19b6ef0e1db4b6be47a9d58371e213bc81da0e6e5bb33a`
- **Inspection scope:** `selected_sections_read`
- **Sections inspected:** Pillar overview and 'Retrieval-Augmented Generation (RAG)' section in reports/pillars/retrieval-search-ranking.md (177 records, Breakout, Co-Evolving).

## 5-Rung Why-Ladder

1. **What changed.** Generative systems retrieve fresh external passages, catalog attributes, or graph subgraphs at query time, and base the answer on them. They no longer answer only from frozen model weights.
2. **Why it helps.** Injecting up-to-date, verifiable source passages gives the generator access to private, recent, or long-tail facts absent from training data and enables explicit source citations.
3. **Why that matters (missing information).** Parametric language models hit a limit of missing information. Weights freeze at training cutoff, cannot hold private or fast-changing inventories, and cannot distinguish remembered fact from plausible fabrication.
4. **Where you see it.** A customer asks a store's chat assistant about the current return policy. Before writing, the system searches the store's live policy pages and product catalog. It passes the matching passages to the model along with the question. The model writes its answer from those passages and cites them. A policy change made last week shows up in the answer without training the model again.
5. **Disproof test.** Test the RAG system with deliberately contradictory or irrelevant retrieved passages. If the generator still makes confident unsupported claims, or cites passages that do not support the answer, the grounding is for show only.

## MML Layer 1 — Everyday Words First

- **Declared everyday words (6).** `look up`, `fresh`, `notes`, `cite`, `guess`, `facts`

**Question & purpose.** How can an answer system stay correct on today's news or a private product list without being rebuilt every day?

**Plain answer.** First it finds fresh source notes for the question. It hands them to the writer and requires the answer to stick to those notes. It cites where each fact came from. That replaces guesses from old memory with facts you can check.

**Answer-changing condition.** This works only when the look up step finds the right notes and the writer follows them. Wrong notes, or notes the writer ignores, still produce wrong answers.

## MML Layer 2 — Real Example, Limits & Transfer

**Where you see it.** You ask a search engine's answer box about a recent event. The answer lists links to the pages it used. You can click a link and check the fact yourself.

**What this example does not show.** The model does not always notice when the passages fail to answer the question. It can mix retrieved text with made-up facts from memory. It can then attach a citation that does not support the claim.

**Transfer puzzle.** A retail shopping assistant (like Amazon Rufus) answers whether a charger fits a brand-new laptop by retrieving product specs. Yet it sometimes invents a wattage number that is not in the spec sheet. Where is the failure, and how do you test it?

- **Strong.** Separates retrieval failure (wrong/stale spec fetched) from generation faithfulness failure (ignoring the retrieved spec — information limit) and proposes a citation-entailment / abstain test.
- **Partial.** Blames hallucinations generally without separating lookup quality from faithfulness to retrieved context.
- **Misconception.** Assumes adding RAG automatically eliminates fabricated claims.

## MML Layer 3 — Precise Terms & Evidence Boundaries

### Precise Terms Anchored to Plain Meanings

- **Retrieval-Augmented Generation (RAG)** — *open-book lookup before writing*. Fetching relevant external documents at inference time and conditioning an LLM's output on them.
- **GraphRAG** — *open-book lookup over connected facts*. Retrieving structured entity neighborhoods or community summaries from a knowledge graph before generation.
- **Citation Faithfulness** — *checking that the cited note actually proves the claim*. Whether every generated statement is directly entailed by the retrieved source it cites.

### Supported Evidence (Pinned to Source)

- The unified 2022–2026 atlas counts 177 records for Retrieval-Augmented Generation (RAG). Of these, 152 are from academia, 6 from industry tracks, 17 from industrial labs and 2 from engineering blogs. The topic's share moved from 0.44% (2022–23) to 2.51% (2025–26). Velocity is 5.22x and the industry share is 14.1% (stage: Breakout; lead: Co-Evolving).

### Exemplar papers, as recorded

- Industrial-lab & industry-track exemplars in source dossier: Amazon Rufus & E-Commerce Hybrid Retrieval-Augmented Shopping Assistants (EngineeringBlog 2025, deployed_system); Learning to Trust: Dynamic Utilization of Retrieval-Augmented Generation for E-commerce Search Relevance (SIGIR 2026, deep_essay); Agentic Multi-Source Grounding for Enhanced Query Intent Understanding: A DoorDash Case Study (SIGIR 2026, deep_essay).
- Academic frontier exemplars in source dossier: mKG-RAG: Leveraging Multimodal Knowledge Graphs in Retrieval-Augmented Generation for Knowledge-intensive VQA (SIGIR 2026, deep_essay); Chain of Evidence: Pixel-Level Visual Attribution for Iterative Retrieval-Augmented Generation (SIGIR 2026, deep_essay); DA-RAG: Dynamic Attributed Community Search for Retrieval-Augmented Generation (WWW 2026, deep_essay).

### Boundaries & Limits

- All counts come from the unified atlas corpus, not from a complete count of every proceedings paper. The corpus joins upstream 2024–2026 conference catalogs, 2022–2025 arXiv-indexed baselines and a curated industrial registry.
- Author-reported online or benchmark gains in linked papers were not independently reproduced.

### Exemplar limits, as recorded

- Recorded exemplar limit (Amazon Rufus & E-Commerce Hybrid Retrieval-Augmented Shoppin): Hallucinated compatibility claims and stale inventory/price attributes carry direct customer-trust costs.
- Recorded exemplar limit (Learning to Trust: Dynamic Utilization of Retrieval-Augmente): The method assumes that comparative signals (with vs. without context) are available during training, which requires either user clicks or explicit relevance labels. It does not establish how well the policy transfers to
