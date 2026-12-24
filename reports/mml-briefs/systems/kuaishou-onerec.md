# Kuaishou OneRec: Unifying Retrieve and Rank with Generative Recommender

> **Status:** `draft_awaiting_meaning_review` · **Claims allowed:** `false` · **Kind:** `deployed_system` · **ID:** `deployed_system:kuaishou-onerec`

## Provenance

- **Source:** `data/industrial_production_registry.json`
- **SHA-256:** `15f079ff00536a6529164d1eec130db3a656834cb1cc943da4262a29851cd3de`
- **Inspection scope:** `selected_sections_read`
- **Sections inspected:** Registry entry #1: OneRec: Unifying Retrieve and Rank with Generative Recommender and Iterative Preference Alignment (https://arxiv.org/abs/2502.18965).

## 5-Rung Why-Ladder

1. **What changed:** Kuaishou replaced its multi-stage retrieve-and-rank short-video funnel with a single encoder-decoder generative recommender using semantic session codes and iterative preference alignment.
2. **Why it helps:** Generating the final session picks inside one model eliminates stage-to-stage hand-offs where an upstream retriever discards videos before the downstream ranker sees them.
3. **Why that matters (`waiting_or_movement`):** Production short-video stacks hit a waiting_or_movement limit that historically forced multi-stage funnels, creating objective mismatch between retrieval and ranking; unified session generation collapses those stages.
4. **Where you see it:** On Kuaishou's short-video app, OneRec replaces separate steps that first gather candidate videos and then rank them. One model reads a viewer's history and writes out the list of videos for the session. It names each video by a short code shared with similar videos. No early step can drop a good video before the final choice is made.
5. **Disproof test:** Freeze OneRec's semantic codebook for two weeks on a fast-churning short-video feed and compare online watch time against a freshly updated cascade; if codebook drift erodes gains, continuous codebook refresh is essential.

## MML Layer 1 — Everyday Words First

- **Declared everyday words (6):** `stages`, `drop`, `one`, `codes`, `fresh`, `match`

**Question & purpose:** How can a short-video app skip the usual three-stage funnel and still pick videos fast?

**Plain answer:** Give each video one of a set of short codes shared with similar videos. Train one model to write the whole session list directly. That removes the hand-offs between stages, where early steps drop the best videos.

**Answer-changing condition:** This works only if the video codes stay fresh as new videos arrive every hour. If the codes go stale, new videos get the wrong codes and fail to match the right viewers.

## MML Layer 2 — Real Example, Limits & Transfer

**Where you see it:** You open a short-video app and swipe through a session of clips. In a split design, a first step gathers candidates and a second step ranks them. A video cut by the first step never reaches you. With OneRec, one model picks the whole session.

**What this example does not show:** Short-video catalogs change by millions of uploads per day. The video codes drift as the catalog changes. Keeping them up to date is hard work to run day to day.

**Transfer puzzle:** A short-video platform unifies retrieval and ranking into one code-generating model, sees strong week-1 watch time, then watches new-creator views collapse in week 3. What drifted?

- **Strong:** Unified generation removes multi-stage hand-off losses (waiting_or_movement), but rapid short-video churn causes codebook drift and cold-start onboarding gaps if codes are not refreshed.
- **Partial:** Notes new videos aren't showing up without linking it to semantic codebook drift.
- **Misconception:** Assumes unifying retrieve and rank removes the need for continuous catalog/codebook maintenance.

## MML Layer 3 — Precise Terms & Evidence Boundaries

### Precise Terms Anchored to Plain Meanings

- **OneRec** — *single-stage generative session recommender*: Kuaishou's unified encoder-decoder architecture replacing cascaded retrieval and ranking.
- **Iterative Preference Alignment** — *coaching the generator on better session lists*: Using preference optimization (DPO-style) over session reward signals to steer generated lists.

### Supported Evidence (Pinned to Source)

- System: OneRec: Unifying Retrieve and Rank with Generative Recommender and Iterative Preference Alignment (Kuaishou · arXiv 2025 · Industrial Lab System).
- Author-reported outcome: Kuaishou reported online watch-time gains (+1.68% to +6.56% across short-video feeds) while consolidating serving architecture.
- Mapped canonical subtheme: recommender-systems-personalization / generative-recommendation-semantic-ids.

### Boundaries & Limits

- Semantic codebook drift under rapid short-video churn and cold-start item onboarding remain operationally demanding.
- Production metrics are author-reported; no independent deployment reproduction was performed.
