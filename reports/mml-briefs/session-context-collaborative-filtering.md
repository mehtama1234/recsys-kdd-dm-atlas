# Session, Context & Collaborative Filtering

> **Status:** `draft_awaiting_meaning_review` · **Claims allowed:** `false` · **Kind:** `conference_topic` · **ID:** `conference_topic:session-context-collaborative-filtering`

## Provenance

- **Source:** `reports/pillars/recommender-systems-personalization.md`
- **SHA-256:** `124d1e1386937cc38a573f7353d6035d3c3204b50e34f34e4644ef88f4db5ae3`
- **Inspection scope:** `selected_sections_read`
- **Sections inspected:** Pillar overview and 'Session, Context & Collaborative Filtering' section in reports/pillars/recommender-systems-personalization.md (804 records, Scaling / Productionizing, Industry-Led).

## 5-Rung Why-Ladder

1. **What changed.** Context-aware and session-based recommenders base collaborative filtering on immediate session intent, time, and location (e.g., next-POI, current basket). They no longer rely on a single timeless user vector.
2. **Why it helps.** Separating right-now context from long-term averages lets the system distinguish a weekday commute from a weekend family trip or a gift purchase for someone else.
3. **Why that matters (missing information).** Static collaborative filtering hits a limit of missing information. Averaging all past behavior into one timeless user profile erases the immediate context. That context can completely change what is relevant right now.
4. **Where you see it.** A food delivery app sees the same user order one quick coffee at 7 a.m. on a weekday. At 8 p.m. on a Saturday, that user orders dinner for six people. A single average profile would mix these two habits. Instead the app reads the current session, the time and the location. It suggests what fits this order, not the user's blended average.
5. **Disproof test.** Compare context-conditioned scoring against static collaborative filtering on a single-context utility (e.g., B2B parts reordering); if time/location context adds zero lift, static co-occurrence captures the signal.

## MML Layer 1 — Everyday Words First

- **Declared everyday words (6).** `now`, `place`, `mood`, `group`, `average`, `session`

**Question & purpose.** Why does knowing what you liked last week fail if the app ignores what you are doing right now?

**Plain answer.** One lifetime average blurs your workday habits, weekend trips and gift shopping together. Reading your current session, time and place shows what fits right now. The app suggests that instead of your blended average.

**Answer-changing condition.** Session context matters when the same person has different needs across the week. If someone always uses an app for one fixed task, context adds little.

## MML Layer 2 — Real Example, Limits & Transfer

**Where you see it.** A map app suggests coffee shops near your train station at 8 a.m. At 7 p.m. it suggests dinner spots near home. The app uses the time and your location, not just your past favorites.

**What this example does not show.** Time of day is easy to read, but other context is not. Telling whether a shopping session is a gift for someone else or a personal purchase is noisy. It is easy to get wrong.

**Transfer puzzle.** A parent uses their shopping account for one evening to buy a birthday toy for a nephew, and their homepage is flooded with toys for weeks. How does session-aware modeling prevent this?

- **Strong.** Separating short-term session intent from long-term user profiles prevents transient context (a gift session) from corrupting the permanent profile (information limit).
- **Partial.** Suggests ignoring one-off clicks without distinguishing session-level state from long-term preference state.
- **Misconception.** Thinks collaborative filtering needs more historical years of data to ignore a single gift session.

## MML Layer 3 — Precise Terms & Evidence Boundaries

### Precise Terms Anchored to Plain Meanings

- **Collaborative Filtering (CF)** — *matching people with similar past picks*. Predicting preferences from patterns across many users' interaction matrices.
- **Session-Based Recommendation** — *reading the current visit's intent*. Modeling short, anonymous or transient interaction sequences to capture right-now intent.
- **Context-Aware / Next-POI Recommendation** — *factoring in time and place*. Conditioning item or location predictions on temporal, spatial, and situational context.

### Supported Evidence (Pinned to Source)

- The unified 2022–2026 atlas counts 804 records for Session, Context & Collaborative Filtering. Of these, 625 are from academia, 69 from industry tracks, 110 from industrial labs and 0 from engineering blogs. The topic's share moved from 21.61% (2022–23) to 7.7% (2025–26). Velocity is 0.36x and the industry share is 22.3% (stage: Scaling / Productionizing; lead: Industry-Led).

### Exemplar papers, as recorded

- Industrial-lab & industry-track exemplars in source dossier: ONeRec: Towards Openness-Aware and Adaptive Proactive News Recommendation (WWW 2026, deep_essay); An Action-Aware Generative Sequence Modeling for Short Video Recommendation (SIGIR 2026, deep_essay); From Agnostic to Specific: Latent Preference Diffusion for Multi-Behavior Sequential Recommendation (KDD 2026, deep_essay).
- Academic frontier exemplars in source dossier: Unleashing the Potential of Neighbors: Diffusion-based Latent Neighbor Generation for Session-based Recommendation (KDD 2026, deep_essay); ZoRRO: A Zero-Weight Personalized Recommender System for Scalable News Recommendation (SIGIR 2026, deep_essay); Multi-Perspective Driven Expected Location Preferences for Next POI Recommendations (SIGIR 2026, deep_essay).

### Boundaries & Limits

- All counts come from the unified atlas corpus, not from a complete count of every proceedings paper. The corpus joins upstream 2024–2026 conference catalogs, 2022–2025 arXiv-indexed baselines and a curated industrial registry.
- Author-reported online or benchmark gains in linked papers were not independently reproduced.

### Exemplar limits, as recorded

- Recorded exemplar limit (ONeRec: Towards Openness-Aware and Adaptive Proactive News R): Several assumptions have to hold. Reading history must actually reveal openness to novelty, not just reflect what the site previously exposed or what happened to be available. The target news direction must be chosen res
- Recorded exemplar limit (An Action-Aware Generative Sequence Modeling for Short Video): The method assumes that action sequences are predictable from historical sequences, which may not hold if user behavior is highly exploratory or influenced by external factors. The model requires rich action histories to
