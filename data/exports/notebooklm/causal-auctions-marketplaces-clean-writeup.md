# Why do likely-buyer coupons and consumer-only ranking backfire in real markets? — Clean Companion Writeup

> **Domain:** `recsys-kdd-dm-atlas` · **Fundamental Limit:** `incentive_or_proxy_gap` · **Status:** `draft_awaiting_meaning_review`

## 1. Plain-Language Takeaway
**Puzzle:** Why can maximizing raw clicks, single-auction bids, or one-sided consumer scores waste money and break real marketplaces?

Giving discounts to likely buyers wastes money on people who would have bought anyway, and pushing every diner to one tiny kitchen creates long lines. Measuring real extra lift, pacing fixed daily budgets across the day, and balancing both sides of a shared market align choices with lasting value.

## 2. 5-Rung Why-Ladder
1. **What changed:** Commercial systems shift from raw conversion/click prediction to causal uplift (CATE), trajectory-level generative auto-bidding (Alibaba AIGB), multi-week long-term value pricing (KDD AIGP), price-elastic booking rankers (Airbnb), and two-sided marketplace dispatch (DoorDash/Uber).
2. **Why it helps:** Uplift focuses subsidies on persuadable users, trajectory bidding respects daily budget/ROI limits across traffic waves, and two-sided balancing prevents finite supply congestion.
3. **Why that matters:** Market decisions hit an incentive_or_proxy_gap limit (plus hard supply/budget boundaries): raw clicks and short-term conversions diverge from incremental profit, multi-week retention, and shared-supply marketplace equilibrium.
4. **Simple picture:** Handing a 20% off coupon to someone already standing at the cash register gives away profit without creating one extra sale.
5. **What would disprove it:** Run a randomized holdout comparing uplift targeting vs. likely-buyer targeting at equal budget, or compare a user-randomized marketplace A/B test against a whole-city switchback; if user-level gains vanish under switchback or multi-agent rollout, proxy/interference bias drove the offline win.

## 3. Analogy & Where It Breaks
- **Familiar example:** Directing rush-hour cars across two bridges instead of routing everyone onto the shortest bridge until it gridlocks.
- **Where it breaks:** Bridges do not quit if they get too few cars, whereas couriers, merchants, and creators leave a platform if ranking starves them of income, and rival ad bidders actively change clearing prices.

## 4. Active-Recall Transfer Check
- **Scenario:** A delivery app runs a user-level A/B test giving treatment users priority courier dispatch; treatment orders rise 10%, so leadership forecasts +10% total company orders on full launch.
- **Question:** *Why will full launch likely deliver near 0% net lift, and what test exposes this beforehand?*
- **Strong answer:** Couriers are finite and shared (boundary_constraint + proxy gap); treatment users cannibalized control's couriers, which a whole-city switchback experiment reveals before launch.
- **Common misconception:** Assumes a user-randomized lift in a supply-constrained marketplace scales linearly to 100% rollout.
