# Conversational & Interactive Search

> **Status:** `draft_awaiting_meaning_review` · **Claims allowed:** `false` · **Kind:** `conference_topic` · **ID:** `conference_topic:conversational-interactive-search`

## Provenance

- **Source:** `reports/pillars/retrieval-search-ranking.md`
- **SHA-256:** `956ca2a3e69356d74a19b6ef0e1db4b6be47a9d58371e213bc81da0e6e5bb33a`
- **Inspection scope:** `selected_sections_read`
- **Sections inspected:** Pillar overview and 'Conversational & Interactive Search' section in reports/pillars/retrieval-search-ranking.md (18 records, Plateauing, Academia-Led).

## 5-Rung Why-Ladder

1. **What changed.** Search interfaces support multi-turn dialogue, clarifying questions, and stateful session refinement instead of forcing users to pack an entire complex need into one static keyword box.
2. **Why it helps.** Asking a targeted clarifying question or refining across turns elicits hidden constraints (budget, skill level, context) that a two-word query omits.
3. **Why that matters (missing information).** One-shot search hits a limit of missing information. Short queries are fundamentally underspecified, so no single static ranking can satisfy mutually exclusive user intents at once.
4. **Where you see it.** A person types 'tape' into a hardware store's website. Instead of listing 200 kinds of tape, the search asks 'for painting walls or fixing pipes?'. The answer adds a need the first query left out. The site then ranks only tapes that fit that use.
5. **Disproof test.** Compare a multi-turn clarifying interface against a fast one-shot search page on simple navigational queries ('weather Seattle'). If extra turns increase time-to-success without improving satisfaction, dialogue gets in the way.

## MML Layer 1 — Everyday Words First

- **Declared everyday words (6).** `ask`, `turns`, `clues`, `narrow`, `box`, `goal`

**Question & purpose.** Why can a short back-and-forth beat a single search box on tricky questions?

**Plain answer.** A short query in a search box rarely holds all your hidden needs, so the system guesses. One quick follow-up question pulls out the missing clues. The results then narrow to your real goal.

**Answer-changing condition.** Asking helps when your goal is vague or complex. When you already know the exact page you want, extra turns slow you down.

## MML Layer 2 — Real Example, Limits & Transfer

**Where you see it.** A person asks a travel site's assistant for flights. The assistant asks for dates and budget before showing results. The list then holds only flights that fit.

**What this example does not show.** A human helper notices impatience and stops asking. Automated search assistants sometimes ask annoying or repeated questions. Those questions push users back to plain keyword search.

**Transfer puzzle.** A support portal adds a chatbot that always asks three clarifying questions before showing any help articles, even when users type 'reset password'. Why did user satisfaction drop?

- **Strong.** Clarifying turns only help when the query is underspecified (information limit); forcing turns on clear, navigational intents adds pure friction.
- **Partial.** Says the bot asks too many questions without distinguishing underspecified vs. clear intents.
- **Misconception.** Assumes conversational search is always superior to one-shot search regardless of query clarity.

## MML Layer 3 — Precise Terms & Evidence Boundaries

### Precise Terms Anchored to Plain Meanings

- **Conversational Search** — *multi-turn search with memory*. Interactive IR where queries, clarifications, and results evolve across stateful dialogue turns.
- **Clarifying Question Generation** — *asking one question to split ambiguous intents*. Selecting a minimal follow-up question that maximizes information gain over candidate user intents.
- **Exploratory Search** — *learning what you want as you search*. Open-ended search tasks where the user's own goal refines as they inspect intermediate results.

### Supported Evidence (Pinned to Source)

- The unified 2022–2026 atlas counts 18 records for Conversational & Interactive Search. Of these, 16 are from academia, 0 from industry tracks, 2 from industrial labs and 0 from engineering blogs. The topic's share moved from 0.58% (2022–23) to 0.2% (2025–26). Velocity is 0.4x and the industry share is 11.1% (stage: Plateauing; lead: Academia-Led).

### Exemplar papers, as recorded

- Industrial-lab & industry-track exemplars in source dossier: Can LLMs Really Help Query Understanding In Web Search? A Practical Perspective (CIKM 2025, title); Leveraging Generative Models for Real-Time Query-Driven Text Summarization in Large-Scale Web Search (CIKM 2025, title).
- Academic frontier exemplars in source dossier: (Everything You Never Knew You Needed To Know About) Rank-Biased Measurement For Web Search (WWW 2026, deep_essay); Cognitive Style Shapes Search Behaviours: An fNIRS Study of Exploratory Search (SIGIR 2026, deep_essay); Evaluating Proactivity in Conversational Search through Anticipatory Retrieval (SIGIR 2026, deep_essay).

### Boundaries & Limits

- All counts come from the unified atlas corpus, not from a complete count of every proceedings paper. The corpus joins upstream 2024–2026 conference catalogs, 2022–2025 arXiv-indexed baselines and a curated industrial registry.
- Author-reported online or benchmark gains in linked papers were not independently reproduced.
