# Microsoft Bing & Prometheus: Hybrid Web-Scale Retrieval & Grounded Search

> **Status:** `draft_awaiting_meaning_review` · **Claims allowed:** `false` · **Kind:** `deployed_system` · **ID:** `deployed_system:microsoft-bing-prometheus`

## Provenance

- **Source:** `data/industrial_production_registry.json`
- **SHA-256:** `15f079ff00536a6529164d1eec130db3a656834cb1cc943da4262a29851cd3de`
- **Inspection scope:** `selected_sections_read`
- **Sections inspected:** Registry entry #16: Microsoft Bing & Prometheus: Hybrid Web-Scale Retrieval, LLM Reranking & Grounded Search (https://www.microsoft.com/en-us/research/).

## 5-Rung Why-Ladder

1. **What changed:** Microsoft combined query orchestration, multi-index hybrid retrieval, distilled cross-encoder rerankers, and citation-constrained generation to serve grounded answers at web scale.
2. **Why it helps:** Separating fast multi-index retrieval and distilled reranking from grounded synthesis keeps end-to-end web answers fresh and interactive under strict latency budgets.
3. **Why that matters (`waiting_or_movement`):** Web-scale grounded search hits a waiting_or_movement limit: searching billions of fresh web pages and synthesizing cited answers live requires tightly budgeted orchestration across fast indexes and distilled rerankers.
4. **Simple picture:** A newsroom desk where fast researchers pull five verified clippings in two seconds and hand them to a writer who drafts a brief paragraph with footnotes.
5. **Disproof test:** Audit multi-document synthesized answers for citation entailment (does the cited page actually support the exact merged sentence?); if cross-page synthesis introduces ungrounded blends, citation checks are failing.

## MML Layer 1 — Everyday Words First

- **Declared everyday words (6):** `fast`, `fresh`, `clip`, `cite`, `blend`, `check`

**Question & purpose:** How can a web search engine pull fresh pages from billions of sites and write a cited answer in seconds?

**Plain answer:** Split the job: fast indexes pull fresh pages, a compact scorer picks the top few, and the writer summarizes only those pages with clear citations. That keeps live web answers fast and checkable.

**Answer-changing condition:** Cited summaries stay trustworthy only when every blended claim actually matches its cited page. Merging facts from several pages still risks subtle mix-ups.

## MML Layer 2 — Analogy, Boundary & Transfer

**Familiar situation:** An executive assistant handing you a three-bullet brief with sticky notes marking the exact source pages.

**What the analogy does not preserve:** A careful assistant flags when two pages disagree, whereas automated web synthesizers can smoothly blend two conflicting pages under one footnote.

**Transfer puzzle:** A grounded web search engine cites two valid articles in one sentence, yet the combined sentence states a date that appears in neither article. Where did the pipeline fail?

- **Strong:** Orchestrated retrieval solves web latency (waiting_or_movement), but multi-document synthesis still faces citation-faithfulness failures unless sentence-level entailment is verified.
- **Partial:** Notes the writer blended two sources wrongly without naming citation faithfulness.
- **Misconception:** Assumes attaching live URLs to a generated answer guarantees every sentence is entailed by those URLs.

## MML Layer 3 — Precise Terms & Evidence Boundaries

### Precise Terms Anchored to Plain Meanings

- **Prometheus Orchestrator** — *coordinating query rewriting, web indexes, and grounded writing*: Microsoft's serving layer bridging Bing's live web index with LLM synthesis.
- **Multi-Document Citation Faithfulness** — *ensuring merged sentences match their sources*: Verifying that synthesized claims across multiple retrieved pages remain strictly entailed by cited passages.

### Supported Evidence (Pinned to Source)

- System: Microsoft Bing & Prometheus: Hybrid Web-Scale Retrieval, LLM Reranking & Grounded Search (Microsoft · SIGIR 2024 · Industry).
- Author-reported outcome: Productionized across Bing/Copilot search surfaces with measurable gains in complex query satisfaction.
- Mapped canonical subtheme: retrieval-search-ranking / neural-llm-reranking.

### Boundaries & Limits

- Citation faithfulness under multi-document synthesis remains an active failure mode.
- Production metrics are author-reported; no independent deployment reproduction was performed.
