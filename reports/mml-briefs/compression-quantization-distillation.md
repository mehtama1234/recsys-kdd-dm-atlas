# Compression, Quantization & Distillation

> **Status:** `draft_awaiting_meaning_review` · **Claims allowed:** `false` · **Kind:** `conference_topic` · **ID:** `conference_topic:compression-quantization-distillation`

## Provenance

- **Source:** `reports/pillars/systems-scaling-production-infra.md`
- **SHA-256:** `dfe2cf992f854540206106600b706c94dcbe5c16a184afc0aaf6ae53243c4115`
- **Inspection scope:** `selected_sections_read`
- **Sections inspected:** Pillar overview and 'Compression, Quantization & Distillation' section in reports/pillars/systems-scaling-production-infra.md (179 records, Breakout, Co-Evolving).

## 5-Rung Why-Ladder

1. **What changed:** Serving pipelines distill large teacher models into compact student rankers/verifiers and apply FP8/INT8 quantization and pruning instead of serving raw billion-parameter models directly on every request.
2. **Why it helps:** Shrinking weight precision and model depth slashes memory bandwidth and inference latency by 4–10x while retaining most of the teacher's ranking or verification decisions.
3. **Why that matters (`waiting_or_movement`):** High-QPS production serving hits a waiting_or_movement limit: moving full-precision weights for huge models across GPU memory on every user request exceeds both millisecond latency budgets and hardware cost ceilings.
4. **Simple picture:** A master chef writes a crisp one-page prep card so line cooks can plate 200 dinners an hour at almost the same quality instead of having the master chef cook every single dish alone.
5. **Disproof test:** Measure not just average NDCG/accuracy after distillation or quantization, but tail-slice accuracy on rare/hard queries and calibration error; if compression preserves easy head queries while quietly collapsing on hard tail slices, the student lost the teacher's hardest decisions.

## MML Layer 1 — Everyday Words First

- **Declared everyday words (6):** `shrink`, `fast`, `teach`, `cost`, `keep`, `small`

**Question & purpose:** How do apps use the smarts of a giant model when serving it live to millions of people would be too slow and expensive?

**Plain answer:** Train the giant model offline, then have it teach a small fast model and shrink its numbers so it runs cheaply in milliseconds. That keeps most of the good decisions at a fraction of the time and cost.

**Answer-changing condition:** Shrinking works best when the small model is tested on hard edge cases, not just easy averages. If compression quietly breaks rare or safety-critical cases, the speedup is a false saving.

## MML Layer 2 — Analogy, Boundary & Transfer

**Familiar situation:** Compressing a huge raw studio audio file into a compact streaming file that sounds almost identical while downloading ten times faster.

**What the analogy does not preserve:** Audio compression degrades smoothly across the whole track, whereas model quantization or distillation can look spotless on average while abruptly breaking rare long-tail or safety edge cases.

**Transfer puzzle:** A team distills a huge fact-checking LLM into a 10x smaller student model; average test accuracy drops only 0.4%, so they ship it — then discover it misses 40% of subtle multi-hop contradictions. Why?

- **Strong:** Distillation solves the serving latency/memory limit (waiting_or_movement), but average metrics hide tail collapse on hard reasoning slices; evaluation must check hard-slice preservation explicitly.
- **Partial:** Notes the small model is weaker on hard cases without tying it to average-vs-tail verification.
- **Misconception:** Assumes a <1% drop in average test accuracy guarantees uniform preservation across all query types.

## MML Layer 3 — Precise Terms & Evidence Boundaries

### Precise Terms Anchored to Plain Meanings

- **Knowledge Distillation** — *training a small fast student from a large teacher*: Transferring soft logits, rankings, or intermediate states from an expensive offline teacher into a compact serving model.
- **Quantization (INT8 / FP8)** — *storing weights with fewer bits*: Reducing numerical precision of weights and activations to cut memory bandwidth and accelerate GPU/edge throughput.
- **Hard-Slice / Tail Degradation** — *compression breaking rare tough cases first*: Disproportionate accuracy loss on rare or complex inputs even when aggregate benchmark scores barely move.

### Supported Evidence (Pinned to Source)

- Unified 2022–2026 atlas counts for Compression, Quantization & Distillation: 179 records (156 academia, 9 industry track, 14 industrial lab, 0 engineering blog); share shifted from 1.61% (2022–23) to 2.38% (2025–26) (1.46x velocity, 12.8% industry share, Breakout, Co-Evolving).
- Industrial-lab & industry-track exemplars in source dossier: Accelerating Generative Recommendation via Simple Categorical User Sequence Compression (WSDM 2026, deep_essay); HyFunc: Accelerating LLM-based Function Calls for Agentic AI through Hybrid-Model Cascade and Dynamic Templating (KDD 2026, deep_essay); HybridSparse: An End-to-End Hybrid Framework for Efficient Large-Scale Retrieval (SIGIR 2026, deep_essay).
- Academic frontier exemplars in source dossier: Efficient Sparse Retrieval with Lightweight Superblock Pruning (SIGIR 2026, deep_essay); jina-embeddings-v5-text: Compact and Robust Text Embedding Models using Task-Targeted Distillation (SIGIR 2026, deep_essay); Layer-wise Token Compression for Efficient Document Reranking (SIGIR 2026, deep_essay).

### Boundaries & Limits

- All counts reflect the unified atlas corpus (upstream 2024–2026 conference catalogs + 2022–2025 arXiv-indexed baselines + curated industrial registry) rather than an exhaustive proceedings census.
- Author-reported online or benchmark gains in linked papers were not independently reproduced.
- Recorded exemplar limit (Accelerating Generative Recommendation via Simple Categorica): The abstract does not prove that category-based compression will work for every catalog or every user. It assumes item categorical features are available and meaningful, and that users' important interests can often be p
- Recorded exemplar limit (HyFunc: Accelerating LLM-based Function Calls for Agentic AI): The method assumes that user intent can be reliably compressed into a soft token that a retriever can understand. If users describe functions in ways that don't align with the retriever's embedding space, relevant functi
