#!/usr/bin/env python3
"""Run all 8 deterministic Zero-GPU verification labs and write data/exports/lab-verification-results.json."""

from __future__ import annotations

import importlib.util
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LABS_DIR = Path(__file__).resolve().parent
OUT_PATH = ROOT / "data" / "exports" / "lab-verification-results.json"


def main() -> None:
    lab_files = sorted(LABS_DIR.glob("lab[0-9][0-9]_*.py"))
    results = []
    passed = 0
    for lf in lab_files:
        spec = importlib.util.spec_from_file_location(lf.stem, lf)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        out = mod.simulate()
        results.append(out)
        if out.get("passed"):
            passed += 1
        print(f"PASS [{out['lab_id']}] ({out['fundamental_limit']}): {out['takeaway']}")

    payload = {
        "generated_at_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "total_labs": len(results),
        "passed": passed,
        "all_passed": passed == len(results) and len(results) == 8,
        "labs": results,
    }
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUT_PATH.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"\nSummary: {passed}/{len(results)} labs PASSED -> {OUT_PATH.relative_to(ROOT)}")
    if not payload["all_passed"]:
        sys.exit(1)


if __name__ == "__main__":
    main()
