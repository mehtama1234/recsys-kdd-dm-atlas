# Scaling Laws for RecSys & IR

> **Status:** `draft_awaiting_meaning_review` · **Claims allowed:** `false` · **Kind:** `conference_topic` · **ID:** `conference_topic:scaling-laws-recsys-ir`

## Provenance

- **Source:** `reports/pillars/systems-scaling-production-infra.md`
- **SHA-256:** `5544943272f91ab1bad06f4ac5b1a8f68d501304c87e34eb6a48229eaf9e701b`
- **Inspection scope:** `selected_sections_read`
- **Sections inspected:** Pillar overview and 'Scaling Laws for RecSys & IR' section in reports/pillars/systems-scaling-production-infra.md (51 records, Scaling / Productionizing, Industry-Led).

## 5-Rung Why-Ladder

1. **What changed.** Industrial labs replace heterogeneous hand-crafted DLRM stacks with homogeneous sequence-transformer architectures (e.g., Meta HSTU/ULTRA-HSTU) that exhibit smooth compute-and-data scaling laws.
2. **Why it helps.** Removing irregular memory-bound feature bottlenecks lets additional training FLOPs and longer user histories convert predictably into measurable quality gains.
3. **Why that matters (a fixed constraint).** Traditional recommendation architectures hit a fixed constraint. Giant sparse ID embedding tables are limited by memory bandwidth rather than compute. So adding more GPUs gives flat returns until the architecture itself can scale with compute.
4. **Where you see it.** Older recommendation systems were built from many hand-made feature parts. Much of their time went to looking up huge tables of item IDs in memory. Adding more computers barely helped, because memory was the bottleneck. Meta's HSTU design replaced those parts with one uniform model that reads long user histories. With that design, extra training compute and longer histories turned into steady quality gains.
5. **Disproof test.** Measure quality gain per 10x compute increase on a small-catalog or low-traffic domain, counting serving FLOPs and memory cost. If the scaling slope flattens early, or serving cost exceeds business lift, large-scale compute scaling does not pay off there.

## MML Layer 1 — Everyday Words First

- **Declared everyday words (6).** `scale`, `choke`, `more`, `power`, `payoff`, `shape`

**Question & purpose.** Why did more computing power make language tools much smarter while old recommendation systems barely changed?

**Plain answer.** Old recommendation systems spent most of their time looking up giant tables of item IDs. Extra power sat idle at that memory choke point. A uniform, step-by-step shape removes the choke point. Then more power turns into steady payoff as you scale.

**Answer-changing condition.** Bigger scale pays off only with huge streams of user events and enough traffic to cover the cost. On a small catalog, a compact setup reaches its limit cheaply.

## MML Layer 2 — Real Example, Limits & Transfer

**Where you see it.** When you scroll a feed in a large social app, a recommendation model picks each post. It bases the pick on your past activity. A model that can read more of that activity has more to go on when it picks.

**What this example does not show.** Offline error scores can keep falling as the model grows. At the same time, live user engagement can stop rising. Gains measured offline do not guarantee gains for real users.

**Transfer puzzle.** A mid-sized e-commerce site with 50,000 products copies a trillion-parameter generative scaling architecture from a giant social platform. It spends 20x more on GPUs, and sees no online lift over its gradient-boosted + small transformer ranker. Why?

- **Strong.** Scaling laws overcome memory-bound bottlenecks (a fixed constraint) at massive data/catalog scale. But on a 50k-item catalog, data/sample size is the bottleneck, not model capacity. That makes huge compute uneconomical.
- **Partial.** Notes the catalog is too small without contrasting memory-bound vs. compute-bound regimes and data ceilings.
- **Misconception.** Assumes published trillion-parameter scaling curves automatically justify giant models at any company size.

## MML Layer 3 — Precise Terms & Evidence Boundaries

### Precise Terms Anchored to Plain Meanings

- **Recommendation Scaling Laws** — *predictable gains as compute and data grow*. Empirical power-law relationships between training FLOPs, sequence length, model size, and ranking loss (e.g., Meta HSTU / ULTRA-HSTU).
- **Memory-Bandwidth Bound vs. Compute Bound** — *waiting on table lookups vs. doing math*. Hardware regime distinction explaining why sparse DLRM embedding tables stall GPU utilization compared to dense attention layers.
- **Scaling Slope** — *how much quality rises per 10x compute*. The exponent governing return on extra FLOPs — which can vary sharply between offline loss and online business metrics.

### Supported Evidence (Pinned to Source)

- The unified 2022–2026 atlas counts 51 records for Scaling Laws for RecSys & IR. Of these, 24 are from academia, 15 from industry tracks, 12 from industrial labs and 0 from engineering blogs. The topic's share moved from 0.44% (2022–23) to 0.68% (2025–26). Velocity is 1.49x and the industry share is 52.9% (stage: Scaling / Productionizing; lead: Industry-Led).

### Exemplar papers, as recorded

- Industrial-lab & industry-track exemplars in source dossier: Bending the Scaling Law Curve in Large-Scale Recommendation Systems (KDD 2026, full_paper_review); Unified Semantic Modeling Framework for Large-Scale Job Understanding at Linkedin (SIGIR 2026, deep_essay); Energy Scaling Laws for Diffusion Models: Quantifying Compute in Image Generation (FAccT 2026, abstract).
- Academic frontier exemplars in source dossier: Scaling and Stabilizing Large-Scale Embedding-Based Retrieval (SIGIR 2026, deep_essay); C3Flow: SIMD-Style Concurrent Claude Code Workflow for Scaling Deep Research (SIGIR 2026, deep_essay); Coarse-Fine: A Novel VPA Strategy for Boosting Resource Utilization of Transient Offline Tasks (WWW 2026, deep_essay).

### Boundaries & Limits

- All counts come from the unified atlas corpus, not from a complete count of every proceedings paper. The corpus joins upstream 2024–2026 conference catalogs, 2022–2025 arXiv-indexed baselines and a curated industrial registry.
- Author-reported online or benchmark gains in linked papers were not independently reproduced.

### Exemplar limits, as recorded

- Recorded exemplar limit (Unified Semantic Modeling Framework for Large-Scale Job Unde): The method assumes that the taxonomy of attributes covers the jobs users care about—if a new job type appears (e.g., prompt engineer five years ago), the system may struggle until fine-tuned on examples. It relies on the
