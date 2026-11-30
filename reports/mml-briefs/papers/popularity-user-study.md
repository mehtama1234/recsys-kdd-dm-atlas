# Popularity Bias Mitigation: A User-Centric Music Study (RecSys 2024)

> **Status:** `draft_awaiting_meaning_review` · **Claims allowed:** `false` · **Kind:** `research_paper` · **ID:** `research_paper:popularity-user-study`

## Provenance

- **Source:** `../recsys-kdd-research/papers/popularity-user-study-review.md`
- **SHA-256:** `408893b235efcd7723cb753d467cf905efe4a4ffef356062a83d227c917e6322`
- **Inspection scope:** `selected_sections_read`
- **Sections inspected:** Full-paper review card recsys-kdd-research/papers/popularity-user-study-review.md (17 non-empty lines).

## 5-Rung Why-Ladder

1. **What changed:** A 40-participant user study compared RankALS, Calibrated Popularity, and FA*IR across three randomly ordered playlist tasks, finding no statistically significant direct satisfaction difference (p=0.687–0.756) while linking lower familiarity to lower satisfaction.
2. **Why it helps:** Directly asking real listeners tests whether offline popularity-debiasing gains actually feel good to humans rather than assuming lower popularity equals happier users.
3. **Why that matters (`sample_support`):** Small human studies hit a sample_support limit: with 40 participants and zero identified mainstream listeners, 'no statistically significant difference' is NOT proof of 'no harm' or lasting artist benefit.
4. **Simple picture:** Asking 40 indie-music fans to taste-test three playlists and seeing no huge complaint does not prove mainstream radio listeners will be happy or that small bands will gain lasting fans.
5. **Disproof test:** Replicate with a larger powered sample that explicitly includes mainstream listeners and tracks 14-day voluntary return plus artist discovery; if mainstream listeners drop satisfaction when familiarity falls, the null result was underpowered and sample-skewed.

## MML Layer 1 — Everyday Words First

- **Declared everyday words (6):** `small`, `proof`, `harm`, `known`, `happy`, `group`

**Question & purpose:** If a 40-person music study finds no clear drop in happiness when hiding popular songs, does that prove hiding hits is harmless?

**Plain answer:** No. A small test of 40 people with no mainstream listeners cannot prove there is no harm. In fact, less-known songs still felt less satisfying in the same study, so absence of proof is not proof of safety.

**Answer-changing condition:** A null difference only becomes reassuring when the study is large enough to catch real drops and actually includes every listener group affected.

## MML Layer 2 — Analogy, Boundary & Transfer

**Familiar situation:** Testing a spicy new recipe on 10 spice-lovers, hearing no complaints, and claiming the whole cafeteria will love it.

**What the analogy does not preserve:** Cafeteria diners give instant feedback on one meal, whereas music popularity changes also affect whether listeners return weeks later and whether niche artists gain lasting audiences.

**Transfer puzzle:** A product manager cites a 40-user niche study with p=0.70 to argue that cutting mainstream hits by 50% has zero risk to user satisfaction. What two evidence limits did they miss?

- **Strong:** Low statistical power (sample_support: n=40) means 'no detected difference' is not 'no harm', and the missing mainstream listener segment plus familiarity-satisfaction link prevent generalizing to all users.
- **Partial:** Notes 40 people is small without mentioning missing mainstream listeners or the familiarity link.
- **Misconception:** Treats a non-significant p-value (p=0.70) in a small skewed study as proof of zero user harm.

## MML Layer 3 — Precise Terms & Evidence Boundaries

### Precise Terms Anchored to Plain Meanings

- **Null Result vs. Proof of No Harm** — *failing to detect a drop does not prove zero drop*: Statistical distinction between non-significance in an underpowered sample (n=40) and established equivalence.
- **Sample Coverage Limit** — *zero identified mainstream listeners in the study*: External validity boundary preventing generalization from niche-skewed participants to mainstream audiences.

### Supported Evidence (Pinned to Source)

- Audited full-paper review card: Popularity mitigation: what did listeners experience? (RecSys 2024).
- Pinned review source: recsys-kdd-research/papers/popularity-user-study-review.md.

### Boundaries & Limits

- Findings and qualifications come from the audited full-paper inspection in recsys-kdd-research; no experiments or code were re-executed.
- Keep review_status='draft_awaiting_meaning_review' and claims_allowed=false until human meaning review.
