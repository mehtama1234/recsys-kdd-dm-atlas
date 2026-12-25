# Privacy, Federated Learning & Unlearning

> **Status:** `draft_awaiting_meaning_review` · **Claims allowed:** `false` · **Kind:** `conference_topic` · **ID:** `conference_topic:privacy-federated-unlearning`

## Provenance

- **Source:** `reports/pillars/trust-safety-privacy-fairness.md`
- **SHA-256:** `29b9b18ae631a3ecebb16e6240f4605c88a29702e69313554fe526a5b6f38562`
- **Inspection scope:** `selected_sections_read`
- **Sections inspected:** Pillar overview and 'Privacy, Federated Learning & Unlearning' section in reports/pillars/trust-safety-privacy-fairness.md (136 records, Mature, Co-Evolving).

## 5-Rung Why-Ladder

1. **What changed.** Systems keep raw user data on-device through federated learning, and add differential privacy noise. They support machine unlearning (forgetting deleted users' influence) instead of collecting all raw personal logs centrally forever.
2. **Why it helps.** Bounding how much any single user's data can leak through gradients or weights satisfies legal deletion rights and reduces breach blast radius without abandoning personalization.
3. **Why that matters (a fixed constraint).** Personalization hits a fixed constraint. Legal regulations (like GDPR right-to-be-forgotten) and user privacy expectations strictly limit what raw personal data may leave a device. They also limit what may stay memorized in model weights.
4. **Where you see it.** A phone keyboard app learns to suggest the next word. Your typing stays on your phone. The phone computes a small model update and adds random noise to it. Only that blurred update goes to the company's server, where it is combined with updates from many phones. If you delete your account, an unlearning step removes your influence from the model.
5. **Disproof test.** Run gradient-inversion or membership-inference attacks against a federated or unlearned model, even with LoRA adapters. If an attacker can still rebuild user text, or tell whether a forgotten user was in training, the privacy claim fails.

## MML Layer 1 — Everyday Words First

- **Declared everyday words (6).** `private`, `device`, `share`, `forget`, `leak`, `safe`

**Question & purpose.** How can an app learn from millions of people without storing everyone's private data in one place?

**Plain answer.** Each device learns small updates from its own data and shares only blurred summaries. The server combines these to learn group patterns. When someone opts out, a forget step removes their trace from the model. Raw private data stays off central servers.

**Answer-changing condition.** Local updates keep data safe only when they are blurred enough to block rebuilding attacks. Unblurred updates can still leak private text even when raw files never leave the phone.

## MML Layer 2 — Real Example, Limits & Transfer

**Where you see it.** Your phone suggests words as you type, and the suggestions improve over time. Apps also offer a button to delete your data. Behind that button, the company must remove your records and, in some systems, their effect on the model.

**What this example does not show.** A model update holds many numbers, and it can sometimes be turned back into private sentences. The added noise must be large enough, with a formal limit, to block this. Without that limit, private text can leak even if raw files never leave the device.

**Transfer puzzle.** A messaging app freezes its large language model and uses federated LoRA adapters so users never upload raw texts — only small adapter updates. A security team still recovers private sentences from the updates. Why?

- **Strong.** Privacy is a hard, fixed constraint. Keeping raw text on-device does not stop gradient-inversion attacks on small adapter updates. It needs formal differential privacy noise or secure aggregation as well.
- **Partial.** Notes adapter updates still leak info without naming gradient inversion or differential privacy.
- **Misconception.** Assumes federated learning automatically guarantees zero data leakage because raw text stays on the phone.

## MML Layer 3 — Precise Terms & Evidence Boundaries

### Precise Terms Anchored to Plain Meanings

- **Federated Learning (FL)** — *learning locally and sharing only updates*. Distributed training where devices compute model updates locally without uploading raw user data.
- **Differential Privacy (DP)** — *adding calibrated noise to hide any single person*. A mathematical guarantee bounding how much a model's output can change if any one user's record is added or removed.
- **Machine Unlearning** — *scrubbing a user's influence without full retraining*. Removing the statistical effect of deleted user data from a trained model to honor deletion requests.

### Supported Evidence (Pinned to Source)

- The unified 2022–2026 atlas counts 136 records for Privacy, Federated Learning & Unlearning. Of these, 131 are from academia, 1 from industry tracks, 4 from industrial labs and 0 from engineering blogs. The topic's share moved from 1.75% (2022–23) to 1.79% (2025–26). Velocity is 1.02x and the industry share is 3.7% (stage: Mature; lead: Co-Evolving).

### Exemplar papers, as recorded

- Industrial-lab & industry-track exemplars in source dossier: Snap Spotlight & Real-Time On-Device / Cloud Personalization Under Trust Constraints (UMAP 2025, deployed_system); FedUMM: A General Framework for Federated Learning with Unified Multimodal Models (WWW 2026, deep_essay); Does Ad-Free Mean Less Data Collection? An Empirical Study of Platform Data Practices and User Expectations (WWW 2026, deep_essay).
- Academic frontier exemplars in source dossier: DIARY: Differentially Private Recovery with Adaptive Privacy Budgets in Federated Unlearning (WWW 2026, deep_essay); WinFLoRA: Incentivizing Client-Adaptive Aggregation in Federated LoRA under Privacy Heterogeneity (WWW 2026, deep_essay); CelebCaption: A Benchmark Dataset for Identity-Sensitive Unlearning in Image Captioning (WSDM 2026, deep_essay).

### Boundaries & Limits

- All counts come from the unified atlas corpus, not from a complete count of every proceedings paper. The corpus joins upstream 2024–2026 conference catalogs, 2022–2025 arXiv-indexed baselines and a curated industrial registry.
- Author-reported online or benchmark gains in linked papers were not independently reproduced.

### Exemplar limits, as recorded

- Recorded exemplar limit (Snap Spotlight & Real-Time On-Device / Cloud Personalization): User trust perceptions vary widely by transparency framing and cannot be inferred from engagement clicks alone.
- Recorded exemplar limit (FedUMM: A General Framework for Federated Learning with Unif): The abstract supports an empirical experience report, not a universal guarantee. The method assumes the frozen BLIP3o backbone already has enough broad capability that small adapters can express the needed changes. It al
