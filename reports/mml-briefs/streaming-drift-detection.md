# Streaming & Concept Drift

> **Status:** `draft_awaiting_meaning_review` · **Claims allowed:** `false` · **Kind:** `conference_topic` · **ID:** `conference_topic:streaming-drift-detection`

## Provenance

- **Source:** `reports/pillars/time-series-spatiotemporal-anomaly.md`
- **SHA-256:** `d5f555472c077d520e6580aae0794af3ae95d36d29ab84c865588533dfd72f22`
- **Inspection scope:** `selected_sections_read`
- **Sections inspected:** Pillar overview and 'Streaming & Concept Drift' section in reports/pillars/time-series-spatiotemporal-anomaly.md (54 records, Scaling / Productionizing, Co-Evolving).

## 5-Rung Why-Ladder

1. **What changed.** Streaming learners maintain compact sketches, sliding-window drift detectors, and incremental updates rather than training once on a static batch and re-running monthly.
2. **Why it helps.** Detecting when incoming feature or label distributions shift triggers fast adaptation before a stale model silently degrades on live traffic.
3. **Why that matters (feedback or delay).** Live streams hit a limit of feedback or delay. The world changes all the time, while the true labels arrive late. So static batch models fall further and further out of step with what is happening now.
4. **Where you see it.** A payment company scores each card purchase for fraud as it happens. Fraud patterns change from week to week. The system keeps compact summaries of recent purchases and compares them with older ones. When the mix of purchases shifts, it updates the model in small steps. A model trained once and rerun monthly would keep missing new fraud.
5. **Disproof test.** Inject sudden and gradual distribution shifts into a live stream. Compare drift-triggered adaptation against periodic fixed retraining. If noisy drift alarms cause constant back-and-forth updates that hurt stability, the detector threshold is set wrong.

## MML Layer 1 — Everyday Words First

- **Declared everyday words (6).** `stream`, `shift`, `stale`, `watch`, `adapt`, `late`

**Question & purpose.** Why does a model that worked well last month quietly get worse on live traffic with no code change?

**Plain answer.** People's habits and outside events keep changing, but a frozen model goes stale. The system watches the incoming stream for real shifts. It then updates bit by bit to adapt. This keeps predictions in line with today.

**Answer-changing condition.** Fast updates help when real habits change. If updates react to brief random noise, the model wobbles and does worse than steady, scheduled updates.

## MML Layer 2 — Real Example, Limits & Transfer

**Where you see it.** A shopping app keeps recommending winter coats after spring arrives. A news app misses a topic that everyone suddenly cares about. Both happen when a model stops matching how people behave now.

**What this example does not show.** The true outcome often arrives late. A loan default, or a 30-day churn label that says whether a customer left, shows up weeks after the shift begins. Until then, the system must spot change from the inputs alone.

**Transfer puzzle.** A live-streaming recommender retrains every 5 minutes on immediate clicks to handle drift, and suddenly locks onto viral clickbait while long-term viewers drop. What trade-off did it hit?

- **Strong.** Streaming updates solve distribution drift (a limit of feedback or delay). But adapting faster than delayed true outcomes arrive makes the model over-react to noisy short-term proxies.
- **Partial.** Notes 5-minute updates are too fast without connecting label delay to proxy over-reaction.
- **Misconception.** Assumes faster continuous updates are always safer than slower batch retraining.

## MML Layer 3 — Precise Terms & Evidence Boundaries

### Precise Terms Anchored to Plain Meanings

- **Concept Drift** — *when the relationship between inputs and outcomes changes*. A shift in the underlying conditional distribution P(y|x) over time.
- **Streaming Sketch** — *compact live summary of a fast data stream*. Sub-linear memory data structures (e.g., Count-Min Sketch, HyperLogLog) tracking stream statistics in one pass.
- **Delayed Feedback** — *when the true outcome arrives long after the prediction*. The gap between serving time and label observation (e.g., conversions, chargebacks, or churn).

### Supported Evidence (Pinned to Source)

- The unified 2022–2026 atlas counts 54 records for Streaming & Concept Drift. Of these, 44 are from academia, 6 from industry tracks, 4 from industrial labs and 0 from engineering blogs. The topic's share moved from 0.58% (2022–23) to 0.72% (2025–26). Velocity is 1.22x and the industry share is 18.5% (stage: Scaling / Productionizing; lead: Co-Evolving).

### Exemplar papers, as recorded

- Industrial-lab & industry-track exemplars in source dossier: Live or Lie: Action-Aware Capsule Multiple Instance Learning for Risk Assessment in Live Streaming Platforms (KDD 2026, deep_essay); Multi-Objective Ranking for Live-Streaming: Balancing Fresh and Delayed Signals with Segment-Aware Targeting (RecSys 2026, abstract); TubiFM: Unified Item, Carousel, and Search Ranking for Streaming Discovery (RecSys 2026, abstract).
- Academic frontier exemplars in source dossier: Anomaly Detection of Interaction Behaviors in Streaming Graphs (WWW 2026, deep_essay); JitterSketch: Finding Jittery Flows in Network Streams (WWW 2026, deep_essay); CREAM: Continual Retrieval on Dynamic Streaming Corpora with Adaptive Soft Memory (KDD 2026, deep_essay).

### Boundaries & Limits

- All counts come from the unified atlas corpus, not from a complete count of every proceedings paper. The corpus joins upstream 2024–2026 conference catalogs, 2022–2025 arXiv-indexed baselines and a curated industrial registry.
- Author-reported online or benchmark gains in linked papers were not independently reproduced.

### Exemplar limits, as recorded

- Recorded exemplar limit (Live or Lie: Action-Aware Capsule Multiple Instance Learning): The method assumes room-level labels are accurate; if the labeling process is noisy (risky rooms mislabeled as safe, safe rooms mislabeled as risky), the learned model inherits and propagates that noise. The paper is eva
