# Deep Survey: Why can high offline scores and raw automated judge grades still mislead you?

> **Wave:** 2 · **Domain:** `recsys-kdd-dm-atlas` · **Fundamental Limit:** `sample_support` · **Covered Records:** 459
> **Verified Local Sources:** `reports/pillars/evaluation-experimentation-offline-online.md`, `data/trends.json`, `data/dossiers.json`, `data/industrial_production_registry.json`, `audits/mml_v2_audit.json`

## 1. Scope & Verified Corpus Counts

- **Evaluation, Experimentation & Offline-to-Online** (`reports/pillars/evaluation-experimentation-offline-online.md`): **459** deduplicated records · Maturity: `Mature` · Lead: `Co-Evolving` · Industry share: **13.5%** · Velocity (2025–26 vs 2022–23): **0.95x**
  - *Online A/B Testing & Variance Reduction*: 12 records (0.0% → 0.18%, 4.6x velocity, 50.0% industry, `Scaling / Productionizing`)
  - *Off-Policy Evaluation (OPE) & Debiasing*: 104 records (2.48% → 1.25%, 0.51x velocity, 12.5% industry, `Plateauing`)
  - *LLM-as-a-Judge & Automated Evaluation*: 16 records (0.0% → 0.23%, 5.6x velocity, 12.5% industry, `Mature`)
  - *User Simulators & Synthetic Environments*: 20 records (0.29% → 0.27%, 0.94x velocity, 10.0% industry, `Mature`)
  - *Benchmark Validity & Metric Alignment*: 307 records (3.36% → 3.93%, 1.17x velocity, 12.7% industry, `Mature`)

## 2. Core Mechanism & Causal Shift

- **What changed:** Evaluation methodology adopts CUPED variance reduction, non-parametric auction OPE (DPM-OPE), Rogan–Gladen judge calibration with honest confidence intervals (ICML 2026 Judge Reporting), dataset-boundary audits (WSDM TRUE), standardized full-coverage re-evaluation (SIGIR ReDial), and denser-reference checks (RecSys Convergent Validity).
- **Why it helps:** Subtracting pre-experiment variance shrinks live test noise, Rogan–Gladen removes systematic judge error while accounting for finite human check size `m`, and standardized chronological splits eliminate preprocessing coverage skew.
- **Fundamental limit (`sample_support`):** Measurement hits a sample_support limit: sparse click logs leave zero support for unshown actions, finite human calibration sets leave real uncertainty in judge accuracy, and dropping 4–22% of test cases (ReDial) invalidates cross-paper comparisons.

## 3. Evidence Boundaries & Disproof Criterion

- **Boundary / counterexample:** Rogan–Gladen intervals explode if the judge is near-random (`q0 + q1` near 1) or if the calibration set comes from a different distribution; even clean denser offline references (Convergent Validity) remain noisy gauges compared to live human outcomes.
- **What local evidence does not establish:** TRUE's rubric pipeline learns from 10% labeled examples of evaluated datasets, so its overall pipeline is not strictly zero-shot; DPM-OPE's 99th-percentile weight clipping trades variance for tail bias.
- **Disproof test:** Run an A/A test on variance reduction, flip candidate/length order on an automated judge, or restore the 4–22% dropped test items in a benchmark; if false positives exceed 5% or system rankings flip, the measurement design is invalid.
