# Domain & Scientific Foundation Models

> **Status:** `draft_awaiting_meaning_review` · **Claims allowed:** `false` · **Kind:** `conference_topic` · **ID:** `conference_topic:domain-foundation-models`

## Provenance

- **Source:** `reports/pillars/foundation-models-agents-reasoning.md`
- **SHA-256:** `85db899e9f3457e1df198745daf3566a20e15371d012de3bfe823f7e792a4e1d`
- **Inspection scope:** `selected_sections_read`
- **Sections inspected:** Pillar overview and 'Domain & Scientific Foundation Models' section in reports/pillars/foundation-models-agents-reasoning.md (159 records, Mature, Academia-Led).

## 5-Rung Why-Ladder

1. **What changed:** Specialized foundation models pre-train on domain-native structures (molecules, clinical records, climate grids, financial filings, scientific literature) instead of applying generic web-text models out of the box.
2. **Why it helps:** Domain-native tokenization and pre-training encode physical, biological, or regulatory regularities that generic web text rarely sees, enabling transfer to scarce specialized tasks.
3. **Why that matters (`sample_support`):** High-stakes scientific and enterprise domains hit a sample_support limit: labeled experiments (drug trials, rare diseases, extreme weather) are costly and sparse, while generic web corpora lack domain invariants.
4. **Simple picture:** A general reader can pronounce medical words, but a specialist trained on thousands of lab scans spots subtle warning signs that never appear in everyday news articles.
5. **Disproof test:** Compare a domain-specialized foundation model against a strong domain-specific physical/statistical baseline (e.g., physics simulator or XGBoost on clinical features) on prospective out-of-time splits; if the domain FM fails to beat the lightweight baseline, pre-training has not captured transferable domain laws.

## MML Layer 1 — Everyday Words First

- **Declared everyday words (6):** `field`, `rare`, `rules`, `trained`, `scans`, `plain`

**Question & purpose:** Why do general web models struggle on specialized fields like medicine, weather, or chemistry?

**Plain answer:** Everyday web text rarely contains the exact rules and rare patterns of labs, clinics, or weather grids. Training directly on field data builds a shared base for scarce local problems.

**Answer-changing condition:** Field pre-training pays off when local labeled examples are scarce and field rules stay consistent. When a simple physics formula already works well, a huge model may add cost without gain.

## MML Layer 2 — Analogy, Boundary & Transfer

**Familiar situation:** Training a weather forecaster on decades of radar and pressure maps rather than newspaper articles about storms.

**What the analogy does not preserve:** Meteorologists combine radar with explicit laws of fluid physics, whereas purely data-driven domain models can still violate conservation laws or clinical safety rules outside their training distribution.

**Transfer puzzle:** A hospital trains a clinical foundation model on ten years of adult ICU charts and deploys it directly to a pediatric ward with few labeled cases, seeing dangerous dosing suggestions. Why?

- **Strong:** Domain pre-training addresses scarce labels (sample_support) only where underlying domain invariants hold; pediatric physiology violates adult-ICU assumptions, creating a dangerous distribution shift.
- **Partial:** Notes kids are different from adults without framing sample support vs. domain-invariant transfer limits.
- **Misconception:** Assumes any 'medical' foundation model transfers safely across all clinical subpopulations.

## MML Layer 3 — Precise Terms & Evidence Boundaries

### Precise Terms Anchored to Plain Meanings

- **Domain Foundation Model** — *specialist base model trained on field-native data*: A large pre-trained model built on domain-specific modalities (molecular graphs, EHRs, climate grids, financial filings).
- **Prospective Out-of-Time Validation** — *testing on future unseen cases*: Evaluating models strictly on chronologically later records to prevent leakage and measure real deployment drift.
- **Physical / Domain Invariant** — *a field law that must not be broken*: Hard scientific or regulatory constraints (e.g., mass conservation, dosage bounds) that pure statistical correlation can violate.

### Supported Evidence (Pinned to Source)

- Unified 2022–2026 atlas counts for Domain & Scientific Foundation Models: 159 records (141 academia, 3 industry track, 15 industrial lab, 0 engineering blog); share shifted from 1.9% (2022–23) to 2.15% (2025–26) (1.13x velocity, 11.3% industry share, Mature, Academia-Led).
- Industrial-lab & industry-track exemplars in source dossier: Balanced Anomaly-guided Ego-graph Diffusion Model for Inductive Graph Anomaly Detection (KDD 2026, deep_essay); Mapping Emerging Climate Misinformation Playbooks in the Global South (FAccT 2026, abstract); Can Open-Weight Models Compete on Financial Text Comprehension? (arXiv 2026, abstract).
- Academic frontier exemplars in source dossier: BeLink: Biomedical Entity Linking meets Generative Re-Ranking (SIGIR 2026, deep_essay); BioCLEAR Benchmark for Biomedical Text Simplification (SIGIR 2026, deep_essay); Communication-efficient Federated Graph Classification via Generative Diffusion Modeling (KDD 2026, deep_essay).

### Boundaries & Limits

- All counts reflect the unified atlas corpus (upstream 2024–2026 conference catalogs + 2022–2025 arXiv-indexed baselines + curated industrial registry) rather than an exhaustive proceedings census.
- Author-reported online or benchmark gains in linked papers were not independently reproduced.
- Recorded exemplar limit (Balanced Anomaly-guided Ego-graph Diffusion Model for Induct): The ego-graph diffusion model assumes anomalous nodes have consistent local structure; if anomalies are heterogeneous or context-dependent, the model cannot generalize. Curriculum learning introduces hyperparameters—when
