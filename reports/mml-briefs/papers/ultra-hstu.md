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
4. **Where you see it:** A large social or video app ranks posts using each user's long history of items and actions. Older models stored each item and the user's action on it as two separate entries. ULTRA-HSTU adds them into one entry, which halves the history length. Each entry then looks only at nearby entries plus a fixed set of key entries, not at every other entry. Cost grows in step with history length, so much longer histories fit the serving budget.
5. **Disproof test:** Scale window sizes `K1, K2` proportionally with history length `L` or compare offline scaling slope against live online engagement lift; if cost turns quadratic when windows grow or live gains lag offline slopes, linear scaling claims are bounded.

## MML Layer 1 — Everyday Words First

- **Declared everyday words (6):** `half`, `stack`, `scan`, `fast`, `cost`, `scale`

**Question & purpose:** How can a ranking model read much longer user histories without its computing cost blowing up?

**Plain answer:** It merges each item and the user's action on it into one slot, cutting the list in half. It then scans nearby moments plus a fixed set of key moments, not every pair. So cost scales steadily as histories get longer.

**Answer-changing condition:** Steady cost holds only while the nearby and key window sizes stay fixed. Faster quality gains on offline logs must still be checked against live serving results.

## MML Layer 2 — Real Example, Limits & Transfer

**Where you see it:** On a video app, your feed reflects a long record of what you watched, liked, and skipped. Using more of that record helps the app know your tastes. Comparing every past action with every other one is too slow for each feed refresh. Looking at recent actions plus a few key ones keeps refresh times low.

**What this example does not show:** Adding item and action into one entry assumes the sum keeps enough detail about how they interact. Gains in quality, compute, and deployment each still need separate checks.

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
