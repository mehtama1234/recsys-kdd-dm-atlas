# Snap Spotlight & My AI: On-Device/Cloud Personalization Under Trust Constraints

> **Status:** `draft_awaiting_meaning_review` · **Claims allowed:** `false` · **Kind:** `deployed_system` · **ID:** `deployed_system:snap-spotlight-trust`

## Provenance

- **Source:** `data/industrial_production_registry.json`
- **SHA-256:** `15f079ff00536a6529164d1eec130db3a656834cb1cc943da4262a29851cd3de`
- **Inspection scope:** `selected_sections_read`
- **Sections inspected:** Registry entry #17: Snap Spotlight & Real-Time On-Device / Cloud Personalization Under Trust Constraints (https://eng.snap.com/).

## 5-Rung Why-Ladder

1. **What changed:** Snap combined privacy-respecting user signals, mobile context, and longitudinal trust studies (e.g., My AI trust-as-a-situated-state) instead of optimizing mobile engagement clicks in isolation.
2. **Why it helps:** Tracking how user trust shifts with transparency framing and ongoing use prevents short-term engagement tactics from eroding long-term comfort on personal mobile social apps.
3. **Why that matters (`boundary_constraint`):** Mobile social personalization hits a boundary_constraint limit: personal privacy norms, device limits, and situated user trust bound what signals can be used and how transparently systems must behave.
4. **Simple picture:** A close friend who remembers your preferences respectfully earns trust, while a stranger reciting private details about your day creeps you out even if the guess is accurate.
5. **Disproof test:** Measure longitudinal user trust and comfort ratings alongside engagement clicks across different transparency framings; if high engagement co-occurs with falling trust, clicks are hiding trust erosion.

## MML Layer 1 — Everyday Words First

- **Declared everyday words (6):** `trust`, `phone`, `private`, `clear`, `clicks`, `comfort`

**Question & purpose:** Why can accurate personalization on a personal mobile app still lose user trust?

**Plain answer:** On a personal phone app, how private and clear a system feels matters as much as whether a pick is accurate. Measuring user trust directly over time catches discomfort that click counts hide.

**Answer-changing condition:** Trust depends on the setting and how clearly the app explains itself. A feature that feels helpful in a public feed can feel creepy in a private chat.

## MML Layer 2 — Analogy, Boundary & Transfer

**Familiar situation:** A local shopkeeper remembering your usual coffee order feels friendly, while them knowing where you drove yesterday feels intrusive.

**What the analogy does not preserve:** Human social norms are felt immediately in a conversation, whereas mobile apps must run explicit longitudinal user studies because silent clicks never measure creepiness.

**Transfer puzzle:** A social chat assistant adds hyper-personalized memory and sees message replies rise 5% in week 1, while a survey shows 22% of users feel uncomfortable with how much it remembers. Why didn't clicks catch it?

- **Strong:** Privacy and situated trust are hard boundary_constraints that engagement clicks cannot measure; longitudinal trust studies and transparency controls are required.
- **Partial:** Notes clicks don't measure comfort without framing situated trust over time.
- **Misconception:** Assumes higher message engagement proves users trust and welcome deeper personal memory.

## MML Layer 3 — Precise Terms & Evidence Boundaries

### Precise Terms Anchored to Plain Meanings

- **Situated User Trust** — *trust that changes with context and use over time*: Treating trust as a dynamic state shaped by transparency, privacy boundaries, and interaction history rather than a static score.
- **On-Device + Cloud Split** — *keeping sensitive mobile context close to the phone*: Partitioning lightweight contextual signals on-device while running heavy candidate ranking in the cloud.

### Supported Evidence (Pinned to Source)

- System: Snap Spotlight & Real-Time On-Device / Cloud Personalization Under Trust Constraints (Snap · UMAP 2025 · Industry).
- Author-reported outcome: Informed production feed personalization and trust-calibration design on mobile social surfaces.
- Mapped canonical subtheme: trust-safety-privacy-fairness / privacy-federated-unlearning.

### Boundaries & Limits

- User trust perceptions vary widely by transparency framing and cannot be inferred from engagement clicks alone.
- Production metrics are author-reported; no independent deployment reproduction was performed.
