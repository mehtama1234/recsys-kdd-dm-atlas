# Breaking Determinism: Off-Policy Evaluation for Ad Auctions (WSDM 2026)

> **Status:** `draft_awaiting_meaning_review` · **Claims allowed:** `false` · **Kind:** `research_paper` · **ID:** `research_paper:auction-ope`

## Provenance

- **Source:** `../recsys-kdd-research/papers/auction-ope-review.md`
- **SHA-256:** `02e1482f931ed2ce33643ccdaeca671557f596d5c11499dbf170ecd3b0c1f87a`
- **Inspection scope:** `selected_sections_read`
- **Sections inspected:** Full-paper review card recsys-kdd-research/papers/auction-ope-review.md (23 non-empty lines).

## 5-Rung Why-Ladder

1. **What changed:** DPM-OPE splits auction market scores into adaptive quantile bins, estimates a non-parametric bin hazard in place of missing policy propensities for SNIPS, and clips weights at the 99th percentile.
2. **Why it helps:** Exploiting natural stochasticity in competing auction bids enables off-policy evaluation even when the platform's own bidding policy is deterministic.
3. **Why that matters (`sample_support`):** Deterministic auction policies hit a sample_support limit: standard IPS fails when the policy never randomizes its own bids, so DPM-OPE leverages market-price randomness via bin hazards — while 99th-percentile clipping trades bias for variance.
4. **Where you see it:** An ad platform enters an auction each time a page loads. Its own bidding rule is fixed: the same situation always gets the same bid. The other advertisers' bids change from one auction to the next. DPM-OPE groups the market prices into bins and measures how often each bin occurs. From that spread, the team estimates how often a different bid would have won, using only past logs.
5. **Disproof test:** Test DPM-OPE when competing bids are tightly concentrated or when weight clipping at the 99th percentile truncates large tail bids; if clipping hides rare high-value auctions, bias grows sharply.

## MML Layer 1 — Everyday Words First

- **Declared everyday words (6):** `fixed`, `rivals`, `bins`, `cap`, `chance`, `bias`

**Question & purpose:** How can you test a new ad-bidding rule on past records when the old rule always used a fixed bid?

**Plain answer:** Your own bid was fixed, but rivals' bids change from auction to auction. Grouping market prices into bins shows the chance that a different bid would have won. A cap on extreme weights keeps one rare case from swinging the estimate.

**Answer-changing condition:** This works only when rivals' bids spread widely enough to cover the prices the new rule wants to test. The cap adds some bias, and it can hide rare high-value bids.

## MML Layer 2 — Real Example, Limits & Transfer

**Where you see it:** When you load a news page or a video, an ad auction runs before the ad appears. Many advertisers bid for that one slot. The winning price shifts from one page load to the next because rival bids change. This natural spread lets a platform test a new bid rule on old records without a live trial.

**What this example does not show:** Rival bids are not fixed background noise. If a major bidder changes its rule, competitors respond and their bids shift too. The past spread of market prices then no longer describes the new market.

**Transfer puzzle:** An ad team uses DPM-OPE with 99th-percentile weight capping to evaluate a policy that bids aggressively on rare high-value holiday clicks. What risk should they watch?

- **Strong:** DPM-OPE uses market randomness to overcome deterministic-policy support limits (sample_support), but 99th-percentile weight clipping trades variance for bias and can underestimate rare high-value tail bids.
- **Partial:** Notes clipping can bias rare bids without framing deterministic logging vs. market-hazard estimation.
- **Misconception:** Assumes non-parametric bin hazards completely eliminate clipping bias and overlap limits.

## MML Layer 3 — Precise Terms & Evidence Boundaries

### Precise Terms Anchored to Plain Meanings

- **DPM-OPE (Bin-Hazard SNIPS)** — *using rival bid randomness when your own bidder is fixed*: Estimating effective propensities from adaptive quantile bins of competing market scores.
- **Weight Clipping (99th Percentile)** — *capping extreme reweighting ratios*: Variance-reduction cap that introduces downward bias on rare high-weight tail events.

### Supported Evidence (Pinned to Source)

- Audited full-paper review card: Breaking Determinism: auction OPE (WSDM 2026).
- Pinned review source: recsys-kdd-research/papers/auction-ope-review.md.

### Boundaries & Limits

- Findings and qualifications come from the audited full-paper inspection in recsys-kdd-research; no experiments or code were re-executed.
- Keep review_status='draft_awaiting_meaning_review' and claims_allowed=false until human meaning review.
