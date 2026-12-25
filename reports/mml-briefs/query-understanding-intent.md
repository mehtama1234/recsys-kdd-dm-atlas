# Query Understanding & Intent

> **Status:** `draft_awaiting_meaning_review` · **Claims allowed:** `false` · **Kind:** `conference_topic` · **ID:** `conference_topic:query-understanding-intent`

## Provenance

- **Source:** `reports/pillars/retrieval-search-ranking.md`
- **SHA-256:** `956ca2a3e69356d74a19b6ef0e1db4b6be47a9d58371e213bc81da0e6e5bb33a`
- **Inspection scope:** `selected_sections_read`
- **Sections inspected:** Pillar overview and 'Query Understanding & Intent' section in reports/pillars/retrieval-search-ranking.md (44 records, Mature, Academia-Led).

## 5-Rung Why-Ladder

1. **What changed.** Search pipelines rewrite, expand, and classify raw user queries before they reach the index, using query logs and language models. They no longer pass noisy literal strings straight to retrieval.
2. **Why it helps.** Resolving abbreviations, typos, synonyms, and implicit intent bridges the vocabulary gap between how users type and how documents are written.
3. **Why that matters (missing information).** Raw user queries hit a limit of missing information. People type 2–4 terse, misspelled, or ambiguous words that omit the exact terms used in the best documents.
4. **Where you see it.** A user types 'fix leaky sink u-pipe' into a hardware store's search box. Before looking up products, the search engine rewrites the query. It fixes typos, expands short forms and adds the trade term 'P-trap plumbing repair'. Product pages written with 'P-trap' now show up. Without the rewrite, the user's words and the page's words would not overlap.
5. **Disproof test.** Evaluate query rewriting on strict Boolean or rare-entity queries. If aggressive LLM rewriting drifts away from the user's literal constraint (topic drift), precision drops below literal matching.

## MML Layer 1 — Everyday Words First

- **Declared everyday words (6).** `words`, `intent`, `rewrite`, `bridge`, `gap`, `match`

**Question & purpose.** Why do search engines rewrite your query behind the scenes before looking up pages?

**Plain answer.** People type short, messy phrases that rarely match the exact words in helpful pages. The engine rewrites the phrase to capture your real intent. This bridges the gap between your words and the page's words before the lookup starts.

**Answer-changing condition.** Rewriting helps when your phrasing is messy or vague. If you typed an exact name or error code, a rewrite can drift off target and hide the exact match.

## MML Layer 2 — Real Example, Limits & Transfer

**Where you see it.** You type 'movie with talking raccoon space' into a search engine. The top result is 'Guardians of the Galaxy', even though you never typed the title. The engine worked out what you meant before it looked up pages.

**What this example does not show.** An automated rewriter does not always know when to take you literally. It can add conditions you never asked for. It can also change a specific product model number into a different one.

**Transfer puzzle.** A developer searches an internal docs engine for 'error 0x8004'. The new LLM query expander rewrites it to 'general Windows startup failure', and the exact error page drops far down the list. What failed?

- **Strong.** Query rewriting is meant to bridge vocabulary gaps on underspecified queries (information limit); applying unconstrained expansion to exact literal identifiers causes intent drift.
- **Partial.** Notes the rewriter changed the error code without identifying the literal-vs-semantic routing condition.
- **Misconception.** Thinks every query should always be expanded with more synonyms to boost recall.

## MML Layer 3 — Precise Terms & Evidence Boundaries

### Precise Terms Anchored to Plain Meanings

- **Query Rewriting / Reformulation** — *translating messy typing into clear search terms*. Transforming raw user queries to fix spelling, resolve context, or align with document vocabulary.
- **Intent Classification** — *guessing what kind of answer the user wants*. Routing queries by intent (navigational, informational, transactional) to choose retrieval and UI layout.
- **Vocabulary Mismatch** — *user words differ from document words*. The classic IR failure where relevant documents use different terms than the user's query.

### Supported Evidence (Pinned to Source)

- The unified 2022–2026 atlas counts 44 records for Query Understanding & Intent. Of these, 43 are from academia, 0 from industry tracks, 1 from industrial labs and 0 from engineering blogs. The topic's share moved from 0.0% (2022–23) to 0.65% (2025–26). Velocity is 14.0x and the industry share is 2.3% (stage: Mature; lead: Academia-Led).

### Exemplar papers, as recorded

- Industrial-lab & industry-track exemplars in source dossier: Powering Job Search at Scale: LLM-Enhanced Query Understanding in Job Matching Systems (CIKM 2025, title).
- Academic frontier exemplars in source dossier: AdaQE-CG: Adaptive Query Expansion for Web-Scale Generative AI Model and Data Card Generation (WWW 2026, deep_essay); Intent-Aware Neural Query Reformulation for Behavior-Aligned Product Search (SIGIR 2025, abstract); BOND: Bootstrapping From-Scratch Name Disambiguation with Multi-task Promoting (WWW 2024, abstract).

### Boundaries & Limits

- All counts come from the unified atlas corpus, not from a complete count of every proceedings paper. The corpus joins upstream 2024–2026 conference catalogs, 2022–2025 arXiv-indexed baselines and a curated industrial registry.
- Author-reported online or benchmark gains in linked papers were not independently reproduced.
