# OD-LLM: Task-Adaptive Compression for On-Device LLM Recommendation (WSDM 2026)

> **Status:** `draft_awaiting_meaning_review` · **Claims allowed:** `false` · **Kind:** `research_paper` · **ID:** `research_paper:od-llm`

## Provenance

- **Source:** `../recsys-kdd-research/papers/od-llm-review.md`
- **SHA-256:** `45250375f7ce8f1a47d4e62b6c841d7b739b68cdccdedf26d73e53a76f81f6f7`
- **Inspection scope:** `selected_sections_read`
- **Sections inspected:** Full-paper review card recsys-kdd-research/papers/od-llm-review.md (28 non-empty lines).

## 5-Rung Why-Ladder

1. **What changed:** OD-LLM applies task-adaptive low-rank compression to a recommendation-tuned LLaMA-7B model (LC-Rec with RQ-VAE codes) to shrink memory and runtime across three Amazon benchmarks.
2. **Why it helps:** Pruning low-impact singular directions tailored to recommendation tasks cuts parameter memory and inference runtime while preserving more quality than uniform compression.
3. **Why that matters (`waiting_or_movement`):** On-device LLM serving hits a waiting_or_movement limit: a full 7B model exceeds phone RAM and battery/latency budgets, though offline Amazon runtime tradeoffs alone do not prove end-to-end live phone deployment.
4. **Where you see it:** A shopping app wants to run its recommendation language model on the user's phone instead of a server. The full model is too large for phone memory. OD-LLM removes the parts of the model that matter least for the recommendation task. This cuts memory use and running time while keeping more quality than cutting evenly everywhere. The tests used stored Amazon data, so real phone use still needs its own trial.
5. **Disproof test:** Measure real phone memory, thermal throttling, battery drain, and live catalog updates on actual mobile hardware; if latency or heat spikes fail on a real phone, server-simulated Amazon runtime gains do not prove live mobile readiness.

## MML Layer 1 — Everyday Words First

- **Declared everyday words (6):** `phone`, `shrink`, `fit`, `fast`, `trim`, `real`

**Question & purpose:** How can a 7-billion-parameter recommender shrink toward phone size, and what is still unproven about real phones?

**Plain answer:** Trim away the parts of the model that matter least for recommendation. The model then needs far less memory and runs faster, giving good quality-speed trade-offs on fixed test collections. Full use on real phones is still not proven.

**Answer-changing condition:** Task-focused trimming works when the model has one narrow job. Real phone use still faces battery, heat, and live catalog updates that the lab tests did not cover.

## MML Layer 2 — Real Example, Limits & Transfer

**Where you see it:** You open a shopping app on a train with a weak signal. If the recommender runs on your phone, suggestions still appear without asking a server. That needs a model small enough for the phone's memory and battery.

**What this example does not show:** A smaller model on paper is not yet proven on a real phone. It must still be tested for sudden memory spikes and slowdowns when the phone heats up. It must also handle updates to the item catalog.

**Transfer puzzle:** A startup cites OD-LLM's three-dataset Amazon benchmarks as proof that a compressed 7B LLM can run smoothly inside their live mobile shopping app with 10M changing SKUs. What gap did they skip?

- **Strong:** Task-adaptive compression addresses memory/runtime limits (waiting_or_movement) on static benchmarks, but does not prove live mobile deployment under thermal, battery, and dynamic 10M-SKU catalog constraints.
- **Partial:** Notes phones have battery/heat limits without distinguishing offline compression tradeoffs from live deployment.
- **Misconception:** Treats offline benchmark runtime reductions as a complete production mobile deployment proof.

## MML Layer 3 — Precise Terms & Evidence Boundaries

### Precise Terms Anchored to Plain Meanings

- **Task-Adaptive Low-Rank Compression** — *trimming weight directions least needed for recommendation*: Compressing a recommendation-tuned LLaMA-7B (LC-Rec) model using task-aware low-rank factorization.
- **Limited Deployment Boundary** — *offline dataset tradeoffs vs. live phone execution*: Explicit scope distinction between benchmark runtime gains and real on-device thermal/catalog deployment.

### Supported Evidence (Pinned to Source)

- Audited full-paper review card: OD-LLM: task-adaptive compression with a limited deployment claim (WSDM 2026).
- Pinned review source: recsys-kdd-research/papers/od-llm-review.md.

### Boundaries & Limits

- Findings and qualifications come from the audited full-paper inspection in recsys-kdd-research; no experiments or code were re-executed.
- Keep review_status='draft_awaiting_meaning_review' and claims_allowed=false until human meaning review.
