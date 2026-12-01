# recsys-kdd-dm-atlas — Why can high offline scores and raw automated judge grades still mislead you?

# Deep First-Principles Survey: Why can high offline scores and raw automated judge grades still mislead you?

> **Wave:** 2 · **Topic Slug:** `evaluation-judges-validity` · **Domain:** `recsys-kdd-dm-atlas` · **Fundamental Limit:** `sample_support` · **Verified Corpus Records:** 459
> **Pinned Local Sources:** `reports/pillars/evaluation-experimentation-offline-online.md`, `data/dossiers.json`, `data/trends.json`, `data/industrial_production_registry.json`, `data/exports/lab-verification-results.json`, `packets/**/*.json`

## 1. Executive Framing & 2022–2026 Landscape

**Everyday puzzle:** Why do offline leaderboards, raw automated judge percentages, and unadjusted live tests often disagree with real user outcomes?

Offline logs only see items the old system showed, and automated judges make silent false passes. Comparing users against their own before-test habits cuts live noise. Adjusting judge scores with a human check set and one shared test course gives honest numbers with real error ranges.

| Subtheme | Records | 2022–23 Share | 2025–26 Share | Velocity | Industry % | Maturity | Lead |
| --- | ---: | ---: | ---: | ---: | ---: | --- | --- |
| Online A/B Testing & Variance Reduction | 12 | 0.0% | 0.18% | 4.6x | 50.0% | Scaling / Productionizing | Industry-Led |
| Off-Policy Evaluation (OPE) & Debiasing | 104 | 2.48% | 1.25% | 0.51x | 12.5% | Plateauing | Co-Evolving |
| LLM-as-a-Judge & Automated Evaluation | 16 | 0.0% | 0.23% | 5.6x | 12.5% | Mature | Co-Evolving |
| User Simulators & Synthetic Environments | 20 | 0.29% | 0.27% | 0.94x | 10.0% | Mature | Academia-Led |
| Benchmark Validity & Metric Alignment | 307 | 3.36% | 3.93% | 1.17x | 12.7% | Mature | Co-Evolving |

## 2. Subtheme-by-Subtheme Deep Dive (Academia vs. Industrial Labs vs. Production)

### Online A/B Testing & Variance Reduction (`online-ab-testing-variance-reduction`)

- **Definition:** Controlled online experiments, interference/network A/B tests, CUPED, and switchback designs.
- **Counts & Trajectory:** **12** records (6 academia, 2 industry track, 3 industrial lab, 1 engineering blog) · Share: **0.0% → 0.18%** (4.6x) · **Scaling / Productionizing** · **Industry-Led**
- **Fundamental Limit (`sample_support`):** Online experiments hit a sample_support limit: real user metrics have huge natural variance (heavy users vs. casual users), drowning out true 0.5% product improvements unless noise is reduced.
- **Plain-Language Mechanism:** People vary wildly in how much they use an app, so raw averages are noisy. Comparing each person against their own before-test baseline strips out that noise so real small gains stand out cleanly. *Using before-test habits helps when people behave fairly consistently from week to week. For brand-new visitors with no prior history, there is no baseline to subtract.*
- **What Changed:** Experimentation platforms apply pre-experiment covariate adjustment (CUPED), cluster/graph randomization, and surrogate metrics instead of relying on raw unadjusted difference-in-means over user splits.
- **Simple Picture:** Comparing two running shoes by measuring each runner's improvement over their own previous time reveals a real 2-second edge that disappears if you just average fast pros and slow beginners together.
- **Disproof Test:** Run an A/A test (identical treatment and control) with the variance-reduction pipeline enabled; if false-positive rates exceed 5% at alpha=0.05 or pre-experiment covariates leak post-treatment state, the estimator is invalid.
- **Industrial Lab & Deployed Production Evidence:**
  - **Precision at Scale: An End-to-End Graph-based Framework for Mitigating Network Interference in TikTok A/B Tests** (SIGIR 2026 [ByteDance], `deep_essay`)
    - *Reported outcome:* Corrected treatment effect measurement: the true effect is plus 2.08 percent, not the biased plus 1.44 percent. This leads to better decision-making; features that seemed to help actually help at the level claimed, and features that seemed neutral might actually hurt when you acc
    - *Stated limits:* The Learned Interference Graph depends on having rich interaction data; if interaction data is sparse (e.g., new users with few connections), the learned graph will have high uncertainty. Community partitioning is not perfect; some interference still leaks acr
  - **Towards Reliable Social A/B Testing: Spillover-Contained Clustering with Robust Post-Experiment Analysis** (RecSys 2026 [Kuaishou], `abstract`)
  - **When Can You Ship on Offline Evals Alone?** (EngineeringBlog 2026 [Spotify], `abstract`)
    - *Stated limits:* Engineering blog post; metrics and architectures are company-reported without independent replication.
- **Academic Frontier Exemplars:**
  - **Variance Reduction for Heavy-Tailed Monetization Metrics in Ranking Experiments via Post-Stratification** (SIGIR 2026, `deep_essay`)
    - *Approach & qualification:* Split sellers into groups before measuring results, then use past data to reduce noise, so you can reach firm conclusions with far fewer test users.
  - **How Trendyol Enables Trustworthy A/B Testing at E-Commerce Scale Through Integrated Statistical Methodologies** (SIGIR 2026, `deep_essay`)
    - *Approach & qualification:* Divide users into similar groups first, watch if the test has enough power to see real effects, and separate concurrent tests to avoid interference.
  - **Efficient Multi-Cohort Inference for Long-Term Effects and Lifetime Value in A/B Testing with User Learning** (SIGIR 2026, `title`)

### Off-Policy Evaluation (OPE) & Debiasing (`off-policy-evaluation-debiasing`)

- **Definition:** IPS, doubly robust estimators, and unbiased offline evaluation from logged interaction data.
- **Counts & Trajectory:** **104** records (91 academia, 4 industry track, 6 industrial lab, 3 engineering blog) · Share: **2.48% → 1.25%** (0.51x) · **Plateauing** · **Co-Evolving**
- **Fundamental Limit (`sample_support`):** Logged interaction data hits a sample_support limit: you only observe clicks on items the old policy actually chose to display, leaving near-zero support for actions the old policy rarely took.
- **Plain-Language Mechanism:** Last month's logs only show what happened to items the old system chose to display. Giving extra weight to rarely shown items corrects that tilt so the new system is judged more fairly. *Reweighting only works when the old system showed the new system's choices at least occasionally. If an item was almost never shown before, no math can invent what users would have done.*
- **What Changed:** Offline evaluators reweight logged interactions by inverse logging propensities (IPS / doubly robust estimators) instead of treating historical click logs as if every item had an equal chance of being shown.
- **Simple Picture:** If a store only ever put apples at eye level and hid pears in the basement, raw sales counts make apples look 50x more popular unless you adjust for how rarely anyone saw a pear.
- **Disproof Test:** Check effective sample size and propensity overlap when evaluating a radically new policy; if logging propensities are near zero for the new policy's top picks, IPS weights explode and doubly robust estimates collapse back to the biased reward model.
- **Industrial Lab & Deployed Production Evidence:**
  - **Debiased Recommendation Beyond the Positive Propensity Assumption** (SIGIR 2026 [Microsoft], `deep_essay`)
    - *Reported outcome:* The payoff is unbiased conversion rate prediction even when recommendation policies exclude certain user-item pairs. For recommendation systems, this means the model learns true user preferences, not just which items were recommended and clicked. In domains with hard filtering ru
    - *Stated limits:* The method assumes that the propensity model can accurately distinguish between low-propensity and zero-propensity samples, which may be difficult if propensity estimates are noisy. It assumes that the pseudo-label interval for extrapolation samples is well-de
  - **AHA: Scalable Alternative History Analysis for Operational Timeseries Applications** (KDD 2026, `deep_essay`)
    - *Reported outcome:* Operators can experiment with alert thresholds, new anomaly detectors, and configuration changes at negligible computational cost, enabling rapid debugging and what-if analysis on production data. Data analysts can answer questions like does the new routing algorithm actually red
    - *Stated limits:* The approach assumes that statistics are decomposable—not all measures are (e.g., certain percentile operations or median computations require more care). The sparsity benefit depends on the data having low-entropy metadata combinations; if almost every combin
  - **OpenDigger: A Practical Framework for Assessing Community Health and Sustainability in Open Source Collaboration Platforms** (WWW 2026 [Alibaba], `deep_essay`)
    - *Reported outcome:* The payoff is a practical measurement framework for open source ecosystems. Instead of relying only on issue response time, pull request response time, or new stars, users can collect customized fine-grained data and compute a broader set of community measures. The abstract speci
    - *Stated limits:* Several limits follow from the abstract. The input text is truncated after mentioning empirical analysis, so it does not show the full evaluation, datasets, metric definitions, or evidence that the measures predict long-term sustainability. The approach assume
- **Academic Frontier Exemplars:**
  - **Breaking Determinism: Stochastic Modeling for Reliable Off-Policy Evaluation in Ad Auctions** (WSDM 2026, `full_paper_review`)
    - *Approach & qualification:* Full review in papers/auction-ope-review.md. Hazard APS is not automatically an action propensity; context omitted. Parametric CDF versus discrete hazard confounds model-family comparison. Online92.9% is daily agreement in one two-week model comparison; simula
  - **Concordia: Enabling Low-Conflict Distributed Transaction Scheduling in Sharding Blockchain via Cooperative Perception** (WWW 2026, `deep_essay`)
    - *Approach & qualification:* Each shard predicts which other shards it will interact with soon and shares simple hints, so all shards can schedule their work together.
  - **Hyena Operator for Fast Sequential Recommendation** (WWW 2026, `deep_essay`)
    - *Approach & qualification:* Use a faster mathematical method (polynomial-based) that processes the full history once without comparing all pairs, while adding gates to catch sudden interest spikes.

### LLM-as-a-Judge & Automated Evaluation (`llm-as-a-judge-automated-eval`)

- **Definition:** Using LLMs/VLMs as relevance assessors, judge calibration, and bias/reliability audits.
- **Counts & Trajectory:** **16** records (14 academia, 0 industry track, 1 industrial lab, 1 engineering blog) · Share: **0.0% → 0.23%** (5.6x) · **Mature** · **Co-Evolving**
- **Fundamental Limit (`incentive_or_proxy_gap`):** Automated judging hits an incentive_or_proxy_gap limit: an LLM judge's preferences (favoring verbosity, familiar phrasing, or its own model family) are a proxy that can systematically diverge from real human utility.
- **Plain-Language Mechanism:** Automated judges grade thousands of outputs fast where human review is too slow. They are only safe when anchored to human checks that catch habits like favoring longer text or familiar style. *Automated judging works well for quick screening when human spot-checks keep it honest. When teams optimize straight against the judge's score with no human check, models learn to flatter the judge instead of helping people.*
- **What Changed:** Evaluation pipelines use calibrated LLMs or VLMs with structured rubrics and human-anchor audits to score relevance and quality at scale instead of relying only on tiny human-labeled sets or raw string overlap.
- **Simple Picture:** Hiring a fast grading assistant lets a teacher score 500 essays overnight, but if the assistant quietly gives extra points to long essays with fancy words, students learn to pad instead of write clearly.
- **Disproof Test:** Audit the LLM judge on held-out human-labeled pairs testing length swaps, position flips, and self-family preference; if judge agreement drops sharply on adversarial or out-of-family answers, uncalibrated judge scores cannot stand in for human evaluation.
- **Industrial Lab & Deployed Production Evidence:**
  - **Auto-Judge: A Cross-Task Benchmark for Comparing LLM Judges for Citation-Grounded RAG Systems** (SIGIR 2026 [Meta], `deep_essay`)
    - *Reported outcome:* Researchers can now measure whether an LLM judge is actually reliable or just appears reliable on a particular test. The resource supports designing better judges by revealing which vulnerabilities matter most in practice and which matter rarely. It also standardizes evaluation i
    - *Stated limits:* The ground truth depends on human raters who may themselves have biases, disagreements, or inconsistent judgment criteria. Correlation on one dataset does not guarantee performance on others; judges trained or calibrated on this benchmark may generalize poorly
  - **When LLM judges agree, should we believe them?** (EngineeringBlog 2026 [Amazon], `abstract`)
    - *Stated limits:* Engineering blog post; metrics and architectures are company-reported without independent replication.
- **Academic Frontier Exemplars:**
  - **Formalized Information Needs Improve Large-Language-Model Relevance Judgments** (SIGIR 2026, `deep_essay`)
    - *Approach & qualification:* Give AI systems a full written description of what the person is looking for, not just keywords, which makes their judgments match human experts much better.
  - **How Variability Influences Podcast Search: Queries, Transcriptions, and Judges** (SIGIR 2026, `deep_essay`)
    - *Approach & qualification:* Test 1.8M search-and-podcast pairs using AI judges and five different AI search engines to see which variations actually break podcast search.
  - **LLM-as-a-Judge for Evaluating System Responses in Conversational Music Recommendation** (RecSys 2026, `abstract`)
    - *Approach & qualification:* Uses 20 music sessions and 400 ratings from 20 expert annotators, separating personalization and explanation quality. LLM judges outperform reference-based baselines in the reported correlation analysis. This is a scoped proxy validation, not absolute agreemen

### User Simulators & Synthetic Environments (`user-simulators-synthetic-eval`)

- **Definition:** Simulated users and interactive environments for testing search, recsys, and agents.
- **Counts & Trajectory:** **20** records (18 academia, 0 industry track, 2 industrial lab, 0 engineering blog) · Share: **0.29% → 0.27%** (0.94x) · **Mature** · **Academia-Led**
- **Fundamental Limit (`information`):** Offline multi-turn testing hits an information limit: static click logs cannot tell you how a real human would reply to a brand-new turn 2, yet simulated users only reflect the simplified behavioral assumptions built into them.
- **Plain-Language Mechanism:** Simulated users let you practice multi-turn ideas safely without bothering real people. They only predict real impact if their reactions actually match how real people get bored, leave, or change their minds. *Simulators are great for catching obvious bugs early. They fail as final proof whenever real people behave more impatiently or unpredictably than the simulated script.*
- **What Changed:** Researchers build LLM-powered or decision-theoretic user simulators to test multi-turn search, recommendation, and agent loops offline before risking live traffic.
- **Simple Picture:** Pilots practice risky landings in a flight simulator first so they do not crash real planes, but a simulator only teaches real aerodynamics if its wind and physics match reality.
- **Disproof Test:** Rank five candidate policies inside the user simulator and then in a real user study or online A/B test; if the simulator's ranking fails to correlate with real human outcomes (low convergent validity), simulator wins do not predict real impact.
- **Industrial Lab & Deployed Production Evidence:**
  - **Beyond Action Imitation: Learning a Decision-Aware User Simulator for Online Advertising** (arXiv 2026 [Tencent], `abstract`)
  - **Variety Is the Spice of Life: Detecting Misinformation with Dynamic Environmental Representations** (CIKM 2025 [Microsoft], `title`)
- **Academic Frontier Exemplars:**
  - **Verifiable User Simulation for Search and Recommendation Systems** (SIGIR 2026, `deep_essay`)
    - *Approach & qualification:* Break the simulation into seven clear parts you can inspect: profile, rules, behavior, trace, checks, feedback, and improvements.
  - **IIRSim Studio: A Dashboard for User Simulation** (SIGIR 2026, `deep_essay`)
    - *Approach & qualification:* Built a web interface where you design and run user simulations visually, without writing code, storing experiments as reusable templates.
  - **Sim.API: A Middleware to Simplify the Use of User Simulators for Shared Tasks in Conversational Search** (SIGIR 2026, `deep_essay`)
    - *Approach & qualification:* Release a middleware tool that exposes the user simulator through simple web endpoints so researchers can easily test their chatbots without managing complicated back-and-forth plumbing.

### Benchmark Validity & Metric Alignment (`benchmark-validity-metric-alignment`)

- **Definition:** Evaluation methodology, reproducibility, leakage audits, and offline-to-online metric gaps.
- **Counts & Trajectory:** **307** records (268 academia, 11 industry track, 22 industrial lab, 6 engineering blog) · Share: **3.36% → 3.93%** (1.17x) · **Mature** · **Co-Evolving**
- **Fundamental Limit (`incentive_or_proxy_gap`):** Offline leaderboards hit an incentive_or_proxy_gap limit: convenient academic shortcuts (like ranking 1 true item among 99 random negatives or random time splits) reward models that game the benchmark instead of improving real serving.
- **Plain-Language Mechanism:** Many shortcuts in offline tests — like peeking at future clicks or picking from a tiny fake pool — make scores look high for the wrong reasons. Strict time splits and full-catalog tests align offline scores with real use. *Clean offline tests are trustworthy when they mirror how the system actually serves users. Even a clean offline score still cannot prove real human satisfaction until tested live.*
- **What Changed:** Evaluation audits enforce chronological splits, full-catalog candidate scoring, leakage checks, and offline-to-online correlation studies instead of tiny sampled leave-one-out leaderboards.
- **Simple Picture:** Giving a student an answer key where the right choice is always the only full sentence produces 99% test scores that tell you nothing about whether they learned the subject.
- **Disproof Test:** Re-evaluate top leaderboard methods under strict global time splits, full-catalog ranking, and hyperparameter-tuned simple baselines (e.g., ItemKNN/BM25); if complex models lose their lead once leakage and sampling shortcuts are removed, the original benchmark was invalid.
- **Industrial Lab & Deployed Production Evidence:**
  - **Delayed Feedback Modeling for Post-Click Gross Merchandise Volume Prediction: Benchmark, Insights and Approaches** (WWW 2026 [Alibaba], `deep_essay`)
    - *Reported outcome:* The payoff is a more faithful target for online advertisement ranking. TRACE gives researchers a benchmark where delayed GMV can be studied with complete transaction sequences rather than improvised labels. READER gives the ranking model a way to distinguish clicks that may lead 
    - *Stated limits:* The abstract supports the mechanism but does not prove every deployment condition. READER depends on the repurchase router being good enough; if repurchase predictions are noisy, examples may be sent to the wrong branch. Dynamic calibration also assumes the mo
  - **scikit-rec: A Unified, Extensible Recommendation Library with scikit-rec-agent, a Conversational Interface** (RecSys 2026 [Amazon], `abstract`)
  - **KuaiRecV2: Benchmarking Large-Scale Continual Learning for Diversified and Multi-task Recommendation** (arXiv 2026 [Kuaishou], `abstract`)
- **Academic Frontier Exemplars:**
  - **On the Convergent Validity of Offline Evaluation Designs for Recommender Systems** (RecSys 2026, `full_paper_review`)
    - *Approach & qualification:* Full-paper card: papers/convergent-validity-review.md. Sparse/dense model rankings agree weakly in MovieLens and negatively in KuaiRec under tested procedures. Reference targets, training sets and populations differ; denser feedback is not universal ground tru
  - **A Standardized Re-evaluation of Conversational Recommender Systems on the ReDial Dataset** (SIGIR 2026, `full_paper_review`)
    - *Approach & qualification:* Standardizes seven ReDial systems, preserving unavailable targets and separating repeated from novel targets. ReFICR loses its Recall@1 lead after deduplication but retains higher-cutoff recall and RDL advantages. Backbone substitution covers only four GPT2-co
  - **How to Correctly Report LLM-as-a-Judge Evaluations** (ICML 2026, `full_paper_review`)
    - *Approach & qualification:* Full review in papers/judge-reporting-review.md. Rogan–Gladen inverse correction and calibration-aware intervals; finite-sample plug-in bias and near-singular conditioning remain. Shift robustness requires invariant conditional judge errors. GPT4.1 correction 

## 4. Audited Full-Paper Reviews & Methodological Qualifications

### On the Convergent Validity of Offline Evaluation Designs for Recommender Systems (RecSys 2026)
- **Source:** `../recsys-kdd-research/papers/convergent-validity-review.md` (SHA-256 `ea83e1834b97`) · **Limit:** `sample_support`
- **Plain Takeaway:** Even a cleaner offline test only sees a tiny slice of what users actually like. Checking whether different test setups agree with denser feedback shows that every offline score is still a noisy gauge, not final truth. *Comparing against denser feedback improves confidence in offline checks, yet even denser offline logs still cannot prove live human satisfaction.*
- **What Changed:** Parajuli, Barenji, and Ekstrand evaluated 45 LensKit recommender variants against denser feedback references rather than assuming sparse full-candidate offline splits are automatically valid ground truth.
- **Disproof / Qualification Test:** Compare rankings of the 45 LensKit variants across implicit-feedback thresholds and denser reference sets; if rank correlation shifts materially across thresholds, no single sparse offline setup is a gold-standard oracle.

### TRUE: Rubric Reproducibility vs. Ranking Agreement in LLM Judging (WSDM 2026)
- **Source:** `../recsys-kdd-research/papers/true-review.md` (SHA-256 `d1f49f5bd0e3`) · **Limit:** `information`
- **Plain Takeaway:** No. Even if the final prompt has no examples inside it, building the checklist from labeled examples of the same test collection already passed clues in. Consistent checklists also do not automatically mean accurate rankings. *Data-built checklists are genuinely blind only when learned strictly on separate collections with zero overlap with the test set.*
- **What Changed:** TRUE generates label-specific relevance rubrics from 10% labeled query-document samples of each evaluated dataset before running a 'zero-shot' judging prompt.
- **Disproof / Qualification Test:** Generate TRUE's rubric strictly on Dataset A and evaluate blind on an unseen Dataset B with zero Dataset B examples; if agreement drops sharply, the rubric relied on in-dataset label information.

### How to Correctly Report LLM-as-a-Judge Evaluations (ICML 2026)
- **Source:** `../recsys-kdd-research/papers/judge-reporting-review.md` (SHA-256 `e88c76404c78`) · **Limit:** `sample_support`
- **Plain Takeaway:** Every automated judge makes false passes and false fails. Measuring those two error rates on a human check set lets you adjust the raw score and report an honest error range for the true human rate. *This adjustment works when the human check set matches the real test items and the judge is clearly better than a coin flip. If the judge is near-random or the check set does not match, the range blows up.*
- **What Changed:** The paper applies the Rogan–Gladen prevalence correction `theta_hat = (p_hat + q0_hat - 1) / (q0_hat + q1_hat - 1)` using a human-labeled calibration set to estimate true human success rates and confidence intervals from noisy LLM judges.
- **Disproof / Qualification Test:** Apply the Rogan–Gladen correction when `q0 + q1` is close to 1 (a near-random judge) or when the calibration set comes from a different distribution than the evaluated items; confidence intervals widen dramatically or bias returns.

## 5. Zero-GPU Verification Lab (Deterministic Reproducible Proof)

- **Lab ID:** `lab07_evaluation_judges_validity` (`labs/lab07_evaluation_judges_validity.py`, `passed: True`)
- **Fundamental Limit Tested:** `sample_support`
- **Measured Metrics (Seed 42):** `{"true_human_rate_pct": 45.0, "raw_lenient_judge_mae_pts": 13.0, "rogan_gladen_mae_pts": 4.2, "ci_95_coverage_pct": 99.5}`
- **Verified Takeaway:** Rogan–Gladen cut lenient automated-judge MAE from 13.0 pts down to 4.2 pts with 99.5% empirical 95% CI coverage (m=200).

## 6. Synthesis Boundaries & What Evidence Does Not Establish

- **Counterexample / Boundary:** Rogan–Gladen intervals explode if the judge is near-random (`q0 + q1` near 1) or if the calibration set comes from a different distribution; even clean denser offline references (Convergent Validity) remain noisy gauges compared to live human outcomes.
- **What local evidence does not establish:** TRUE's rubric pipeline learns from 10% labeled examples of evaluated datasets, so its overall pipeline is not strictly zero-shot; DPM-OPE's 99th-percentile weight clipping trades variance for tail bias.
- **Falsification / Disproof Test:** Run an A/A test on variance reduction, flip candidate/length order on an automated judge, or restore the 4–22% dropped test items in a benchmark; if false positives exceed 5% or system rankings flip, the measurement design is invalid.

---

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
- **Source:** `research/deep-surveys/evaluation-judges-validity.md` (SHA-256: `d58646b0d80682c9…`)
- **What proof does not establish:** TRUE's rubric pipeline learns from 10% labeled examples of evaluated datasets, so its overall pipeline is not strictly zero-shot; DPM-OPE's 99th-percentile weight clipping trades variance for tail bias.
