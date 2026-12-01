# Deep Survey: Why do live training loops, privacy limits, and hardware bottlenecks reshape every real system?

> **Wave:** 2 · **Domain:** `recsys-kdd-dm-atlas` · **Fundamental Limit:** `feedback_or_delay` · **Covered Records:** 1,505
> **Verified Local Sources:** `reports/pillars/trust-safety-privacy-fairness.md`, `reports/pillars/systems-scaling-production-infra.md`, `data/trends.json`, `data/dossiers.json`, `data/industrial_production_registry.json`, `audits/mml_v2_audit.json`

## 1. Scope & Verified Corpus Counts

- **Trust, Safety, Privacy, Fairness & Governance** (`reports/pillars/trust-safety-privacy-fairness.md`): **1,074** deduplicated records · Maturity: `Breakout` · Lead: `Industry-Led` · Industry share: **3.8%** · Velocity (2025–26 vs 2022–23): **1.62x**
  - *Popularity, Exposure & Position Bias*: 30 records (1.02% → 0.32%, 0.35x velocity, 10.0% industry, `Plateauing`)
  - *Fairness & Multi-Stakeholder Accountability*: 705 records (2.63% → 10.1%, 3.79x velocity, 3.0% industry, `Breakout`)
  - *Privacy, Federated Learning & Unlearning*: 136 records (1.75% → 1.79%, 1.02x velocity, 3.7% industry, `Mature`)
  - *Misinformation, Manipulation & Social Dynamics*: 45 records (1.61% → 0.45%, 0.3x velocity, 4.4% industry, `Plateauing`)
  - *Adversarial Robustness & Security*: 158 records (2.04% → 2.04%, 1.0x velocity, 6.3% industry, `Mature`)
- **Systems, Scaling & Production Infrastructure** (`reports/pillars/systems-scaling-production-infra.md`): **431** deduplicated records · Maturity: `Scaling / Productionizing` · Lead: `Industry-Led` · Industry share: **24.6%** · Velocity (2025–26 vs 2022–23): **1.32x**
  - *Scaling Laws for RecSys & IR*: 51 records (0.44% → 0.68%, 1.49x velocity, 52.9% industry, `Scaling / Productionizing`)
  - *Feature Stores, Embeddings & Vector Indexes*: 21 records (0.44% → 0.26%, 0.63x velocity, 19.0% industry, `Plateauing`)
  - *Compression, Quantization & Distillation*: 181 records (1.61% → 2.39%, 1.47x velocity, 13.8% industry, `Breakout`)
  - *Low-Latency GPU, Cloud & Edge Serving*: 165 records (1.46% → 2.13%, 1.44x velocity, 27.9% industry, `Scaling / Productionizing`)
  - *Continuous Training, Freshness & Feedback Loops*: 13 records (0.29% → 0.17%, 0.65x velocity, 30.8% industry, `Scaling / Productionizing`)

## 2. Core Mechanism & Causal Shift

- **What changed:** Production stacks pair hardware-scalable sequence ranking (Meta HSTU, ULTRA-HSTU linear semi-local attention, NVIDIA Merlin GPU serving, OD-LLM compression), collisionless streaming tables (ByteDance Monolith), continuous-training audits (YouTube Music), multi-stakeholder fairness (LinkedIn, FAccT participatory ranking), and privacy/trust controls (Snap, federated unlearning, adversarial red-teaming).
- **Why it helps:** Separating compute-bound layers from memory bottlenecks restores serving speed, auditing multi-week loops catches adaptation neutralization, and explicit privacy/fairness guardrails protect users and minority providers.
- **Fundamental limit (`feedback_or_delay`):** Real deployment hits intertwined feedback_or_delay, waiting_or_movement, and boundary_constraint limits: continuous retraining adapts around static serving tweaks, memory buses choke sparse tables, and legal/privacy/adversarial rules hold against worst-case attacks rather than average clicks.

## 3. Evidence Boundaries & Disproof Criterion

- **Boundary / counterexample:** Trillion-parameter scaling and minute-level streaming sync do not pay off on small or slow-changing catalogs; RecSys 2024's 40-listener music study (p=0.687–0.756, zero mainstream listeners) proves 'no detected difference' is not proof of 'no harm'.
- **What local evidence does not establish:** OD-LLM's offline Amazon compression benchmarks do not prove live mobile thermal/battery readiness; FAccT 2026 participatory ranking highlights adversarial manipulation risks in transparent controls.
- **Disproof test:** Measure multi-week discovery under live continuous retraining (21+ days), run gradient-inversion attacks on federated adapters, and benchmark p99.9 latency under viral cache misses; if day-2 diversity fades by day 14 or adapters leak text, static lab assurances failed.
