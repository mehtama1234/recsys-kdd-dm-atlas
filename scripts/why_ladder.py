#!/usr/bin/env python3
"""Repeatable First-Principles 5-Rung Why-Ladder + 3-Layer MML scaffold, validator, and renderer."""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

FUNDAMENTAL_LIMITS = {
    "information",
    "waiting_or_movement",
    "feedback_or_delay",
    "sample_support",
    "boundary_constraint",
    "incentive_or_proxy_gap",
}

INSPECTION_SCOPES = {
    "selected_sections_read",
    "complete_source_read",
    "unavailable",
}

CIRCULAR_RESULT_PHRASES = [
    "more robust",
    "more efficient",
    "works better",
    "better performance",
    "higher accuracy",
    "more scalable",
]

MARKETING_CLICHES = [
    "revolutionary",
    "paradigm shift",
    "state-of-the-art",
    "holistic",
    "unlocks",
    "seamless",
    "game-changer",
    "synergy",
]

LAYER1_JARGON = [
    "embedding",
    "transformer",
    "tokenization",
    "autoregressive",
    "rq-vae",
    "codebook",
    "quantization",
    "beam search",
    "dpo",
    "hstu",
    "dlrm",
    "neural",
    "gradient",
    "softmax",
    "logit",
    "backpropagation",
    "hyperparameter",
    "encoder-decoder",
    "semantic id",
    "retrieval-rerank",
]


def sha256_source(source: str) -> str:
    p = Path(source)
    if p.exists() and p.is_file():
        return hashlib.sha256(p.read_bytes()).hexdigest()
    return hashlib.sha256(source.encode("utf-8")).hexdigest()


def avg_sentence_words(text: str) -> float:
    sents = [s.strip() for s in re.split(r"[.!?]+", text) if s.strip()]
    if not sents:
        return 0.0
    return sum(len(s.split()) for s in sents) / len(sents)


def cmd_scaffold(args: argparse.Namespace) -> None:
    packet = {
        "id": args.id,
        "title": args.title,
        "kind": args.kind,
        "review_status": "draft_awaiting_meaning_review",
        "claims_allowed": False,
        "provenance": {
            "source": args.source,
            "sha256": sha256_source(args.source),
            "inspection_scope": "selected_sections_read",
            "sections_inspected": "",
        },
        "why_ladder": {
            "what_changed": "",
            "why_it_helps": "",
            "why_that_matters": "",
            "fundamental_limit": "",
            "simple_picture": "",
            "disproof_test": "",
        },
        "mml": {
            "layer_1": {
                "everyday_words": [],
                "question_and_purpose": "",
                "layer_1_plain_answer": "",
                "answer_changing_condition": "",
            },
            "layer_2": {
                "familiar_situation": "",
                "what_analogy_does_not_preserve": "",
                "transfer": {
                    "puzzle": "",
                    "rubric": {
                        "strong": "",
                        "partial": "",
                        "misconception": "",
                    },
                },
            },
            "layer_3": {
                "precise_terms": [],
                "evidence": {
                    "supported_claims": [],
                    "boundaries_and_limits": [],
                },
            },
        },
    }
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(packet, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Scaffolded packet -> {out}")


def cmd_validate(args: argparse.Namespace) -> None:
    path = Path(args.packet)
    p = json.loads(path.read_text(encoding="utf-8"))
    errors: list[str] = []

    if p.get("review_status") != "draft_awaiting_meaning_review":
        errors.append("review_status must remain 'draft_awaiting_meaning_review' prior to human review")
    if p.get("claims_allowed") is not False:
        errors.append("claims_allowed must remain false prior to human review")

    prov = p.get("provenance") or {}
    if not prov.get("source"):
        errors.append("provenance.source is required")
    if not prov.get("sha256") or len(prov["sha256"]) != 64:
        errors.append("provenance.sha256 must be a 64-char hex digest")
    if prov.get("inspection_scope") not in INSPECTION_SCOPES:
        errors.append(f"provenance.inspection_scope must be one of {sorted(INSPECTION_SCOPES)}")

    wl = p.get("why_ladder") or {}
    for field in ("what_changed", "why_it_helps", "why_that_matters", "simple_picture", "disproof_test"):
        if not (wl.get(field) or "").strip():
            errors.append(f"why_ladder.{field} is empty")
    if wl.get("fundamental_limit") not in FUNDAMENTAL_LIMITS:
        errors.append(f"why_ladder.fundamental_limit must be one of {sorted(FUNDAMENTAL_LIMITS)}")

    wih = (wl.get("why_it_helps") or "").lower()
    for phrase in CIRCULAR_RESULT_PHRASES:
        if phrase in wih:
            errors.append(f"why_ladder.why_it_helps contains circular result phrase: '{phrase}'")

    mml = p.get("mml") or {}
    l1 = mml.get("layer_1") or {}
    ew = l1.get("everyday_words") or []
    if not (4 <= len(ew) <= 6):
        errors.append(f"mml.layer_1.everyday_words must have 4-6 words (got {len(ew)})")

    l1_text = " ".join(
        [
            l1.get("question_and_purpose") or "",
            l1.get("layer_1_plain_answer") or "",
            l1.get("answer_changing_condition") or "",
        ]
    ).strip()
    if not l1_text:
        errors.append("mml.layer_1 text fields are empty")
    l1_low = l1_text.lower()
    for cliche in MARKETING_CLICHES:
        if cliche in l1_low:
            errors.append(f"mml.layer_1 contains marketing cliche: '{cliche}'")
    for term in LAYER1_JARGON:
        if re.search(rf"\b{re.escape(term)}\b", l1_low):
            errors.append(f"mml.layer_1 contains technical jargon: '{term}'")
    avg_w = avg_sentence_words(l1_text)
    if avg_w > 26.0:
        errors.append(f"mml.layer_1 average sentence length {avg_w:.1f} words > 26.0")

    l2 = mml.get("layer_2") or {}
    if not (l2.get("familiar_situation") or "").strip():
        errors.append("mml.layer_2.familiar_situation is empty")
    if not (l2.get("what_analogy_does_not_preserve") or "").strip():
        errors.append("mml.layer_2.what_analogy_does_not_preserve is empty")
    tr = l2.get("transfer") or {}
    if not (tr.get("puzzle") or "").strip():
        errors.append("mml.layer_2.transfer.puzzle is empty")
    rubric = tr.get("rubric") or {}
    for k in ("strong", "partial", "misconception"):
        if not (rubric.get(k) or "").strip():
            errors.append(f"mml.layer_2.transfer.rubric.{k} is empty")

    l3 = mml.get("layer_3") or {}
    if not (l3.get("precise_terms") or []):
        errors.append("mml.layer_3.precise_terms must be non-empty")
    ev = l3.get("evidence") or {}
    if not (ev.get("supported_claims") or []):
        errors.append("mml.layer_3.evidence.supported_claims must be non-empty")
    if not (ev.get("boundaries_and_limits") or []):
        errors.append("mml.layer_3.evidence.boundaries_and_limits must be non-empty")

    print(
        json.dumps(
            {
                "packet": str(path),
                "fundamental_limit": wl.get("fundamental_limit"),
                "layer_1_avg_sentence_words": round(avg_w, 1),
                "errors": errors,
            },
            indent=2,
        )
    )
    if errors:
        sys.exit(1)


def cmd_render(args: argparse.Namespace) -> None:
    p = json.loads(Path(args.packet).read_text(encoding="utf-8"))
    prov = p["provenance"]
    wl = p["why_ladder"]
    l1 = p["mml"]["layer_1"]
    l2 = p["mml"]["layer_2"]
    l3 = p["mml"]["layer_3"]

    lines = [
        f"# {p['title']}",
        "",
        f"> **Status:** `{p['review_status']}` · **Claims allowed:** `{str(p['claims_allowed']).lower()}` · **Kind:** `{p['kind']}` · **ID:** `{p['id']}`",
        "",
        "## Provenance",
        "",
        f"- **Source:** `{prov['source']}`",
        f"- **SHA-256:** `{prov['sha256']}`",
        f"- **Inspection scope:** `{prov['inspection_scope']}`",
        f"- **Sections inspected:** {prov.get('sections_inspected', '—')}",
        "",
        "## 5-Rung Why-Ladder",
        "",
        f"1. **What changed:** {wl['what_changed']}",
        f"2. **Why it helps:** {wl['why_it_helps']}",
        f"3. **Why that matters (`{wl['fundamental_limit']}`):** {wl['why_that_matters']}",
        f"4. **Simple picture:** {wl['simple_picture']}",
        f"5. **Disproof test:** {wl['disproof_test']}",
        "",
        "## MML Layer 1 — Everyday Words First",
        "",
        f"- **Declared everyday words ({len(l1['everyday_words'])}):** {', '.join(f'`{w}`' for w in l1['everyday_words'])}",
        "",
        f"**Question & purpose:** {l1['question_and_purpose']}",
        "",
        f"**Plain answer:** {l1['layer_1_plain_answer']}",
        "",
        f"**Answer-changing condition:** {l1['answer_changing_condition']}",
        "",
        "## MML Layer 2 — Analogy, Boundary & Transfer",
        "",
        f"**Familiar situation:** {l2['familiar_situation']}",
        "",
        f"**What the analogy does not preserve:** {l2['what_analogy_does_not_preserve']}",
        "",
        f"**Transfer puzzle:** {l2['transfer']['puzzle']}",
        "",
        "- **Strong:** " + l2["transfer"]["rubric"]["strong"],
        "- **Partial:** " + l2["transfer"]["rubric"]["partial"],
        "- **Misconception:** " + l2["transfer"]["rubric"]["misconception"],
        "",
        "## MML Layer 3 — Precise Terms & Evidence Boundaries",
        "",
        "### Precise Terms Anchored to Plain Meanings",
        "",
    ]
    for item in l3["precise_terms"]:
        lines.append(f"- **{item['term']}** — *{item['plain_anchor']}*: {item['definition']}")
    lines.extend(["", "### Supported Evidence (Pinned to Source)", ""])
    for c in l3["evidence"]["supported_claims"]:
        lines.append(f"- {c}")
    lines.extend(["", "### Boundaries & Limits", ""])
    for b in l3["evidence"]["boundaries_and_limits"]:
        lines.append(f"- {b}")

    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")
    print(f"Rendered brief -> {out}")


def main() -> None:
    parser = argparse.ArgumentParser(description="First-principles 5-Rung Why-Ladder + MML CLI")
    sub = parser.add_subparsers(dest="cmd", required=True)

    sc = sub.add_parser("scaffold")
    sc.add_argument("--id", required=True)
    sc.add_argument("--title", required=True)
    sc.add_argument("--source", required=True)
    sc.add_argument("--kind", default="conference_topic")
    sc.add_argument("--out", required=True)

    va = sub.add_parser("validate")
    va.add_argument("packet")

    re_p = sub.add_parser("render")
    re_p.add_argument("packet")
    re_p.add_argument("--out", required=True)

    args = parser.parse_args()
    if args.cmd == "scaffold":
        cmd_scaffold(args)
    elif args.cmd == "validate":
        cmd_validate(args)
    elif args.cmd == "render":
        cmd_render(args)


if __name__ == "__main__":
    main()
