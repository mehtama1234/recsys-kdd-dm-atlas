# MultiTab: Conditional Evidence for Tabular Model Selection (KDD 2026)

> **Status:** `draft_awaiting_meaning_review` · **Claims allowed:** `false` · **Kind:** `research_paper` · **ID:** `research_paper:multitab`

## Provenance

- **Source:** `../recsys-kdd-research/papers/multitab-review.md`
- **SHA-256:** `f30f7c4a34076f4cc386234b7330d1ad35da636619dfbe2f858c9e883c3bc4a4`
- **Inspection scope:** `selected_sections_read`
- **Sections inspected:** Full-paper review card recsys-kdd-research/papers/multitab-review.md (9 non-empty lines).

## 5-Rung Why-Ladder

1. **What changed.** MultiTab benchmarked 13 tabular models across 196 datasets grouped by seven dataset-characteristic axes, distinguishing feature-interaction models from sample-similarity models after cleaning missing columns.
2. **Why it helps.** Stratifying results by dataset traits shows *when* tree/interaction models beat similarity/neural models instead of declaring one universal winner across all tables.
3. **Why that matters (too few examples).** Tabular benchmarking hits a sample_support limit: aggregate averages across arbitrary datasets mask sharp regime differences, and normalized min-max scores shift whenever the comparator list or missing-data preprocessing changes.
4. **Where you see it.** A data team must pick a model that predicts an outcome from a table of records. MultiTab compared 13 models on many tables, grouped by seven table traits. Models that combine features did best on some groups. Models that compare similar rows did best on others. Removing some models from the comparison changes every other model's relative score.
5. **Disproof test.** Add or remove one strong comparator or retain heavily missing raw columns without quantile preprocessing; if normalized relative rankings shift, model selection is strictly conditional on preprocessing and comparator set.

## MML Layer 1 — Everyday Words First

- **Declared everyday words (6).** `table`, `traits`, `winner`, `group`, `clean`, `shift`

**Question & purpose.** Is there one best model for every table of data, or does the winner depend on the table?

**Plain answer.** No single model is the winner on every table. Grouping results by table traits shows which kind of model fits which kind of data. Cleaning steps and the set of compared models can shift the ranks.

**Answer-changing condition.** These lessons carry over only when your table matches the cleaned test tables. If your table has many missing values that the tests removed, test on your raw data directly.

## MML Layer 2 — Real Example, Limits & Transfer

**Where you see it.** A bank, a shop, or a hospital stores records in tables of rows and columns. Each team picks a model to predict something from those tables. The best choice depends on the kind of table, not on one overall ranking.

**What this example does not show.** MultiTab's scores are scaled between the best and worst model in each test. So each score depends on the exact set of 13 models compared. Scores also depend on first removing columns with many missing values.

**Transfer puzzle.** A team picks the #1 average model from a cleaned tabular benchmark and deploys it straight onto messy enterprise tables with 40% missing values, where it loses to simple trees. Why?

- **Strong.** Tabular wins are conditional on dataset traits, preprocessing (dropping missing columns), and comparator set (sample_support / regime dependence), not universal across messy raw tables.
- **Partial.** Notes the benchmark dropped missing columns without noting comparator-set sensitivity.
- **Misconception.** Assumes the highest average-ranked model on a 196-dataset benchmark is automatically best on any new table.

## MML Layer 3 — Precise Terms & Evidence Boundaries

### Precise Terms Anchored to Plain Meanings

- **Conditional Model Selection** — *matching model family to table traits*. Evaluating tabular models across seven dataset-characteristic axes rather than a single global average.
- **Comparator-Dependent Normalization** — *relative scores shifting when the rival list changes*. Min-max error normalization within each dataset that depends on which baseline models were included.

### Supported Evidence (Pinned to Source)

- Audited full-paper review card: MultiTab: conditional evidence for tabular model selection (KDD 2026).
- Pinned review source: recsys-kdd-research/papers/multitab-review.md.

### Boundaries & Limits

- Findings and qualifications come from the audited full-paper inspection in recsys-kdd-research; no experiments or code were re-executed.
- Keep review_status='draft_awaiting_meaning_review' and claims_allowed=false until human meaning review.
