# Sequential & Long-Horizon Modeling

> **Status:** `draft_awaiting_meaning_review` · **Claims allowed:** `false` · **Kind:** `conference_topic` · **ID:** `conference_topic:sequential-long-horizon-modeling`

## Provenance

- **Source:** `reports/pillars/recommender-systems-personalization.md`
- **SHA-256:** `124d1e1386937cc38a573f7353d6035d3c3204b50e34f34e4644ef88f4db5ae3`
- **Inspection scope:** `selected_sections_read`
- **Sections inspected:** Pillar overview and 'Sequential & Long-Horizon Modeling' section in reports/pillars/recommender-systems-personalization.md (125 records, Scaling / Productionizing, Co-Evolving).

## 5-Rung Why-Ladder

1. **What changed.** Recommenders model thousands of ordered lifelong user actions using compressed subsequences, hierarchical transformers, or state-space models instead of looking only at the last 20–50 clicks.
2. **Why it helps.** Longer action histories preserve recurring seasonal tastes and distinct multi-interest clusters rather than letting one recent binge overwrite a user's long-term profile.
3. **Why that matters (waiting or movement).** Lifelong user modeling hits a limit of waiting or movement. Full quadratic attention over 10,000 past events per request exceeds real-time latency and memory budgets. This forces compression or state-space architectures.
4. **Where you see it.** A video app has years of watch history for a user who loves jazz and hiking. One weekend the user watches plumbing tutorials. A model that reads only the last 20–50 clicks fills the feed with plumbing. A model that reads thousands of past actions, in compressed form, still shows jazz and hiking too.
5. **Disproof test.** Compare a 10,000-event lifelong sequence model against a 50-event recent-window model on fast-changing impulse categories (e.g., breaking news). If old history adds noise or latency without lifting retention, short windows are enough.

## MML Layer 1 — Everyday Words First

- **Declared everyday words (6).** `history`, `memory`, `recent`, `binge`, `compress`, `fast`

**Question & purpose.** Why does one random weekend binge take over your feed, and why can't apps read your whole history every second?

**Plain answer.** Short memory lets one odd binge push out your real tastes. Reading thousands of old actions live is too slow. Apps compress old history into compact highlights. This keeps long-term memory fast enough to use.

**Answer-changing condition.** Long memory pays off when your tastes repeat over months. For breaking news or one-off errands, recent clicks matter far more than last year's history.

## MML Layer 2 — Real Example, Limits & Transfer

**Where you see it.** You watch a few cooking videos to plan one dinner party. The next day your feed is full of recipes, and your usual music videos are gone. Apps that keep a longer history bring your regular interests back faster.

**What this example does not show.** Automated compression picks what to keep without human judgment. It can drop a rare interest. It can also hold on to tastes the user outgrew years ago.

**Transfer puzzle.** A streaming service caches a user's 2-year taste summary to save serving time. After the user's kids stop watching cartoons, the feed still pushes cartoons for months. What is the trade-off?

- **Strong.** Compressing/caching lifelong history solves the serving latency limit (waiting or movement), but stale summaries lag behind genuine taste shifts unless paired with decay or recent-interest gating.
- **Partial.** Suggests updating the cache more often without connecting serving cost to long-vs-short memory balance.
- **Misconception.** Believes simply storing longer raw histories with no decay always improves relevance.

## MML Layer 3 — Precise Terms & Evidence Boundaries

### Precise Terms Anchored to Plain Meanings

- **Lifelong User Behavior Modeling** — *remembering years of actions without slowing down*. Retrieving or compressing thousands of historical user interactions per request (e.g., SIM, TWIN, Netflix foundation recsys).
- **Sequential Recommendation** — *predicting the next item from ordered history*. Modeling user interactions as an ordered sequence (e.g., SASRec, Mamba/state-space, HSTU).
- **Interest Over-Smoothing** — *blending distinct hobbies into bland averages*. Collapsing a user's separate interests (e.g., cooking and fitness) into one muddled vector.

### Supported Evidence (Pinned to Source)

- The unified 2022–2026 atlas counts 125 records for Sequential & Long-Horizon Modeling. Of these, 99 are from academia, 7 from industry tracks, 18 from industrial labs and 1 from engineering blogs. The topic's share moved from 2.19% (2022–23) to 1.44% (2025–26). Velocity is 0.67x and the industry share is 20.8% (stage: Scaling / Productionizing; lead: Co-Evolving).

### Exemplar papers, as recorded

- Industrial-lab & industry-track exemplars in source dossier: Foundation Models for Personalized Recommendations at Netflix (EngineeringBlog 2025, deployed_system); Countering Interest Over-Smoothing: Distilling Latent Factors via Diffusion for Multi-Interest Retrieval (SIGIR 2026, deep_essay); Purifying Interaction Sequences: Topology-Aware Spectral Denoising for Side-Information Integrated Sequential Recommendation (RecSys 2026, abstract).
- Academic frontier exemplars in source dossier: Lifelong Sequential Recommendation with Adaptive Subsequence Compression and Contextual Fusion (WWW 2026, deep_essay); An Analysis of Attribute Utilization in Side Information-integrated Sequential Recommendation (SIGIR 2026, deep_essay); Temporal-Series-Aware Adaptive Positional Encoding for Transformer-based Sequential Recommendation (WWW 2026, deep_essay).

### Boundaries & Limits

- All counts come from the unified atlas corpus, not from a complete count of every proceedings paper. The corpus joins upstream 2024–2026 conference catalogs, 2022–2025 arXiv-indexed baselines and a curated industrial registry.
- Author-reported online or benchmark gains in linked papers were not independently reproduced.

### Exemplar limits, as recorded

- Recorded exemplar limit (Foundation Models for Personalized Recommendations at Netfli): Latency budgets still require distilling or caching foundation representations rather than running full autoregressive decoding per request.
- Recorded exemplar limit (Countering Interest Over-Smoothing: Distilling Latent Factor): The method assumes that interests are genuinely disentangled in user behavior, which may not hold if interests are correlated or overlapping. A cooking enthusiast might also be interested in nutrition, and these interest
