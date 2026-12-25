# Google TIGER: Generative Retrieval with Semantic IDs via RQ-VAE

> **Status:** `draft_awaiting_meaning_review` · **Claims allowed:** `false` · **Kind:** `deployed_system` · **ID:** `deployed_system:google-tiger`

## Provenance

- **Source:** `data/industrial_production_registry.json`
- **SHA-256:** `15f079ff00536a6529164d1eec130db3a656834cb1cc943da4262a29851cd3de`
- **Inspection scope:** `selected_sections_read`
- **Sections inspected:** Registry entry #2: TIGER: Recommender Systems with Generative Retrieval (Semantic IDs via RQ-VAE) (https://arxiv.org/abs/2305.05065).

## 5-Rung Why-Ladder

1. **What changed.** Google quantized item content features into hierarchical discrete Semantic IDs using RQ-VAE and trained a sequence-to-sequence model to autoregressively generate the next item's code.
2. **Why it helps.** Similar items share leading code digits, letting newly added or rare items inherit meaning from neighboring items instead of starting with a blank random ID vector.
3. **Why that matters (missing information).** Flat item ID tables hit an information limit: random IDs carry zero shared structure across items, so cold-start items have no signal until they accumulate many interactions.
4. **Where you see it.** In Google's TIGER design, each item gets a short code built from its content features, the facts that describe it. Items with similar content share the first parts of the code. A model reads the codes of items a user viewed and writes out the code of the next item, part by part. A new item gets its code on day one. Because it shares code parts with similar items, the model can recommend it before anyone clicks it.
5. **Disproof test.** Disable constrained decoding or skip codebook updates on a changing catalog; if the generator outputs invalid codes or misplaces new items, codebook upkeep and trie constraints are non-negotiable.

## MML Layer 1 — Everyday Words First

- **Declared everyday words (6).** `code`, `shelf`, `shared`, `new`, `blank`, `valid`

**Question & purpose.** How can a recommender understand a new item before anyone has clicked on it?

**Plain answer.** It turns each item's traits into a short code made of several parts. Similar items have shared first parts. So a new item carries useful clues from day one, not a blank random number.

**Answer-changing condition.** This depends on keeping the codes up to date and blocking codes that are not valid. If the codes go stale or nothing blocks bad codes, the model invents codes for items that do not exist.

## MML Layer 2 — Real Example, Limits & Transfer

**Where you see it.** A store adds a new product to its site today. Nobody has bought or clicked it yet. You still see it among suggestions next to similar items you viewed. That happens because its code shares parts with those similar items.

**What this example does not show.** Item codes are learned from the catalog. When the catalog shifts, the codes stop fitting the items. The code table must be rebuilt from time to time.

**Transfer puzzle.** A team adopts TIGER's hierarchical codes for a music catalog but lets the generator output any 4-digit code freely; 15% of outputs match no real song. What piece is missing?

- **Strong.** Hierarchical codes solve the cold-start information limit, but require constrained decoding (prefix trie) to guarantee every generated code maps to a valid catalog item.
- **Partial.** Says to filter out bad codes afterward without naming constrained prefix decoding.
- **Misconception.** Thinks training longer will prevent an unconstrained generator from ever emitting invalid codes.

## MML Layer 3 — Precise Terms & Evidence Boundaries

### Precise Terms Anchored to Plain Meanings

- **TIGER / Semantic ID** — *hierarchical content-derived item code*. Residual-quantized discrete item identifier allowing generative retrieval.
- **RQ-VAE** — *layered quantizer turning traits into short codes*. Residual-Quantized Variational Autoencoder producing coarse-to-fine discrete code tuples.

### Supported Evidence (Pinned to Source)

- System: TIGER: Recommender Systems with Generative Retrieval (Semantic IDs via RQ-VAE) (Google · NeurIPS 2023 · Industrial Lab).
- Author-reported outcome: Established the Semantic ID paradigm widely adopted in subsequent YouTube, Google, Kuaishou, and Alibaba generative retrieval systems.
- Mapped canonical subtheme: recommender-systems-personalization / generative-recommendation-semantic-ids.

### Boundaries & Limits

- Requires periodic codebook retraining as catalogs evolve and constrained beam search to avoid invalid IDs.
- Production metrics are author-reported; no independent deployment reproduction was performed.
