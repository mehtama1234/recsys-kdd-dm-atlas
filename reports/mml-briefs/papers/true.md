# TRUE: Rubric Reproducibility vs. Ranking Agreement in LLM Judging (WSDM 2026)

> **Status:** `draft_awaiting_meaning_review` · **Claims allowed:** `false` · **Kind:** `research_paper` · **ID:** `research_paper:true`

## Provenance

- **Source:** `../recsys-kdd-research/papers/true-review.md`
- **SHA-256:** `d1f49f5bd0e3fe8ea03ec380840ec27ccfbd2fa7105fdbb11c60bd8895e9f54a`
- **Inspection scope:** `selected_sections_read`
- **Sections inspected:** Full-paper review card recsys-kdd-research/papers/true-review.md (15 non-empty lines).

## 5-Rung Why-Ladder

1. **What changed.** TRUE generates label-specific relevance rubrics from 10% labeled query-document samples of each evaluated dataset before running a 'zero-shot' judging prompt.
2. **Why it helps.** Explicit data-derived rubrics make automated judging criteria inspectable and reproducible across runs instead of relying on ad-hoc hand-written prompts.
3. **Why that matters (missing information).** Evaluation pipelines hit an information boundary: labeling the judging prompt 'zero-shot' while deriving its rubric from labeled examples of the evaluated dataset leaks dataset-specific label information, and rubric reproducibility is different from true ranking agreement.
4. **Where you see it.** A search team uses a language model to judge whether documents answer search queries. TRUE first writes a grading checklist from 10% of the human-labeled query-document pairs in the test data. The judge then grades with that checklist and no examples in its prompt. Grading becomes consistent across runs. But the judge is not blind to the test data, so it is not truly zero-shot.
5. **Disproof test.** Generate TRUE's rubric strictly on Dataset A and evaluate blind on an unseen Dataset B with zero Dataset B examples; if agreement drops sharply, the rubric relied on in-dataset label information.

## MML Layer 1 — Everyday Words First

- **Declared everyday words (6).** `peek`, `rules`, `blind`, `check`, `same`, `fair`

**Question & purpose.** If an automated judge uses a checklist learned from 10% of the test data, is it truly blind?

**Plain answer.** No. The final prompt holds no examples, but the checklist came from labeled examples of the same test data. That peek already passed in clues. Consistent rules also do not prove accurate rankings.

**Answer-changing condition.** Data-built checklists are truly blind only when learned on separate collections with no overlap with the test items. Only then is the comparison fair.

## MML Layer 2 — Real Example, Limits & Transfer

**Where you see it.** A company reports that its AI judge rated search results without seeing labeled examples. You then learn its grading checklist was written from 10% of the same labeled test data. Its results do not show how it does on truly unseen data.

**What this example does not show.** Writing grading rules from data is open and repeatable, which is useful. The problem is only the label. A checklist built from the test data should not be called zero-shot, meaning built without labeled examples from that data.

**Transfer puzzle.** A team builds an LLM grading rubric using 10% of their production benchmark and reports 'zero-shot judge accuracy of 88%'. Why is that label misleading?

- **Strong.** Information from the evaluated dataset crossed into rubric construction (information boundary), so the overall pipeline is few-shot/supervised on that dataset, not zero-shot; reproducibility must also be separated from ranking agreement.
- **Partial.** Notes 10% of the dataset was used without distinguishing judging prompt vs. overall pipeline boundary.
- **Misconception.** Treats any prompt without inline examples as zero-shot regardless of how the prompt's rubric was constructed.

## MML Layer 3 — Precise Terms & Evidence Boundaries

### Precise Terms Anchored to Plain Meanings

- **Information Boundary in Rubric Generation** — *separating prompt form from where the rubric came from*. Distinguishing a zero-shot judging prompt from a rubric pipeline trained on 10% labeled samples of the target dataset.
- **Rubric Reproducibility vs. Ranking Agreement** — *consistent grading is not automatically right ranking*. Separating run-to-run rubric stability from true alignment with human relevance orderings.

### Supported Evidence (Pinned to Source)

- Audited full-paper review card: TRUE: rubric reproducibility and ranking agreement are different evidence (WSDM 2026).
- Pinned review source: recsys-kdd-research/papers/true-review.md.

### Boundaries & Limits

- Findings and qualifications come from the audited full-paper inspection in recsys-kdd-research; no experiments or code were re-executed.
- Keep review_status='draft_awaiting_meaning_review' and claims_allowed=false until human meaning review.
