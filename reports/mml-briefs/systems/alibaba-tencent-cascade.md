# Alibaba & Tencent: Multi-Stage Cascade Calibration & Pre-Ranking Reward Alignment

> **Status:** `draft_awaiting_meaning_review` · **Claims allowed:** `false` · **Kind:** `deployed_system` · **ID:** `deployed_system:alibaba-tencent-cascade`

## Provenance

- **Source:** `data/industrial_production_registry.json`
- **SHA-256:** `15f079ff00536a6529164d1eec130db3a656834cb1cc943da4262a29851cd3de`
- **Inspection scope:** `selected_sections_read`
- **Sections inspected:** Registry entry #10: Large-Scale Multi-Stage Cascade Calibration & Pre-Ranking Reward Alignment (https://kdd.org/).

## 5-Rung Why-Ladder

1. **What changed:** Production funnels calibrate pre-ranking objectives directly against downstream ranker and online reward outcomes instead of training pre-rankers solely on raw impression clicks.
2. **Why it helps:** Teaching the fast early filter what the final ranker actually promotes stops the pre-ranker from cutting high-value candidates before the main ranker runs.
3. **Why that matters (`waiting_or_movement`):** Web-scale serving hits a waiting_or_movement limit that forces a multi-stage funnel; without cross-stage calibration, sample selection bias causes early stages to discard items the final stage wants.
4. **Where you see it:** In large apps at Alibaba and Tencent, the system picks a few items to show from a huge catalog. A fast early filter cuts the catalog to a short list. A slower final model then orders that list. The early filter is trained on what the final model and users reward, not only on raw clicks. So it stops cutting items the final model would have put near the top.
5. **Disproof test:** Change the final ranker's business objective without recalibrating the pre-ranker; if end-to-end recall drops, the cascade proxy is strictly coupled to its surrounding environment.

## MML Layer 1 — Everyday Words First

- **Declared everyday words (6):** `funnel`, `early`, `match`, `drop`, `fast`, `list`

**Question & purpose:** How do large apps stop a fast early filter from dropping items the final step would choose?

**Plain answer:** They train the fast early filter on what the final step and users actually reward. This makes the early filter's choices match the final step. Good items then stay on the short list instead of being cut early.

**Answer-changing condition:** This match holds only while the final step's goal stays the same. When the final step changes what it values, the early filter must be trained again right away.

## MML Layer 2 — Real Example, Limits & Transfer

**Where you see it:** You open a shopping app and scroll the home feed. Before showing you a few items, the app looked at a huge number of them in a fraction of a second. A fast first step cut most of them, and a slower step ordered the rest. If the first step cut an item you wanted, it never reaches your screen.

**What this example does not show:** Production systems filter tens of thousands of items in milliseconds. The final model's weights are updated often. Each update pulls the early filter out of line with the final model again.

**Transfer puzzle:** A feed team updates its final ranker to reward long-term user satisfaction, forgets to recalibrate its pre-ranker, and sees zero movement in satisfaction. What happened?

- **Strong:** Latency forces a multi-stage funnel (waiting_or_movement); the uncalibrated pre-ranker kept filtering by old click proxies and dropped satisfaction-rich candidates upstream.
- **Partial:** Notes the pre-ranker wasn't updated without framing stage-boundary candidate loss.
- **Misconception:** Assumes upgrading the final ranker alone guarantees end-to-end funnel gains.

## MML Layer 3 — Precise Terms & Evidence Boundaries

### Precise Terms Anchored to Plain Meanings

- **Pre-Ranking Reward Calibration** — *aligning fast early filters with final outcomes*: Training pre-rankers against downstream ranker/reranker reward proxies to reduce funnel loss.
- **Environment-Bound Approximation** — *calibration only holds while neighbors stay fixed*: The limit that a pre-ranker proxy must be re-fit whenever retrieval or final ranking changes.

### Supported Evidence (Pinned to Source)

- System: Large-Scale Multi-Stage Cascade Calibration & Pre-Ranking Reward Alignment (Alibaba, Tencent · KDD 2025 · ADS).
- Author-reported outcome: Production cascade systems reported higher end-to-end recall and revenue without increasing full-ranker latency.
- Mapped canonical subtheme: retrieval-search-ranking / multi-stage-cascade-ranking.

### Boundaries & Limits

- Calibrated proxies must be re-fit whenever retrieval or final ranking objectives change.
- Production metrics are author-reported; no independent deployment reproduction was performed.
