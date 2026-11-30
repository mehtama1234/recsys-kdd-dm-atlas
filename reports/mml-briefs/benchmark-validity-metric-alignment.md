# Benchmark Validity & Metric Alignment

> **Status:** `draft_awaiting_meaning_review` · **Claims allowed:** `false` · **Kind:** `conference_topic` · **ID:** `conference_topic:benchmark-validity-metric-alignment`

## Provenance

- **Source:** `reports/pillars/evaluation-experimentation-offline-online.md`
- **SHA-256:** `3e0882b9593476c935f3b8b60e97ea106f675f942f89f916de2ba0fd2fc6962f`
- **Inspection scope:** `selected_sections_read`
- **Sections inspected:** Pillar overview and 'Benchmark Validity & Metric Alignment' section in reports/pillars/evaluation-experimentation-offline-online.md (301 records, Mature, Academia-Led).

## 5-Rung Why-Ladder

1. **What changed:** Evaluation audits enforce chronological splits, full-catalog candidate scoring, leakage checks, and offline-to-online correlation studies instead of tiny sampled leave-one-out leaderboards.
2. **Why it helps:** Removing future-data leakage and sampled-candidate distortions ensures reported offline gains reflect genuine generalization rather than benchmark artifacts.
3. **Why that matters (`incentive_or_proxy_gap`):** Offline leaderboards hit an incentive_or_proxy_gap limit: convenient academic shortcuts (like ranking 1 true item among 99 random negatives or random time splits) reward models that game the benchmark instead of improving real serving.
4. **Simple picture:** Giving a student an answer key where the right choice is always the only full sentence produces 99% test scores that tell you nothing about whether they learned the subject.
5. **Disproof test:** Re-evaluate top leaderboard methods under strict global time splits, full-catalog ranking, and hyperparameter-tuned simple baselines (e.g., ItemKNN/BM25); if complex models lose their lead once leakage and sampling shortcuts are removed, the original benchmark was invalid.

## MML Layer 1 — Everyday Words First

- **Declared everyday words (6):** `test`, `fair`, `leak`, `real`, `score`, `match`

**Question & purpose:** Why do models that win academic benchmark tables often fail to beat simple baselines in production?

**Plain answer:** Many shortcuts in offline tests — like peeking at future clicks or picking from a tiny fake pool — make scores look high for the wrong reasons. Strict time splits and full-catalog tests align offline scores with real use.

**Answer-changing condition:** Clean offline tests are trustworthy when they mirror how the system actually serves users. Even a clean offline score still cannot prove real human satisfaction until tested live.

## MML Layer 2 — Analogy, Boundary & Transfer

**Familiar situation:** Testing a firefighter in full gear inside a smoky training house instead of a multiple-choice quiz in an air-conditioned room.

**What the analogy does not preserve:** Firefighting drills test one clear physical skill, whereas recommendation benchmarks must proxy shifting human tastes across millions of items.

**Transfer puzzle:** A paper reports a +12% NDCG jump by randomly holding out 1 click per user and ranking it against 99 randomly sampled items. Why might this fail completely in production?

- **Strong:** Random leave-one-out leaks future global trends and 99-negative sampling distorts top-K ranking (incentive_or_proxy_gap); strict chronological splits and full-catalog evaluation are required.
- **Partial:** Notes 99 negatives is too easy without flagging temporal leakage or offline-to-online alignment.
- **Misconception:** Assumes a +12% NDCG gain on any public benchmark reliably transfers to production.

## MML Layer 3 — Precise Terms & Evidence Boundaries

### Precise Terms Anchored to Plain Meanings

- **Temporal Leakage** — *accidentally peeking at future data during training*: Data contamination caused by random or per-user leave-one-out splits that let future interactions inform past predictions.
- **Sampled-Metric Distortion** — *scoring against 99 easy decoys instead of the full catalog*: Bias introduced when top-K ranking metrics are approximated on tiny random negative samples.
- **Offline-to-Online Alignment** — *whether offline gains predict live A/B wins*: Measuring how faithfully offline metrics track real online user and business outcomes.

### Supported Evidence (Pinned to Source)

- Unified 2022–2026 atlas counts for Benchmark Validity & Metric Alignment: 301 records (268 academia, 11 industry track, 22 industrial lab, 0 engineering blog); share shifted from 3.36% (2022–23) to 3.88% (2025–26) (1.15x velocity, 11.0% industry share, Mature, Academia-Led).
- Industrial-lab & industry-track exemplars in source dossier: Delayed Feedback Modeling for Post-Click Gross Merchandise Volume Prediction: Benchmark, Insights and Approaches (WWW 2026, deep_essay); scikit-rec: A Unified, Extensible Recommendation Library with scikit-rec-agent, a Conversational Interface (RecSys 2026, abstract); KuaiRecV2: Benchmarking Large-Scale Continual Learning for Diversified and Multi-task Recommendation (arXiv 2026, abstract).
- Academic frontier exemplars in source dossier: On the Convergent Validity of Offline Evaluation Designs for Recommender Systems (RecSys 2026, full_paper_review); A Standardized Re-evaluation of Conversational Recommender Systems on the ReDial Dataset (SIGIR 2026, full_paper_review); How to Correctly Report LLM-as-a-Judge Evaluations (ICML 2026, full_paper_review).

### Boundaries & Limits

- All counts reflect the unified atlas corpus (upstream 2024–2026 conference catalogs + 2022–2025 arXiv-indexed baselines + curated industrial registry) rather than an exhaustive proceedings census.
- Author-reported online or benchmark gains in linked papers were not independently reproduced.
- Recorded exemplar limit (Delayed Feedback Modeling for Post-Click Gross Merchandise V): The abstract supports the mechanism but does not prove every deployment condition. READER depends on the repurchase router being good enough; if repurchase predictions are noisy, examples may be sent to the wrong branch.
