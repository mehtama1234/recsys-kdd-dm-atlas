# Misinformation, Manipulation & Social Dynamics

> **Status:** `draft_awaiting_meaning_review` · **Claims allowed:** `false` · **Kind:** `conference_topic` · **ID:** `conference_topic:misinformation-manipulation-social`

## Provenance

- **Source:** `reports/pillars/trust-safety-privacy-fairness.md`
- **SHA-256:** `29b9b18ae631a3ecebb16e6240f4605c88a29702e69313554fe526a5b6f38562`
- **Inspection scope:** `selected_sections_read`
- **Sections inspected:** Pillar overview and 'Misinformation, Manipulation & Social Dynamics' section in reports/pillars/trust-safety-privacy-fairness.md (45 records, Plateauing, Academia-Led).

## 5-Rung Why-Ladder

1. **What changed.** Verification and social-integrity pipelines combine multi-step evidence retrieval, claim decomposition, and social-cascade network analysis instead of judging isolated posts from surface writing style alone.
2. **Why it helps.** Checking atomic sub-claims against credible external evidence and spotting coordinated amplification networks catches plausible, fluent fabrications that style-only classifiers miss.
3. **Why that matters (missing information).** Misinformation detection hits a limit of missing information. Modern synthetic or edited rumors look the same in style as real news. So truth cannot be judged from text style alone, without outside evidence and provenance.
4. **Where you see it.** A post claims a store is giving away $100 gift cards, and 500 identical copies appear within minutes. The writing looks polished and real. A checking system splits the post into single claims. It searches the store's official pages for proof. It also notices that brand-new accounts posted the copies at the same time. Both signals mark the post as fake.
5. **Disproof test.** Test a fact-checker on new breaking events with conflicting early reports and adversarial paraphrases. If accuracy collapses outside static benchmark datasets (CHEF/HOVER), the verifier relies on quirks of the datasets rather than grounded evidence.

## MML Layer 1 — Everyday Words First

- **Declared everyday words (6).** `check`, `proof`, `spread`, `fake`, `source`, `crowd`

**Question & purpose.** Why can't a detector spot fake news just by reading how a post is written?

**Plain answer.** False claims can be written in calm, polished language that reads the same as real reporting. Checking each claim against trusted sources gives real proof. Watching for coordinated fake crowds shows how a lie spreads.

**Answer-changing condition.** Source checking works when reliable evidence exists. During fast-breaking events, verified facts do not exist yet. Automated labels then go wrong and need clear notes about uncertainty.

## MML Layer 2 — Real Example, Limits & Transfer

**Where you see it.** A person sees a shocking screenshot shared widely on social media. They look up the original official announcement. They also notice five brand-new accounts posted the exact same wording at the same second.

**What this example does not show.** Automated checkers struggle with sarcasm. They also struggle when trusted sources disagree or update their reports over time. Early in breaking news, no settled source exists to check against.

**Transfer puzzle.** A social platform trains a rumor detector on 2023 clickbait headlines and deploys it in 2026 against fluent LLM-written health misinformation; detection recall plunges. Why?

- **Strong.** Text style alone cannot separate truth from fluent fabrication (a limit of missing information). Verification requires multi-step external evidence retrieval and coordinated-propagation signals rather than surface style classifiers.
- **Partial.** Notes LLM text looks more polished without proposing evidence retrieval or cascade checks.
- **Misconception.** Thinks training a larger style-only text classifier will reliably separate true from false claims without external evidence.

## MML Layer 3 — Precise Terms & Evidence Boundaries

### Precise Terms Anchored to Plain Meanings

- **Multi-Step Evidence Retrieval & Verification** — *breaking a claim apart and checking trusted sources*. Decomposing complex claims into verifiable sub-claims, retrieving credible evidence, and checking entailment.
- **Coordinated Amplification / Cascade Analysis** — *spotting fake crowds pushing the same post*. Detecting synchronized bot or astroturfing networks from temporal and structural sharing graphs.
- **Influence Maximization** — *finding key spreaders in a social network*. Selecting seed nodes in a graph to maximize or contain information diffusion.

### Supported Evidence (Pinned to Source)

- The unified 2022–2026 atlas counts 45 records for Misinformation, Manipulation & Social Dynamics. Of these, 43 are from academia, 1 from industry tracks, 1 from industrial labs and 0 from engineering blogs. The topic's share moved from 1.61% (2022–23) to 0.45% (2025–26). Velocity is 0.3x and the industry share is 4.4% (stage: Plateauing; lead: Academia-Led).

### Exemplar papers, as recorded

- Industrial-lab & industry-track exemplars in source dossier: MUSER: A MUlti-Step Evidence Retrieval Enhancement Framework for Fake News Detection (KDD 2023, abstract); Expert-led Debunking of Health Misinformation on TikTok (CHI 2026, title).
- Academic frontier exemplars in source dossier: Fact-Checking Strategies in Web: Lateral Navigation in the Browser Boosts Health Misinformation Detection Even Under Confirmation Bias (WWW 2026, deep_essay); A Fact-Checking Framework with Denoising Evidence Retrieval and LLM-Based Debate Verification (WWW 2026, deep_essay); DHOW-MiLLA: Joint Workshop on Diffusion of Harmful Content on Online Web and Countering Misinformation in the Age of LLMs and Agents (WWW 2026, deep_essay).

### Boundaries & Limits

- All counts come from the unified atlas corpus, not from a complete count of every proceedings paper. The corpus joins upstream 2024–2026 conference catalogs, 2022–2025 arXiv-indexed baselines and a curated industrial registry.
- Author-reported online or benchmark gains in linked papers were not independently reproduced.
