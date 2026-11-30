# TRUE: Rubric Reproducibility vs. Ranking Agreement in LLM Judging (WSDM 2026)

> **Status:** `draft_awaiting_meaning_review` · **Claims allowed:** `false` · **Kind:** `research_paper` · **ID:** `research_paper:true`

## Provenance

- **Source:** `../recsys-kdd-research/papers/true-review.md`
- **SHA-256:** `d1f49f5bd0e3fe8ea03ec380840ec27ccfbd2fa7105fdbb11c60bd8895e9f54a`
- **Inspection scope:** `selected_sections_read`
- **Sections inspected:** Full-paper review card recsys-kdd-research/papers/true-review.md (15 non-empty lines).

## 5-Rung Why-Ladder

1. **What changed:** TRUE generates label-specific relevance rubrics from 10% labeled query-document samples of each evaluated dataset before running a 'zero-shot' judging prompt.
2. **Why it helps:** Explicit data-derived rubrics make automated judging criteria inspectable and reproducible across runs instead of relying on ad-hoc hand-written prompts.
3. **Why that matters (`information`):** Evaluation pipelines hit an information boundary: labeling the judging prompt 'zero-shot' while deriving its rubric from labeled examples of the evaluated dataset leaks dataset-specific label information, and rubric reproducibility is different from true ranking agreement.
4. **Simple picture:** Writing a neat grading checklist after peeking at 10% of the answer key makes grading consistent, but it is no longer a blind zero-shot test.
5. **Disproof test:** Generate TRUE's rubric strictly on Dataset A and evaluate blind on an unseen Dataset B with zero Dataset B examples; if agreement drops sharply, the rubric relied on in-dataset label information.

## MML Layer 1 — Everyday Words First

- **Declared everyday words (6):** `peek`, `rules`, `blind`, `check`, `same`, `fair`

**Question & purpose:** If an automated judge uses a zero-shot prompt built from a checklist learned on 10% of the test dataset, is it truly zero-shot?

**Plain answer:** No. Even if the final prompt has no examples inside it, building the checklist from labeled examples of the same dataset already passed dataset clues in. Consistent checklists also do not automatically mean accurate rankings.

**Answer-changing condition:** Data-built checklists are genuinely blind only when learned strictly on separate datasets with zero overlap with the test set.

## MML Layer 2 — Analogy, Boundary & Transfer

**Familiar situation:** Calling a quiz 'closed-book' when you wrote the study guide directly from 10% of the actual exam questions.

**What the analogy does not preserve:** TRUE's pipeline is transparent and reproducible, which is valuable — the boundary is simply not mislabeling dataset-derived rubrics as zero-shot.

**Transfer puzzle:** A team builds an LLM grading rubric using 10% of their production benchmark and reports 'zero-shot judge accuracy of 88%'. Why is that label misleading?

- **Strong:** Information from the evaluated dataset crossed into rubric construction (information boundary), so the overall pipeline is few-shot/supervised on that dataset, not zero-shot; reproducibility must also be separated from ranking agreement.
- **Partial:** Notes 10% of the dataset was used without distinguishing judging prompt vs. overall pipeline boundary.
- **Misconception:** Treats any prompt without inline examples as zero-shot regardless of how the prompt's rubric was constructed.

## MML Layer 3 — Precise Terms & Evidence Boundaries

### Precise Terms Anchored to Plain Meanings

- **Information Boundary in Rubric Generation** — *separating prompt form from where the rubric came from*: Distinguishing a zero-shot judging prompt from a rubric pipeline trained on 10% labeled samples of the target dataset.
- **Rubric Reproducibility vs. Ranking Agreement** — *consistent grading is not automatically right ranking*: Separating run-to-run rubric stability from true alignment with human relevance orderings.

### Supported Evidence (Pinned to Source)

- Audited full-paper review card: TRUE: rubric reproducibility and ranking agreement are different evidence (WSDM 2026).
- Pinned review source: recsys-kdd-research/papers/true-review.md.

### Boundaries & Limits

- Findings and qualifications come from the audited full-paper inspection in recsys-kdd-research; no experiments or code were re-executed.
- Keep review_status='draft_awaiting_meaning_review' and claims_allowed=false until human meaning review.
