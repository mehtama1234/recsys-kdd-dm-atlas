# Time-Series Foundation Models & Forecasting

> **Status:** `draft_awaiting_meaning_review` · **Claims allowed:** `false` · **Kind:** `conference_topic` · **ID:** `conference_topic:time-series-foundation-forecasting`

## Provenance

- **Source:** `reports/pillars/time-series-spatiotemporal-anomaly.md`
- **SHA-256:** `d5f555472c077d520e6580aae0794af3ae95d36d29ab84c865588533dfd72f22`
- **Inspection scope:** `selected_sections_read`
- **Sections inspected:** Pillar overview and 'Time-Series Foundation Models & Forecasting' section in reports/pillars/time-series-spatiotemporal-anomaly.md (282 records, Plateauing, Academia-Led).

## 5-Rung Why-Ladder

1. **What changed.** Forecasting shifts from per-series ARIMA/ETS fitting to patched transformers and zero-shot time-series foundation models trained across thousands of diverse series with explicit seasonal and exogenous signals.
2. **Why it helps.** Sharing temporal shapes (weekly cycles, holiday spikes, trend ramps) across many series enables reasonable forecasts for new or short series that lack years of own history.
3. **Why that matters (feedback or delay).** Forecasting hits a limit of feedback or delay. Future outcomes are only seen after time passes. Short series cannot reveal annual cycles or rare regime shifts on their own.
4. **Where you see it.** A grocery chain adds a new ice-cream product with three weeks of sales. A forecasting model trained on thousands of other products already knows weekly cycles, summer peaks and holiday spikes. It applies those shapes to the new product. The forecast rises into summer and falls in winter instead of copying the last three weeks.
5. **Disproof test.** Compare a time-series foundation model against a simple seasonal-naive or linear baseline (DLinear) on rolling-origin out-of-sample windows. If simple seasonal persistence matches it on stable series, heavy foundation inference is not needed.

## MML Layer 1 — Everyday Words First

- **Declared everyday words (6).** `past`, `cycles`, `future`, `short`, `borrow`, `season`

**Question & purpose.** How can you forecast next month's demand for a brand-new product that only has two weeks of history?

**Plain answer.** Two weeks of numbers cannot show yearly seasons or holiday jumps. A model can borrow shared shapes from thousands of older product histories. These shapes fill in the missing cycles right away, so the future forecast follows the right season.

**Answer-changing condition.** Borrowing shapes works when the new product follows the same calendar cycles. If a sudden shock or policy change breaks past cycles, no past shape can predict it.

## MML Layer 2 — Real Example, Limits & Transfer

**Where you see it.** A new hotel opens near the beach and must plan staff for August before it has any August history. The plan comes from the seasonal booking patterns of nearby hotels.

**What this example does not show.** Some series have no steady seasons. Financial and web traffic series can break suddenly, for example when a new competitor arrives or something goes viral. Borrowed past shapes fail after such breaks.

**Transfer puzzle.** A retail chain uses a pre-trained demand forecaster that predicts every store's weekly sales well, but misses a sudden 3x spike during an unannounced local festival. Why?

- **Strong.** Past time-series shapes address delayed seasonal feedback (a limit of feedback or delay). But purely historical waves cannot anticipate unobserved external shocks unless exogenous event signals are supplied.
- **Partial.** Says the model didn't know about the festival without connecting historical wave borrowing to exogenous-event limits.
- **Misconception.** Thinks training on more historical years of normal weeks will let a forecaster predict unannounced one-off events.

## MML Layer 3 — Precise Terms & Evidence Boundaries

### Precise Terms Anchored to Plain Meanings

- **Time-Series Foundation Model** — *shared wave-shape forecaster*. A model pre-trained across large collections of diverse time series to perform zero-shot or few-shot forecasting.
- **Rolling-Origin Evaluation** — *testing forecasts strictly forward in time*. Repeatedly forecasting future horizons from moving historical cutoffs to prevent future data leakage.
- **Exogenous Signal** — *outside calendar or event clues*. External known variables (holidays, promotions, weather) that drive spikes invisible in past values alone.

### Supported Evidence (Pinned to Source)

- The unified 2022–2026 atlas counts 282 records for Time-Series Foundation Models & Forecasting. Of these, 265 are from academia, 5 from industry tracks, 11 from industrial labs and 1 from engineering blogs. The topic's share moved from 4.67% (2022–23) to 3.57% (2025–26). Velocity is 0.77x and the industry share is 6.0% (stage: Plateauing; lead: Academia-Led).

### Exemplar papers, as recorded

- Industrial-lab & industry-track exemplars in source dossier: Macro-Micro Collaborative Learning for Logical Data Center Microservice Indicators Forecasting (WWW 2026, deep_essay); Spatial-Temporal Inference of Indoor RSSI and CQI for 3D Coverage Mapping using Dynamic Graph Attention Networks (WWW 2026, deep_essay); Aura: Universal Multi-dimensional Exogenous Integration for Aviation Time Series (KDD 2026, abstract).
- Academic frontier exemplars in source dossier: QuiZSF: A Retrieval-Augmented Framework for Zero-Shot Time Series Forecasting (WWW 2026, full_paper_review); Stationarity-Aware Retrieval-Augmented Time Series Forecasting (KDD 2026, full_paper_review); GFMixer: Decoupled Temporal Gradient and Fourier-Aware Attention for Time Series Forecasting (WWW 2026, deep_essay).

### Boundaries & Limits

- All counts come from the unified atlas corpus, not from a complete count of every proceedings paper. The corpus joins upstream 2024–2026 conference catalogs, 2022–2025 arXiv-indexed baselines and a curated industrial registry.
- Author-reported online or benchmark gains in linked papers were not independently reproduced.

### Exemplar limits, as recorded

- Recorded exemplar limit (Macro-Micro Collaborative Learning for Logical Data Center M): Several assumptions must hold. The Macro Graph must describe real service relationships; if shared-function, backup, or cooperation links are wrong or stale, message passing can spread error. The Micro Matrix must captur
- Recorded exemplar limit (Spatial-Temporal Inference of Indoor RSSI and CQI for 3D Cov): The claims depend on the multi-level 5G dataset representing the kinds of high-rise environments where the method would be used. If a new building has different materials, layouts, antenna placements, or exterior sensing
