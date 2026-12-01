# Deep Survey: Why do yesterday's patterns fail when traffic, weather, or fraudsters shift?

> **Wave:** 2 · **Domain:** `recsys-kdd-dm-atlas` · **Fundamental Limit:** `feedback_or_delay` · **Covered Records:** 565
> **Verified Local Sources:** `reports/pillars/time-series-spatiotemporal-anomaly.md`, `data/trends.json`, `data/dossiers.json`, `data/industrial_production_registry.json`, `audits/mml_v2_audit.json`

## 1. Scope & Verified Corpus Counts

- **Time Series, Spatio-Temporal & Anomaly/Fraud** (`reports/pillars/time-series-spatiotemporal-anomaly.md`): **565** deduplicated records · Maturity: `Mature` · Lead: `Academia-Led` · Industry share: **8.8%** · Velocity (2025–26 vs 2022–23): **0.85x**
  - *Time-Series Foundation Models & Forecasting*: 282 records (4.67% → 3.57%, 0.77x velocity, 6.0% industry, `Plateauing`)
  - *Spatio-Temporal & Mobility Mining*: 109 records (1.02% → 1.43%, 1.38x velocity, 11.9% industry, `Mature`)
  - *Fraud, Abuse & Anomaly Detection*: 68 records (1.75% → 0.78%, 0.46x velocity, 7.4% industry, `Plateauing`)
  - *Streaming & Concept Drift*: 54 records (0.58% → 0.72%, 1.22x velocity, 18.5% industry, `Scaling / Productionizing`)
  - *Industrial & AIOps Log/Trace Mining*: 52 records (0.44% → 0.69%, 1.51x velocity, 9.6% industry, `Mature`)

## 2. Core Mechanism & Causal Shift

- **What changed:** Temporal mining combines stationarity-aware retrieval (SARAF), external multi-domain forecasting libraries (QuiZSF), streaming drift detectors, relational fraud-ring graphs, and distributed trace+log AIOps root-cause analysis.
- **Why it helps:** Adapting retrieval diversity to stationarity avoids repeating stale windows during regime shifts, while shared device/payment graphs and call traces localize novel fraud rings and upstream cloud faults before labeled examples accumulate.
- **Fundamental limit (`feedback_or_delay`):** Temporal and adversarial domains hit a feedback_or_delay limit: future demand, confirmed chargebacks, and cascading outages reveal ground truth late, while adversaries and external shocks constantly break past stationary assumptions.

## 3. Evidence Boundaries & Disproof Criterion

- **Boundary / counterexample:** Purely historical time-series shapes cannot foresee unannounced external shocks without exogenous event inputs; aggressive streaming updates faster than label delay can over-react to noisy short-term clicks.
- **What local evidence does not establish:** Simulated GPS-masking trajectory benchmarks do not prove safety during real physical disasters without independent local map and sensor validation.
- **Disproof test:** Test forecasters and fraud detectors strictly forward in time (rolling-origin / out-of-time splits) across an external shock or novel scam wave; if performance collapses compared to a random historical split, the model memorized stationary past noise.
