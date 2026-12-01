# Why can high offline scores and raw automated judge grades still mislead you? — Clean Companion Writeup

> **Domain:** `recsys-kdd-dm-atlas` · **Fundamental Limit:** `sample_support` · **Status:** `draft_awaiting_meaning_review`

## 1. Plain-Language Takeaway
**Puzzle:** Why do offline leaderboards, raw automated judge percentages, and unadjusted live tests often disagree with real user outcomes?

Offline logs only see items the old system showed, and automated judges make silent false passes. Comparing users against their own before-test habits cuts live noise. Adjusting judge scores with a human check set and one shared test course gives honest numbers with real error ranges.

## 2. 5-Rung Why-Ladder
1. **What changed:** Evaluation methodology adopts CUPED variance reduction, non-parametric auction OPE (DPM-OPE), Rogan–Gladen judge calibration with honest confidence intervals (ICML 2026 Judge Reporting), dataset-boundary audits (WSDM TRUE), standardized full-coverage re-evaluation (SIGIR ReDial), and denser-reference checks (RecSys Convergent Validity).
2. **Why it helps:** Subtracting pre-experiment variance shrinks live test noise, Rogan–Gladen removes systematic judge error while accounting for finite human check size `m`, and standardized chronological splits eliminate preprocessing coverage skew.
3. **Why that matters:** Measurement hits a sample_support limit: sparse click logs leave zero support for unshown actions, finite human calibration sets leave real uncertainty in judge accuracy, and dropping 4–22% of test cases (ReDial) invalidates cross-paper comparisons.
4. **Simple picture:** If a rapid medical test has a 20% false-positive rate, reporting the raw positive count as exact disease prevalence misleads everyone until you adjust for test error and state the margin of error.
5. **What would disprove it:** Run an A/A test on variance reduction, flip candidate/length order on an automated judge, or restore the 4–22% dropped test items in a benchmark; if false positives exceed 5% or system rankings flip, the measurement design is invalid.

## 3. Analogy & Where It Breaks
- **Familiar example:** Calibrating a kitchen thermometer in boiling and freezing water before trusting its reading on a roast.
- **Where it breaks:** A thermometer's offset stays fixed across dishes, whereas an automated judge's sensitivity and specificity shift when you change tasks, prompts, or model families.

## 4. Active-Recall Transfer Check
- **Scenario:** A team uses a lenient automated judge on 10,000 answers (reporting 80% ± 0.8% raw pass rate) without adjusting for its 32% false-pass rate measured on 200 human checks.
- **Question:** *Why is '80% ± 0.8%' doubly wrong, and what corrects both errors?*
- **Strong answer:** It ignores systematic false-pass bias AND finite calibration-sample uncertainty `m=200` (sample_support limit); applying the Rogan–Gladen estimator with calibration-aware confidence intervals fixes both.
- **Common misconception:** Believes evaluating 10,000 items with an uncalibrated judge makes the 0.8% error bar valid.
