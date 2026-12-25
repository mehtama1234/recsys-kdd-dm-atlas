# Cold-Start & Cross-Domain Transfer

> **Status:** `draft_awaiting_meaning_review` · **Claims allowed:** `false` · **Kind:** `conference_topic` · **ID:** `conference_topic:cold-start-cross-domain-transfer`

## Provenance

- **Source:** `reports/pillars/recommender-systems-personalization.md`
- **SHA-256:** `124d1e1386937cc38a573f7353d6035d3c3204b50e34f34e4644ef88f4db5ae3`
- **Inspection scope:** `selected_sections_read`
- **Sections inspected:** Pillar overview and 'Cold-Start & Cross-Domain Transfer' section in reports/pillars/recommender-systems-personalization.md (81 records, Scaling / Productionizing, Industry-Led).

## 5-Rung Why-Ladder

1. **What changed.** Recommenders transfer user preferences across domains (e.g., books → movies, search → feed) and use content/LLM priors. They no longer wait for interaction counts to build up on every new user or item.
2. **Why it helps.** Side information and cross-domain bridges supply initial signal when interaction history is empty, preventing new users and new items from being starved of exposure.
3. **Why that matters (too few examples).** Collaborative filtering hits a limit of too few examples. With zero or one interaction, pure ID co-occurrence has no statistical support to tell good matches from random noise.
4. **Where you see it.** A person has rated many books in an app that also sells movies. They open the movie section for the first time with no movie history. The app uses their book ratings and the movie descriptions to pick first suggestions. It does not wait until the person has rated 30 movies. A brand-new movie gets shown based on its description and genre, before anyone has watched it.
5. **Disproof test.** Test cross-domain transfer between two weakly related domains (e.g., grocery staples → music taste). If transferred priors hurt cold-start accuracy compared with a simple popularity-plus-content baseline, negative transfer is happening.

## MML Layer 1 — Everyday Words First

- **Declared everyday words (6).** `new`, `empty`, `bridge`, `other`, `clues`, `start`

**Question & purpose.** How can a service suggest anything useful to a new user or a new item with zero clicks?

**Plain answer.** With zero clicks, the usual click history is empty. The service borrows clues from item descriptions or from what the person liked in another area. That gives a sensible start right away.

**Answer-changing condition.** Borrowing clues helps only when tastes carry over between areas. If two areas have unrelated tastes, borrowing steers new users the wrong way.

## MML Layer 2 — Real Example, Limits & Transfer

**Where you see it.** A person signs up for a music app and picks a few favorite artists. The first playlist uses those picks and song details. Without them, the app has no history for this person.

**What this example does not show.** Automated transfer between apps moves private signals the person never chose to share across them. It also adds noise when the two areas barely overlap. Then the borrowed signal steers suggestions the wrong way.

**Transfer puzzle.** A super-app transfers a user's ride-hailing destination history directly into its music recommender for new listeners and sees worse song skips. Why did transfer fail?

- **Strong.** Cold-start suffers from zero local clicks (too few examples). So transfer only helps when the source and target domains share preference structure. Unrelated domains (commute routes → music taste) cause negative transfer.
- **Partial.** Notes the two domains are unrelated without tying it to sample support or negative transfer.
- **Misconception.** Assumes adding more data from any other domain always improves cold-start recommendations.

## MML Layer 3 — Precise Terms & Evidence Boundaries

### Precise Terms Anchored to Plain Meanings

- **Cold-Start Problem** — *starting with zero clicks*. Making predictions for new users or newly added items that lack prior interaction history.
- **Cross-Domain Recommendation (CDR)** — *bridging tastes across related areas*. Transferring user or item representations from a data-rich source domain to a sparse target domain.
- **Negative Transfer** — *when borrowed clues hurt instead of help*. Degradation in target-domain accuracy caused by transferring mismatched patterns from an unrelated source domain.

### Supported Evidence (Pinned to Source)

- The unified 2022–2026 atlas counts 81 records for Cold-Start & Cross-Domain Transfer. Of these, 62 are from academia, 8 from industry tracks, 11 from industrial labs and 0 from engineering blogs. The topic's share moved from 1.17% (2022–23) to 0.95% (2025–26). Velocity is 0.82x and the industry share is 23.5% (stage: Scaling / Productionizing; lead: Industry-Led).

### Exemplar papers, as recorded

- Industrial-lab & industry-track exemplars in source dossier: GenHAR: Generalizing Cross-domain Human Activity Recognition for Last-mile Delivery (KDD 2026, deep_essay); Set-Based Cross-Domain Recommendation (SIGIR 2026, deep_essay); Meta-Learning Driven Few-Shot Knowledge Transfer with Dual-Stage Adaptive Data Replay for Cross-Domain Recommendation (WWW 2026, deep_essay).
- Academic frontier exemplars in source dossier: Sharpness-Consistent Cross-Domain Recommendation for Cold-Start Items (WWW 2026, deep_essay); DDIREC: Domain-Disentanglement on Item Representations for Cross-Domain Recommendation (WSDM 2026, deep_essay); Bridging Time and Domains: A Time-aware Framework for Cross-Domain Sequential Recommendation (WWW 2026, deep_essay).

### Boundaries & Limits

- All counts come from the unified atlas corpus, not from a complete count of every proceedings paper. The corpus joins upstream 2024–2026 conference catalogs, 2022–2025 arXiv-indexed baselines and a curated industrial registry.
- Author-reported online or benchmark gains in linked papers were not independently reproduced.

### Exemplar limits, as recorded

- Recorded exemplar limit (GenHAR: Generalizing Cross-domain Human Activity Recognition): The method assumes that activities have consistent temporal structure across cities and sensors. If an activity is performed very differently in different regions (e.g., local traffic rules change how workers navigate), 
- Recorded exemplar limit (Set-Based Cross-Domain Recommendation): The paper does not establish that permutation-invariant architectures outperform simpler methods (like concatenating domain-specific embeddings) on standard benchmarks. The domain indicator is a simple binary tag; more c
