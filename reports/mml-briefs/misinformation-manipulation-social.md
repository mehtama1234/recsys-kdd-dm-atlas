# Misinformation, Manipulation & Social Dynamics

> **Status:** `draft_awaiting_meaning_review` · **Claims allowed:** `false` · **Kind:** `conference_topic` · **ID:** `conference_topic:misinformation-manipulation-social`

## Provenance

- **Source:** `reports/pillars/trust-safety-privacy-fairness.md`
- **SHA-256:** `29b9b18ae631a3ecebb16e6240f4605c88a29702e69313554fe526a5b6f38562`
- **Inspection scope:** `selected_sections_read`
- **Sections inspected:** Pillar overview and 'Misinformation, Manipulation & Social Dynamics' section in reports/pillars/trust-safety-privacy-fairness.md (45 records, Plateauing, Academia-Led).

## 5-Rung Why-Ladder

1. **What changed:** Verification and social-integrity pipelines combine multi-step evidence retrieval, claim decomposition, and social-cascade network analysis instead of judging isolated posts from surface writing style alone.
2. **Why it helps:** Checking atomic sub-claims against credible external evidence and spotting coordinated amplification networks catches plausible, fluent fabrications that style-only classifiers miss.
3. **Why that matters (`information`):** Misinformation detection hits an information limit: modern synthetic or edited rumors look stylistically identical to real news, so veracity cannot be determined from text style alone without external evidence and provenance.
4. **Simple picture:** A counterfeit $100 bill printed on crisp paper fools a quick glance; checking the watermark against official records and tracing who dumped 500 identical bills at once exposes the fake.
5. **Disproof test:** Test a fact-checker on newly emerging breaking events with conflicting early reports and adversarial paraphrases; if accuracy collapses outside static benchmark datasets (CHEF/HOVER), the verifier relies on dataset artifacts rather than grounded evidence.

## MML Layer 1 — Everyday Words First

- **Declared everyday words (6):** `check`, `proof`, `spread`, `fake`, `source`, `crowd`

**Question & purpose:** Why can't a detector spot fake news just by reading how a post is written?

**Plain answer:** False claims can be written in calm, polished language that looks just like real reporting. Checking each claim against trusted sources and watching for coordinated fake crowds gives real proof instead of style guesses.

**Answer-changing condition:** Source checking works when reliable evidence exists to check against. During fast-breaking events before verified facts exist, automated labels can be wrong and need clear uncertainty notices.

## MML Layer 2 — Analogy, Boundary & Transfer

**Familiar situation:** Checking a shocking viral screenshot by looking up the original official announcement and seeing whether five brand-new accounts posted the exact same wording at the same second.

**What the analogy does not preserve:** A human investigator understands sarcasm and shifting breaking news, whereas automated verifiers struggle when trusted sources themselves disagree or update over time.

**Transfer puzzle:** A social platform trains a rumor detector on 2023 clickbait headlines and deploys it in 2026 against fluent LLM-written health misinformation; detection recall plunges. Why?

- **Strong:** Text style alone cannot separate truth from fluent fabrication (information limit); verification requires multi-step external evidence retrieval and coordinated-propagation signals rather than surface style classifiers.
- **Partial:** Notes LLM text looks more polished without proposing evidence retrieval or cascade checks.
- **Misconception:** Thinks training a larger style-only text classifier will reliably separate true from false claims without external evidence.

## MML Layer 3 — Precise Terms & Evidence Boundaries

### Precise Terms Anchored to Plain Meanings

- **Multi-Step Evidence Retrieval & Verification** — *breaking a claim apart and checking trusted sources*: Decomposing complex claims into verifiable sub-claims, retrieving credible evidence, and checking entailment.
- **Coordinated Amplification / Cascade Analysis** — *spotting fake crowds pushing the same post*: Detecting synchronized bot or astroturfing networks from temporal and structural sharing graphs.
- **Influence Maximization** — *finding key spreaders in a social network*: Selecting seed nodes in a graph to maximize or contain information diffusion.

### Supported Evidence (Pinned to Source)

- Unified 2022–2026 atlas counts for Misinformation, Manipulation & Social Dynamics: 45 records (43 academia, 1 industry track, 1 industrial lab, 0 engineering blog); share shifted from 1.61% (2022–23) to 0.45% (2025–26) (0.3x velocity, 4.4% industry share, Plateauing, Academia-Led).
- Industrial-lab & industry-track exemplars in source dossier: MUSER: A MUlti-Step Evidence Retrieval Enhancement Framework for Fake News Detection (KDD 2023, abstract); Expert-led Debunking of Health Misinformation on TikTok (CHI 2026, title).
- Academic frontier exemplars in source dossier: Fact-Checking Strategies in Web: Lateral Navigation in the Browser Boosts Health Misinformation Detection Even Under Confirmation Bias (WWW 2026, deep_essay); A Fact-Checking Framework with Denoising Evidence Retrieval and LLM-Based Debate Verification (WWW 2026, deep_essay); DHOW-MiLLA: Joint Workshop on Diffusion of Harmful Content on Online Web and Countering Misinformation in the Age of LLMs and Agents (WWW 2026, deep_essay).

### Boundaries & Limits

- All counts reflect the unified atlas corpus (upstream 2024–2026 conference catalogs + 2022–2025 arXiv-indexed baselines + curated industrial registry) rather than an exhaustive proceedings census.
- Author-reported online or benchmark gains in linked papers were not independently reproduced.
