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
4. **Simple picture:** Replacing a tangled city of one-lane tollbooths with a wide uniform expressway lets every extra lane of engines actually move more traffic.
5. **Disproof test:** Deploy HSTU on a small-catalog or low-traffic product without custom GPU kernels and compare against a compact feature-cross baseline at matched serving cost; if scaling flattens early, the compute regime does not justify it.

## MML Layer 1 — Everyday Words First

- **Declared everyday words (6):** `stream`, `lanes`, `choke`, `shape`, `scale`, `cost`

**Question & purpose:** How did Meta get recommendation models to keep improving steadily when given much larger computers?

**Plain answer:** Old recommendation setups got stuck waiting on huge lookup tables, so extra computing power sat idle. Turning user actions into one clean stream with uniform layers removes that choke point so larger computers pay off.

**Answer-changing condition:** This pays off only with massive event logs and custom serving gear. On a small catalog with modest traffic, a simpler setup matches it for far less cost.

## MML Layer 2 — Analogy, Boundary & Transfer

**Familiar situation:** Switching a factory from twenty custom hand-built stations to one smooth assembly line so adding faster machines immediately raises output.

**What the analogy does not preserve:** Factory output is measured in identical parts per hour, whereas online recommendation gains require huge logging pipelines and can still plateau on smaller catalogs.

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
