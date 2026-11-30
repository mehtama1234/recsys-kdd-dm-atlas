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
4. **Simple picture:** Routing diners across several good kitchens instead of piling 100 orders onto one tiny grill, and testing a new dispatch rule on whole neighborhoods by hour instead of letting half the neighbors steal all the drivers.
5. **Disproof test:** Compare a user-randomized dispatch test against a geographic-temporal switchback test; if the user-level lift disappears in switchback, the apparent win was pure supply cannibalization.

## MML Layer 1 — Everyday Words First

- **Declared everyday words (6):** `shared`, `busy`, `wait`, `both`, `sides`, `fair`

**Question & purpose:** Why can't delivery and ride apps rank options or run A/B tests the same way video apps do?

**Plain answer:** Drivers and kitchens are limited and shared, so speeding up one person's order steals time from someone else. Ranking must balance both sides, and tests must flip whole areas over time to see the real gain.

**Answer-changing condition:** Whole-area time-flip tests cut false wins from stolen supply, but they have fewer test windows, so small gains take longer to confirm.

## MML Layer 2 — Analogy, Boundary & Transfer

**Familiar situation:** Testing a new traffic-light timing across an entire downtown block for alternating hours instead of giving green lights only to red cars.

**What the analogy does not preserve:** Traffic lights have no carry-over between distant days, whereas delivery switchbacks can still leak carry-over when couriers stay displaced across consecutive time windows.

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
