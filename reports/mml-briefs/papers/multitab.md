# MultiTab: Conditional Evidence for Tabular Model Selection (KDD 2026)

> **Status:** `draft_awaiting_meaning_review` · **Claims allowed:** `false` · **Kind:** `research_paper` · **ID:** `research_paper:multitab`

## Provenance

- **Source:** `../recsys-kdd-research/papers/multitab-review.md`
- **SHA-256:** `f30f7c4a34076f4cc386234b7330d1ad35da636619dfbe2f858c9e883c3bc4a4`
- **Inspection scope:** `selected_sections_read`
- **Sections inspected:** Full-paper review card recsys-kdd-research/papers/multitab-review.md (9 non-empty lines).

## 5-Rung Why-Ladder

1. **What changed:** MultiTab benchmarked 13 tabular models across 196 datasets grouped by seven dataset-characteristic axes, distinguishing feature-interaction models from sample-similarity models after cleaning missing columns.
2. **Why it helps:** Stratifying results by dataset traits shows *when* tree/interaction models beat similarity/neural models instead of declaring one universal winner across all tables.
3. **Why that matters (`sample_support`):** Tabular benchmarking hits a sample_support limit: aggregate averages across arbitrary datasets mask sharp regime differences, and normalized min-max scores shift whenever the comparator list or missing-data preprocessing changes.
4. **Simple picture:** Testing 13 vehicles across mud, highways, snow, and city alleys shows why no single vehicle wins everywhere — and why dropping trucks from the test changes every car's relative rank.
5. **Disproof test:** Add or remove one strong comparator or retain heavily missing raw columns without quantile preprocessing; if normalized relative rankings shift, model selection is strictly conditional on preprocessing and comparator set.

## MML Layer 1 — Everyday Words First

- **Declared everyday words (6):** `table`, `traits`, `winner`, `group`, `clean`, `shift`

**Question & purpose:** Is there one best model for every spreadsheet problem, or does the winner depend on the shape of the table?

**Plain answer:** No single model wins on every table. Grouping results by table traits shows which model fits which kind of data, while reminding you that cleaning steps and which rivals are included can shift the ranks.

**Answer-changing condition:** Test-suite lessons carry over only when your real table matches the cleaned test setup. If your table has heavy missing entries that the test suite dropped, test on your raw data directly.

## MML Layer 2 — Analogy, Boundary & Transfer

**Familiar situation:** Picking running shoes vs. hiking boots depending on whether you are on a track or a rocky trail.

**What the analogy does not preserve:** Terrain is visible before you start, whereas MultiTab's normalized scores depend mathematically on the exact set of 13 models compared and on removing heavily missing columns first.

**Transfer puzzle:** A team picks the #1 average model from a cleaned tabular benchmark and deploys it straight onto messy enterprise tables with 40% missing values, where it loses to simple trees. Why?

- **Strong:** Tabular wins are conditional on dataset traits, preprocessing (dropping missing columns), and comparator set (sample_support / regime dependence), not universal across messy raw tables.
- **Partial:** Notes the benchmark dropped missing columns without noting comparator-set sensitivity.
- **Misconception:** Assumes the highest average-ranked model on a 196-dataset benchmark is automatically best on any new table.

## MML Layer 3 — Precise Terms & Evidence Boundaries

### Precise Terms Anchored to Plain Meanings

- **Conditional Model Selection** — *matching model family to table traits*: Evaluating tabular models across seven dataset-characteristic axes rather than a single global average.
- **Comparator-Dependent Normalization** — *relative scores shifting when the rival list changes*: Min-max error normalization within each dataset that depends on which baseline models were included.

### Supported Evidence (Pinned to Source)

- Audited full-paper review card: MultiTab: conditional evidence for tabular model selection (KDD 2026).
- Pinned review source: recsys-kdd-research/papers/multitab-review.md.

### Boundaries & Limits

- Findings and qualifications come from the audited full-paper inspection in recsys-kdd-research; no experiments or code were re-executed.
- Keep review_status='draft_awaiting_meaning_review' and claims_allowed=false until human meaning review.
