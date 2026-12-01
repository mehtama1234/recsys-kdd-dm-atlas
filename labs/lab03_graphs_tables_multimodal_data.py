#!/usr/bin/env python3
"""Lab 03: Scarce-Label Entity Resolution & Multimodal/Graph Prior Transfer vs. Split Dirty Records."""

from __future__ import annotations

import random


def simulate() -> dict:
    rng = random.Random(42)
    # 500 real products; dirty catalog splits each product into 3 duplicate IDs -> starves per-ID counts
    n_true = 500
    true_quality = [rng.random() for _ in range(n_true)]
    # 1,200 total clicks split across 1,500 dirty IDs vs 500 deduplicated IDs + visual prior
    dirty_counts = [0] * (n_true * 3)
    clean_counts = [0] * n_true
    for _ in range(1200):
        idx = rng.choices(range(n_true), weights=[0.1 + q for q in true_quality], k=1)[0]
        clean_counts[idx] += 1
        dirty_counts[idx * 3 + rng.randrange(3)] += 1

    # Recall of top-50 quality items using dirty ID counts vs deduplicated + noisy visual prior (r=0.75)
    top50 = set(sorted(range(n_true), key=lambda i: true_quality[i], reverse=True)[:50])
    dirty_top_ids = sorted(range(n_true * 3), key=lambda d: dirty_counts[d], reverse=True)[:50]
    dirty_recall = round(100.0 * len(top50 & {d // 3 for d in dirty_top_ids}) / 50.0, 1)

    visual_prior = [0.75 * true_quality[i] + 0.25 * rng.random() for i in range(n_true)]
    clean_score = [0.5 * (clean_counts[i] / max(1, max(clean_counts))) + 0.5 * visual_prior[i] for i in range(n_true)]
    clean_top = set(sorted(range(n_true), key=lambda i: clean_score[i], reverse=True)[:50])
    clean_recall = round(100.0 * len(top50 & clean_top) / 50.0, 1)
    assert clean_recall > dirty_recall
    return {
        "lab_id": "lab03_graphs_tables_multimodal_data",
        "topic": "graphs-tables-multimodal-data",
        "fundamental_limit": "sample_support",
        "metrics": {
            "dirty_split_id_top50_recall_pct": dirty_recall,
            "dedup_plus_visual_prior_top50_recall_pct": clean_recall,
        },
        "takeaway": f"Merging 3x split duplicate records and fusing a visual prior lifted Top-50 scarce-label recall from {dirty_recall}% to {clean_recall}%.",
        "passed": True,
    }


if __name__ == "__main__":
    import json
    print(json.dumps(simulate(), indent=2))
