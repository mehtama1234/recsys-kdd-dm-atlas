# Spotify: Conversational & Proactive Music Discovery Agents

> **Status:** `draft_awaiting_meaning_review` · **Claims allowed:** `false` · **Kind:** `deployed_system` · **ID:** `deployed_system:spotify-conversational-agents`

## Provenance

- **Source:** `data/industrial_production_registry.json`
- **SHA-256:** `15f079ff00536a6529164d1eec130db3a656834cb1cc943da4262a29851cd3de`
- **Inspection scope:** `selected_sections_read`
- **Sections inspected:** Registry entry #7: Conversational & Proactive Music Discovery Agents at Spotify (https://recsys.acm.org/recsys26/contributions/).

## 5-Rung Why-Ladder

1. **What changed:** Spotify paired LLM conversational agents grounded in music catalog retrieval with synthetic-data self-improvement loops for open-ended mood and context discovery.
2. **Why it helps:** Letting listeners describe nuanced moods and constraints in natural language elicits intent that static playlist browsing hides.
3. **Why that matters (`information`):** Static music feeds hit an information limit: silent skips never explain a listener's specific mood or occasion, yet evaluating conversational agents requires separating the UX shift from the underlying training loop.
4. **Simple picture:** Asking a knowledgeable music friend for 'calm rainy-day jazz with no vocals' instead of skipping twenty random playlists.
5. **Disproof test:** Run a matched-experience ablation keeping the conversational UI identical while turning off the synthetic-data self-improvement loop; if online lift disappears, the UX change — not the self-improvement loop — drove the gain.

## MML Layer 1 — Everyday Words First

- **Declared everyday words (6):** `mood`, `ask`, `skip`, `words`, `test`, `fair`

**Question & purpose:** How do conversational music agents help with open-ended moods, and what makes their online gains tricky to credit?

**Plain answer:** Plain words let listeners ask for an exact mood in one turn instead of skipping tracks blindly. Still, when a brand-new chat screen beats an old page, you need a matched test to tell whether the chat screen or the training loop caused the win.

**Answer-changing condition:** Conversational discovery shines when you know a mood you want to describe. When you just want instant background music, typing feels slower than tapping play.

## MML Layer 2 — Analogy, Boundary & Transfer

**Familiar situation:** Opening a new cafe with both a nicer patio and new coffee beans — if sales rise, you cannot tell whether the patio or the beans drove the jump until you test one at a time.

**What the analogy does not preserve:** A cafe owner can swap beans cleanly in a day, whereas conversational agents intertwine prompt wording, retrieval catalog grounding, and UI flow.

**Transfer puzzle:** A music app tests a new conversational agent with synthetic self-training against its old static search bar and reports +9% session satisfaction, crediting synthetic training. What is missing?

- **Strong:** Dialogue solves implicit-skip ambiguity (information limit), but comparing a new conversational UX against a static search bar confounds UI change with synthetic self-training — requiring a matched-UX ablation.
- **Partial:** Notes the UI changed without proposing a matched-experience ablation.
- **Misconception:** Credits all online lift from a new conversational product solely to its underlying model training trick.

## MML Layer 3 — Precise Terms & Evidence Boundaries

### Precise Terms Anchored to Plain Meanings

- **Catalog-Grounded Conversational Agent** — *chat helper locked to real songs*: An LLM dialogue agent retrieving and ranking real catalog items rather than hallucinating titles.
- **Factorial / Matched-UX Ablation** — *changing one piece while holding the screen fixed*: Isolating model/training improvements from interface changes in online experiments.

### Supported Evidence (Pinned to Source)

- System: Conversational & Proactive Music Discovery Agents at Spotify (Spotify · RecSys 2026 · Industry).
- Author-reported outcome: Spotify reported online engagement lifts over session-refinement baselines on conversational discovery surfaces.
- Mapped canonical subtheme: recommender-systems-personalization / conversational-agentic-recsys.

### Boundaries & Limits

- Online lift conflates the broader conversational UX change with the underlying synthetic-data training loop.
- Production metrics are author-reported; no independent deployment reproduction was performed.
