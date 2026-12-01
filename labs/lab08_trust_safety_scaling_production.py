#!/usr/bin/env python3
"""Lab 08: Continuous Daily Retraining Neutralizing a Serving Variety Boost (28-day YouTube Music loop)."""

from __future__ import annotations

import random


def simulate() -> dict:
    rng = random.Random(42)
    is_niche = [i >= 20 for i in range(100)]
    true_click_prob = [0.55 if is_niche[i] else 0.85 for i in range(100)]
    score = [0.50 if is_niche[i] else 0.80 for i in range(100)]
    serving_boost = 0.25

    niche_shares = []
    for _ in range(28):
        shown_niche = total_shown = 0
        for _ in range(150):
            ranked = sorted(
                range(100),
                key=lambda i: score[i] + (serving_boost if is_niche[i] else 0.0) + rng.gauss(0, 0.04),
                reverse=True,
            )[:10]
            for i in ranked:
                total_shown += 1
                if is_niche[i]:
                    shown_niche += 1
                clicked = 1.0 if rng.random() < true_click_prob[i] else 0.0
                score[i] += 0.015 * (clicked - score[i])
        niche_shares.append(round(100.0 * shown_niche / total_shown, 1))

    assert niche_shares[0] > niche_shares[-1]
    return {
        "lab_id": "lab08_trust_safety_scaling_production",
        "topic": "trust-safety-scaling-production",
        "fundamental_limit": "feedback_or_delay",
        "metrics": {
            "day_1_niche_share_pct": niche_shares[0],
            "day_7_niche_share_pct": niche_shares[6],
            "day_28_niche_share_pct": niche_shares[-1],
        },
        "takeaway": f"Continuous daily retraining pushed a +0.25 serving variety boost from {niche_shares[0]}% niche share on Day 1 down to {niche_shares[6]}% by Day 7 and {niche_shares[-1]}% by Day 28.",
        "passed": True,
    }


if __name__ == "__main__":
    import json
    print(json.dumps(simulate(), indent=2))
