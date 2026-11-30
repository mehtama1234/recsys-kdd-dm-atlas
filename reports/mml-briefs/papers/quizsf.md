# QuiZSF: External Retrieval Under Two Zero-Shot Forecasting Protocols (WWW 2026)

> **Status:** `draft_awaiting_meaning_review` · **Claims allowed:** `false` · **Kind:** `research_paper` · **ID:** `research_paper:quizsf`

## Provenance

- **Source:** `../recsys-kdd-research/papers/quizsf-review.md`
- **SHA-256:** `4c5aff8e82db55b06ad1adf1680a345dc7af07783934a6db53861c00d0f4de1e`
- **Inspection scope:** `selected_sections_read`
- **Sections inspected:** Full-paper review card recsys-kdd-research/papers/quizsf-review.md (17 non-empty lines).

## 5-Rung Why-Ladder

1. **What changed:** QuiZSF pairs a numerical time-series backbone (TTM-Base trained on 38.7M points) with an external retrieval base of 27 datasets (34M–143M points across 7 domains) under two distinct zero-shot protocols.
2. **Why it helps:** Retrieving matching historical shapes from a large external library supplies forecasting context for held-out datasets without fine-tuning on the target dataset.
3. **Why that matters (`sample_support`):** Zero-shot forecasting hits a sample_support limit: target series have zero local training data, so performance depends heavily on how large and domain-relevant the external retrieval library is — and what 'zero-shot' actually means.
4. **Simple picture:** Solving a brand-new puzzle with no practice rounds by looking up similar solved puzzles inside a 27-volume reference library.
5. **Disproof test:** Test QuiZSF on a held-out domain completely absent from its 7-domain retrieval library and inspect unresolved windowing/retrieval choices; if gains vanish when the library lacks domain neighbors, zero-shot strength came from library overlap.

## MML Layer 1 — Everyday Words First

- **Declared everyday words (6):** `library`, `past`, `new`, `match`, `size`, `rules`

**Question & purpose:** How does a forecaster predict a brand-new data collection it was never trained on, and what does 'blind' really mean there?

**Plain answer:** It searches a huge outside library of past time series to find matching wave shapes and borrows them for the new series. That means predicting without local training still depends heavily on what sits inside that outside library.

**Answer-changing condition:** External lookup helps when the library holds similar wave shapes from related fields. If the new series behaves unlike anything in the library, lookup cannot rescue it.

## MML Layer 2 — Analogy, Boundary & Transfer

**Familiar situation:** Diagnosing a rare engine noise without ever owning that car model by searching a giant archive of recorded engine sounds.

**What the analogy does not preserve:** Archive audio clips are clearly labeled by engine type, whereas QuiZSF's two zero-shot protocols differ in pre-training data and leave several windowing/retrieval choices to verify.

**Transfer puzzle:** A team assumes 'zero-shot retrieval forecasting' requires zero domain coverage in the retrieval database and applies it to a brand-new physical sensor type. What limit will they hit?

- **Strong:** Zero-shot retrieval overcomes zero target training data (sample_support) by borrowing from an external library (34M–143M points); if the library lacks analogous domain patterns, retrieval cannot supply valid matches.
- **Partial:** Notes the library needs similar data without clarifying the two zero-shot protocol boundaries.
- **Misconception:** Treats 'zero-shot' as magic generalization independent of external library composition.

## MML Layer 3 — Precise Terms & Evidence Boundaries

### Precise Terms Anchored to Plain Meanings

- **External Retrieval Forecasting** — *borrowing matching shapes from a 27-dataset library*: Conditioning zero-shot time-series predictions on retrieved historical windows from a 34M–143M point reference base.
- **Zero-Shot Protocol Boundary** — *defining exactly what data was held out*: Separating no-target-fine-tuning from external pre-training and retrieval-base domain overlap.

### Supported Evidence (Pinned to Source)

- Audited full-paper review card: QuiZSF: external retrieval under two zero-shot protocols (WWW 2026).
- Pinned review source: recsys-kdd-research/papers/quizsf-review.md.

### Boundaries & Limits

- Findings and qualifications come from the audited full-paper inspection in recsys-kdd-research; no experiments or code were re-executed.
- Keep review_status='draft_awaiting_meaning_review' and claims_allowed=false until human meaning review.
