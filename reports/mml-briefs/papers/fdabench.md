# FDABench: Evaluating Analytical Agents Across Heterogeneous Data Sources (KDD 2026)

> **Status:** `draft_awaiting_meaning_review` · **Claims allowed:** `false` · **Kind:** `research_paper` · **ID:** `research_paper:fdabench`

## Provenance

- **Source:** `../recsys-kdd-research/papers/fdabench-review.md`
- **SHA-256:** `e164fadc628ab289865f532ab09f87c4d5ddae9e8dc0aa739b25c6c31a229a95`
- **Inspection scope:** `selected_sections_read`
- **Sections inspected:** Full-paper review card recsys-kdd-research/papers/fdabench-review.md (8 non-empty lines).

## 5-Rung Why-Ladder

1. **What changed:** FDABench evaluates analytical data agents across multi-source, multi-step tasks combining exact choice matching with process-level measures (SQL accuracy, external evidence integration, reasoning) validated against 3 experts on 200 tasks.
2. **Why it helps:** Checking both intermediate tool steps and final reports catches agents that write valid-looking prose over broken SQL or ignore required external data sources.
3. **Why that matters (a gap between the measure and the goal):** Agent evaluation hits an incentive_or_proxy_gap limit: grading only a single SQL string or final prose hides silent multi-step tool failures, while automated report judges still carry uncertainty beyond the 200 expert-checked tasks.
4. **Where you see it:** A company uses an AI agent to answer business questions from several data sources. The agent writes database queries, pulls outside documents, and writes a report. FDABench grades both the middle steps and the final answer. It checks whether the queries are correct and whether required outside evidence was used. An agent that writes a convincing report on top of a broken query loses points.
5. **Disproof test:** Compare an agent's final-prose score against its intermediate SQL/tool accuracy; if plausible reports mask wrong intermediate queries, outcome-only grading is broken.

## MML Layer 1 — Everyday Words First

- **Declared everyday words (6):** `steps`, `check`, `sources`, `final`, `hide`, `proof`

**Question & purpose:** Why is grading a data-analysis agent only on its final summary not enough?

**Plain answer:** A smooth final summary can hide broken queries or skipped data sources. Checking the middle steps and the final answer together shows whether the work was done right. This gives proof of the process, not just a good-looking result.

**Answer-changing condition:** Checking steps plus outcome works where expert spot-checks confirm the automated grader. Outside the tested task mix, the grader's errors remain unmeasured.

## MML Layer 2 — Real Example, Limits & Transfer

**Where you see it:** You ask a company's data assistant for sales figures by region. It returns a clean, confident summary. If its query skipped a table or misread a column, the summary is still wrong. Checking the query and data steps catches that mistake before someone acts on it.

**What this example does not show:** Some parts of the task have one exact right answer, such as a multiple-choice pick. Open-ended analysis reports have no single correct answer. They are graded by an automated judge, whose agreement with experts was checked on only 200 tasks.

**Transfer puzzle:** A company evaluates its internal BI agent solely on whether managers like the tone of its final slide summary, and misses repeated SQL join errors. What does FDABench show is missing?

- **Strong:** Outcome-only grading creates an incentive_or_proxy_gap; multi-source analytical agents require both process checks (SQL/tool accuracy, source integration) and expert-anchored judge validation.
- **Partial:** Suggests checking the SQL queries without mentioning multi-source integration or judge validation bounds.
- **Misconception:** Assumes a well-written executive summary implies correct underlying data queries.

## MML Layer 3 — Precise Terms & Evidence Boundaries

### Precise Terms Anchored to Plain Meanings

- **Process + Outcome Agent Evaluation** — *grading both tool steps and final report*: FDABench's combined assessment of SQL accuracy, external evidence integration, reasoning, and final answers.
- **Expert-Anchored Judge Validation** — *checking the automated grader against 3 experts on 200 tasks*: Empirical check bounding judge reliability without claiming universal accuracy across unseen task regimes.

### Supported Evidence (Pinned to Source)

- Audited full-paper review card: FDABench: evaluating analytical agents across heterogeneous sources (KDD 2026).
- Pinned review source: recsys-kdd-research/papers/fdabench-review.md.

### Boundaries & Limits

- Findings and qualifications come from the audited full-paper inspection in recsys-kdd-research; no experiments or code were re-executed.
- Keep review_status='draft_awaiting_meaning_review' and claims_allowed=false until human meaning review.
