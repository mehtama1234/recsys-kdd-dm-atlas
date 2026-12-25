# Spatio-Temporal & Mobility Mining

> **Status:** `draft_awaiting_meaning_review` · **Claims allowed:** `false` · **Kind:** `conference_topic` · **ID:** `conference_topic:spatiotemporal-mobility-mining`

## Provenance

- **Source:** `reports/pillars/time-series-spatiotemporal-anomaly.md`
- **SHA-256:** `d5f555472c077d520e6580aae0794af3ae95d36d29ab84c865588533dfd72f22`
- **Inspection scope:** `selected_sections_read`
- **Sections inspected:** Pillar overview and 'Spatio-Temporal & Mobility Mining' section in reports/pillars/time-series-spatiotemporal-anomaly.md (109 records, Mature, Academia-Led).

## 5-Rung Why-Ladder

1. **What changed.** Mobility and urban models encode road/region topology, multi-scale spatial hierarchies, and time-of-day patterns together. They add volunteer/web signals when GPS is sparse. They no longer treat coordinates as isolated points.
2. **Why it helps.** Respecting physical road connectivity and coarse-to-fine regional patterns reconstructs missing trajectory segments and predicts travel times even where direct GPS pings are sparse.
3. **Why that matters (missing information).** Geospatial data hits a limit of missing information. GPS traces drop out in tunnels, rural areas, or disasters. Straight-line distance ignores actual road networks, bridges, and rush-hour bottlenecks.
4. **Where you see it.** A delivery service loses a van's GPS signal for five minutes. The system knows the road network, including one-way streets. It also knows typical traffic for that time of day. It fills the gap with the most likely route along real roads. Its travel time estimates follow real streets, not straight lines through buildings.
5. **Disproof test.** Test trajectory recovery on real unseen emergency or cross-region deployments with independent sensor ground truth. Do not rely only on simulated masking on clean urban datasets. If recovered paths break physical road constraints or fail across travel modes, the model overfit regular urban patterns.

## MML Layer 1 — Everyday Words First

- **Declared everyday words (6).** `map`, `roads`, `gaps`, `time`, `route`, `trace`

**Question & purpose.** How can a system estimate travel time or fill missing location gaps when GPS signals drop out?

**Plain answer.** Raw map dots ignore real roads, bridges and rush-hour jams. The system reads the road layout and the time of day together. It then fills gaps along real routes instead of drawing straight lines.

**Answer-changing condition.** This relies on maps and normal traffic patterns staying valid. During a flood or road closure, past patterns can send people into blocked streets.

## MML Layer 2 — Real Example, Limits & Transfer

**Where you see it.** You track a food order in an app, and the driver's dot moves along streets, not across blocks. The arrival time grows at rush hour. Both come from the app reading the road map and the time of day.

**What this example does not show.** People do not stay on one fixed network. They switch between walking, bikes, buses and cars. In real emergencies they take detours that past patterns do not show.

**Transfer puzzle.** A disaster-response team deploys a trajectory-recovery model trained on normal weekday city commutes to locate stranded travelers after an earthquake destroys two bridges. What breaks?

- **Strong.** Normal road topology and commute priors fill missing GPS gaps (a limit of missing information). But destroyed bridges make the learned spatial graph wrong. That requires live local sensor/map checks rather than trust in simulated datasets.
- **Partial.** Notes the bridges are out without tying it to stale spatial-graph assumptions vs. simulated benchmarks.
- **Misconception.** Assumes high accuracy on simulated GPS-masking benchmarks proves safety in real emergencies.

## MML Layer 3 — Precise Terms & Evidence Boundaries

### Precise Terms Anchored to Plain Meanings

- **Spatio-Temporal Graph Mining** — *combining road layout with live time waves*. Modeling entities whose state evolves over both spatial network topology and temporal dynamics.
- **Trajectory Recovery** — *filling missing route segments*. Reconstructing fine-grained movement paths from sparse, noisy, or interrupted location observations.
- **Estimated Time of Arrival (ETA) / Travel-Time Estimation** — *predicting trip duration under traffic*. Forecasting route duration by combining road-segment structure, driver/vehicle context, and time-varying congestion.

### Supported Evidence (Pinned to Source)

- The unified 2022–2026 atlas counts 109 records for Spatio-Temporal & Mobility Mining. Of these, 96 are from academia, 10 from industry tracks, 3 from industrial labs and 0 from engineering blogs. The topic's share moved from 1.02% (2022–23) to 1.43% (2025–26). Velocity is 1.38x and the industry share is 11.9% (stage: Mature; lead: Academia-Led).

### Exemplar papers, as recorded

- Industrial-lab & industry-track exemplars in source dossier: MixTTE: Multi-Level Mixture-of-Experts for Scalable and Adaptive Travel Time Estimation (KDD 2026, deep_essay); Towards Rare Social Event Prediction via Mediator Learning (WWW 2026, deep_essay); Language Disparities in Moderation Workforce Allocation by Social Media Platforms (FAccT 2026, abstract).
- Academic frontier exemplars in source dossier: TRACE: Trajectory Recovery with State Propagation Diffusion for Urban Mobility (WWW 2026, deep_essay); LLM-Enhanced Web-Centric Spatio-Temporal Intelligence: Methods, Applications, and Frontier Research (WWW 2026, deep_essay); Incident-Guided Spatiotemporal Traffic Forecasting (KDD 2026, deep_essay).

### Boundaries & Limits

- All counts come from the unified atlas corpus, not from a complete count of every proceedings paper. The corpus joins upstream 2024–2026 conference catalogs, 2022–2025 arXiv-indexed baselines and a curated industrial registry.
- Author-reported online or benchmark gains in linked papers were not independently reproduced.

### Exemplar limits, as recorded

- Recorded exemplar limit (MixTTE: Multi-Level Mixture-of-Experts for Scalable and Adap): The method assumes that expert specialization by road type captures the main sources of heterogeneity. If traffic dynamics are determined by other factors (weather, special events, construction), the expert design may no
- Recorded exemplar limit (Towards Rare Social Event Prediction via Mediator Learning): The claim depends on the event streams containing real precursor structure. If rare social events occur because of outside shocks not visible in the web-based streams, the router may find weak or misleading mediators. It
