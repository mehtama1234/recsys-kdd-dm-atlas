# Domain & Scientific Foundation Models

> **Status:** `draft_awaiting_meaning_review` · **Claims allowed:** `false` · **Kind:** `conference_topic` · **ID:** `conference_topic:domain-foundation-models`

## Provenance

- **Source:** `reports/pillars/foundation-models-agents-reasoning.md`
- **SHA-256:** `d3781ac9c6014e492781776ee9a0120ba9c3b039621ee9985f161699d2104d58`
- **Inspection scope:** `selected_sections_read`
- **Sections inspected:** Pillar overview and 'Domain & Scientific Foundation Models' section in reports/pillars/foundation-models-agents-reasoning.md (161 records, Mature, Co-Evolving).

## 5-Rung Why-Ladder

1. **What changed.** Specialized foundation models pre-train on domain-native structures (molecules, clinical records, climate grids, financial filings, scientific literature) instead of applying generic web-text models out of the box.
2. **Why it helps.** Domain-native tokenization and pre-training encode physical, biological, or regulatory regularities that generic web text rarely sees, enabling transfer to scarce specialized tasks.
3. **Why that matters (too few examples).** High-stakes scientific and enterprise domains hit a limit of too few examples. Labeled experiments (drug trials, rare diseases, extreme weather) are costly and sparse. Generic web text lacks the rules that always hold in the domain.
4. **Where you see it.** A hospital uses a model pre-trained on many clinical records and lab results. A general web-text model rarely saw such data. The hospital has few labeled cases of a rare disease. The pre-trained model starts from patterns common across clinical records. So it needs fewer local examples to flag warning signs of that disease.
5. **Disproof test.** Compare a domain-specialized foundation model against a strong domain-specific physical/statistical baseline (e.g., physics simulator or XGBoost on clinical features). Use prospective out-of-time splits. If the domain FM fails to beat the lightweight baseline, pre-training has not captured domain laws that transfer.

## MML Layer 1 — Everyday Words First

- **Declared everyday words (6).** `field`, `rare`, `rules`, `trained`, `scans`, `plain`

**Question & purpose.** Why do general web models struggle in specialized fields such as medicine, weather, or chemistry?

**Plain answer.** Everyday web text rarely contains the exact rules and rare patterns of labs, clinics, or weather readings. A model trained directly on field data, such as scans and records, learns those patterns. It then serves as a shared base for small local problems with few examples.

**Answer-changing condition.** Field pre-training pays off when local labeled examples are scarce and field rules stay steady. When a simple physics formula already works well, a huge model adds cost without gain.

## MML Layer 2 — Real Example, Limits & Transfer

**Where you see it.** A weather service trains a forecast model on decades of radar and pressure readings, not on news articles about storms. A person sees the result in the forecast on their phone.

**What this example does not show.** Weather experts combine radar data with explicit physics laws. A model trained only on data does not know those laws. Outside its training data, it breaks conservation laws or clinical safety rules.

**Transfer puzzle.** A hospital trains a clinical foundation model on ten years of adult ICU charts. It deploys the model directly to a pediatric ward with few labeled cases, and sees dangerous dosing suggestions. Why?

- **Strong.** Domain pre-training addresses scarce labels (too few examples) only where underlying domain invariants hold; pediatric physiology violates adult-ICU assumptions, creating a dangerous distribution shift.
- **Partial.** Notes kids are different from adults without framing sample support vs. domain-invariant transfer limits.
- **Misconception.** Assumes any 'medical' foundation model transfers safely across all clinical subpopulations.

## MML Layer 3 — Precise Terms & Evidence Boundaries

### Precise Terms Anchored to Plain Meanings

- **Domain Foundation Model** — *specialist base model trained on field-native data*. A large pre-trained model built on domain-specific modalities (molecular graphs, EHRs, climate grids, financial filings).
- **Prospective Out-of-Time Validation** — *testing on future unseen cases*. Evaluating models strictly on chronologically later records to prevent leakage and measure real deployment drift.
- **Physical / Domain Invariant** — *a field law that must not be broken*. Hard scientific or regulatory constraints (e.g., mass conservation, dosage bounds) that pure statistical correlation can violate.

### Supported Evidence (Pinned to Source)

- The unified 2022–2026 atlas counts 161 records for Domain & Scientific Foundation Models. Of these, 141 are from academia, 3 from industry tracks, 15 from industrial labs and 2 from engineering blogs. The topic's share moved from 1.9% (2022–23) to 2.16% (2025–26). Velocity is 1.13x and the industry share is 12.4% (stage: Mature; lead: Co-Evolving).

### Exemplar papers, as recorded

- Industrial-lab & industry-track exemplars in source dossier: Balanced Anomaly-guided Ego-graph Diffusion Model for Inductive Graph Anomaly Detection (KDD 2026, deep_essay); Mapping Emerging Climate Misinformation Playbooks in the Global South (FAccT 2026, abstract); Can Open-Weight Models Compete on Financial Text Comprehension? (arXiv 2026, abstract).
- Academic frontier exemplars in source dossier: BeLink: Biomedical Entity Linking meets Generative Re-Ranking (SIGIR 2026, deep_essay); BioCLEAR Benchmark for Biomedical Text Simplification (SIGIR 2026, deep_essay); Communication-efficient Federated Graph Classification via Generative Diffusion Modeling (KDD 2026, deep_essay).

### Boundaries & Limits

- All counts come from the unified atlas corpus, not from a complete count of every proceedings paper. The corpus joins upstream 2024–2026 conference catalogs, 2022–2025 arXiv-indexed baselines and a curated industrial registry.
- Author-reported online or benchmark gains in linked papers were not independently reproduced.

### Exemplar limits, as recorded

- Recorded exemplar limit (Balanced Anomaly-guided Ego-graph Diffusion Model for Induct): The ego-graph diffusion model assumes anomalous nodes have consistent local structure; if anomalies are heterogeneous or context-dependent, the model cannot generalize. Curriculum learning introduces hyperparameters—when
