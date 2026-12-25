# RL & Long-Term Value Optimization

> **Status:** `draft_awaiting_meaning_review` · **Claims allowed:** `false` · **Kind:** `conference_topic` · **ID:** `conference_topic:reinforcement-learning-long-term-value`

## Provenance

- **Source:** `reports/pillars/causal-auctions-ads-marketplaces.md`
- **SHA-256:** `33826074eaf867f9f11b1b75f749a3180f78e79b669483e268194f9151492d45`
- **Inspection scope:** `selected_sections_read`
- **Sections inspected:** Pillar overview and 'RL & Long-Term Value Optimization' section in reports/pillars/causal-auctions-ads-marketplaces.md (62 records, Scaling / Productionizing, Industry-Led).

## 5-Rung Why-Ladder

1. **What changed.** Sequential decision policies use bandits and offline reinforcement learning to optimize cumulative multi-session value (LTV, retention) rather than greedily maximizing immediate next-click reward.
2. **Why it helps.** Explicitly valuing future states allows the policy to invest in exploratory, trust-building, or low-fatigue actions today that pay off across later sessions.
3. **Why that matters (feedback or delay).** Short-sighted optimization hits a limit of feedback or delay. Actions taken today (like sending too many push notifications or showing repetitive content) cause delayed churn or loyalty days later.
4. **Where you see it.** A news app decides how many alerts to send each user. Sending many alerts gets more taps today. It also makes some users turn alerts off or delete the app. The system scores each choice by its total value across future visits, not just the next tap. So it paces alerts and tries new topics to keep users coming back.
5. **Disproof test.** Evaluate an offline RL policy using high-confidence off-policy bounds and a multi-week online holdout. If cumulative 28-day retention does not beat a tuned multi-objective greedy ranker, high variance in long-horizon credit assignment is erasing the theoretical gain.

## MML Layer 1 — Everyday Words First

- **Declared everyday words (6).** `today`, `later`, `pace`, `return`, `burn`, `value`

**Question & purpose.** Why can chasing what happens right now hurt how much people use a service next month?

**Plain answer.** Pushing hard for a click today, for example with constant alerts, can burn people out. Then they leave next week. Scoring actions by their total value across later visits keeps today's choice in line with people's return.

**Answer-changing condition.** Long-range planning pays off when today's choice changes whether someone comes back later. When visits are rare one-offs, planning far ahead mostly adds noise.

## MML Layer 2 — Real Example, Limits & Transfer

**Where you see it.** You install a shopping app and it sends a few useful alerts instead of one every hour. You keep the app instead of deleting it. The app gave up some taps that day and kept you as a user.

**What this example does not show.** The system learns from logged past data. Actions it rarely took in the past have very few examples. So its estimate of their long-term effect is very uncertain.

**Transfer puzzle.** A mobile app trains a push-notification model to maximize same-day opens; opens jump 20% in week 1, then 30% of users disable notifications by week 4. How does long-term value optimization frame this?

- **Strong.** Notification fatigue is a delayed consequence (a limit of feedback or delay). Long-term value / RL formulations explicitly penalize permission disablement and optimize cumulative multi-week active days rather than single-day opens.
- **Partial.** Suggests capping notifications per day without framing delayed credit assignment or cumulative value optimization.
- **Misconception.** Thinks same-day open rate is a sufficient objective if you just add more user features.

## MML Layer 3 — Precise Terms & Evidence Boundaries

### Precise Terms Anchored to Plain Meanings

- **Offline Reinforcement Learning** — *learning multi-step policies from past logs*. Optimizing sequential policies for cumulative discounted reward using logged trajectories without unsafe live exploration.
- **Contextual Bandits** — *balancing trying new picks against safe picks*. Online exploration-exploitation policies that condition action choice on current user/context features.
- **Long-Term Value (LTV) / Credit Assignment** — *linking today's choice to next month's outcome*. Attributing delayed retention or revenue outcomes back to earlier ranking or notification decisions.

### Supported Evidence (Pinned to Source)

- The unified 2022–2026 atlas counts 62 records for RL & Long-Term Value Optimization. Of these, 47 are from academia, 7 from industry tracks, 8 from industrial labs and 0 from engineering blogs. The topic's share moved from 1.46% (2022–23) to 0.68% (2025–26). Velocity is 0.48x and the industry share is 24.2% (stage: Scaling / Productionizing; lead: Industry-Led).

### Exemplar papers, as recorded

- Industrial-lab & industry-track exemplars in source dossier: Effective Online 3D Bin Packing with Lookahead Parcels Using Monte Carlo Tree Search (KDD 2026, deep_essay); A Long-term Value Prediction Framework In Video Ranking (WWW 2026, deep_essay); CC-OR-Net: A Unified Framework for LTV Prediction through Structural Decoupling (WWW 2026, deep_essay).
- Academic frontier exemplars in source dossier: Revisiting IPS-based Algorithms for Off-Policy Evaluation of Contextual Bandits (WWW 2026, deep_essay); Toward Generalized Web Agent Training: A Deep Dive into Entropy-Balanced Reinforcement Learning (WWW 2026, deep_essay); Anonymous Linear Bandits for Multi-User Systems (WWW 2026, deep_essay).

### Boundaries & Limits

- All counts come from the unified atlas corpus, not from a complete count of every proceedings paper. The corpus joins upstream 2024–2026 conference catalogs, 2022–2025 arXiv-indexed baselines and a curated industrial registry.
- Author-reported online or benchmark gains in linked papers were not independently reproduced.

### Exemplar limits, as recorded

- Recorded exemplar limit (Effective Online 3D Bin Packing with Lookahead Parcels Using): The method assumes that lookahead information is accurate and available, which may not hold if items are mislabeled or if the queue is disrupted by rush orders. If lookahead is unavailable or too short for the method to 
- Recorded exemplar limit (A Long-term Value Prediction Framework In Video Ranking): The main assumptions are that the evidence preserved by the method is the evidence that really matters, and that the measured patterns continue outside the reported setting. the abstract says the current focus is the aut
