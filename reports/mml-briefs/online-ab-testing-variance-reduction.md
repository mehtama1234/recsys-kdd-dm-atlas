# Online A/B Testing & Variance Reduction

> **Status:** `draft_awaiting_meaning_review` · **Claims allowed:** `false` · **Kind:** `conference_topic` · **ID:** `conference_topic:online-ab-testing-variance-reduction`

## Provenance

- **Source:** `reports/pillars/evaluation-experimentation-offline-online.md`
- **SHA-256:** `a2a0f7afcd36ed9bf16db90d69e4b3ed02fbeb71a45663afee503815e449d626`
- **Inspection scope:** `selected_sections_read`
- **Sections inspected:** Pillar overview and 'Online A/B Testing & Variance Reduction' section in reports/pillars/evaluation-experimentation-offline-online.md (12 records, Scaling / Productionizing, Industry-Led).

## 5-Rung Why-Ladder

1. **What changed.** Experimentation platforms apply pre-experiment covariate adjustment (CUPED), cluster/graph randomization, and surrogate metrics instead of relying on raw unadjusted difference-in-means over user splits.
2. **Why it helps.** Subtracting predictable pre-experiment user variation shrinks measurement noise without biasing the average, letting teams detect small real effects with far fewer users or days.
3. **Why that matters (too few examples).** Online experiments hit a limit of too few examples. Real user metrics vary hugely by nature (heavy users vs. casual users). That variation hides true 0.5% product improvements unless noise is reduced.
4. **Where you see it.** A shopping app tests a faster checkout page on half its users. Some users shop daily and some once a month, so raw averages swing a lot. The team subtracts each user's own activity from before the test. What is left is closer to the change caused by the new page. This way a small real effect, such as a 2-second gain, stands out instead of getting lost.
5. **Disproof test.** Run an A/A test (identical treatment and control) with the variance-reduction pipeline enabled. The estimator is invalid if false-positive rates exceed 5% at alpha=0.05. It is also invalid if pre-experiment covariates leak post-treatment state.

## MML Layer 1 — Everyday Words First

- **Declared everyday words (6).** `noise`, `before`, `after`, `test`, `fair`, `small`

**Question & purpose.** Why can a real gain vanish inside a live test, and how do teams spot small gains faster?

**Plain answer.** People vary hugely in how much they use an app, so raw averages carry a lot of noise. Teams compare each person's behavior after the change with their own behavior before the test. This strips out much of the noise. Small real gains then stand out sooner.

**Answer-changing condition.** Using before-test habits helps when people behave about the same from week to week. For brand-new visitors with no history, there is nothing to subtract.

## MML Layer 2 — Real Example, Limits & Transfer

**Where you see it.** Apps you use often run tests where you and a friend see different versions of a screen. The company compares how each group behaves. It uses each person's past behavior to spot small real effects with fewer users or days.

**What this example does not show.** Subtracting each user's past behavior assumes users do not affect each other. On social networks and marketplaces, users interact. A change in one group spills over to the other group, and baseline subtraction cannot fix that.

**Transfer puzzle.** A social app launches a new sharing button and wants to detect a 0.3% engagement lift in 7 days. Meanwhile, friends in treatment and control share links with each other. What two experimental tools are needed?

- **Strong.** Pre-experiment baseline adjustment (CUPED) shrinks user variance (too few examples), while graph/cluster randomization handles friend-to-friend spillover.
- **Partial.** Mentions either variance reduction or network clustering, but misses the other.
- **Misconception.** Thinks running the test for two more days with unadjusted user averages will eliminate both high variance and friend spillover.

## MML Layer 3 — Precise Terms & Evidence Boundaries

### Precise Terms Anchored to Plain Meanings

- **CUPED (Variance Reduction)** — *subtracting each user's before-test baseline*. Controlled-experiment Using Pre-Experiment Data — reducing estimator variance via covariates uncorrelated with treatment assignment.
- **Minimum Detectable Effect (MDE)** — *smallest real gain a test can reliably spot*. The smallest true treatment effect detectable at chosen statistical power and significance levels.
- **Graph / Cluster Randomization** — *assigning whole friend groups together*. Randomizing at the community or geographic cluster level to bound social or marketplace spillover.

### Supported Evidence (Pinned to Source)

- The unified 2022–2026 atlas counts 12 records for Online A/B Testing & Variance Reduction. Of these, 6 are from academia, 2 from industry tracks, 3 from industrial labs and 1 from engineering blogs. The topic's share moved from 0.0% (2022–23) to 0.18% (2025–26). Velocity is 4.6x and the industry share is 50.0% (stage: Scaling / Productionizing; lead: Industry-Led).

### Exemplar papers, as recorded

- Industrial-lab & industry-track exemplars in source dossier: Precision at Scale: An End-to-End Graph-based Framework for Mitigating Network Interference in TikTok A/B Tests (SIGIR 2026, deep_essay); Towards Reliable Social A/B Testing: Spillover-Contained Clustering with Robust Post-Experiment Analysis (RecSys 2026, abstract); When Can You Ship on Offline Evals Alone? (EngineeringBlog 2026, abstract).
- Academic frontier exemplars in source dossier: Variance Reduction for Heavy-Tailed Monetization Metrics in Ranking Experiments via Post-Stratification (SIGIR 2026, deep_essay); How Trendyol Enables Trustworthy A/B Testing at E-Commerce Scale Through Integrated Statistical Methodologies (SIGIR 2026, deep_essay); Efficient Multi-Cohort Inference for Long-Term Effects and Lifetime Value in A/B Testing with User Learning (SIGIR 2026, title).

### Boundaries & Limits

- All counts come from the unified atlas corpus, not from a complete count of every proceedings paper. The corpus joins upstream 2024–2026 conference catalogs, 2022–2025 arXiv-indexed baselines and a curated industrial registry.
- Author-reported online or benchmark gains in linked papers were not independently reproduced.

### Exemplar limits, as recorded

- Recorded exemplar limit (Precision at Scale: An End-to-End Graph-based Framework for ): The Learned Interference Graph depends on having rich interaction data; if interaction data is sparse (e.g., new users with few connections), the learned graph will have high uncertainty. Community partitioning is not pe
