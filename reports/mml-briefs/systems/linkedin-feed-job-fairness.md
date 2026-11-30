# LinkedIn Feed & Job Search: Multi-Stakeholder Fairness & Qualified Matching

> **Status:** `draft_awaiting_meaning_review` · **Claims allowed:** `false` · **Kind:** `deployed_system` · **ID:** `deployed_system:linkedin-feed-job-fairness`

## Provenance

- **Source:** `data/industrial_production_registry.json`
- **SHA-256:** `15f079ff00536a6529164d1eec130db3a656834cb1cc943da4262a29851cd3de`
- **Inspection scope:** `selected_sections_read`
- **Sections inspected:** Registry entry #13: LinkedIn Feed & Job Search: Multi-Stakeholder Fairness, Graph Retrieval & LLM Reranking (https://www.linkedin.com/blog/engineering).

## 5-Rung Why-Ladder

1. **What changed:** LinkedIn paired dual-encoder/LLM retrieval tuned for qualified job applications with post-processing fairness reranking ensuring representative exposure across candidate groups.
2. **Why it helps:** Optimizing for qualified recruiter responses and representative exposure prevents historical click skew from locking qualified underrepresented candidates out of visibility.
3. **Why that matters (`incentive_or_proxy_gap`):** Professional marketplaces hit an incentive_or_proxy_gap limit: raw click counts reward flashy titles and amplify historical demographic skew rather than qualified, fair hiring matches.
4. **Simple picture:** Making sure a recruiter's top search page shows qualified candidates across the full talent pool rather than only people who share the same over-represented buzzwords.
5. **Disproof test:** Measure qualified-applicant and recruiter-response rates alongside demographic exposure parity; if parity constraints hold while qualified matches stay flat or improve, fairness did not harm hiring utility.

## MML Layer 1 — Everyday Words First

- **Declared everyday words (6):** `fair`, `match`, `seen`, `hire`, `clicks`, `groups`

**Question & purpose:** How can a job search engine improve qualified hires while keeping candidate visibility fair across groups?

**Plain answer:** Raw job clicks reward flashy postings and repeat past skew. Tuning search for real qualified matches and checking group visibility in the final list keeps hiring strong and fair at the same time.

**Answer-changing condition:** This works when leadership sets clear guardrails linking short-term clicks to real hiring outcomes. If teams only judge by raw clicks, fairness checks get rolled back unfairly.

## MML Layer 2 — Analogy, Boundary & Transfer

**Familiar situation:** Blind auditioning musicians behind a screen so talent — not past stereotypes — decides who makes the orchestra.

**What the analogy does not preserve:** Auditions evaluate one performer at a time, whereas job search engines must balance thousands of recruiters, millions of seekers, and legal/policy parity rules at once.

**Transfer puzzle:** A recruiting platform adds fairness reranking; raw recruiter profile views dip 0.8%, while interview invites rise 2% and group exposure becomes balanced. Should they keep it?

- **Strong:** Yes: raw profile views are a narrow proxy (incentive_or_proxy_gap), whereas interview invites measure true qualified matching alongside fair exposure.
- **Partial:** Says yes because interviews rose, without framing proxy-vs-outcome trade-offs.
- **Misconception:** Rejects the change solely because raw profile views dipped 0.8%.

## MML Layer 3 — Precise Terms & Evidence Boundaries

### Precise Terms Anchored to Plain Meanings

- **Representative Fairness Reranking** — *balancing qualified visibility across groups*: Post-processing ranking constraints maintaining proportional exposure across demographic groups.
- **Qualified-Application Objective** — *optimizing real job fit over raw clicks*: Training retrieval and ranking on downstream recruiter-confirmed qualification rather than click-through.

### Supported Evidence (Pinned to Source)

- System: LinkedIn Feed & Job Search: Multi-Stakeholder Fairness, Graph Retrieval & LLM Reranking (LinkedIn · KDD 2025 · ADS).
- Author-reported outcome: LinkedIn reported improved qualified-applicant rates while maintaining fairness parity constraints in production.
- Mapped canonical subtheme: trust-safety-privacy-fairness / fairness-multi-stakeholder-accountability.

### Boundaries & Limits

- Trade-offs between short-term click metrics and long-term hiring outcomes require explicit executive guardrails.
- Production metrics are author-reported; no independent deployment reproduction was performed.
