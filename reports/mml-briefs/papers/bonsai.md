# BONSAI: Optimizing Textual Decoding Tries in LLM-Based Generative Recommendation (RecSys 2026)

> **Status:** `draft_awaiting_meaning_review` · **Claims allowed:** `false` · **Kind:** `research_paper` · **ID:** `research_paper:bonsai`

## Provenance

- **Source:** `../recsys-kdd-research/papers/bonsai-review.md`
- **SHA-256:** `177121e4b0609402316fb84a020eb42f349906673d5e596df1352512e66b9664`
- **Inspection scope:** `selected_sections_read`
- **Sections inspected:** Full-paper review card recsys-kdd-research/papers/bonsai-review.md (23 non-empty lines).

## 5-Rung Why-Ladder

1. **What changed:** BONSAI builds variable-depth textual item ID tries via greedy set cover over item metadata terms instead of fixed-depth, fixed-width item code trees.
2. **Why it helps:** Reducing early branching width concentrates beam-search probability mass on informative early splits so the decoder wastes fewer steps on dead branches.
3. **Why that matters (`waiting_or_movement`):** Constrained generative decoding hits a waiting_or_movement limit: wide early branching forces wider beams and more decoding steps, starving beam survival of the right item.
4. **Where you see it:** A shopping app uses a language model to recommend items by writing out an item's text ID word by word. Only valid IDs are allowed, so the allowed IDs form a tree of word choices. BONSAI builds that tree from item description words. It picks the words so that the first word splits the catalog into a few clear groups. The model then spends fewer search steps on dead branches, and the right item stays among the kept options more often.
5. **Disproof test:** Test BONSAI on catalogs with sparse or noisy metadata where greedy set cover creates deep unbalanced chains; if accuracy drops below fixed-width codes when metadata is noisy, the idealized branching-only optimality model does not hold.

## MML Layer 1 — Everyday Words First

- **Declared everyday words (6):** `tree`, `branch`, `narrow`, `steps`, `pick`, `words`

**Question & purpose:** Why can two item IDs built from the same words give very different recommendation accuracy?

**Plain answer:** The order of the words shapes the search tree. Putting words that split items cleanly first leaves a narrow set of early choices. The search then wastes fewer steps on dead branches and keeps the right pick.

**Answer-changing condition:** Reshaping the tree helps when item descriptions contain clear splitting words. The paper's math proof covers only a simplified branching model, not every messy live catalog.

## MML Layer 2 — Real Example, Limits & Transfer

**Where you see it:** On a shopping app, you see a row of suggested items. Behind it, a model writes out each item's ID one word at a time. If the first words leave too many choices open, the search drops the right item early. Ordering the ID words so early words split items cleanly helps keep the right item in your results.

**What this example does not show:** The model does not give each branch an equal chance. Its chances for the next word vary unevenly across words. So a split that looks even by item count is not always even for the model.

**Transfer puzzle:** A team switches from fixed 4-digit item codes to variable-depth word trees on a catalog whose seller titles are mostly brandless noise ('item 123'). Why might BONSAI lose its edge?

- **Strong:** BONSAI cuts branching overhead (waiting_or_movement) by exploiting informative metadata splits; noisy metadata eliminates clean early splits.
- **Partial:** Notes noisy titles hurt the tree without connecting it to early branching survival.
- **Misconception:** Assumes BONSAI's theoretical optimality holds unconditionally for any catalog.

## MML Layer 3 — Precise Terms & Evidence Boundaries

### Precise Terms Anchored to Plain Meanings

- **Variable-Depth Decoding Trie** — *uneven word tree built for sharp early splits*: A prefix tree of item-metadata terms constructed via greedy set cover to minimize early branching.
- **Branching-Only Survival Model** — *idealized math model used for the optimality proof*: Simplified probabilistic assumption under which BONSAI's global/local optimality guarantees hold.

### Supported Evidence (Pinned to Source)

- Audited full-paper review card: BONSAI: optimize the search structure, then qualify the guarantee (RecSys 2026).
- Pinned review source: recsys-kdd-research/papers/bonsai-review.md.

### Boundaries & Limits

- Findings and qualifications come from the audited full-paper inspection in recsys-kdd-research; no experiments or code were re-executed.
- Keep review_status='draft_awaiting_meaning_review' and claims_allowed=false until human meaning review.
