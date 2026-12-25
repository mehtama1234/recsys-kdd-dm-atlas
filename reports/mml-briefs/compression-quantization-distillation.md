# Compression, Quantization & Distillation

> **Status:** `draft_awaiting_meaning_review` · **Claims allowed:** `false` · **Kind:** `conference_topic` · **ID:** `conference_topic:compression-quantization-distillation`

## Provenance

- **Source:** `reports/pillars/systems-scaling-production-infra.md`
- **SHA-256:** `5544943272f91ab1bad06f4ac5b1a8f68d501304c87e34eb6a48229eaf9e701b`
- **Inspection scope:** `selected_sections_read`
- **Sections inspected:** Pillar overview and 'Compression, Quantization & Distillation' section in reports/pillars/systems-scaling-production-infra.md (181 records, Breakout, Co-Evolving).

## 5-Rung Why-Ladder

1. **What changed.** Serving pipelines distill large teacher models into compact student rankers/verifiers and apply FP8/INT8 quantization and pruning instead of serving raw billion-parameter models directly on every request.
2. **Why it helps.** Shrinking weight precision and model depth slashes memory bandwidth and inference latency by 4–10x while retaining most of the teacher's ranking or verification decisions.
3. **Why that matters (waiting or movement).** High-QPS production serving hits a limit of waiting or movement. Moving full-precision weights for huge models across GPU memory on every user request is too slow and too costly. It exceeds both millisecond latency budgets and hardware cost ceilings.
4. **Where you see it.** A shopping site has a large, accurate model for ranking search results. Running it on every search is too slow and too costly. The team uses the large model's answers to train a small model. They also store the small model's numbers with fewer digits. When 200 searches arrive at once, the small model answers each within milliseconds. Most of its rankings match the large model.
5. **Disproof test.** After distillation or quantization, measure more than average NDCG/accuracy. Also measure tail-slice accuracy on rare/hard queries, and calibration error. If compression keeps easy head queries but quietly fails on hard tail slices, the student lost the teacher's hardest decisions.

## MML Layer 1 — Everyday Words First

- **Declared everyday words (6).** `shrink`, `fast`, `teach`, `cost`, `keep`, `small`

**Question & purpose.** How do apps use a giant model's skill when running it live for millions of people is too slow and costly?

**Plain answer.** The team trains the giant model offline first. It then teaches a small, fast model by showing it its answers. The team also shrinks the numbers inside the small model. The result keeps most good decisions at a fraction of the time and cost.

**Answer-changing condition.** Shrinking works when the small model passes tests on hard rare cases, not only easy common ones. If compression quietly breaks rare or safety-critical cases, the speedup is a false saving.

## MML Layer 2 — Real Example, Limits & Transfer

**Where you see it.** A person types a query into a shopping app and results appear almost at once. Behind that speed, a small model trained by a larger one does the ranking. The larger model did its work earlier, away from live traffic.

**What this example does not show.** Compression errors are not spread evenly. A compressed model scores well on average across common queries. It still breaks on rare, hard or safety-critical cases. Average scores hide those failures.

**Transfer puzzle.** A team distills a huge fact-checking LLM into a 10x smaller student model. Average test accuracy drops only 0.4%, so they ship it. Then they discover it misses 40% of subtle multi-hop contradictions. Why?

- **Strong.** Distillation solves the serving latency/memory limit (a limit of waiting or movement). But average metrics hide tail collapse on hard reasoning slices. Evaluation must check hard-slice preservation explicitly.
- **Partial.** Notes the small model is weaker on hard cases without tying it to average-vs-tail verification.
- **Misconception.** Assumes a <1% drop in average test accuracy guarantees uniform preservation across all query types.

## MML Layer 3 — Precise Terms & Evidence Boundaries

### Precise Terms Anchored to Plain Meanings

- **Knowledge Distillation** — *training a small fast student from a large teacher*. Transferring soft logits, rankings, or intermediate states from an expensive offline teacher into a compact serving model.
- **Quantization (INT8 / FP8)** — *storing weights with fewer bits*. Reducing numerical precision of weights and activations to cut memory bandwidth and accelerate GPU/edge throughput.
- **Hard-Slice / Tail Degradation** — *compression breaking rare tough cases first*. Disproportionate accuracy loss on rare or complex inputs even when aggregate benchmark scores barely move.

### Supported Evidence (Pinned to Source)

- The unified 2022–2026 atlas counts 181 records for Compression, Quantization & Distillation. Of these, 156 are from academia, 9 from industry tracks, 14 from industrial labs and 2 from engineering blogs. The topic's share moved from 1.61% (2022–23) to 2.39% (2025–26). Velocity is 1.47x and the industry share is 13.8% (stage: Breakout; lead: Co-Evolving).

### Exemplar papers, as recorded

- Industrial-lab & industry-track exemplars in source dossier: Accelerating Generative Recommendation via Simple Categorical User Sequence Compression (WSDM 2026, deep_essay); HyFunc: Accelerating LLM-based Function Calls for Agentic AI through Hybrid-Model Cascade and Dynamic Templating (KDD 2026, deep_essay); HybridSparse: An End-to-End Hybrid Framework for Efficient Large-Scale Retrieval (SIGIR 2026, deep_essay).
- Academic frontier exemplars in source dossier: Efficient Sparse Retrieval with Lightweight Superblock Pruning (SIGIR 2026, deep_essay); jina-embeddings-v5-text: Compact and Robust Text Embedding Models using Task-Targeted Distillation (SIGIR 2026, deep_essay); Layer-wise Token Compression for Efficient Document Reranking (SIGIR 2026, deep_essay).

### Boundaries & Limits

- All counts come from the unified atlas corpus, not from a complete count of every proceedings paper. The corpus joins upstream 2024–2026 conference catalogs, 2022–2025 arXiv-indexed baselines and a curated industrial registry.
- Author-reported online or benchmark gains in linked papers were not independently reproduced.

### Exemplar limits, as recorded

- Recorded exemplar limit (Accelerating Generative Recommendation via Simple Categorica): The abstract does not prove that category-based compression will work for every catalog or every user. It assumes item categorical features are available and meaningful, and that users' important interests can often be p
- Recorded exemplar limit (HyFunc: Accelerating LLM-based Function Calls for Agentic AI): The method assumes that user intent can be reliably compressed into a soft token that a retriever can understand. If users describe functions in ways that don't align with the retriever's embedding space, relevant functi
