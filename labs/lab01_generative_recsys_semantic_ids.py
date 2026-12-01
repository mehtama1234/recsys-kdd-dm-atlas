#!/usr/bin/env python3
"""Lab 01: Shelf Codes (Semantic IDs) vs. Flat Random IDs under 12% daily churn & codebook drift."""

from __future__ import annotations

import random


def simulate() -> dict:
    rng = random.Random(42)
    n_items = 1200
    item_cluster = [rng.randrange(16) for _ in range(n_items)]
    item_clicks = [rng.randint(0, 20) for _ in range(n_items)]
    codebook = list(item_cluster)

    flat_hits, fresh_hits, stale_hits = [], [], []
    for day in range(30):
        for i in range(n_items):
            if rng.random() < 0.12:
                item_cluster[i] = rng.randrange(16)
                item_clicks[i] = 0
                if day % 7 == 0:
                    codebook[i] = item_cluster[i]
        cold = [i for i in range(n_items) if item_clicks[i] == 0]
        fh = sh = sth = 0
        trials = 150
        for _ in range(trials):
            target = rng.randrange(16)
            if any(item_cluster[i] == target for i in rng.sample(cold, min(5, len(cold)))):
                fh += 1
            cand_fresh = [i for i in cold if (item_cluster[i] == target if rng.random() < 0.80 else rng.randrange(16) == target)]
            if cand_fresh and any(item_cluster[i] == target for i in cand_fresh[:5]):
                sh += 1
            cand_stale = [i for i in cold if codebook[i] == target]
            if cand_stale and any(item_cluster[i] == target for i in cand_stale[:5]):
                sth += 1
        flat_hits.append(100.0 * fh / trials)
        fresh_hits.append(100.0 * sh / trials)
        stale_hits.append(100.0 * sth / trials)

    avg_flat = round(sum(flat_hits) / len(flat_hits), 1)
    avg_fresh = round(sum(fresh_hits) / len(fresh_hits), 1)
    day30_stale = round(stale_hits[-1], 1)
    assert avg_fresh > avg_flat and day30_stale < avg_fresh
    return {
        "lab_id": "lab01_generative_recsys_semantic_ids",
        "topic": "generative-recsys-semantic-ids",
        "fundamental_limit": "information",
        "metrics": {
            "flat_random_id_hit5_pct": avg_flat,
            "fresh_shelf_code_hit5_pct": avg_fresh,
            "stale_codebook_day30_hit5_pct": day30_stale,
        },
        "takeaway": f"Fresh shared shelf codes hit {avg_fresh}% vs {avg_flat}% for flat random IDs on cold items, while a stale codebook decayed to {day30_stale}% by Day 30.",
        "passed": True,
    }


if __name__ == "__main__":
    import json
    print(json.dumps(simulate(), indent=2))
