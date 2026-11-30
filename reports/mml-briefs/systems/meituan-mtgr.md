# Meituan MTGR: Scaling Industrial Generative Recommendation with Heterogeneous Features

> **Status:** `draft_awaiting_meaning_review` · **Claims allowed:** `false` · **Kind:** `deployed_system` · **ID:** `deployed_system:meituan-mtgr`

## Provenance

- **Source:** `data/industrial_production_registry.json`
- **SHA-256:** `15f079ff00536a6529164d1eec130db3a656834cb1cc943da4262a29851cd3de`
- **Inspection scope:** `selected_sections_read`
- **Sections inspected:** Registry entry #8: MTGR / Scaling Industrial Generative Recommendation with Heterogeneous Features (https://arxiv.org/abs/2505.18654).

## 5-Rung Why-Ladder

1. **What changed:** Meituan built an HSTU-style encoder ranker (MTGR) that retains real-time heterogeneous cross features alongside user action sequences using group layer normalization and user-level candidate aggregation.
2. **Why it helps:** Keeping live cross features (location, store ETA, inventory) inside a sequence encoder prevents local-commerce ranking from losing critical real-time context while sharing user computation across candidates.
3. **Why that matters (`information`):** Local-commerce ranking hits an information limit: pure sequence-only generative models drop real-time physical cross features (distance, kitchen busyness, price) that decide whether a diner actually orders.
4. **Simple picture:** Remembering a diner's favorite noodle shops is useless if you ignore that one shop is 20 miles away or closed right now; checking both history and live facts together gets the order right.
5. **Disproof test:** Measure serving memory and latency alongside CTR/CVR as cross-feature token count grows; if added sequence length busts QPS latency budgets without incremental conversion lift over a compact cross-feature ranker, hybridization is too costly.

## MML Layer 1 — Everyday Words First

- **Declared everyday words (6):** `live`, `facts`, `past`, `share`, `cost`, `fit`

**Question & purpose:** Why couldn't a local food-and-services app just drop its real-time cross features when adopting a sequence model?

**Plain answer:** In local services, live facts like distance, price, and store open status matter as much as past tastes. Keeping those live facts inside the sequence reader while sharing user work across candidates preserves accuracy at high speed.

**Answer-changing condition:** Mixing live facts with long history pays off when physical context drives choices. Adding too many live tokens stretches sequence length and serving memory, so token budgets stay tight.

## MML Layer 2 — Analogy, Boundary & Transfer

**Familiar situation:** Picking lunch by combining what you usually crave with which nearby spots are open and have short lines right now.

**What the analogy does not preserve:** A person checks two nearby spots effortlessly, whereas a high-QPS ranking server must share user computation across hundreds of candidate stores per request to stay within millisecond limits.

**Transfer puzzle:** A delivery app replaces its feature-rich ranker with a pure user-history sequence model and sees conversion fall during rainy rush hours. Why?

- **Strong:** Pure sequence models drop real-time cross features like distance, weather, and ETA (information limit); MTGR preserves heterogeneous cross features while sharing user-level computation.
- **Partial:** Notes live delivery time matters without connecting it to sequence-only vs. hybrid cross-feature design.
- **Misconception:** Assumes pure sequence models automatically make real-time cross features obsolete in local commerce.

## MML Layer 3 — Precise Terms & Evidence Boundaries

### Precise Terms Anchored to Plain Meanings

- **MTGR** — *sequence ranker that keeps live cross features*: Meituan's industrial encoder framework combining HSTU-style user-history sharing with heterogeneous domain features.
- **Group Layer Normalization** — *normalizing each feature family cleanly*: Domain-specific normalization keeping heterogeneous numerical/categorical cross features well-scaled inside attention layers.

### Supported Evidence (Pinned to Source)

- System: MTGR / Scaling Industrial Generative Recommendation with Heterogeneous Features (Meituan · arXiv 2025 · Industrial Lab System).
- Author-reported outcome: Meituan reported online CTR/CVR gains and compute-scaling benefits in high-QPS local-services ranking.
- Mapped canonical subtheme: recommender-systems-personalization / generative-recommendation-semantic-ids.

### Boundaries & Limits

- Hybridizing cross features with generative tokens increases sequence length and serving memory footprint.
- Production metrics are author-reported; no independent deployment reproduction was performed.
