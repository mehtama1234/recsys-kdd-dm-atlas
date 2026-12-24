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
4. **Where you see it:** A person types a question into Microsoft Bing. Fast indexes pull candidate pages from the web, and a compact scoring model picks the top few. A language model then writes a short answer from only those pages. Each claim carries a citation to the page it came from. The whole process runs within seconds.
5. **Disproof test:** Audit multi-document synthesized answers for citation entailment (does the cited page actually support the exact merged sentence?); if cross-page synthesis introduces ungrounded blends, citation checks are failing.

## MML Layer 1 — Everyday Words First

- **Declared everyday words (6):** `fast`, `fresh`, `clip`, `cite`, `blend`, `check`

**Question & purpose:** How can a web search engine pull fresh pages from billions of sites and write a cited answer in seconds?

**Plain answer:** It splits the job into steps. Fast indexes pull fresh pages, and a compact scoring model picks the top few. Then a writer summarizes only those pages and cites each one. That keeps live web answers fast and easy to check.

**Answer-changing condition:** Cited answers stay trustworthy only when each blended claim matches its cited page. Merging facts from several pages still risks subtle mix-ups.

## MML Layer 2 — Real Example, Limits & Transfer

**Where you see it:** You ask a search engine a question and get a short written answer at the top. Each sentence has a small link to the page it came from. You can click a link to check that the page says what the answer claims.

**What this example does not show:** Two source pages sometimes disagree. The automated writer can blend them smoothly into one sentence under one citation. It does not always flag the conflict.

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
