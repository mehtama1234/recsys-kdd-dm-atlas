# Two-Sided Marketplaces & Creator Economics

> **Status:** `draft_awaiting_meaning_review` · **Claims allowed:** `false` · **Kind:** `conference_topic` · **ID:** `conference_topic:two-sided-marketplaces-creator-economics`

## Provenance

- **Source:** `reports/pillars/causal-auctions-ads-marketplaces.md`
- **SHA-256:** `33826074eaf867f9f11b1b75f749a3180f78e79b669483e268194f9151492d45`
- **Inspection scope:** `selected_sections_read`
- **Sections inspected:** Pillar overview and 'Two-Sided Marketplaces & Creator Economics' section in reports/pillars/causal-auctions-ads-marketplaces.md (75 records, Mature, Co-Evolving).

## 5-Rung Why-Ladder

1. **What changed.** Marketplace ranking and dispatch systems jointly optimize both sides of the market (consumers + couriers/merchants/creators) and evaluate with cluster or switchback tests instead of consumer-only ranking.
2. **Why it helps.** Accounting for limited supply (drivers, kitchen capacity, creator attention) prevents sending every consumer to one overloaded supplier and measures true marketplace equilibrium.
3. **Why that matters (a fixed constraint).** Two-sided platforms hit a fixed constraint. Physical supply is finite and shared, so improving one user's match directly consumes supply needed by another user (network interference).
4. **Where you see it.** A food delivery app has one small, top-rated cafe and many good cafes nearby. If it shows the top cafe first to everyone, that kitchen gets a two-hour backlog. Food arrives late and cold while the other cafes sit idle. So the app ranks with kitchen capacity and courier supply in mind. It tests changes by switching whole areas or time blocks, because one user's order affects others.
5. **Disproof test.** Compare a standard user-randomized A/B test against a time-region switchback test on a supply-constrained delivery market. If the user-level test shows a huge lift that vanishes under switchback, the apparent gain was taken from control users.

## MML Layer 1 — Everyday Words First

- **Declared everyday words (6).** `supply`, `shared`, `line`, `both`, `sides`, `crowded`

**Question & purpose.** Why can sending everyone to the single best restaurant or driver make the whole marketplace worse?

**Plain answer.** Kitchens, drivers and seats are limited and shared. Sending everyone to the same top pick creates a long line and delays. So ranking must balance both sides of the market at once: buyers and the supply that serves them.

**Answer-changing condition.** Balancing supply matters when items or slots are scarce, such as rides, tables or couriers. For digital files with unlimited copies, one user watching does not block another.

## MML Layer 2 — Real Example, Limits & Transfer

**Where you see it.** You open a delivery app at dinner time and your favorite restaurant shows a long wait. The app suggests other nearby places with shorter waits. It is spreading orders across kitchens and drivers.

**What this example does not show.** Suppliers can leave. Creators, merchants and drivers who get too little demand or income quit the platform for good. So the ranking must also keep enough work flowing to each supplier.

**Transfer puzzle.** A food-delivery app runs a user-level A/B test where treatment users get faster courier priority and order 10% more. Leadership projects +10% company-wide orders upon full launch, but orders stay flat. Why?

- **Strong.** Couriers are a finite shared resource (a fixed constraint). Treatment users simply stole courier capacity from control users (network interference), which a switchback or cluster experiment would expose.
- **Partial.** Notes there aren't enough drivers for everyone without naming network interference or switchback testing.
- **Misconception.** Assumes a 10% lift in a user-randomized marketplace A/B test scales linearly to 100% rollout.

## MML Layer 3 — Precise Terms & Evidence Boundaries

### Precise Terms Anchored to Plain Meanings

- **Two-Sided Marketplace Optimization** — *balancing both buyers and limited suppliers*. Jointly optimizing consumer demand, supplier utilization, and long-term creator/provider retention.
- **Network Interference / Cannibalization** — *treatment users stealing shared supply from control*. Violation of SUTVA in A/B tests when treatment and control share finite supply.
- **Switchback Experiment** — *alternating the whole region over time windows*. Clustered time-region randomization used by platforms like DoorDash and Uber to measure true marketplace effects.

### Supported Evidence (Pinned to Source)

- The unified 2022–2026 atlas counts 75 records for Two-Sided Marketplaces & Creator Economics. Of these, 65 are from academia, 5 from industry tracks, 5 from industrial labs and 0 from engineering blogs. The topic's share moved from 0.88% (2022–23) to 0.96% (2025–26). Velocity is 1.09x and the industry share is 13.3% (stage: Mature; lead: Co-Evolving).

### Exemplar papers, as recorded

- Industrial-lab & industry-track exemplars in source dossier: Two-Sided Marketplace Ranking & Real-Time Dispatch Optimization at DoorDash and Uber (KDD 2024, deployed_system); LiquidityPool: Game-Theoretic Analysis of Stakeholder Revenue in Ranking-Dependent DeFi (WWW 2026, deep_essay); Quantum-Safe, Efficient, and AI-Enhanced Blockchains for the Web: A Cooperative Tutorial on Quantum Computing, Blockchain Applications, and Data Standards (WWW 2026, deep_essay).
- Academic frontier exemplars in source dossier: Alzo: Auto-Tuning with Reinforcement Learning for DAG-based Blockchains (WWW 2026, deep_essay); Decentralized Video Provenance at the Edge: Blockchain-Assisted Integrity for Security Camera Streams (WWW 2026, deep_essay); ZABAPAD 2026: 1st Workshop on Zero-knowledge Proof and Blockchain for WEB 4.0: Advancing the Post-quantum and Decentralized Era (WWW 2026, deep_essay).

### Boundaries & Limits

- All counts come from the unified atlas corpus, not from a complete count of every proceedings paper. The corpus joins upstream 2024–2026 conference catalogs, 2022–2025 arXiv-indexed baselines and a curated industrial registry.
- Author-reported online or benchmark gains in linked papers were not independently reproduced.

### Exemplar limits, as recorded

- Recorded exemplar limit (Two-Sided Marketplace Ranking & Real-Time Dispatch Optimizat): Switchback experiments have lower statistical power and require careful geographic/temporal clustering.
- Recorded exemplar limit (LiquidityPool: Game-Theoretic Analysis of Stakeholder Revenu): The available abstract does not provide the payoff equation, leader/follower timing, information assumptions, stability proof details, Ethereum sample period, pool fees, governance, withdrawal rules, or the definition of
