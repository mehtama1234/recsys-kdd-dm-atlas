#!/usr/bin/env python3
"""Lab 07: Rogan-Gladen Automated Judge Calibration & Honest 95% Confidence Intervals (200 trials)."""

from __future__ import annotations

import math
import random


def simulate() -> dict:
    rng = random.Random(42)
    true_theta, true_q1, true_q0 = 0.45, 0.90, 0.68
    n_eval, m_cal, trials = 1000, 200, 200
    raw_errs, rg_errs = [], []
    covered = 0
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

    raw_mae = round(100.0 * sum(raw_errs) / trials, 1)
    rg_mae = round(100.0 * sum(rg_errs) / trials, 1)
    cov_pct = round(100.0 * covered / trials, 1)
    assert rg_mae < raw_mae and cov_pct >= 90.0
    return {
        "lab_id": "lab07_evaluation_judges_validity",
        "topic": "evaluation-judges-validity",
        "fundamental_limit": "sample_support",
        "metrics": {
            "true_human_rate_pct": 45.0,
            "raw_lenient_judge_mae_pts": raw_mae,
            "rogan_gladen_mae_pts": rg_mae,
            "ci_95_coverage_pct": cov_pct,
        },
        "takeaway": f"Rogan–Gladen cut lenient automated-judge MAE from {raw_mae} pts down to {rg_mae} pts with {cov_pct}% empirical 95% CI coverage (m=200).",
        "passed": True,
    }


if __name__ == "__main__":
    import json
    print(json.dumps(simulate(), indent=2))
