# DoorDash & Uber: Two-Sided Marketplace Ranking & Switchback Experimentation

> **Status:** `draft_awaiting_meaning_review` · **Claims allowed:** `false` · **Kind:** `deployed_system` · **ID:** `deployed_system:doordash-uber-marketplace`

## Provenance

- **Source:** `data/industrial_production_registry.json`
- **SHA-256:** `15f079ff00536a6529164d1eec130db3a656834cb1cc943da4262a29851cd3de`
- **Inspection scope:** `selected_sections_read`
- **Sections inspected:** Registry entry #11: Two-Sided Marketplace Ranking & Real-Time Dispatch Optimization at DoorDash and Uber (https://careersatdoordash.com/engineering-blog/).

## 5-Rung Why-Ladder

1. **What changed:** Delivery and mobility platforms jointly optimize consumer conversion, courier/kitchen load, and ETA reliability, and test changes with time-region switchback experiments rather than naive user splits.
2. **Why it helps:** Balancing demand across finite couriers and kitchens prevents delivery bottlenecks, while switchback testing measures true market-wide impact without treatment stealing couriers from control.
3. **Why that matters (`boundary_constraint`):** Physical delivery marketplaces hit a boundary_constraint limit: couriers and kitchen prep slots are finite and shared, so naive user-level ranking and user-level A/B tests both fail from congestion and cannibalization.
4. **Where you see it:** A food-delivery app such as DoorDash ranks restaurants for hungry customers. It weighs how busy each kitchen is and how many couriers are nearby, not only what the customer likes. So it spreads orders across several good kitchens instead of piling 100 orders onto one small kitchen. To test a new dispatch rule, it switches the rule on for whole areas during set hours, then off. The test group and the control group never compete for the same couriers at the same time.
5. **Disproof test:** Compare a user-randomized dispatch test against a geographic-temporal switchback test; if the user-level lift disappears in switchback, the apparent win was pure supply cannibalization.

## MML Layer 1 — Everyday Words First

- **Declared everyday words (6):** `shared`, `busy`, `wait`, `both`, `sides`, `fair`

**Question & purpose:** Why can't delivery and ride apps rank options or run tests the same way video apps do?

**Plain answer:** Drivers and kitchens are limited and shared by everyone. Speeding up one order makes someone else wait longer. So ranking must weigh both sides of the market. Tests must switch whole areas on and off over time to see the real gain.

**Answer-changing condition:** Whole-area tests over time remove false wins from stolen supply. But they give fewer test windows. So small gains take longer to confirm.

## MML Layer 2 — Real Example, Limits & Transfer

**Where you see it:** You order dinner on a delivery app on a busy Friday night. The app shows restaurants that can cook and deliver soon, not only your favorites. If your favorite kitchen is swamped, it appears lower, so your wait stays shorter.

**What this example does not show:** Switching whole areas by hour does not fully separate the test from the control. Couriers moved during one time window often stay out of place into the next window. That carry-over still leaks between windows.

**Transfer puzzle:** A ride-hailing team runs a user-level A/B test giving treatment riders closer drivers; treatment bookings rise 6%, so they launch globally and see +0.2%. Why?

- **Strong:** Drivers are a finite shared resource (boundary_constraint); treatment cannibalized control's drivers (network interference), which switchback or cluster randomization exposes.
- **Partial:** Notes drivers were shared without naming switchback testing or cannibalization.
- **Misconception:** Assumes user-randomized A/B lifts scale linearly in supply-constrained marketplaces.

## MML Layer 3 — Precise Terms & Evidence Boundaries

### Precise Terms Anchored to Plain Meanings

- **Switchback Experiment** — *flipping an entire city zone on and off by time block*: Clustered temporal-spatial randomization measuring net marketplace effects under shared supply.
- **Marketplace Dispatch & Ranking Co-Optimization** — *balancing consumer choice with courier/kitchen load*: Jointly optimizing conversion, ETA reliability, and supply utilization.

### Supported Evidence (Pinned to Source)

- System: Two-Sided Marketplace Ranking & Real-Time Dispatch Optimization at DoorDash and Uber (DoorDash, Uber · KDD 2024 · ADS).
- Author-reported outcome: Reported reductions in late deliveries and interference bias compared to naive user-level randomization.
- Mapped canonical subtheme: causal-auctions-ads-marketplaces / two-sided-marketplaces-creator-economics.

### Boundaries & Limits

- Switchback experiments have lower statistical power and require careful geographic/temporal clustering.
- Production metrics are author-reported; no independent deployment reproduction was performed.
