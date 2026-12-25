# Popularity, Exposure & Position Bias

> **Status:** `draft_awaiting_meaning_review` · **Claims allowed:** `false` · **Kind:** `conference_topic` · **ID:** `conference_topic:popularity-exposure-position-bias`

## Provenance

- **Source:** `reports/pillars/trust-safety-privacy-fairness.md`
- **SHA-256:** `29b9b18ae631a3ecebb16e6240f4605c88a29702e69313554fe526a5b6f38562`
- **Inspection scope:** `selected_sections_read`
- **Sections inspected:** Pillar overview and 'Popularity, Exposure & Position Bias' section in reports/pillars/trust-safety-privacy-fairness.md (30 records, Plateauing, Academia-Led).

## 5-Rung Why-Ladder

1. **What changed.** Ranking systems explicitly model position, familiarity, and popularity biases and audit multi-day exposure drift (e.g., controlled-account audits) rather than treating raw click counts as unbiased preference.
2. **Why it helps.** Separating 'clicked because it was placed #1 and already famous' from genuine fit slows rich-get-richer feedback loops and surfaces overlooked long-tail items.
3. **Why that matters (feedback or delay).** Interactive feeds hit a limit of feedback or delay. Showing popular items at the top generates more clicks. Those clicks train tomorrow's model to show them even more, so exposure becomes more and more skewed.
4. **Where you see it.** A music app puts last week's 10 most-played songs at the top of every home screen. People tap the top items more because they see them first. Those taps feed into next week's training data. The model concludes the same 10 songs are best and pushes them harder. Modeling position and fame separately gives new songs a fair chance.
5. **Disproof test.** Run a multi-week live study under continuous retraining (like the YouTube Music industry study). Measure both popularity concentration and real discovery. If continuous retraining cancels a serving-time debiasing boost within days, static debiasing is not enough.

## MML Layer 1 — Everyday Words First

- **Declared everyday words (6).** `top`, `famous`, `loop`, `hidden`, `drift`, `fair`

**Question & purpose.** Why do already famous items keep winning in feeds even when people would love lesser-known ones?

**Plain answer.** Items at the top get more clicks simply because people see them first. Those extra clicks tell the next model to push them even higher. Adjusting for position and fame breaks this one-way loop. Good items that stayed hidden get a fair chance.

**Answer-changing condition.** This helps when good lesser-known items are hidden by the loop. If a famous item wins because almost everyone truly prefers it, pushing it down hurts people.

## MML Layer 2 — Real Example, Limits & Transfer

**Where you see it.** You open a video app and the top row shows the same 5 famous videos you saw yesterday. Newer videos you would enjoy sit far down the page. Few people scroll that far, so those videos rarely get clicks.

**What this example does not show.** A live system trains its model again on fresh logs, over and over. Over several days, that training can quietly undo a fix that added variety at serving time. Teams must check exposure across days to catch this drift.

**Transfer puzzle.** A music app adds a serving-time penalty on popular artists. In week 1 long-tail plays rise, but by week 3 the effect disappears under continuous daily retraining. What happened?

- **Strong.** Feedback loops under continuous training (a limit of feedback or delay) adapt around serving-time tweaks. Reducing popularity dominance also does not automatically create true discovery without measuring sustained return.
- **Partial.** Notes the model retrained over the tweak without distinguishing popularity reduction from genuine discovery.
- **Misconception.** Assumes a one-time serving-time popularity penalty permanently solves exposure bias.

## MML Layer 3 — Precise Terms & Evidence Boundaries

### Precise Terms Anchored to Plain Meanings

- **Position & Popularity Bias** — *clicks caused by top placement or prior fame*. Systematic skew where users click top-ranked or widely known items disproportionately relative to true intrinsic fit.
- **Personalization Drift** — *feeds narrowing over repeated sessions*. Multi-day shift in topic or stance exposure driven by iterative user-model feedback loops (e.g., UMAP 2026 TikTok audit).
- **Familiarity Bias** — *preferring items merely because they were seen before*. User tendency to engage with previously encountered items over equally good unfamiliar ones.

### Supported Evidence (Pinned to Source)

- The unified 2022–2026 atlas counts 30 records for Popularity, Exposure & Position Bias. Of these, 27 are from academia, 1 from industry tracks, 2 from industrial labs and 0 from engineering blogs. The topic's share moved from 1.02% (2022–23) to 0.32% (2025–26). Velocity is 0.35x and the industry share is 10.0% (stage: Plateauing; lead: Academia-Led).

### Exemplar papers, as recorded

- Industrial-lab & industry-track exemplars in source dossier: Learning to Alleviate Familiarity Bias in Video Recommendation (WWW 2026, deep_essay); Baseline and Incremental: User, Item, and Request Debiasing in Instagram Feed Ranking (arXiv 2026, abstract); USD: A User-Intent-Driven Sampling and Dual-Debiasing Framework for Large-Scale Homepage Recommendations (RecSys 2025, abstract).
- Academic frontier exemplars in source dossier: Cross-Category Basket Recommendation via Transactional Debiasing and Graph Propagation (SIGIR 2026, deep_essay); SAGERec: Sampling and Gating for Enhanced Long-Tail Item Recommendations (WSDM 2026, deep_essay); Long-Tailed Recognition of Evidential Experts for Graph-level Classification (WWW 2026, deep_essay).

### Boundaries & Limits

- All counts come from the unified atlas corpus, not from a complete count of every proceedings paper. The corpus joins upstream 2024–2026 conference catalogs, 2022–2025 arXiv-indexed baselines and a curated industrial registry.
- Author-reported online or benchmark gains in linked papers were not independently reproduced.

### Exemplar limits, as recorded

- Recorded exemplar limit (Learning to Alleviate Familiarity Bias in Video Recommendati): The available abstract does not specify the familiarity features, correction formula, candidate-set coverage, experiment duration, user and creator definitions, or statistical uncertainty. Familiarity can reflect real pr
