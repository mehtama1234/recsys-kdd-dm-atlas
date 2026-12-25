# Benchmark Validity & Metric Alignment

> **Status:** `draft_awaiting_meaning_review` · **Claims allowed:** `false` · **Kind:** `conference_topic` · **ID:** `conference_topic:benchmark-validity-metric-alignment`

## Provenance

- **Source:** `reports/pillars/evaluation-experimentation-offline-online.md`
- **SHA-256:** `a2a0f7afcd36ed9bf16db90d69e4b3ed02fbeb71a45663afee503815e449d626`
- **Inspection scope:** `selected_sections_read`
- **Sections inspected:** Pillar overview and 'Benchmark Validity & Metric Alignment' section in reports/pillars/evaluation-experimentation-offline-online.md (307 records, Mature, Co-Evolving).

## 5-Rung Why-Ladder

1. **What changed.** Evaluation audits enforce chronological splits, full-catalog candidate scoring, leakage checks, and offline-to-online correlation studies instead of tiny sampled leave-one-out leaderboards.
2. **Why it helps.** Removing future-data leakage and sampled-candidate distortions ensures reported offline gains reflect genuine generalization rather than benchmark artifacts.
3. **Why that matters (a gap between the measure and the goal).** Offline leaderboards hit a gap between the measure and the goal. Convenient academic shortcuts include ranking 1 true item among 99 random negatives, or random time splits. They reward models that game the benchmark instead of improving real serving.
4. **Where you see it.** A research team tests a new recommender on past shopping logs. The test hides one item each user bought and mixes it with a small pool of random items. The model only has to rank the bought item above random ones. A score of 99% on such a test says little about real use. On a shopping site, real users choose among all products, and the easy test score does not carry over.
5. **Disproof test.** Re-evaluate top leaderboard methods under strict global time splits, full-catalog ranking, and tuned simple baselines (e.g., ItemKNN/BM25). If complex models lose their lead once leakage and sampling shortcuts are removed, the original benchmark was invalid.

## MML Layer 1 — Everyday Words First

- **Declared everyday words (6).** `test`, `fair`, `leak`, `real`, `score`, `match`

**Question & purpose.** Why do models that win academic test tables often fail to beat simple rules in real use?

**Plain answer.** Many offline tests contain shortcuts. Some let the model peek at clicks from the future, which is a leak. Others ask it to pick from a tiny pool of random items. Strict time splits and tests over the full catalog make offline scores match real use.

**Answer-changing condition.** Clean offline tests are fair when they copy how the system actually serves users. Even a clean offline score cannot prove real user satisfaction until a live test runs.

## MML Layer 2 — Real Example, Limits & Transfer

**Where you see it.** A streaming app reports that a new recommender won an offline test. After launch, people watch about as much as before. The offline test used shortcuts that real use does not offer.

**What this example does not show.** Even a clean offline test only estimates human taste from past logs. People's tastes shift over time, and the catalog holds millions of items. A test score therefore cannot fully stand in for live user satisfaction.

**Transfer puzzle.** A paper reports a +12% NDCG jump by randomly holding out 1 click per user and ranking it against 99 randomly sampled items. Why might this fail completely in production?

- **Strong.** Random leave-one-out leaks future global trends and 99-negative sampling distorts top-K ranking (a gap between the measure and the goal). Strict chronological splits and full-catalog evaluation are required.
- **Partial.** Notes 99 negatives is too easy without flagging temporal leakage or offline-to-online alignment.
- **Misconception.** Assumes a +12% NDCG gain on any public benchmark reliably transfers to production.

## MML Layer 3 — Precise Terms & Evidence Boundaries

### Precise Terms Anchored to Plain Meanings

- **Temporal Leakage** — *accidentally peeking at future data during training*. Data contamination caused by random or per-user leave-one-out splits that let future interactions inform past predictions.
- **Sampled-Metric Distortion** — *scoring against 99 easy decoys instead of the full catalog*. Bias introduced when top-K ranking metrics are approximated on tiny random negative samples.
- **Offline-to-Online Alignment** — *whether offline gains predict live A/B wins*. Measuring how faithfully offline metrics track real online user and business outcomes.

### Supported Evidence (Pinned to Source)

- The unified 2022–2026 atlas counts 307 records for Benchmark Validity & Metric Alignment. Of these, 268 are from academia, 11 from industry tracks, 22 from industrial labs and 6 from engineering blogs. The topic's share moved from 3.36% (2022–23) to 3.93% (2025–26). Velocity is 1.17x and the industry share is 12.7% (stage: Mature; lead: Co-Evolving).

### Exemplar papers, as recorded

- Industrial-lab & industry-track exemplars in source dossier: Delayed Feedback Modeling for Post-Click Gross Merchandise Volume Prediction: Benchmark, Insights and Approaches (WWW 2026, deep_essay); scikit-rec: A Unified, Extensible Recommendation Library with scikit-rec-agent, a Conversational Interface (RecSys 2026, abstract); KuaiRecV2: Benchmarking Large-Scale Continual Learning for Diversified and Multi-task Recommendation (arXiv 2026, abstract).
- Academic frontier exemplars in source dossier: On the Convergent Validity of Offline Evaluation Designs for Recommender Systems (RecSys 2026, full_paper_review); A Standardized Re-evaluation of Conversational Recommender Systems on the ReDial Dataset (SIGIR 2026, full_paper_review); How to Correctly Report LLM-as-a-Judge Evaluations (ICML 2026, full_paper_review).

### Boundaries & Limits

- All counts come from the unified atlas corpus, not from a complete count of every proceedings paper. The corpus joins upstream 2024–2026 conference catalogs, 2022–2025 arXiv-indexed baselines and a curated industrial registry.
- Author-reported online or benchmark gains in linked papers were not independently reproduced.

### Exemplar limits, as recorded

- Recorded exemplar limit (Delayed Feedback Modeling for Post-Click Gross Merchandise V): The abstract supports the mechanism but does not prove every deployment condition. READER depends on the repurchase router being good enough; if repurchase predictions are noisy, examples may be sent to the wrong branch.
