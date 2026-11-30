# Alibaba AIGB: Generative Auto-Bidding in Online Advertising Auctions

> **Status:** `draft_awaiting_meaning_review` · **Claims allowed:** `false` · **Kind:** `deployed_system` · **ID:** `deployed_system:alibaba-aigb`

## Provenance

- **Source:** `data/industrial_production_registry.json`
- **SHA-256:** `15f079ff00536a6529164d1eec130db3a656834cb1cc943da4262a29851cd3de`
- **Inspection scope:** `selected_sections_read`
- **Sections inspected:** Registry entry #9: AIGB / Generative Auto-Bidding in Online Advertising Auctions (https://arxiv.org/abs/2405.16141).

## 5-Rung Why-Ladder

1. **What changed:** Alibaba modeled day-long ad auto-bidding as conditional diffusion trajectory generation trained on logged auction histories rather than myopic step-by-step RL.
2. **Why it helps:** Planning the whole day's bidding trajectory jointly respects hard budget and ROI constraints across changing traffic waves instead of reacting greedily to single auctions.
3. **Why that matters (`boundary_constraint`):** Ad auto-bidding hits a boundary_constraint limit: advertisers face strict daily spend caps and ROI floors inside shifting auctions where greedy early bids starve afternoon opportunities.
4. **Simple picture:** Mapping out your spending plan for an entire day-long auction before the doors open so you stay inside your cash envelope and save bids for the best lots.
5. **Disproof test:** Deploy generative auto-bidders for multiple competing advertisers simultaneously in a live or multi-agent market; if clearing prices shift so single-agent offline gains shrink, equilibrium adaptation must be modeled.

## MML Layer 1 — Everyday Words First

- **Declared everyday words (6):** `plan`, `day`, `budget`, `bids`, `limits`, `market`

**Question & purpose:** How can an ad bidder plan an entire day's spend under strict budget and return limits?

**Plain answer:** Instead of guessing one bid at a time, generate a full-day pacing plan from past auction curves that fits inside the cash limit and return floor.

**Answer-changing condition:** Whole-day planning works well when daily auction prices stay familiar. When many rival bidders upgrade at the same time, market prices shift and old curves stop matching.

## MML Layer 2 — Analogy, Boundary & Transfer

**Familiar situation:** Planning a grocery budget for the whole week ahead so you do not run out of money by Wednesday.

**What the analogy does not preserve:** Grocery prices are fixed tags, whereas in ad auctions your own and rivals' bidding plans actively move the prices.

**Transfer puzzle:** An ad platform validates a diffusion auto-bidder on logged historical auctions (+12% ROI) and rolls it out to all advertisers, where average ROI rises only +1.5%. Why?

- **Strong:** Logged auctions hold rival bids fixed; under hard budget/ROI constraints (boundary_constraint), universal rollout changes market clearing prices (multi-agent equilibrium shift).
- **Partial:** Notes competitors also got smarter without contrasting offline replay vs. equilibrium shift.
- **Misconception:** Treats single-agent offline auction replay as a direct prediction of platform-wide rollout lift.

## MML Layer 3 — Precise Terms & Evidence Boundaries

### Precise Terms Anchored to Plain Meanings

- **AIGB (Generative Auto-Bidding)** — *whole-day bid planning via conditional diffusion*: Formulating sequential ad bidding as conditional trajectory generation under budget/ROI constraints.
- **Clearing-Price Equilibrium Shift** — *market prices rising when everyone upgrades*: Multi-agent feedback effect when competing advertisers simultaneously adopt stronger bidding policies.

### Supported Evidence (Pinned to Source)

- System: AIGB / Generative Auto-Bidding in Online Advertising Auctions (Alibaba · NeurIPS 2024 · Industrial Lab).
- Author-reported outcome: Alibaba reported improved GMV and ROI constraint satisfaction in live e-commerce ad auctions.
- Mapped canonical subtheme: causal-auctions-ads-marketplaces / autobidding-pacing-ad-auctions.

### Boundaries & Limits

- Offline-to-online market equilibrium shifts when multiple advertisers adopt generative bidders simultaneously.
- Production metrics are author-reported; no independent deployment reproduction was performed.
