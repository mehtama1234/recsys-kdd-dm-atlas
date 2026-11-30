# Google TIGER: Generative Retrieval with Semantic IDs via RQ-VAE

> **Status:** `draft_awaiting_meaning_review` · **Claims allowed:** `false` · **Kind:** `deployed_system` · **ID:** `deployed_system:google-tiger`

## Provenance

- **Source:** `data/industrial_production_registry.json`
- **SHA-256:** `15f079ff00536a6529164d1eec130db3a656834cb1cc943da4262a29851cd3de`
- **Inspection scope:** `selected_sections_read`
- **Sections inspected:** Registry entry #2: TIGER: Recommender Systems with Generative Retrieval (Semantic IDs via RQ-VAE) (https://arxiv.org/abs/2305.05065).

## 5-Rung Why-Ladder

1. **What changed:** Google quantized item content features into hierarchical discrete Semantic IDs using RQ-VAE and trained a sequence-to-sequence model to autoregressively generate the next item's code.
2. **Why it helps:** Similar items share leading code digits, letting newly added or rare items inherit meaning from neighboring items instead of starting with a blank random ID vector.
3. **Why that matters (`information`):** Flat item ID tables hit an information limit: random IDs carry zero shared structure across items, so cold-start items have no signal until they accumulate many interactions.
4. **Simple picture:** Replacing random coat-check tickets with four-digit library shelf codes so any new book immediately sits next to similar books.
5. **Disproof test:** Disable constrained decoding or skip codebook updates on a changing catalog; if the generator outputs invalid codes or misplaces new items, codebook upkeep and trie constraints are non-negotiable.

## MML Layer 1 — Everyday Words First

- **Declared everyday words (6):** `code`, `shelf`, `shared`, `new`, `blank`, `valid`

**Question & purpose:** How can a recommender understand a brand-new item before anyone has clicked on it?

**Plain answer:** Turn each item's traits into a short multi-part shelf code where similar items share the first parts. Then a brand-new item carries useful clues from day one instead of a blank random number.

**Answer-changing condition:** This depends on keeping the shelf map updated and blocking invalid codes. If the map goes stale or decoding is unconstrained, the model invents codes for items that do not exist.

## MML Layer 2 — Analogy, Boundary & Transfer

**Familiar situation:** Assigning zip codes to houses so a delivery driver immediately knows the neighborhood of a brand-new house on an existing street.

**What the analogy does not preserve:** Zip codes rarely change, whereas learned item codebooks must be periodically rebuilt as catalogs shift.

**Transfer puzzle:** A team adopts TIGER's hierarchical codes for a music catalog but lets the generator output any 4-digit code freely; 15% of outputs match no real song. What piece is missing?

- **Strong:** Hierarchical codes solve the cold-start information limit, but require constrained decoding (prefix trie) to guarantee every generated code maps to a valid catalog item.
- **Partial:** Says to filter out bad codes afterward without naming constrained prefix decoding.
- **Misconception:** Thinks training longer will prevent an unconstrained generator from ever emitting invalid codes.

## MML Layer 3 — Precise Terms & Evidence Boundaries

### Precise Terms Anchored to Plain Meanings

- **TIGER / Semantic ID** — *hierarchical content-derived item code*: Residual-quantized discrete item identifier allowing generative retrieval.
- **RQ-VAE** — *layered quantizer turning traits into short codes*: Residual-Quantized Variational Autoencoder producing coarse-to-fine discrete code tuples.

### Supported Evidence (Pinned to Source)

- System: TIGER: Recommender Systems with Generative Retrieval (Semantic IDs via RQ-VAE) (Google · NeurIPS 2023 · Industrial Lab).
- Author-reported outcome: Established the Semantic ID paradigm widely adopted in subsequent YouTube, Google, Kuaishou, and Alibaba generative retrieval systems.
- Mapped canonical subtheme: recommender-systems-personalization / generative-recommendation-semantic-ids.

### Boundaries & Limits

- Requires periodic codebook retraining as catalogs evolve and constrained beam search to avoid invalid IDs.
- Production metrics are author-reported; no independent deployment reproduction was performed.
