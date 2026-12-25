# Conversational & Agentic RecSys

> **Status:** `draft_awaiting_meaning_review` · **Claims allowed:** `false` · **Kind:** `conference_topic` · **ID:** `conference_topic:conversational-agentic-recsys`

## Provenance

- **Source:** `reports/pillars/recommender-systems-personalization.md`
- **SHA-256:** `124d1e1386937cc38a573f7353d6035d3c3204b50e34f34e4644ef88f4db5ae3`
- **Inspection scope:** `selected_sections_read`
- **Sections inspected:** Pillar overview and 'Conversational & Agentic RecSys' section in reports/pillars/recommender-systems-personalization.md (297 records, Scaling / Productionizing, Co-Evolving).

## 5-Rung Why-Ladder

1. **What changed.** Interactive and agentic recommenders let users state goals, critique suggestions, and steer personas in natural language rather than communicating solely through silent clicks and skips.
2. **Why it helps.** Explicit natural-language feedback resolves ambiguity in one turn (e.g., 'same vibe, less intense, under 30 minutes') that would take dozens of implicit skips to infer.
3. **Why that matters (missing information).** Implicit-feedback feeds hit a limit of missing information. A skip never tells the system *why* you skipped (wrong mood, already seen, too long, or busy right now).
4. **Where you see it.** A music app lets a listener type a request such as 'same vibe, less intense, shorter'. The assistant reads the request and changes the playlist in one step. Without this, the app sees only silent skips. A skip does not say whether the song was too slow, already heard, or wrong for the moment.
5. **Disproof test.** Compare a conversational agent against a matched-UX non-agentic baseline. This separates the synthetic-data/agent loop from the UI change, as noted in RecSys 2026 Spotify industry analysis. If the lift vanishes once UX is matched, the gain came from the interface, not the agent reasoning.

## MML Layer 1 — Everyday Words First

- **Declared everyday words (6).** `tell`, `why`, `skip`, `steer`, `mood`, `clear`

**Question & purpose.** Why is letting people say what they want in plain words so different from guessing from silent clicks?

**Plain answer.** A silent skip does not tell the app why you passed on an item. Letting you state your mood or limit in plain words gives clear feedback in one turn. That replaces dozens of blind guesses.

**Answer-changing condition.** Talking helps when you have a specific mood or limit you can name. When you just want to scroll without effort, typing feels like extra work.

## MML Layer 2 — Real Example, Limits & Transfer

**Where you see it.** A person asks a music app's assistant for 'upbeat songs for running, no lyrics'. The next playlist fits the request. Before such features, the person skipped track after track and hoped the app noticed.

**What this example does not show.** A language-based assistant sometimes names items that the catalog does not have. It needs strict checks against live inventory to prevent this.

**Transfer puzzle.** A music app launches a conversational DJ and sees higher session length than its old playlist page, then credits its new LLM self-improvement loop. What confound did they miss?

- **Strong.** Explicit dialogue removes the doubt about what a skip means (a limit of missing information). But comparing a brand-new conversational UX against an old static UI mixes up the interface change with the agent/training loop. It needs a matched-UX ablation.
- **Partial.** Notes the comparison is unfair because the UI changed, without explaining the implicit-feedback limit or matched-UX test.
- **Misconception.** Treats any online engagement lift on a new chat surface as proof that the LLM reasoning loop itself caused the gain.

## MML Layer 3 — Precise Terms & Evidence Boundaries

### Precise Terms Anchored to Plain Meanings

- **Conversational Recommender System (CRS)** — *steering recommendations by talking*. A dialogue-driven recommender that elicits preferences, explains picks, and refines suggestions across turns.
- **Implicit Feedback Ambiguity** — *a skip does not say why*. The lack of explicit negative-reason signal in click/skip logs.
- **Matched-Experience Ablation** — *testing the engine without changing the screen*. An experimental control holding the user interface constant while swapping only the underlying model or training loop.

### Supported Evidence (Pinned to Source)

- The unified 2022–2026 atlas counts 297 records for Conversational & Agentic RecSys. Of these, 237 are from academia, 19 from industry tracks, 37 from industrial labs and 4 from engineering blogs. The topic's share moved from 3.65% (2022–23) to 3.72% (2025–26). Velocity is 1.02x and the industry share is 20.2% (stage: Scaling / Productionizing; lead: Co-Evolving).

### Exemplar papers, as recorded

- Industrial-lab & industry-track exemplars in source dossier: Conversational & Proactive Music Discovery Agents at Spotify (RecSys 2026, deployed_system); HumanLLM: Towards Personalized Understanding and Simulation of Human Nature (KDD 2026, deep_essay); PI2I: A Personalized Item-Based Collaborative Filtering Retrieval Framework (WWW 2026, deep_essay).
- Academic frontier exemplars in source dossier: AgenticShop: Benchmarking Agentic Product Curation for Personalized Web Shopping (WWW 2026, deep_essay); Exploring and Improving Cross- and Multi-Domain Personalized Question Answering via a Dual Retrieval Augmentation Approach (SIGIR 2026, deep_essay); Not All Information Brings Benefits: Personalization-Driven Agent Debate for Conversational Recommendation (WWW 2026, deep_essay).

### Boundaries & Limits

- All counts come from the unified atlas corpus, not from a complete count of every proceedings paper. The corpus joins upstream 2024–2026 conference catalogs, 2022–2025 arXiv-indexed baselines and a curated industrial registry.
- Author-reported online or benchmark gains in linked papers were not independently reproduced.

### Exemplar limits, as recorded

- Recorded exemplar limit (Conversational & Proactive Music Discovery Agents at Spotify): Online lift conflates the broader conversational UX change with the underlying synthetic-data training loop.
- Recorded exemplar limit (HumanLLM: Towards Personalized Understanding and Simulation ): The paper assumes public platform data accurately represents individual thinking; people present different selves on different platforms, and public posts are filtered versions. The dataset covers only users on specific
