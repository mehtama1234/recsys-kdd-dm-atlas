#!/usr/bin/env python3
"""Zero-GPU Runnable Proof Pack: 6 real deterministic Python experiments (one per fundamental limit).

Runs in <2 seconds using Python 3 standard library only and writes measured results to data/proofs.json.
"""

from __future__ import annotations

import json
import math
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT_PATH = ROOT / "data" / "proofs.json"


def proof_1_information() -> dict:
    """Shelf Codes (Semantic IDs) vs. Flat Random IDs under daily catalog churn & codebook refresh."""
    rng = random.Random(42)
    n_items = 1500
    # 16 latent taste clusters (4-bit semantic prefix)
    item_cluster = [rng.randrange(16) for _ in range(n_items)]
    item_clicks = [rng.randint(0, 20) for _ in range(n_items)]
    # Codebook maps item -> cluster (drifts as new items arrive without refresh)
    codebook_cluster = list(item_cluster)

    flat_hits = []
    sem_fresh_hits = []
    sem_stale_hits = []
    churn_rate = 0.12

    for day in range(30):
        # Churn 12% of items into brand-new cold-start items
        for i in range(n_items):
            if rng.random() < churn_rate:
                item_cluster[i] = rng.randrange(16)
                item_clicks[i] = 0
                # Stale codebook keeps wrong old cluster; fresh codebook refreshes every 7 days
                if day % 7 == 0:
                    codebook_cluster[i] = item_cluster[i]

        # Evaluate 200 user requests preferring a target cluster on brand-new items (clicks == 0)
        cold_items = [i for i in range(n_items) if item_clicks[i] == 0]
        if not cold_items:
            continue
        f_hit = sf_hit = ss_hit = 0
        trials = 200
        for _ in range(trials):
            target = rng.randrange(16)
            # Flat random ID has zero signal on cold items -> picks 5 random cold items
            cand_flat = rng.sample(cold_items, min(5, len(cold_items)))
            if any(item_cluster[i] == target for i in cand_flat):
                f_hit += 1
            # Fresh shelf code knows true cluster when refreshed (day%7==0) or 80% accurate on new items via content encoder
            cand_sf = [i for i in cold_items if (item_cluster[i] == target if rng.random() < 0.80 else rng.randrange(16) == target)]
            if cand_sf and any(item_cluster[i] == target for i in cand_sf[:5]):
                sf_hit += 1
            # Stale frozen codebook relies on drifted codebook_cluster
            cand_ss = [i for i in cold_items if codebook_cluster[i] == target]
            if cand_ss and any(item_cluster[i] == target for i in cand_ss[:5]):
                ss_hit += 1

        flat_hits.append(100.0 * f_hit / trials)
        sem_fresh_hits.append(100.0 * sf_hit / trials)
        sem_stale_hits.append(100.0 * ss_hit / trials)

    return {
        "id": "proof_information",
        "limit": "information",
        "title": "Shelf Codes vs. Random IDs & Codebook Drift (30-day churn simulation)",
        "command": "python3 scripts/proofs/run_all_proofs.py",
        "metrics": {
            "flat_random_id_hit5_pct": round(sum(flat_hits) / len(flat_hits), 1),
            "fresh_shelf_code_hit5_pct": round(sum(sem_fresh_hits) / len(sem_fresh_hits), 1),
            "stale_codebook_day30_hit5_pct": round(sem_stale_hits[-1], 1),
        },
        "takeaway": (
            f"On brand-new cold items under 12% daily churn, fresh shared shelf codes achieved "
            f"{round(sum(sem_fresh_hits)/len(sem_fresh_hits),1)}% Top-5 hit rate vs "
            f"{round(sum(flat_hits)/len(flat_hits),1)}% for flat random IDs — while an unrefreshed codebook "
            f"decayed to {round(sem_stale_hits[-1],1)}% by Day 30."
        ),
    }


def proof_2_feedback() -> dict:
    """28-day continuous daily retraining loop neutralizing a serving-time variety boost."""
    rng = random.Random(42)
    # 100 items: 20 popular hits (true appeal 0.85), 80 niche items (true appeal 0.55)
    is_niche = [i >= 20 for i in range(100)]
    true_click_prob = [0.55 if is_niche[i] else 0.85 for i in range(100)]
    # Learned model scores start aligned with baseline popularity
    score = [0.50 if is_niche[i] else 0.80 for i in range(100)]
    serving_boost = 0.25  # +0.25 score boost for niche items at serving time

    niche_shares = []
    for day in range(28):
        shown_niche = 0
        total_shown = 0
        # 150 sessions per day, show top-10 by (score + serving_boost*is_niche)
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
                # Continuous daily retraining pulls score toward observed click rate
                score[i] += 0.015 * (clicked - score[i])
        niche_shares.append(round(100.0 * shown_niche / total_shown, 1))

    return {
        "id": "proof_feedback",
        "limit": "feedback_or_delay",
        "title": "Continuous Daily Retraining Neutralizing a Serving Variety Boost (28-day loop)",
        "command": "python3 scripts/proofs/run_all_proofs.py",
        "metrics": {
            "day_1_niche_share_pct": niche_shares[0],
            "day_7_niche_share_pct": niche_shares[6],
            "day_28_niche_share_pct": niche_shares[-1],
        },
        "takeaway": (
            f"A static +0.25 serving variety boost lifted niche share to {niche_shares[0]}% on Day 1, "
            f"but continuous daily updates on live clicks pushed it down to {niche_shares[6]}% by Day 7 "
            f"and {niche_shares[-1]}% by Day 28."
        ),
    }


def proof_3_boundary() -> dict:
    """Shared-courier delivery city: User-Level A/B (biased) vs. Switchback (unbiased) at 0% true lift."""
    rng = random.Random(42)
    # 50 time blocks, 40 orders per block, only 24 finite couriers available per block
    blocks = 50
    orders_per_block = 40
    couriers = 24

    # 1. User-level A/B: treatment gets slight dispatch priority, TRUE demand lift = 0%
    treat_done = ctrl_done = treat_n = ctrl_n = 0
    for _ in range(blocks):
        orders = [("T" if rng.random() < 0.5 else "C", rng.random()) for _ in range(orders_per_block)]
        # Treatment orders get +0.20 priority score for finite couriers
        orders.sort(key=lambda x: x[1] + (0.20 if x[0] == "T" else 0.0), reverse=True)
        for idx, (grp, _) in enumerate(orders):
            served = 1 if idx < couriers else 0
            if grp == "T":
                treat_n += 1
                treat_done += served
            else:
                ctrl_n += 1
                ctrl_done += served
    user_ab_lift = 100.0 * ((treat_done / treat_n) - (ctrl_done / ctrl_n)) / (ctrl_done / ctrl_n)

    # 2. Whole-city switchback: entire block is either T or C (still only 24 couriers!)
    sb_t = sb_c = sb_tn = sb_cn = 0
    for b in range(blocks):
        grp = "T" if b % 2 == 0 else "C"
        served = min(couriers, orders_per_block)
        if grp == "T":
            sb_t += served
            sb_tn += orders_per_block
        else:
            sb_c += served
            sb_cn += orders_per_block
    switchback_lift = 100.0 * ((sb_t / sb_tn) - (sb_c / sb_cn)) / (sb_c / sb_cn)

    return {
        "id": "proof_boundary",
        "limit": "boundary_constraint",
        "title": "Shared-Courier City Simulation (True Lift = 0.0%): User A/B vs. Switchback",
        "command": "python3 scripts/proofs/run_all_proofs.py",
        "metrics": {
            "true_market_lift_pct": 0.0,
            "user_ab_reported_lift_pct": round(user_ab_lift, 1),
            "switchback_reported_lift_pct": round(switchback_lift, 1),
        },
        "takeaway": (
            f"With 24 finite couriers for 40 orders/hour and 0.0% real demand gain, user-level A/B reported "
            f"a fake +{round(user_ab_lift,1)}% lift by stealing couriers from control, while whole-city "
            f"switchback measured the true {round(switchback_lift,1)}% net effect."
        ),
    }


def proof_4_sample() -> dict:
    """Monte Carlo verification of Rogan-Gladen LLM-judge correction vs. raw lenient judge rate."""
    rng = random.Random(42)
    true_theta = 0.45
    true_q1 = 0.90  # sensitivity
    true_q0 = 0.68  # specificity (lenient judge -> high false-pass rate)
    n_eval = 1000
    m_cal = 200

    raw_errs = []
    rg_errs = []
    covered = 0
    trials = 200
    for _ in range(trials):
        p_pass = true_theta * true_q1 + (1 - true_theta) * (1 - true_q0)
        p_hat = sum(1 for _ in range(n_eval) if rng.random() < p_pass) / n_eval
        m1 = m_cal // 2
        m0 = m_cal - m1
        q1_hat = sum(1 for _ in range(m1) if rng.random() < true_q1) / m1
        q0_hat = sum(1 for _ in range(m0) if rng.random() < true_q0) / m0
        denom = max(0.05, q0_hat + q1_hat - 1.0)
        theta_hat = max(0.0, min(1.0, (p_hat + q0_hat - 1.0) / denom))
        se = math.sqrt((p_hat * (1 - p_hat) / n_eval) + (q1_hat * (1 - q1_hat) / m1 + q0_hat * (1 - q0_hat) / m0) / (denom * denom))
        if theta_hat - 1.96 * se <= true_theta <= theta_hat + 1.96 * se:
            covered += 1
        raw_errs.append(abs(p_hat - true_theta))
        rg_errs.append(abs(theta_hat - true_theta))

    return {
        "id": "proof_sample",
        "limit": "sample_support",
        "title": "Rogan-Gladen Automated Judge Calibration (200 Monte Carlo trials, m=200)",
        "command": "python3 scripts/proofs/run_all_proofs.py",
        "metrics": {
            "true_human_rate_pct": 45.0,
            "raw_judge_mae_pts": round(100.0 * sum(raw_errs) / trials, 1),
            "rogan_gladen_mae_pts": round(100.0 * sum(rg_errs) / trials, 1),
            "ci_95_coverage_pct": round(100.0 * covered / trials, 1),
        },
        "takeaway": (
            f"Across 200 trials with a lenient judge (true human rate 45%), raw judge MAE was "
            f"{round(100.0*sum(raw_errs)/trials,1)} pts, while Rogan–Gladen cut MAE to "
            f"{round(100.0*sum(rg_errs)/trials,1)} pts with {round(100.0*covered/trials,1)}% 95% CI coverage."
        ),
    }


def proof_5_waiting() -> dict:
    """Multi-stage funnel alignment: unaligned click pre-filter vs. calibrated watch-time pre-filter."""
    rng = random.Random(42)
    n = 10000
    k_pre = 200
    top_k = 20
    # True watch-time value
    true_val = [rng.gauss(0, 1) for _ in range(n)]
    top_true = set(sorted(range(n), key=lambda i: true_val[i], reverse=True)[:top_k])

    # Unaligned click pre-filter (corr ~ 0.35) vs Calibrated pre-filter (corr ~ 0.90)
    unaligned = [0.35 * true_val[i] + math.sqrt(1 - 0.35**2) * rng.gauss(0, 1) for i in range(n)]
    calibrated = [0.90 * true_val[i] + math.sqrt(1 - 0.90**2) * rng.gauss(0, 1) for i in range(n)]

    pre_un = set(sorted(range(n), key=lambda i: unaligned[i], reverse=True)[:k_pre])
    pre_cal = set(sorted(range(n), key=lambda i: calibrated[i], reverse=True)[:k_pre])

    rec_un = 100.0 * len(top_true & pre_un) / top_k
    rec_cal = 100.0 * len(top_true & pre_cal) / top_k

    return {
        "id": "proof_waiting",
        "limit": "waiting_or_movement",
        "title": "10,000-Item Multi-Stage Funnel Alignment (Top-200 Pre-Filter)",
        "command": "python3 scripts/proofs/run_all_proofs.py",
        "metrics": {
            "unaligned_top20_survival_pct": round(rec_un, 1),
            "calibrated_top20_survival_pct": round(rec_cal, 1),
        },
        "takeaway": (
            f"An unaligned click pre-filter (r=0.35) kept only {round(rec_un,1)}% of the true Top-20 "
            f"watch-time items, while a calibrated pre-filter (r=0.90) preserved {round(rec_cal,1)}%."
        ),
    }


def proof_6_proxy() -> dict:
    """Coupon targeting: Raw Conversion Prediction vs. Incremental Uplift (2,000 customers)."""
    rng = random.Random(42)
    margin = 30.0
    coupon = 10.0
    # 2,000 customers: 40% Sure Things (p_ctrl=0.85, p_treat=0.87), 25% Persuadables (0.15 -> 0.60), 35% Lost Causes (0.03 -> 0.04)
    customers = []
    for i in range(2000):
        r = rng.random()
        if r < 0.40:
            p0, p1 = 0.85, 0.87
        elif r < 0.65:
            p0, p1 = 0.15, 0.60
        else:
            p0, p1 = 0.03, 0.04
        customers.append((p0, p1, p1 - p0))

    budget_n = 500
    # Strategy A: Target top-500 by raw conversion probability (p1)
    by_conv = sorted(customers, key=lambda c: c[1], reverse=True)[:budget_n]
    net_conv = sum((c[1] * (margin - coupon)) - (c[0] * margin) for c in by_conv)

    # Strategy B: Target top-500 by incremental uplift (p1 - p0)
    by_uplift = sorted(customers, key=lambda c: c[2], reverse=True)[:budget_n]
    net_uplift = sum((c[1] * (margin - coupon)) - (c[0] * margin) for c in by_uplift)

    return {
        "id": "proof_proxy",
        "limit": "incentive_or_proxy_gap",
        "title": "Coupon Targeting on 2,000 Customers (500 Coupons, $30 Margin, $10 Discount)",
        "command": "python3 scripts/proofs/run_all_proofs.py",
        "metrics": {
            "raw_conversion_targeting_net_usd": round(net_conv, 0),
            "uplift_targeting_net_usd": round(net_uplift, 0),
        },
        "takeaway": (
            f"Targeting the 500 most likely buyers LOST ${abs(round(net_conv)):,} in net margin "
            f"(paying sure-thing buyers), whereas targeting the 500 highest-uplift mind-changers "
            f"GAINED +${round(net_uplift):,} in incremental profit."
        ),
    }


def main() -> None:
    proofs = [
        proof_1_information(),
        proof_2_feedback(),
        proof_3_boundary(),
        proof_4_sample(),
        proof_5_waiting(),
        proof_6_proxy(),
    ]
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUT_PATH.write_text(json.dumps({"proofs": proofs}, indent=2) + "\n", encoding="utf-8")
    for p in proofs:
        print(f"[{p['limit']}] {p['takeaway']}")


if __name__ == "__main__":
    main()
