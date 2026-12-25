# Off-Policy Evaluation (OPE) & Debiasing

> **Status:** `draft_awaiting_meaning_review` · **Claims allowed:** `false` · **Kind:** `conference_topic` · **ID:** `conference_topic:off-policy-evaluation-debiasing`

## Provenance

- **Source:** `reports/pillars/evaluation-experimentation-offline-online.md`
- **SHA-256:** `a2a0f7afcd36ed9bf16db90d69e4b3ed02fbeb71a45663afee503815e449d626`
- **Inspection scope:** `selected_sections_read`
- **Sections inspected:** Pillar overview and 'Off-Policy Evaluation (OPE) & Debiasing' section in reports/pillars/evaluation-experimentation-offline-online.md (104 records, Plateauing, Co-Evolving).

## 5-Rung Why-Ladder

1. **What changed.** Offline evaluators reweight logged interactions by inverse logging propensities (IPS / doubly robust estimators). They no longer treat historical click logs as if every item had an equal chance of being shown.
2. **Why it helps.** Dividing by the probability that the old system showed an item corrects for exposure skew so rarely shown items are not unfairly penalized in offline replay.
3. **Why that matters (too few examples).** Logged interaction data hits a limit of too few examples. You only see clicks on items the old policy actually chose to display. So there is near-zero support for actions the old policy rarely took.
4. **Where you see it.** A streaming service wants to test a new recommender on last month's logs. The old system showed some items often and kept others almost hidden. For example, raw counts can make a heavily shown item look 50 times more popular than a rarely shown one. So each logged click is divided by the chance the old system showed that item. Rarely shown items get extra weight, and the comparison becomes fair.
5. **Disproof test.** Check effective sample size and propensity overlap when evaluating a very different new policy. If logging propensities are near zero for the new policy's top picks, IPS weights become huge. Doubly robust estimates then fall back to the biased reward model.

## MML Layer 1 — Everyday Words First

- **Declared everyday words (6).** `shown`, `hidden`, `fair`, `count`, `weight`, `old`

**Question & purpose.** Why can't you judge a new recommender fairly just by replaying last month's click logs?

**Plain answer.** Last month's logs only show how people reacted to items the old system chose to show. Items it kept hidden have few clicks simply because few people saw them. Giving extra weight to rarely shown items corrects that tilt. The new system is then judged more fairly.

**Answer-changing condition.** Reweighting only works when the old system showed the new system's picks at least now and then. If an item was almost never shown, no math can invent what people would have done.

## MML Layer 2 — Real Example, Limits & Transfer

**Where you see it.** A shopping app's logs show that 90% of views went to items on the first screen. A new design that promotes other items looks bad in those logs. The team adjusts the counts so items people rarely saw are not judged unfairly.

**What this example does not show.** Real pages combine many items, so there are millions of possible pages. Most new pages were almost never shown before. For those pages the logs hold almost no evidence, and reweighting cannot fill the gap.

**Transfer puzzle.** A team tests a brand-new exploration recommender offline using IPS on logs from a deterministic greedy ranker that never randomized its top-5 slots. Why do the IPS estimates blow up or fail?

- **Strong.** Deterministic logs have zero support (too few examples) for actions never taken by the old policy; IPS requires positive logging propensities (overlap/exploration) or weights become undefined/infinite.
- **Partial.** Notes the old system didn't explore without explaining zero-propensity support failure.
- **Misconception.** Believes doubly robust estimators can accurately evaluate any new policy even from completely deterministic logs.

## MML Layer 3 — Precise Terms & Evidence Boundaries

### Precise Terms Anchored to Plain Meanings

- **Off-Policy Evaluation (OPE)** — *scoring a new rule using old logs*. Estimating the expected online reward of a target policy solely from data logged under a different behavior policy.
- **Inverse Propensity Scoring (IPS)** — *up-weighting rarely shown items*. Reweighting observed outcomes by the inverse probability that the logging policy displayed that action.
- **Positivity / Overlap Violation** — *zero prior evidence for new choices*. When the target policy picks actions that had zero or near-zero probability under the logging policy.

### Supported Evidence (Pinned to Source)

- The unified 2022–2026 atlas counts 104 records for Off-Policy Evaluation (OPE) & Debiasing. Of these, 91 are from academia, 4 from industry tracks, 6 from industrial labs and 3 from engineering blogs. The topic's share moved from 2.48% (2022–23) to 1.25% (2025–26). Velocity is 0.51x and the industry share is 12.5% (stage: Plateauing; lead: Co-Evolving).

### Exemplar papers, as recorded

- Industrial-lab & industry-track exemplars in source dossier: Debiased Recommendation Beyond the Positive Propensity Assumption (SIGIR 2026, deep_essay); AHA: Scalable Alternative History Analysis for Operational Timeseries Applications (KDD 2026, deep_essay); OpenDigger: A Practical Framework for Assessing Community Health and Sustainability in Open Source Collaboration Platforms (WWW 2026, deep_essay).
- Academic frontier exemplars in source dossier: Breaking Determinism: Stochastic Modeling for Reliable Off-Policy Evaluation in Ad Auctions (WSDM 2026, full_paper_review); Concordia: Enabling Low-Conflict Distributed Transaction Scheduling in Sharding Blockchain via Cooperative Perception (WWW 2026, deep_essay); Hyena Operator for Fast Sequential Recommendation (WWW 2026, deep_essay).

### Boundaries & Limits

- All counts come from the unified atlas corpus, not from a complete count of every proceedings paper. The corpus joins upstream 2024–2026 conference catalogs, 2022–2025 arXiv-indexed baselines and a curated industrial registry.
- Author-reported online or benchmark gains in linked papers were not independently reproduced.

### Exemplar limits, as recorded

- Recorded exemplar limit (Debiased Recommendation Beyond the Positive Propensity Assum): The method assumes that the propensity model can accurately distinguish between low-propensity and zero-propensity samples, which may be difficult if propensity estimates are noisy. It assumes that the pseudo-label inter
- Recorded exemplar limit (AHA: Scalable Alternative History Analysis for Operational T): The approach assumes that statistics are decomposable—not all measures are (e.g., certain percentile operations or median computations require more care). The sparsity benefit depends on the data having low-entropy metad
