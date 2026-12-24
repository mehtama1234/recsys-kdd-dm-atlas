# AGENTS.md — Plain-Language & First-Principles Standard

Every research summary, synthesis, brief, or site page added or edited in this repository must follow the **First-Principles Research + Mental-Model-Lab (MML)** standard:

## 1. Evidence Pinning First
- Pin every brief to an exact source path or URL, its SHA-256 hash (for local files), and its honest `inspection_scope` (`selected_sections_read`, `complete_source_read`, or `unavailable`).
- Never invent numbers, paper titles, benchmark results, or claims.
- Keep `review_status: "draft_awaiting_meaning_review"` and `claims_allowed: false` on all generated drafts until a human completes meaning review.

## 2. 5-Rung Why-Ladder (No Circular "Why" Answers)
Every technical explanation must climb all five rungs until it hits one of the six fundamental limits (`information`, `waiting_or_movement`, `feedback_or_delay`, `sample_support`, `boundary_constraint`, `incentive_or_proxy_gap`):
1. **What changed** — The exact method or design change.
2. **Why it helps** — The immediate mechanism. Never use circular result-words (*more robust, more efficient, works better, better performance, higher accuracy, more scalable*).
3. **Why that matters** — Which of the six fundamental limits it removes or relaxes.
4. **Where you see it** (field `simple_picture`) — The real mechanism in a real situation: who does what, in which product, and what happens because of it. Never an analogy or a comparison to something else.
5. **Disproof test** — The exact test or condition that would show the explanation is wrong.

## 3. MML 3-Layer Plain-Language Contract (Everyday Words First)
- **Layer 1 (Everyday Words First):** Start from an everyday puzzle. State the plain answer and the answer-changing condition using 4–6 declared ordinary words. Zero technical jargon, zero marketing clichés (*revolutionary, paradigm shift, state-of-the-art, holistic, unlocks, seamless, game-changer, synergy*), and average sentence length <= 26 words.
- **Layer 2 (Real Example, Limits & Transfer):** Give a real situation where an ordinary reader meets the real mechanism or its effect (field `familiar_situation`). Never use an analogy or a comparison to another field. State plainly what this example does **not** show, or where the mechanism stops holding (field `what_analogy_does_not_preserve`). Include one unfamiliar transfer puzzle with `strong / partial / misconception` rubric anchors.
- **Layer 3 (Precise Terms & Evidence Boundaries):** Attach technical terms only after the everyday meaning is clear, anchor every term to its plain meaning, and state exact evidence boundaries.
