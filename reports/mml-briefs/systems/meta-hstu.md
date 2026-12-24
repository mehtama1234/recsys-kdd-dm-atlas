# Meta HSTU: Trillion-Parameter Sequential Transducers for Generative Recommendations

> **Status:** `draft_awaiting_meaning_review` · **Claims allowed:** `false` · **Kind:** `deployed_system` · **ID:** `deployed_system:meta-hstu`

## Provenance

- **Source:** `data/industrial_production_registry.json`
- **SHA-256:** `15f079ff00536a6529164d1eec130db3a656834cb1cc943da4262a29851cd3de`
- **Inspection scope:** `selected_sections_read`
- **Sections inspected:** Registry entry #0: Actions Speak Louder than Words: Trillion-Parameter Sequential Transducers for Generative Recommendations (HSTU) (https://arxiv.org/abs/2402.17152).

## 5-Rung Why-Ladder

1. **What changed:** Meta replaced hand-engineered sparse DLRM ranking stacks with unified Hierarchical Sequential Transduction Units (HSTU) over raw user action streams and M-FALCON inference.
2. **Why it helps:** Uniform sequence-transducer layers remove memory-bandwidth bottlenecks in sparse feature tables so extra GPU compute and longer action histories translate smoothly into ranking quality.
3. **Why that matters (`boundary_constraint`):** Traditional DLRM stacks hit a hardware boundary_constraint limit: sparse ID table lookups stall GPU compute cores, blocking predictable scaling laws until the model itself becomes compute-scalable.
4. **Where you see it:** At Meta, a ranking model decides which items each person sees. HSTU replaces a stack of hand-built features with one model that reads the person's raw stream of actions. Older designs spent much time waiting on huge lookup tables while the graphics chips sat idle. HSTU uses the same kind of layer throughout. So adding chips and longer histories keeps raising ranking quality.
5. **Disproof test:** Deploy HSTU on a small-catalog or low-traffic product without custom GPU kernels and compare against a compact feature-cross baseline at matched serving cost; if scaling flattens early, the compute regime does not justify it.

## MML Layer 1 — Everyday Words First

- **Declared everyday words (6):** `stream`, `lanes`, `choke`, `shape`, `scale`, `cost`

**Question & purpose:** How did Meta get recommendation models to keep improving as computers grew much larger?

**Plain answer:** Old recommendation setups got stuck waiting on huge lookup tables. Extra computing power sat idle. Meta turned each person's actions into one stream handled by the same kind of layer. That removed the choke point, so larger computers keep paying off as scale grows.

**Answer-changing condition:** This pays off only with massive event logs and custom serving gear. On a small catalog with modest traffic, a simpler setup matches it at far lower cost.

## MML Layer 2 — Real Example, Limits & Transfer

**Where you see it:** You scroll a social app's feed. Each scroll asks a ranking model to order many items within a short time. At Meta, HSTU is the design that replaced the older hand-built ranking stack for this job.

**What this example does not show:** The gains need huge logs of user actions and large systems to collect them. On smaller catalogs, the gains still level off early.

**Transfer puzzle:** A regional retailer with 30,000 products wants to copy Meta's trillion-parameter sequential architecture. What fundamental constraint makes this likely to fail?

- **Strong:** Recognizes HSTU overcomes memory-bandwidth bottlenecks (boundary_constraint) at massive event scale; a 30k-product retailer is data-limited and cost-constrained, not compute-scaling limited.
- **Partial:** Says the retailer is too small without contrasting memory-bound vs. compute-bound regimes.
- **Misconception:** Assumes trillion-parameter scaling architectures beat compact baselines regardless of catalog size.

## MML Layer 3 — Precise Terms & Evidence Boundaries

### Precise Terms Anchored to Plain Meanings

- **HSTU** — *uniform sequence engine over user actions*: Hierarchical Sequential Transduction Unit replacing heterogeneous sparse DLRM blocks.
- **M-FALCON** — *fast candidate scoring inside one pass*: Inference optimization sharing user-history computation across multiple scored candidates.

### Supported Evidence (Pinned to Source)

- System: Actions Speak Louder than Words: Trillion-Parameter Sequential Transducers for Generative Recommendations (HSTU) (Meta · ICML 2024 · Industry / Deployed System).
- Author-reported outcome: Meta reported scaling laws across orders of magnitude of compute and 12.4% online metric improvements in production deployment across large-scale surfaces.
- Mapped canonical subtheme: recommender-systems-personalization / generative-recommendation-semantic-ids.

### Boundaries & Limits

- Requires massive unified event logging, custom GPU kernels, and substantial training compute; transfer to small-catalog or low-traffic settings is unproven.
- Production metrics are author-reported; no independent deployment reproduction was performed.
