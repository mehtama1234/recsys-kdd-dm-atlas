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
4. **Simple picture:** Trimming a heavy reference encyclopedia down to a pocket field guide focused only on local birds so it fits in your backpack — while noting you still need to test carrying it on a real hike.
5. **Disproof test:** Measure real phone memory, thermal throttling, battery drain, and live catalog updates on actual mobile hardware; if latency or heat spikes fail on a real phone, server-simulated Amazon runtime gains do not prove live mobile readiness.

## MML Layer 1 — Everyday Words First

- **Declared everyday words (6):** `phone`, `shrink`, `fit`, `fast`, `trim`, `real`

**Question & purpose:** How can a 7-billion-parameter recommender be shrunk toward phone size, and what is still unproven about running it on real phones?

**Plain answer:** Trim away the parts of the model that matter least for recommendation so it takes far less memory and runs faster. That gives good quality-speed trade-offs on static test collections, though full live phone use is still not proven.

**Answer-changing condition:** Task-focused trimming works when the model only needs one narrow job. Real phone use still faces battery, heat, and live catalog update limits not tested in static lab tests.

## MML Layer 2 — Analogy, Boundary & Transfer

**Familiar situation:** Packing only the exact wrenches needed for a bike repair instead of hauling a 60-pound garage toolbox.

**What the analogy does not preserve:** A lighter bike pouch works identically on any trail, whereas a compressed mobile LLM must still be tested for real device RAM spikes, thermal throttling, and catalog refreshes.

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
