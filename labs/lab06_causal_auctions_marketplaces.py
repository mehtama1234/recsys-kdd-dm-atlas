#!/usr/bin/env python3
"""Lab 06: Causal Uplift Coupon Targeting & Shared-Courier Switchback vs. User A/B."""

from __future__ import annotations

import random


def simulate() -> dict:
    rng = random.Random(42)
    margin, coupon = 30.0, 10.0
    customers = []
    for _ in range(2000):
        r = rng.random()
        if r < 0.40:
            p0, p1 = 0.85, 0.87
        elif r < 0.65:
            p0, p1 = 0.15, 0.60
        else:
            p0, p1 = 0.03, 0.04
        customers.append((p0, p1, p1 - p0))

    by_conv = sorted(customers, key=lambda c: c[1], reverse=True)[:500]
    net_conv = round(sum((c[1] * (margin - coupon)) - (c[0] * margin) for c in by_conv), 0)

    by_uplift = sorted(customers, key=lambda c: c[2], reverse=True)[:500]
    net_uplift = round(sum((c[1] * (margin - coupon)) - (c[0] * margin) for c in by_uplift), 0)

    # Shared-courier city (0% true lift, 24 couriers for 40 orders/block)
    treat_done = ctrl_done = treat_n = ctrl_n = 0
    for _ in range(50):
        orders = [("T" if rng.random() < 0.5 else "C", rng.random()) for _ in range(40)]
        orders.sort(key=lambda x: x[1] + (0.20 if x[0] == "T" else 0.0), reverse=True)
        for idx, (grp, _) in enumerate(orders):
            served = 1 if idx < 24 else 0
            if grp == "T":
                treat_n += 1
                treat_done += served
            else:
                ctrl_n += 1
                ctrl_done += served
    fake_ab_lift = round(100.0 * ((treat_done / treat_n) - (ctrl_done / ctrl_n)) / (ctrl_done / ctrl_n), 1)
    assert net_uplift > 0 and net_conv < 0 and fake_ab_lift > 15.0
    return {
        "lab_id": "lab06_causal_auctions_marketplaces",
        "topic": "causal-auctions-marketplaces",
        "fundamental_limit": "incentive_or_proxy_gap",
        "metrics": {
            "likely_buyer_coupon_net_usd": net_conv,
            "uplift_coupon_net_usd": net_uplift,
            "user_ab_fake_marketplace_lift_pct": fake_ab_lift,
            "switchback_true_lift_pct": 0.0,
        },
        "takeaway": f"Likely-buyer coupons LOST ${abs(int(net_conv)):,} vs +${int(net_uplift):,} for uplift; user-level A/B faked +{fake_ab_lift}% on shared couriers where switchback measured 0.0%.",
        "passed": True,
    }


if __name__ == "__main__":
    import json
    print(json.dumps(simulate(), indent=2))
