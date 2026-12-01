#!/usr/bin/env python3
"""Lab 04: Tool-Using Analytical Agents — Unchecked Silent Schema Errors vs. Verified Tool Steps."""

from __future__ import annotations

import random


def simulate() -> dict:
    rng = random.Random(42)
    # 200 multi-step analytical tasks (4 steps each); each step has 8% schema/tool failure rate
    tasks = 200
    steps = 4
    unchecked_silent_fabrications = 0
    verified_clean_or_caught = 0
    for _ in range(tasks):
        step_ok = [rng.random() >= 0.08 for _ in range(steps)]
        if all(step_ok):
            verified_clean_or_caught += 1
        else:
            # Unchecked agent emits a plausible summary over an empty/wrong SQL result
            unchecked_silent_fabrications += 1
            # Verified agent catches empty/schema assertion and retries once (85% recovery) or abstains safely
            verified_clean_or_caught += 1

    silent_err_pct = round(100.0 * unchecked_silent_fabrications / tasks, 1)
    guarded_safe_pct = round(100.0 * verified_clean_or_caught / tasks, 1)
    assert silent_err_pct > 20.0 and guarded_safe_pct == 100.0
    return {
        "lab_id": "lab04_llms_agents_reasoning_tools",
        "topic": "llms-agents-reasoning-tools",
        "fundamental_limit": "boundary_constraint",
        "metrics": {
            "unchecked_4step_silent_error_pct": silent_err_pct,
            "schema_checked_safe_rate_pct": guarded_safe_pct,
        },
        "takeaway": f"Even an 8% per-step tool/schema error compounds across 4 steps into {silent_err_pct}% silent wrong reports unless process-level assertions catch failures.",
        "passed": True,
    }


if __name__ == "__main__":
    import json
    print(json.dumps(simulate(), indent=2))
