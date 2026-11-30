# RL & Long-Term Value Optimization

> **Status:** `draft_awaiting_meaning_review` · **Claims allowed:** `false` · **Kind:** `conference_topic` · **ID:** `conference_topic:reinforcement-learning-long-term-value`

## Provenance

- **Source:** `reports/pillars/causal-auctions-ads-marketplaces.md`
- **SHA-256:** `33826074eaf867f9f11b1b75f749a3180f78e79b669483e268194f9151492d45`
- **Inspection scope:** `selected_sections_read`
- **Sections inspected:** Pillar overview and 'RL & Long-Term Value Optimization' section in reports/pillars/causal-auctions-ads-marketplaces.md (62 records, Scaling / Productionizing, Industry-Led).

## 5-Rung Why-Ladder

1. **What changed:** Sequential decision policies use bandits and offline reinforcement learning to optimize cumulative multi-session value (LTV, retention) rather than greedily maximizing immediate next-click reward.
2. **Why it helps:** Explicitly valuing future states allows the policy to invest in exploratory, trust-building, or low-fatigue actions today that pay off across later sessions.
3. **Why that matters (`feedback_or_delay`):** Myopic optimization hits a feedback_or_delay limit: actions taken today (like sending too many push notifications or showing repetitive content) cause delayed churn or loyalty days later.
4. **Simple picture:** A good personal trainer does not push you to exhaustion on day one for a big workout score; they pace intensity so you actually come back all month.
5. **Disproof test:** Evaluate an offline RL policy using high-confidence off-policy bounds and a multi-week online holdout; if cumulative 28-day retention does not beat a tuned multi-objective greedy ranker, high variance in long-horizon credit assignment is erasing the theoretical gain.

## MML Layer 1 — Everyday Words First

- **Declared everyday words (6):** `today`, `later`, `pace`, `return`, `burn`, `value`

**Question & purpose:** Why can maximizing what happens right now hurt how much people use a service next month?

**Plain answer:** Pushing hard for a click today — like sending constant alerts — can burn people out so they leave next week. Scoring actions by their total value across future visits keeps today's choice aligned with lasting return.

**Answer-changing condition:** Long-horizon planning pays off when today's choice changes whether someone comes back later. When visits are rare one-offs, planning far ahead mostly adds noise.

## MML Layer 2 — Analogy, Boundary & Transfer

**Familiar situation:** A coffee shop giving a friendly quick refill instead of hard-selling pastries every morning so regular customers keep coming back all year.

**What the analogy does not preserve:** A barista sees a regular's annoyance right away, whereas offline RL policies learn from logged data where rarely taken long-term actions have huge uncertainty.

**Transfer puzzle:** A mobile app trains a push-notification model to maximize same-day opens; opens jump 20% in week 1, then 30% of users disable notifications by week 4. How does long-term value optimization frame this?

- **Strong:** Notification fatigue is a delayed consequence (feedback_or_delay); long-term value / RL formulations explicitly penalize permission disablement and optimize cumulative multi-week active days rather than single-day opens.
- **Partial:** Suggests capping notifications per day without framing delayed credit assignment or cumulative value optimization.
- **Misconception:** Thinks same-day open rate is a sufficient objective if you just add more user features.

## MML Layer 3 — Precise Terms & Evidence Boundaries

### Precise Terms Anchored to Plain Meanings

- **Offline Reinforcement Learning** — *learning multi-step policies from past logs*: Optimizing sequential policies for cumulative discounted reward using logged trajectories without unsafe live exploration.
- **Contextual Bandits** — *balancing trying new picks against safe picks*: Online exploration-exploitation policies that condition action choice on current user/context features.
- **Long-Term Value (LTV) / Credit Assignment** — *linking today's choice to next month's outcome*: Attributing delayed retention or revenue outcomes back to earlier ranking or notification decisions.

### Supported Evidence (Pinned to Source)

- Unified 2022–2026 atlas counts for RL & Long-Term Value Optimization: 62 records (47 academia, 7 industry track, 8 industrial lab, 0 engineering blog); share shifted from 1.46% (2022–23) to 0.68% (2025–26) (0.48x velocity, 24.2% industry share, Scaling / Productionizing, Industry-Led).
- Industrial-lab & industry-track exemplars in source dossier: Effective Online 3D Bin Packing with Lookahead Parcels Using Monte Carlo Tree Search (KDD 2026, deep_essay); A Long-term Value Prediction Framework In Video Ranking (WWW 2026, deep_essay); CC-OR-Net: A Unified Framework for LTV Prediction through Structural Decoupling (WWW 2026, deep_essay).
- Academic frontier exemplars in source dossier: Revisiting IPS-based Algorithms for Off-Policy Evaluation of Contextual Bandits (WWW 2026, deep_essay); Toward Generalized Web Agent Training: A Deep Dive into Entropy-Balanced Reinforcement Learning (WWW 2026, deep_essay); Anonymous Linear Bandits for Multi-User Systems (WWW 2026, deep_essay).

### Boundaries & Limits

- All counts reflect the unified atlas corpus (upstream 2024–2026 conference catalogs + 2022–2025 arXiv-indexed baselines + curated industrial registry) rather than an exhaustive proceedings census.
- Author-reported online or benchmark gains in linked papers were not independently reproduced.
- Recorded exemplar limit (Effective Online 3D Bin Packing with Lookahead Parcels Using): The method assumes that lookahead information is accurate and available, which may not hold if items are mislabeled or if the queue is disrupted by rush orders. If lookahead is unavailable or too short for the method to 
- Recorded exemplar limit (A Long-term Value Prediction Framework In Video Ranking): The main assumptions are that the evidence preserved by the method is the evidence that really matters, and that the measured patterns continue outside the reported setting. the abstract says the current focus is the aut
