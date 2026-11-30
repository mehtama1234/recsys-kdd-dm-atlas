# ReDial Re-Evaluation: What Changes When Evaluation Is Standardized? (SIGIR 2026)

> **Status:** `draft_awaiting_meaning_review` · **Claims allowed:** `false` · **Kind:** `research_paper` · **ID:** `research_paper:redial`

## Provenance

- **Source:** `../recsys-kdd-research/papers/redial-review.md`
- **SHA-256:** `a751360525d3f27e2f24077486e94451e6c829be6fcd04e8f74fd8ef2a6f4385`
- **Inspection scope:** `selected_sections_read`
- **Sections inspected:** Full-paper review card recsys-kdd-research/papers/redial-review.md (17 non-empty lines).

## 5-Rung Why-Ladder

1. **What changed:** The study reproduced seven conversational recommendation systems under their original method-specific preprocessing (which dropped 4–22% of test cases) and then re-evaluated all seven under one standardized benchmark keeping all target items.
2. **Why it helps:** Holding test coverage and preprocessing identical exposes when published leaderboard wins came from silently dropping hard test items rather than genuine model superiority.
3. **Why that matters (`incentive_or_proxy_gap`):** Fragmented benchmarks hit an incentive_or_proxy_gap limit: when each paper filters out 4–22% of awkward test instances differently, reported numbers are not comparable and reward convenient filtering over real accuracy.
4. **Simple picture:** If seven runners each measure their own 5K by skipping whichever uphill blocks they dislike, you only learn who is actually fastest when everyone runs the exact same course.
5. **Disproof test:** Compare relative system rankings before and after standardizing test coverage from 78.3–95.6% up to 100%; if system rankings flip when skipped items are restored, preprocessing differences drove prior published claims.

## MML Layer 1 — Everyday Words First

- **Declared everyday words (6):** `same`, `course`, `skip`, `drop`, `fair`, `rank`

**Question & purpose:** Why can seven published papers on the exact same data collection report numbers you cannot actually compare?

**Plain answer:** Each paper quietly dropped between 4% and 22% of hard test cases during setup. Putting all seven systems onto one exact test course with zero skipped targets reveals which gains were real.

**Answer-changing condition:** Standardizing the test makes systems comparable to each other, yet offline movie-chat logs still cannot replace testing with real live users.

## MML Layer 2 — Analogy, Boundary & Transfer

**Familiar situation:** Comparing seven students' test averages only makes sense when none of them were allowed to cross out the hardest five questions.

**What the analogy does not preserve:** In ML benchmarks, dropping 'unmapped entities' often happens silently inside preprocessing scripts rather than intentionally, yet still distorts leaderboards just as badly.

**Transfer puzzle:** Model A reports 0.34 Recall on ReDial after dropping 18% of unlinked movie mentions, while Model B reports 0.31 Recall on 100% of test mentions. Can you conclude Model A is better?

- **Strong:** No — unequal test coverage (78–96% vs. 100%) makes scores incomparable (incentive_or_proxy_gap); both must be evaluated on the exact same standardized test instances.
- **Partial:** Says Model A dropped hard cases without connecting it to standardized full-coverage re-evaluation.
- **Misconception:** Compares published table numbers across papers assuming the same dataset name guarantees the same test set.

## MML Layer 3 — Precise Terms & Evidence Boundaries

### Precise Terms Anchored to Plain Meanings

- **Preprocessing Coverage Skew** — *silently dropping 4–22% of test cases*: Method-specific entity filtering in ReDial (covering only 78.3–95.6% of test instances) that breaks cross-paper comparability.
- **Standardized Re-Evaluation** — *putting all models on the exact same test set*: Keeping unavailable target items as unique unmapped IDs so every system is scored on 100% of test cases.

### Supported Evidence (Pinned to Source)

- Audited full-paper review card: ReDial re-evaluation: what changes when evaluation is standardized? (SIGIR 2026).
- Pinned review source: recsys-kdd-research/papers/redial-review.md.

### Boundaries & Limits

- Findings and qualifications come from the audited full-paper inspection in recsys-kdd-research; no experiments or code were re-executed.
- Keep review_status='draft_awaiting_meaning_review' and claims_allowed=false until human meaning review.
