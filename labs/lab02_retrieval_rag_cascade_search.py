#!/usr/bin/env python3
"""Lab 02: Multi-Stage Search Funnel Alignment (unaligned click pre-filter vs. calibrated pre-filter)."""

from __future__ import annotations

import math
import random


def simulate() -> dict:
    rng = random.Random(42)
    n, k_pre, top_k = 10000, 200, 20
    true_val = [rng.gauss(0, 1) for _ in range(n)]
    top_true = set(sorted(range(n), key=lambda i: true_val[i], reverse=True)[:top_k])

    unaligned = [0.35 * true_val[i] + math.sqrt(1 - 0.35**2) * rng.gauss(0, 1) for i in range(n)]
    calibrated = [0.90 * true_val[i] + math.sqrt(1 - 0.90**2) * rng.gauss(0, 1) for i in range(n)]

    rec_un = round(100.0 * len(top_true & set(sorted(range(n), key=lambda i: unaligned[i], reverse=True)[:k_pre])) / top_k, 1)
    rec_cal = round(100.0 * len(top_true & set(sorted(range(n), key=lambda i: calibrated[i], reverse=True)[:k_pre])) / top_k, 1)
    assert rec_cal > rec_un
    return {
        "lab_id": "lab02_retrieval_rag_cascade_search",
        "topic": "retrieval-rag-cascade-search",
        "fundamental_limit": "waiting_or_movement",
        "metrics": {
            "unaligned_top20_survival_pct": rec_un,
            "calibrated_top20_survival_pct": rec_cal,
        },
        "takeaway": f"An unaligned click pre-filter preserved only {rec_un}% of true Top-20 final-goal items, while cascade calibration lifted survival to {rec_cal}%.",
        "passed": True,
    }


if __name__ == "__main__":
    import json
    print(json.dumps(simulate(), indent=2))
