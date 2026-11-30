# Cold-Start & Cross-Domain Transfer

> **Status:** `draft_awaiting_meaning_review` · **Claims allowed:** `false` · **Kind:** `conference_topic` · **ID:** `conference_topic:cold-start-cross-domain-transfer`

## Provenance

- **Source:** `reports/pillars/recommender-systems-personalization.md`
- **SHA-256:** `d41dde3d597f8053a7784b41c5fe9a14d4ff2ef238c347ea32de20e41658b1ea`
- **Inspection scope:** `selected_sections_read`
- **Sections inspected:** Pillar overview and 'Cold-Start & Cross-Domain Transfer' section in reports/pillars/recommender-systems-personalization.md (81 records, Scaling / Productionizing, Industry-Led).

## 5-Rung Why-Ladder

1. **What changed:** Recommenders transfer user preferences across domains (e.g., books → movies, search → feed) and leverage content/LLM priors instead of waiting for interaction counts to accumulate on every new user or item.
2. **Why it helps:** Side information and cross-domain bridges supply initial signal when interaction history is empty, preventing new users and new items from being starved of exposure.
3. **Why that matters (`sample_support`):** Collaborative filtering hits a sample_support limit: with zero or one interaction, pure ID co-occurrence has no statistical support to tell good matches from random noise.
4. **Simple picture:** When a friend moves to a new city and asks for restaurant tips, you use what they loved back home plus menu descriptions instead of waiting until they have tried 30 local spots.
5. **Disproof test:** Test cross-domain transfer between two weakly correlated domains (e.g., grocery staples → music taste); if transferred priors hurt cold-start accuracy relative to a simple popularity-plus-content baseline, negative transfer is occurring.

## MML Layer 1 — Everyday Words First

- **Declared everyday words (6):** `new`, `empty`, `bridge`, `other`, `clues`, `start`

**Question & purpose:** How can a service recommend anything useful to a brand-new user or a newly uploaded item with zero clicks?

**Plain answer:** With zero clicks, a plain history table is completely blank. Borrowing clues from item descriptions or from what the person liked in a related area gives a sensible starting point right away.

**Answer-changing condition:** Borrowing clues only works when tastes actually carry over between areas. If two areas have unrelated tastes, borrowing can steer new users the wrong way.

## MML Layer 2 — Analogy, Boundary & Transfer

**Familiar situation:** A librarian recommending a mystery podcast to a first-time podcast listener because they know she borrows detective novels every week.

**What the analogy does not preserve:** A librarian asks permission and sees only one bridge, whereas automated cross-domain transfer can leak private signals across apps or amplify noise when domains barely overlap.

**Transfer puzzle:** A super-app transfers a user's ride-hailing destination history directly into its music recommender for new listeners and sees worse song skips. Why did transfer fail?

- **Strong:** Cold-start suffers from zero local clicks (sample_support), so transfer only helps when source and target domains share preference structure; unrelated domains (commute routes → music taste) cause negative transfer.
- **Partial:** Notes the two domains are unrelated without tying it to sample support or negative transfer.
- **Misconception:** Assumes adding more data from any other domain always improves cold-start recommendations.

## MML Layer 3 — Precise Terms & Evidence Boundaries

### Precise Terms Anchored to Plain Meanings

- **Cold-Start Problem** — *starting with zero clicks*: Making predictions for new users or newly added items that lack prior interaction history.
- **Cross-Domain Recommendation (CDR)** — *bridging tastes across related areas*: Transferring user or item representations from a data-rich source domain to a sparse target domain.
- **Negative Transfer** — *when borrowed clues hurt instead of help*: Degradation in target-domain accuracy caused by transferring mismatched patterns from an unrelated source domain.

### Supported Evidence (Pinned to Source)

- Unified 2022–2026 atlas counts for Cold-Start & Cross-Domain Transfer: 81 records (62 academia, 8 industry track, 11 industrial lab, 0 engineering blog); share shifted from 1.17% (2022–23) to 0.95% (2025–26) (0.82x velocity, 23.5% industry share, Scaling / Productionizing, Industry-Led).
- Industrial-lab & industry-track exemplars in source dossier: GenHAR: Generalizing Cross-domain Human Activity Recognition for Last-mile Delivery (KDD 2026, deep_essay); Set-Based Cross-Domain Recommendation (SIGIR 2026, deep_essay); Meta-Learning Driven Few-Shot Knowledge Transfer with Dual-Stage Adaptive Data Replay for Cross-Domain Recommendation (WWW 2026, deep_essay).
- Academic frontier exemplars in source dossier: Sharpness-Consistent Cross-Domain Recommendation for Cold-Start Items (WWW 2026, deep_essay); DDIREC: Domain-Disentanglement on Item Representations for Cross-Domain Recommendation (WSDM 2026, deep_essay); Bridging Time and Domains: A Time-aware Framework for Cross-Domain Sequential Recommendation (WWW 2026, deep_essay).

### Boundaries & Limits

- All counts reflect the unified atlas corpus (upstream 2024–2026 conference catalogs + 2022–2025 arXiv-indexed baselines + curated industrial registry) rather than an exhaustive proceedings census.
- Author-reported online or benchmark gains in linked papers were not independently reproduced.
- Recorded exemplar limit (GenHAR: Generalizing Cross-domain Human Activity Recognition): The method assumes that activities have consistent temporal structure across cities and sensors. If an activity is performed very differently in different regions (e.g., local traffic rules change how workers navigate), 
- Recorded exemplar limit (Set-Based Cross-Domain Recommendation): The paper does not establish that permutation-invariant architectures outperform simpler methods (like concatenating domain-specific embeddings) on standard benchmarks. The domain indicator is a simple binary tag; more c
