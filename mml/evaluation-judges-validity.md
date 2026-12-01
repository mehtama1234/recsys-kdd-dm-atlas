# Why can high offline scores and raw automated judge grades still mislead you?

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** check, noise, honest, fair, true, range

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** Why do offline leaderboards, raw automated judge percentages, and unadjusted live tests often disagree with real user outcomes?

Offline logs only see items the old system showed, and automated judges make silent false passes. Comparing users against their own before-test habits cuts live noise. Adjusting judge scores with a human check set and one shared test course gives honest numbers with real error ranges.

## 5-Rung Why-Ladder (Fundamental Limit: `sample_support`)
1. **What changed:** Evaluation methodology adopts CUPED variance reduction, non-parametric auction OPE (DPM-OPE), Rogan–Gladen judge calibration with honest confidence intervals (ICML 2026 Judge Reporting), dataset-boundary audits (WSDM TRUE), standardized full-coverage re-evaluation (SIGIR ReDial), and denser-reference checks (RecSys Convergent Validity).
2. **Why it helps:** Subtracting pre-experiment variance shrinks live test noise, Rogan–Gladen removes systematic judge error while accounting for finite human check size `m`, and standardized chronological splits eliminate preprocessing coverage skew.
3. **Why that matters:** Measurement hits a sample_support limit: sparse click logs leave zero support for unshown actions, finite human calibration sets leave real uncertainty in judge accuracy, and dropping 4–22% of test cases (ReDial) invalidates cross-paper comparisons.
4. **Simple picture:** If a rapid medical test has a 20% false-positive rate, reporting the raw positive count as exact disease prevalence misleads everyone until you adjust for test error and state the margin of error.
5. **What would disprove it:** Run an A/A test on variance reduction, flip candidate/length order on an automated judge, or restore the 4–22% dropped test items in a benchmark; if false positives exceed 5% or system rankings flip, the measurement design is invalid.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** Calibrating a kitchen thermometer in boiling and freezing water before trusting its reading on a roast.
- **Where the analogy breaks:** A thermometer's offset stays fixed across dishes, whereas an automated judge's sensitivity and specificity shift when you change tasks, prompts, or model families.
- **Boundary / counterexample:** Rogan–Gladen intervals explode if the judge is near-random (`q0 + q1` near 1) or if the calibration set comes from a different distribution; even clean denser offline references (Convergent Validity) remain noisy gauges compared to live human outcomes.
- **Transfer puzzle:** A team uses a lenient automated judge on 10,000 answers (reporting 80% ± 0.8% raw pass rate) without adjusting for its 32% false-pass rate measured on 200 human checks. *Why is '80% ± 0.8%' doubly wrong, and what corrects both errors?*
  - *Strong answer:* It ignores systematic false-pass bias AND finite calibration-sample uncertainty `m=200` (sample_support limit); applying the Rogan–Gladen estimator with calibration-aware confidence intervals fixes both.
  - *Common misconception:* Believes evaluating 10,000 items with an uncalibrated judge makes the 0.8% error bar valid.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **Rogan–Gladen Judge Estimator** (adjusting raw judge scores for false passes and false fails), **CUPED Variance Reduction** (subtracting each user's before-test baseline to cut noise), **Convergent Validity & Standardized Re-Evaluation** (checking agreement against denser truth on one exact test course)
- **Source:** `research/deep-surveys/evaluation-judges-validity.md` (SHA-256: `443f1fe822339eb2…`)
- **What proof does not establish:** TRUE's rubric pipeline learns from 10% labeled examples of evaluated datasets, so its overall pipeline is not strictly zero-shot; DPM-OPE's 99th-percentile weight clipping trades variance for tail bias.
