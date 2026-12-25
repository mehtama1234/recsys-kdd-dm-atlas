# ReDial Re-Evaluation: What Changes When Evaluation Is Standardized? (SIGIR 2026)

> **Status:** `draft_awaiting_meaning_review` · **Claims allowed:** `false` · **Kind:** `research_paper` · **ID:** `research_paper:redial`

## Provenance

- **Source:** `../recsys-kdd-research/papers/redial-review.md`
- **SHA-256:** `a751360525d3f27e2f24077486e94451e6c829be6fcd04e8f74fd8ef2a6f4385`
- **Inspection scope:** `selected_sections_read`
- **Sections inspected:** Full-paper review card recsys-kdd-research/papers/redial-review.md (17 non-empty lines).

## 5-Rung Why-Ladder

1. **What changed.** The study reproduced seven conversational recommendation systems under their original method-specific preprocessing (which dropped 4–22% of test cases) and then re-evaluated all seven under one standardized benchmark keeping all target items.
2. **Why it helps.** Holding test coverage and preprocessing identical exposes when published leaderboard wins came from silently dropping hard test items rather than genuine model superiority.
3. **Why that matters (a gap between the measure and the goal).** Fragmented benchmarks hit an incentive_or_proxy_gap limit: when each paper filters out 4–22% of awkward test instances differently, reported numbers are not comparable and reward convenient filtering over real accuracy.
4. **Where you see it.** Researchers compare chat-based movie recommenders, which suggest films during a conversation. Each published paper prepared the test data its own way. Some setups silently dropped test cases whose movies were not matched to the catalog. The study re-ran seven systems on one shared test that keeps every target item. Only then do the scores show which system actually performs best.
5. **Disproof test.** Compare relative system rankings before and after standardizing test coverage from 78.3–95.6% up to 100%; if system rankings flip when skipped items are restored, preprocessing differences drove prior published claims.

## MML Layer 1 — Everyday Words First

- **Declared everyday words (6).** `same`, `course`, `skip`, `drop`, `fair`, `rank`

**Question & purpose.** Why can seven published papers on the same data report numbers you cannot compare?

**Plain answer.** Each paper quietly dropped between 4% and 22% of hard test cases during setup. Putting all seven systems on one test course with no skipped targets gives a fair rank. It shows which gains are real.

**Answer-changing condition.** A shared test makes the systems fair to compare. Yet offline movie-chat records still cannot replace testing with real live users.

## MML Layer 2 — Real Example, Limits & Transfer

**Where you see it.** You read that a new movie chat assistant beats older ones on a public test. If its authors removed the hardest test conversations, that win is not real. The comparison is fair only when every system faces the same full set of cases.

**What this example does not show.** In this research, test cases are usually not dropped on purpose. They disappear inside data-preparation scripts, for example when a movie name is not matched to a known entry. The dropped cases still distort the rankings badly.

**Transfer puzzle.** Model A reports 0.34 Recall on ReDial after dropping 18% of unlinked movie mentions, while Model B reports 0.31 Recall on 100% of test mentions. Can you conclude Model A is better?

- **Strong.** No — unequal test coverage (78–96% vs. 100%) makes scores incomparable (incentive_or_proxy_gap); both must be evaluated on the exact same standardized test instances.
- **Partial.** Says Model A dropped hard cases without connecting it to standardized full-coverage re-evaluation.
- **Misconception.** Compares published table numbers across papers assuming the same dataset name guarantees the same test set.

## MML Layer 3 — Precise Terms & Evidence Boundaries

### Precise Terms Anchored to Plain Meanings

- **Preprocessing Coverage Skew** — *silently dropping 4–22% of test cases*. Method-specific entity filtering in ReDial (covering only 78.3–95.6% of test instances) that breaks cross-paper comparability.
- **Standardized Re-Evaluation** — *putting all models on the exact same test set*. Keeping unavailable target items as unique unmapped IDs so every system is scored on 100% of test cases.

### Supported Evidence (Pinned to Source)

- Audited full-paper review card: ReDial re-evaluation: what changes when evaluation is standardized? (SIGIR 2026).
- Pinned review source: recsys-kdd-research/papers/redial-review.md.

### Boundaries & Limits

- Findings and qualifications come from the audited full-paper inspection in recsys-kdd-research; no experiments or code were re-executed.
- Keep review_status='draft_awaiting_meaning_review' and claims_allowed=false until human meaning review.
