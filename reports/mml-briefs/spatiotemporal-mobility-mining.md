# Spatio-Temporal & Mobility Mining

> **Status:** `draft_awaiting_meaning_review` · **Claims allowed:** `false` · **Kind:** `conference_topic` · **ID:** `conference_topic:spatiotemporal-mobility-mining`

## Provenance

- **Source:** `reports/pillars/time-series-spatiotemporal-anomaly.md`
- **SHA-256:** `7b4676e93e21638dbcf31f00372c1e64371065eeb7e5e8864fb9ced15c495fa8`
- **Inspection scope:** `selected_sections_read`
- **Sections inspected:** Pillar overview and 'Spatio-Temporal & Mobility Mining' section in reports/pillars/time-series-spatiotemporal-anomaly.md (109 records, Mature, Academia-Led).

## 5-Rung Why-Ladder

1. **What changed:** Mobility and urban models jointly encode road/region topology, multi-scale spatial hierarchies, and time-of-day dynamics (including volunteer/web signals when GPS is sparse) instead of treating coordinates as isolated points.
2. **Why it helps:** Respecting physical road connectivity and coarse-to-fine regional patterns reconstructs missing trajectory segments and predicts travel times even where direct GPS pings are sparse.
3. **Why that matters (`information`):** Geospatial data hits an information limit: GPS traces drop out in tunnels, rural areas, or disasters, and straight-line distance ignores actual road networks, bridges, and rush-hour bottlenecks.
4. **Simple picture:** If a delivery van's GPS blinks out for five minutes, knowing the one-way street map and rush-hour pattern lets you trace its exact route instead of drawing a straight line through buildings.
5. **Disproof test:** Test trajectory recovery on real unseen emergency or cross-region deployments with independent sensor ground truth (not just simulated masking on clean urban datasets); if recovered paths violate physical road constraints or fail across travel modes, the model overfit urban regularity.

## MML Layer 1 — Everyday Words First

- **Declared everyday words (6):** `map`, `roads`, `gaps`, `time`, `route`, `trace`

**Question & purpose:** How can a system estimate travel time or fill missing location gaps when GPS signals drop out?

**Plain answer:** Raw map dots ignore real roads, bridges, and rush-hour jams. Reading the road layout and time of day together lets the system fill gaps along real paths instead of guessing straight lines.

**Answer-changing condition:** This relies on maps and normal traffic patterns staying valid. During a flood or road closure that breaks the normal map, past patterns can route people into blocked streets.

## MML Layer 2 — Analogy, Boundary & Transfer

**Familiar situation:** Guessing where a friend's train is between two stations by looking at the rail line and schedule rather than drawing a straight arrow across a river.

**What the analogy does not preserve:** Trains stay on fixed rails, whereas people switch between walking, bikes, buses, and cars and take detours during real emergencies.

**Transfer puzzle:** A disaster-response team deploys a trajectory-recovery model trained on normal weekday city commutes to locate stranded travelers after an earthquake destroys two bridges. What breaks?

- **Strong:** Normal road topology and commute priors fill missing GPS gaps (information limit), but destroyed bridges invalidate the learned spatial graph — requiring live local sensor/map validation rather than simulated-dataset trust.
- **Partial:** Notes the bridges are out without tying it to stale spatial-graph assumptions vs. simulated benchmarks.
- **Misconception:** Assumes high accuracy on simulated GPS-masking benchmarks proves safety in real emergencies.

## MML Layer 3 — Precise Terms & Evidence Boundaries

### Precise Terms Anchored to Plain Meanings

- **Spatio-Temporal Graph Mining** — *combining road layout with live time waves*: Modeling entities whose state evolves over both spatial network topology and temporal dynamics.
- **Trajectory Recovery** — *filling missing route segments*: Reconstructing fine-grained movement paths from sparse, noisy, or interrupted location observations.
- **Estimated Time of Arrival (ETA) / Travel-Time Estimation** — *predicting trip duration under traffic*: Forecasting route duration by combining road-segment structure, driver/vehicle context, and time-varying congestion.

### Supported Evidence (Pinned to Source)

- Unified 2022–2026 atlas counts for Spatio-Temporal & Mobility Mining: 109 records (96 academia, 10 industry track, 3 industrial lab, 0 engineering blog); share shifted from 1.02% (2022–23) to 1.44% (2025–26) (1.39x velocity, 11.9% industry share, Mature, Academia-Led).
- Industrial-lab & industry-track exemplars in source dossier: MixTTE: Multi-Level Mixture-of-Experts for Scalable and Adaptive Travel Time Estimation (KDD 2026, deep_essay); Towards Rare Social Event Prediction via Mediator Learning (WWW 2026, deep_essay); Language Disparities in Moderation Workforce Allocation by Social Media Platforms (FAccT 2026, abstract).
- Academic frontier exemplars in source dossier: TRACE: Trajectory Recovery with State Propagation Diffusion for Urban Mobility (WWW 2026, deep_essay); LLM-Enhanced Web-Centric Spatio-Temporal Intelligence: Methods, Applications, and Frontier Research (WWW 2026, deep_essay); Incident-Guided Spatiotemporal Traffic Forecasting (KDD 2026, deep_essay).

### Boundaries & Limits

- All counts reflect the unified atlas corpus (upstream 2024–2026 conference catalogs + 2022–2025 arXiv-indexed baselines + curated industrial registry) rather than an exhaustive proceedings census.
- Author-reported online or benchmark gains in linked papers were not independently reproduced.
- Recorded exemplar limit (MixTTE: Multi-Level Mixture-of-Experts for Scalable and Adap): The method assumes that expert specialization by road type captures the main sources of heterogeneity. If traffic dynamics are determined by other factors (weather, special events, construction), the expert design may no
- Recorded exemplar limit (Towards Rare Social Event Prediction via Mediator Learning): The claim depends on the event streams containing real precursor structure. If rare social events occur because of outside shocks not visible in the web-based streams, the router may find weak or misleading mediators. It
