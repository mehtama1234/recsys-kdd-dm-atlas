# Online A/B Testing & Variance Reduction

> **Status:** `draft_awaiting_meaning_review` · **Claims allowed:** `false` · **Kind:** `conference_topic` · **ID:** `conference_topic:online-ab-testing-variance-reduction`

## Provenance

- **Source:** `reports/pillars/evaluation-experimentation-offline-online.md`
- **SHA-256:** `3e0882b9593476c935f3b8b60e97ea106f675f942f89f916de2ba0fd2fc6962f`
- **Inspection scope:** `selected_sections_read`
- **Sections inspected:** Pillar overview and 'Online A/B Testing & Variance Reduction' section in reports/pillars/evaluation-experimentation-offline-online.md (11 records, Scaling / Productionizing, Industry-Led).

## 5-Rung Why-Ladder

1. **What changed:** Experimentation platforms apply pre-experiment covariate adjustment (CUPED), cluster/graph randomization, and surrogate metrics instead of relying on raw unadjusted difference-in-means over user splits.
2. **Why it helps:** Subtracting predictable pre-experiment user variation shrinks measurement noise without biasing the average, letting teams detect small real effects with far fewer users or days.
3. **Why that matters (`sample_support`):** Online experiments hit a sample_support limit: real user metrics have huge natural variance (heavy users vs. casual users), drowning out true 0.5% product improvements unless noise is reduced.
4. **Simple picture:** Comparing two running shoes by measuring each runner's improvement over their own previous time reveals a real 2-second edge that disappears if you just average fast pros and slow beginners together.
5. **Disproof test:** Run an A/A test (identical treatment and control) with the variance-reduction pipeline enabled; if false-positive rates exceed 5% at alpha=0.05 or pre-experiment covariates leak post-treatment state, the estimator is invalid.

## MML Layer 1 — Everyday Words First

- **Declared everyday words (6):** `noise`, `before`, `after`, `test`, `fair`, `small`

**Question & purpose:** Why can a real improvement disappear inside a live test, and how do teams spot small gains faster?

**Plain answer:** People vary wildly in how much they use an app, so raw averages are noisy. Comparing each person against their own before-test baseline strips out that noise so real small gains stand out cleanly.

**Answer-changing condition:** Using before-test habits helps when people behave fairly consistently from week to week. For brand-new visitors with no prior history, there is no baseline to subtract.

## MML Layer 2 — Analogy, Boundary & Transfer

**Familiar situation:** Testing a new study method by measuring how much each student's score rose from their own prior quiz instead of comparing raw final scores across two random classrooms.

**What the analogy does not preserve:** Students in separate classrooms rarely affect each other's grades, whereas users on social networks or marketplaces interact, creating spillover that plain baseline subtraction cannot fix.

**Transfer puzzle:** A social app launches a new sharing button and wants to detect a 0.3% engagement lift in 7 days, while friends in treatment and control share links with each other. What two experimental tools are needed?

- **Strong:** Pre-experiment baseline adjustment (CUPED) shrinks user variance (sample_support), while graph/cluster randomization handles friend-to-friend spillover.
- **Partial:** Mentions either variance reduction or network clustering, but misses the other.
- **Misconception:** Thinks running the test for two more days with unadjusted user averages will eliminate both high variance and friend spillover.

## MML Layer 3 — Precise Terms & Evidence Boundaries

### Precise Terms Anchored to Plain Meanings

- **CUPED (Variance Reduction)** — *subtracting each user's before-test baseline*: Controlled-experiment Using Pre-Experiment Data — reducing estimator variance via covariates uncorrelated with treatment assignment.
- **Minimum Detectable Effect (MDE)** — *smallest real gain a test can reliably spot*: The smallest true treatment effect detectable at chosen statistical power and significance levels.
- **Graph / Cluster Randomization** — *assigning whole friend groups together*: Randomizing at the community or geographic cluster level to bound social or marketplace spillover.

### Supported Evidence (Pinned to Source)

- Unified 2022–2026 atlas counts for Online A/B Testing & Variance Reduction: 11 records (6 academia, 2 industry track, 3 industrial lab, 0 engineering blog); share shifted from 0.0% (2022–23) to 0.17% (2025–26) (4.4x velocity, 45.5% industry share, Scaling / Productionizing, Industry-Led).
- Industrial-lab & industry-track exemplars in source dossier: Precision at Scale: An End-to-End Graph-based Framework for Mitigating Network Interference in TikTok A/B Tests (SIGIR 2026, deep_essay); Towards Reliable Social A/B Testing: Spillover-Contained Clustering with Robust Post-Experiment Analysis (RecSys 2026, abstract); Experimentation Accelerator: Interpretable Insights and Creative Recommendations for A/B Testing with Content-Aware ranking (KDD 2026, title).
- Academic frontier exemplars in source dossier: Variance Reduction for Heavy-Tailed Monetization Metrics in Ranking Experiments via Post-Stratification (SIGIR 2026, deep_essay); How Trendyol Enables Trustworthy A/B Testing at E-Commerce Scale Through Integrated Statistical Methodologies (SIGIR 2026, deep_essay); Efficient Multi-Cohort Inference for Long-Term Effects and Lifetime Value in A/B Testing with User Learning (SIGIR 2026, title).

### Boundaries & Limits

- All counts reflect the unified atlas corpus (upstream 2024–2026 conference catalogs + 2022–2025 arXiv-indexed baselines + curated industrial registry) rather than an exhaustive proceedings census.
- Author-reported online or benchmark gains in linked papers were not independently reproduced.
- Recorded exemplar limit (Precision at Scale: An End-to-End Graph-based Framework for ): The Learned Interference Graph depends on having rich interaction data; if interaction data is sparse (e.g., new users with few connections), the learned graph will have high uncertainty. Community partitioning is not pe
