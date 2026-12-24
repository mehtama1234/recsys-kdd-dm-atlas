# SARAF: Stationarity-Aware Retrieval for Time-Series Forecasting (KDD 2026)

> **Status:** `draft_awaiting_meaning_review` · **Claims allowed:** `false` · **Kind:** `research_paper` · **ID:** `research_paper:saraf`

## Provenance

- **Source:** `../recsys-kdd-research/papers/saraf-review.md`
- **SHA-256:** `07542054facd1dc1fa5c7c2e460dee6cbdf133d3f190c1cdf700c0f53280f435`
- **Inspection scope:** `selected_sections_read`
- **Sections inspected:** Full-paper review card recsys-kdd-research/papers/saraf-review.md (8 non-empty lines).

## 5-Rung Why-Ladder

1. **What changed:** SARAF estimates how stationary a time series is and adapts retrieval from training windows to trade off similarity against diversity across 8 datasets and 4 horizons.
2. **Why it helps:** Stable series benefit from tight similar past matches, whereas shifting non-stationary series need broader diverse historical analogies to avoid locking onto one outdated pattern.
3. **Why that matters (`feedback_or_delay`):** Forecasting hits a feedback_or_delay limit: when a series is drifting, retrieving only the single closest past window repeats stale dynamics, so retrieval balance must adapt to stationarity.
4. **Where you see it:** A utility or a retailer forecasts a number over time, such as electricity demand or daily sales. SARAF first measures how steady the series is. When the series is steady, it pulls the closest matching past windows from training data. When the series is shifting, it pulls a wider, more varied set of past windows. This keeps the forecast from copying one outdated pattern.
5. **Disproof test:** Compare SARAF's similarity-score closeness redundancy proxy against direct candidate-to-candidate diversity measurement; if direct diversity behaves differently, the redundancy approximation needs careful interpretation.

## MML Layer 1 — Everyday Words First

- **Declared everyday words (6):** `steady`, `shift`, `past`, `match`, `mix`, `ahead`

**Question & purpose:** When forecasting from past windows, should you copy the closest matches or pull a varied mix?

**Plain answer:** When a pattern is steady, the closest past windows work well. When the pattern is shifting, a wider mix of past windows avoids getting stuck on one stale match.

**Answer-changing condition:** Balancing match and mix helps when the training history holds varied past periods. It still cannot see ahead to a brand-new shock never seen in training.

## MML Layer 2 — Real Example, Limits & Transfer

**Where you see it:** A shop forecasts next week's demand from past weeks. In a calm season, the most similar past weeks give a good guide. During a sudden change, copying the single closest past week repeats an old pattern. A varied set of past weeks covers more possible outcomes.

**What this example does not show:** SARAF does not measure how similar the candidate windows are to each other. It estimates overlap from how close their match scores to the current window are. Two windows with close scores are treated as repeats.

**Transfer puzzle:** A demand forecaster always retrieves the top-5 closest historical weeks; it excels on steady staples but breaks on shifting seasonal fashion trends. How does SARAF's idea apply?

- **Strong:** Stationarity-aware retrieval adapts similarity vs. diversity to handle shifting dynamics (feedback_or_delay), using tight matches on steady series and diverse windows on non-stationary ones.
- **Partial:** Suggests adding diversity to retrieval without conditioning it on stationarity.
- **Misconception:** Assumes retrieving only the nearest historical neighbors is always optimal for every time series.

## MML Layer 3 — Precise Terms & Evidence Boundaries

### Precise Terms Anchored to Plain Meanings

- **Stationarity-Aware Retrieval** — *adjusting match-vs-mix based on how steady a series is*: Adapting historical window retrieval diversity according to estimated time-series stationarity.
- **Similarity-Score Redundancy Proxy** — *estimating overlap from query-score closeness*: SARAF's lightweight diversity approximation (which differs from direct pairwise candidate distance).

### Supported Evidence (Pinned to Source)

- Audited full-paper review card: SARAF: stationarity-aware retrieval for forecasting (KDD 2026).
- Pinned review source: recsys-kdd-research/papers/saraf-review.md.

### Boundaries & Limits

- Findings and qualifications come from the audited full-paper inspection in recsys-kdd-research; no experiments or code were re-executed.
- Keep review_status='draft_awaiting_meaning_review' and claims_allowed=false until human meaning review.
