# ULTRA-HSTU: Bending the Scaling Law Curve in Large-Scale RecSys (KDD 2026 ADS)

> **Status:** `draft_awaiting_meaning_review` · **Claims allowed:** `false` · **Kind:** `research_paper` · **ID:** `research_paper:ultra-hstu`

## Provenance

- **Source:** `../recsys-kdd-research/papers/ultra-hstu-review.md`
- **SHA-256:** `d21c42e773adce0ce421ad504938f2b5434b8fd3e36cc24181f71ac1b4387515`
- **Inspection scope:** `selected_sections_read`
- **Sections inspected:** Full-paper review card recsys-kdd-research/papers/ultra-hstu-review.md (23 non-empty lines).

## 5-Rung Why-Ladder

1. **What changed:** ULTRA-HSTU halves sequence length by adding item and action vectors rather than interleaving them, replaces full quadratic attention with fixed-window semi-local attention `O((K1+K2)L)`, and allocates compute selectively across ranking stages.
2. **Why it helps:** Halving token length and making attention linear in history length (for fixed windows) bends the quality-vs-FLOPs curve so much longer histories fit inside production serving budgets.
3. **Why that matters (`waiting_or_movement`):** Long-history ranking hits a waiting_or_movement limit: quadratic attention over interleaved user histories explodes in FLOPs and latency, so structural compute allocation separates quality scaling from raw serving cost.
4. **Simple picture:** Combining each item and your reaction onto one index card instead of two cuts the stack in half, and scanning nearby cards plus key highlights keeps reading time linear as the stack grows.
5. **Disproof test:** Scale window sizes `K1, K2` proportionally with history length `L` or compare offline scaling slope against live online engagement lift; linear cost holds only while windows stay fixed, and offline scaling slopes do not automatically equal proportional online gains.

## MML Layer 1 — Everyday Words First

- **Declared everyday words (6):** `half`, `stack`, `scan`, `fast`, `cost`, `scale`

**Question & purpose:** How can a ranking model read much longer user histories without its computing cost blowing up?

**Plain answer:** Merge each item and action onto one slot to cut list length in half, and scan nearby moments plus a fixed set of global highlights instead of comparing every pair. That keeps computing cost growing steadily instead of exploding.

**Answer-changing condition:** Steady linear cost holds only while the local and global window sizes stay fixed. Also, faster quality slopes on offline logs must still be checked separately against live serving gains.

## MML Layer 2 — Analogy, Boundary & Transfer

**Familiar situation:** Reading a thick project binder by checking the last ten pages closely plus the table of contents, instead of cross-checking every page against every other page.

**What the analogy does not preserve:** Merging item and action onto one slot assumes additive combination preserves enough interaction nuance, and quality, compute, and deployment gains must still be verified separately.

**Transfer puzzle:** A team implements semi-local attention and doubles the local window size every time history length doubles, then wonders why serving cost still grows quadratically. Why?

- **Strong:** Semi-local attention solves quadratic serving cost (waiting_or_movement) with `O((K1+K2)L)` linear scaling ONLY when window sizes `K1, K2` remain fixed; scaling windows with `L` restores `O(L^2)` cost.
- **Partial:** Notes the windows grew too big without stating the fixed-window condition for linear complexity.
- **Misconception:** Assumes semi-local attention is always linear regardless of how window sizes are scaled.

## MML Layer 3 — Precise Terms & Evidence Boundaries

### Precise Terms Anchored to Plain Meanings

- **Semi-Local Attention** — *checking nearby events plus fixed global highlights*: Combining fixed local and global attention windows to achieve `O((K1+K2)L)` cost linear in history length.
- **Additive Item-Action Merging** — *combining item and action onto one token to halve length*: Adding item and action representations instead of interleaving them as separate sequence tokens.

### Supported Evidence (Pinned to Source)

- Audited full-paper review card: ULTRA-HSTU: scaling quality, compute and deployment separately (KDD 2026 ADS).
- Pinned review source: recsys-kdd-research/papers/ultra-hstu-review.md.

### Boundaries & Limits

- Findings and qualifications come from the audited full-paper inspection in recsys-kdd-research; no experiments or code were re-executed.
- Keep review_status='draft_awaiting_meaning_review' and claims_allowed=false until human meaning review.
