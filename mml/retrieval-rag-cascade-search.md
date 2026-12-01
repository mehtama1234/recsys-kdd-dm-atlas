# Why do fast search funnels drop the best answers unless stages stay aligned?

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** funnel, fast, index, notes, drop, order

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** How can a search engine find and cite the right page out of millions in milliseconds without dropping the best answer early?

Reading millions of pages deeply on every search takes far too long, so search uses a fast funnel. Blending an exact word index with a meaning map pulls a small shortlist fast, then a careful reader compares that shortlist and writes answers from live notes. If an early filter uses a different rule than the final picker, it drops the best pages early.

## 5-Rung Why-Ladder (Fundamental Limit: `waiting_or_movement`)
1. **What changed:** Modern search pairs hybrid lexical-dense retrieval, calibrated multi-stage cascades (Alibaba/Tencent pre-ranking alignment), position-debiased listwise reranking (ECIR DebiasFirst), and catalog-grounded RAG (Amazon Rufus, Microsoft Bing Prometheus).
2. **Why it helps:** Pre-built lexical and vector indexes keep lookup in milliseconds, calibrating early filters against final outcomes prevents upstream candidate loss, and live passage retrieval supplies fresh verifiable facts.
3. **Why that matters:** Web-scale search hits a waiting_or_movement limit: cross-attention over millions of pages exceeds interactive latency budgets, forcing a multi-stage funnel where stage misalignment or prompt-order bias silently degrades final answers.
4. **Simple picture:** A soccer scout filtering tryouts by sprint speed while the head coach only picks by passing skill accidentally cuts the coach's best players before the coach ever sees them.
5. **What would disprove it:** Shuffle the input order of top-20 candidates fed to a listwise reranker or change the final stage objective without recalibrating the pre-filter; if top-5 outputs flip with input order or end-to-end recall drops, alignment and position debiasing are broken.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** Airport security using a fast ticket scan, then bag screening, then manual check so only a tiny shortlist reaches the slowest inspection.
- **Where the analogy breaks:** Airport security stages all share one fixed safety rule, whereas search funnels often mix click-trained pre-filters with watch-time or grounded-answer final stages that pull apart.
- **Boundary / counterexample:** When every query is an exact part number or database key, a plain lexical index is faster and avoids semantic drift; when retrieved notes omit a spec (e.g., BPA-free status), RAG must abstain instead of guessing.
- **Transfer puzzle:** A hiring platform upgrades its final interview scorer to value long-term job retention, but leaves its automated resume pre-screener filtering only by keyword count. *Why does final hiring retention barely improve, and what fix restores the funnel?*
  - *Strong answer:* The unaligned pre-screener drops high-retention candidates before the upgraded final scorer sees them (waiting_or_movement funnel limit); recalibrate the pre-screener directly against downstream retention outcomes.
  - *Common misconception:* Thinks making the final interview scorer more complex will recover candidates already cut upstream.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **Hybrid Retrieval (BM25 + ANN)** (blending exact-word and meaning indexes), **Multi-Stage Cascade Calibration** (matching the early filter's rule to the final picker), **Retrieval-Augmented Generation (RAG)** (open-book lookup of fresh notes before writing)
- **Source:** `research/deep-surveys/retrieval-rag-cascade-search.md` (SHA-256: `64bddb23f47b7313…`)
- **What proof does not establish:** Pre-ranker reward calibration holds only while surrounding retrieval and final stages remain fixed; any objective shift requires recalibration.
