# Low-Latency GPU, Cloud & Edge Serving

> **Status:** `draft_awaiting_meaning_review` · **Claims allowed:** `false` · **Kind:** `conference_topic` · **ID:** `conference_topic:low-latency-gpu-edge-serving`

## Provenance

- **Source:** `reports/pillars/systems-scaling-production-infra.md`
- **SHA-256:** `5544943272f91ab1bad06f4ac5b1a8f68d501304c87e34eb6a48229eaf9e701b`
- **Inspection scope:** `selected_sections_read`
- **Sections inspected:** Pillar overview and 'Low-Latency GPU, Cloud & Edge Serving' section in reports/pillars/systems-scaling-production-infra.md (165 records, Scaling / Productionizing, Industry-Led).

## 5-Rung Why-Ladder

1. **What changed.** Production stacks use GPU-fused kernels, hierarchical caching, eBPF/demand-aware network QoS, and on-device/edge execution instead of generic CPU-only request-response serving.
2. **Why it helps.** Keeping hot weights and packet paths close to compute hardware eliminates serialization overhead and tail-latency stalls under bursty high-QPS traffic.
3. **Why that matters (waiting or movement).** Interactive apps hit a limit of waiting or movement. Network round-trips, CPU-GPU memory copies, and queueing collisions at traffic peaks directly breach p99 latency budgets and degrade user experience.
4. **Where you see it.** A video app must return recommendations within a strict time limit. During evening peaks, thousands of requests arrive at once. The app keeps the most-used model data in the memory of its graphics chips (GPUs), right next to where computing happens. It stores recent results for popular requests and runs some steps on the phone itself. Requests skip slow memory copies and long queues.
5. **Disproof test.** Benchmark tail latency (p99/p99.9), throughput-per-watt, and tenant isolation under realistic bursty and adversarial traffic, not just steady average QPS. The serving trade-off is set wrong if caching stale results hurts freshness. It is also set wrong if priority controls leave lower-priority tenants without resources.

## MML Layer 1 — Everyday Words First

- **Declared everyday words (6).** `wait`, `rush`, `close`, `fast`, `copy`, `peak`

**Question & purpose.** Why does a model that runs fast on a laptop still time out when thousands of users hit it at once?

**Plain answer.** In live traffic, data gets copied back and forth and requests wait in crowded queues at peak times. That eats the time budget. Keeping busy work close to the hardware and splitting fast paths from slow ones keeps replies quick during a rush.

**Answer-changing condition.** Custom hardware paths and stored results pay off under heavy rush traffic and strict millisecond targets. Under light traffic, simple standard servers are easier to run and fix.

## MML Layer 2 — Real Example, Limits & Transfer

**Where you see it.** At 8 a.m., many people open a news app at the same moment. Pages still load quickly. Popular results are computed ahead of time, while personal ones are built for each request.

**What this example does not show.** Stored results go stale fast. A score computed seconds ago is already wrong if the user just clicked or bought the item.

**Transfer puzzle.** A serving team caches personalized homepage rankings for 30 minutes to cut GPU costs by 60%, and p99 latency looks great. But users complain they keep seeing items they already bought ten minutes ago. What is the tension?

- **Strong.** Caching relieves the serving latency/compute limit (a limit of waiting or movement). But introduces freshness staleness. Production stacks must pair cached scores with fast live event filtering/invalidation.
- **Partial.** Suggests shortening the cache TTL without framing latency-vs-freshness invalidation.
- **Misconception.** Assumes aggressive caching is a free latency optimization for personalized feeds.

## MML Layer 3 — Precise Terms & Evidence Boundaries

### Precise Terms Anchored to Plain Meanings

- **Tail Latency (p99 / p99.9)** — *how slow the worst 1% of requests get*. High-percentile response time that dominates user experience in fan-out distributed serving.
- **GPU-Accelerated RecSys Serving (e.g., NVIDIA Merlin / HugeCTR)** — *fused hardware paths for embeddings and ranking*. Co-locating embedding lookup, quantized matrix math, and attention on GPUs to maximize throughput per watt.
- **Data-Plane vs. Control-Plane Split** — *fast local packet path plus slower smart controller*. Decoupling ultra-fast per-request enforcement (e.g., eBPF) from periodic demand-aware reallocation.

### Supported Evidence (Pinned to Source)

- The unified 2022–2026 atlas counts 165 records for Low-Latency GPU, Cloud & Edge Serving. Of these, 119 are from academia, 12 from industry tracks, 14 from industrial labs and 20 from engineering blogs. The topic's share moved from 1.46% (2022–23) to 2.13% (2025–26). Velocity is 1.44x and the industry share is 27.9% (stage: Scaling / Productionizing; lead: Industry-Led).

### Exemplar papers, as recorded

- Industrial-lab & industry-track exemplars in source dossier: NVIDIA Merlin, HugeCTR & GPU-Accelerated Vector/Embedding Serving for RecSys (EngineeringBlog 2024, deployed_system); Camel: Frame-Level Bandwidth Estimation for Low-Latency Live Streaming under Video Bitrate Undershooting (WWW 2026, deep_essay); DTransKT: A Dual Transferable Knowledge Tracing Framework for Cross-Disciplinary Self-Adaptation (WWW 2026, deep_essay).
- Academic frontier exemplars in source dossier: LaTune: Lightweight and Adaptive Configuration Tuning for LLM Inference on Edge Devices (WWW 2026, deep_essay); Blind-QEM: A Privacy-Preserving Framework for Quantum Error Mitigation via Zero-Knowledge Proofs (WWW 2026, deep_essay); Causality with Knowledge Graphs: Semantics and Inference (WSDM 2026, deep_essay).

### Boundaries & Limits

- All counts come from the unified atlas corpus, not from a complete count of every proceedings paper. The corpus joins upstream 2024–2026 conference catalogs, 2022–2025 arXiv-indexed baselines and a curated industrial registry.
- Author-reported online or benchmark gains in linked papers were not independently reproduced.

### Exemplar limits, as recorded

- Recorded exemplar limit (NVIDIA Merlin, HugeCTR & GPU-Accelerated Vector/Embedding Se): Requires hardware-specific engineering and careful memory-tier tuning to prevent tail-latency spikes.
- Recorded exemplar limit (Camel: Frame-Level Bandwidth Estimation for Low-Latency Live): The method assumes frame-level feedback is available quickly enough to guide live sending decisions and that it reflects path capacity better than packet-level signals in the studied setting. It also assumes the sender c
