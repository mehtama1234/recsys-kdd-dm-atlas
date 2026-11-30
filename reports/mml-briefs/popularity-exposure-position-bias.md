# Popularity, Exposure & Position Bias

> **Status:** `draft_awaiting_meaning_review` · **Claims allowed:** `false` · **Kind:** `conference_topic` · **ID:** `conference_topic:popularity-exposure-position-bias`

## Provenance

- **Source:** `reports/pillars/trust-safety-privacy-fairness.md`
- **SHA-256:** `8373f5f61c6e38406203bc3693fd5767278d9c28181cc899c58d0f9576dbd97f`
- **Inspection scope:** `selected_sections_read`
- **Sections inspected:** Pillar overview and 'Popularity, Exposure & Position Bias' section in reports/pillars/trust-safety-privacy-fairness.md (30 records, Plateauing, Academia-Led).

## 5-Rung Why-Ladder

1. **What changed:** Ranking systems explicitly model position, familiarity, and popularity biases and audit multi-day exposure drift (e.g., controlled-account audits) rather than treating raw click counts as unbiased preference.
2. **Why it helps:** Separating 'clicked because it was placed #1 and already famous' from genuine fit slows rich-get-richer feedback loops and surfaces overlooked long-tail items.
3. **Why that matters (`feedback_or_delay`):** Interactive feeds hit a feedback_or_delay limit: showing popular items at the top generates more clicks, which trains tomorrow's model to show them even more, creating self-reinforcing exposure skew and drift.
4. **Simple picture:** If a bookstore puts only last week's top-10 bestsellers by the front door and hides new authors in the back corner, next week's sales receipts simply confirm the same 10 books.
5. **Disproof test:** Run a multi-week live study under continuous retraining (like the YouTube Music industry study) measuring both popularity concentration and genuine discovery; if continuous retraining neutralizes a serving-time debiasing boost within days, static debiasing is insufficient.

## MML Layer 1 — Everyday Words First

- **Declared everyday words (6):** `top`, `famous`, `loop`, `hidden`, `drift`, `fair`

**Question & purpose:** Why do already-famous items keep dominating feeds even when users might love lesser-known ones?

**Plain answer:** Items placed at the top get clicked more simply because people see them first, and those extra clicks tell tomorrow's model to push them even harder. Adjusting for position and fame breaks that one-way loop.

**Answer-changing condition:** Debiasing helps when good lesser-known items are being hidden by the loop. If a famous item is popular simply because almost everyone truly prefers it, hiding it hurts users.

## MML Layer 2 — Analogy, Boundary & Transfer

**Familiar situation:** A radio station playing only the top-5 chart songs every hour, so listeners only ever request those same 5 songs.

**What the analogy does not preserve:** A radio DJ notices repetition right away, whereas continuous retraining in production feeds can quietly undo a serving-time diversity tweak over several days.

**Transfer puzzle:** A music app adds a serving-time penalty on popular artists; in week 1 long-tail plays rise, but by week 3 the effect disappears under continuous daily retraining. What happened?

- **Strong:** Feedback loops under continuous training (feedback_or_delay) adapt around serving-time tweaks; reducing popularity dominance also does not automatically create true discovery without measuring sustained return.
- **Partial:** Notes the model retrained over the tweak without distinguishing popularity reduction from genuine discovery.
- **Misconception:** Assumes a one-time serving-time popularity penalty permanently solves exposure bias.

## MML Layer 3 — Precise Terms & Evidence Boundaries

### Precise Terms Anchored to Plain Meanings

- **Position & Popularity Bias** — *clicks caused by top placement or prior fame*: Systematic skew where users click top-ranked or widely known items disproportionately relative to true intrinsic fit.
- **Personalization Drift** — *feeds narrowing over repeated sessions*: Multi-day shift in topic or stance exposure driven by iterative user-model feedback loops (e.g., UMAP 2026 TikTok audit).
- **Familiarity Bias** — *preferring items merely because they were seen before*: User tendency to engage with previously encountered items over equally good unfamiliar ones.

### Supported Evidence (Pinned to Source)

- Unified 2022–2026 atlas counts for Popularity, Exposure & Position Bias: 30 records (27 academia, 1 industry track, 2 industrial lab, 0 engineering blog); share shifted from 1.02% (2022–23) to 0.32% (2025–26) (0.35x velocity, 10.0% industry share, Plateauing, Academia-Led).
- Industrial-lab & industry-track exemplars in source dossier: Learning to Alleviate Familiarity Bias in Video Recommendation (WWW 2026, deep_essay); Baseline and Incremental: User, Item, and Request Debiasing in Instagram Feed Ranking (arXiv 2026, abstract); USD: A User-Intent-Driven Sampling and Dual-Debiasing Framework for Large-Scale Homepage Recommendations (RecSys 2025, abstract).
- Academic frontier exemplars in source dossier: Cross-Category Basket Recommendation via Transactional Debiasing and Graph Propagation (SIGIR 2026, deep_essay); SAGERec: Sampling and Gating for Enhanced Long-Tail Item Recommendations (WSDM 2026, deep_essay); Long-Tailed Recognition of Evidential Experts for Graph-level Classification (WWW 2026, deep_essay).

### Boundaries & Limits

- All counts reflect the unified atlas corpus (upstream 2024–2026 conference catalogs + 2022–2025 arXiv-indexed baselines + curated industrial registry) rather than an exhaustive proceedings census.
- Author-reported online or benchmark gains in linked papers were not independently reproduced.
- Recorded exemplar limit (Learning to Alleviate Familiarity Bias in Video Recommendati): The available abstract does not specify the familiarity features, correction formula, candidate-set coverage, experiment duration, user and creator definitions, or statistical uncertainty. Familiarity can reflect real pr
