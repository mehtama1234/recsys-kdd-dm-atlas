#!/usr/bin/env python3
"""Compare each guide packet with an earlier version, field by field.

A plain-words rewrite may change the wording of a field, but never its numbers. For every text field
of every packet, the numbers in it (digits and number words) must be the same as in the earlier version.
It also reports sentences over 26 words.

    python3 scripts/validate/check_packet_facts.py                 # against origin/main
    python3 scripts/validate/check_packet_facts.py --ref HEAD~1
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MAX_WORDS = 26
NUMBER = re.compile(r"(?<![\w.])\d[\d,]*(?:\.\d+)?%?")
WORD_NUMBERS = ("zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen "
                "seventeen eighteen nineteen twenty thirty forty fifty sixty seventy eighty ninety hundred thousand million").split()
WORD_NUMBER = re.compile(r"\b(" + "|".join(WORD_NUMBERS) + r")\b", re.I)
# "one" used as a pronoun ("the old one", "each one") is not a number.
PRONOUN_ONE = re.compile(r"\b(?:each|every|any|no|the|this|that|which|an?|old|new|other|right|wrong|single)\s+one\b|\bone another\b", re.I)


def numbers(text: str) -> Counter:
    text = PRONOUN_ONE.sub(" ", text)
    return Counter([n.replace(",", "") for n in NUMBER.findall(text)] + [w.lower() for w in WORD_NUMBER.findall(text)])


def fields(x, path=""):
    if isinstance(x, str):
        yield path, x
    elif isinstance(x, dict):
        for k, v in x.items():
            yield from fields(v, f"{path}.{k}")
    elif isinstance(x, list):
        for i, v in enumerate(x):
            yield from fields(v, f"{path}[{i}]")


def long_sentences(text: str) -> list[str]:
    parts = re.split(r"(?:(?<=[.!?])|(?<=[.!?][\"”’']))\s+(?=[A-Z0-9\"“‘'(])", text)
    return [s for s in parts if len(s.split()) > MAX_WORDS]


# Kept as the source recorded them, so they count for facts but not for sentence length: the briefs about one
# paper or one deployed system, and the lists of exemplar papers and their limits in the topic briefs.
RECORDED_PREFIXES = ("Industrial-lab & industry-track exemplars", "Academic frontier exemplars", "Recorded exemplar limit")


def recorded(rel: str, text: str) -> bool:
    return rel.startswith(("packets/papers/", "packets/systems/")) or text.startswith(RECORDED_PREFIXES)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--ref", default="origin/main")
    ap.add_argument("paths", nargs="*", help="packet files (default: every packets/**/*.json)")
    args = ap.parse_args()
    paths = [Path(p) for p in args.paths] or sorted((ROOT / "packets").rglob("*.json"))
    changed = long = 0
    for path in paths:
        rel = path.resolve().relative_to(ROOT).as_posix()
        old = subprocess.run(["git", "show", f"{args.ref}:{rel}"], cwd=ROOT, capture_output=True, text=True)
        if old.returncode:
            continue
        before = dict(fields(json.loads(old.stdout)))
        after = dict(fields(json.loads(path.read_text())))
        for key in sorted(set(before) | set(after)):
            a, b = numbers(before.get(key, "")), numbers(after.get(key, ""))
            if a != b:
                changed += 1
                print(f"{rel}{key}: numbers differ: {sorted((a - b).elements())} -> {sorted((b - a).elements())}")
        for key, text in after.items():
            if recorded(rel, text):
                continue
            for s in long_sentences(text):
                long += 1
                print(f"{rel}{key}: long ({len(s.split())} words): {s[:110]}")
    print(f"{len(paths)} packets · {changed} fields with changed numbers · {long} sentences over 26 words")
    return 1 if changed else 0


if __name__ == "__main__":
    sys.exit(main())
