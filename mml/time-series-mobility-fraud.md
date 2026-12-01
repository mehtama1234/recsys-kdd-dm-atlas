# Why do yesterday's patterns fail when traffic, weather, or fraudsters shift?

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** past, shift, late, ring, trace, fresh

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** How can forecasting, mobility, fraud, and cloud-monitoring systems stay accurate when the world shifts faster than confirmed labels arrive?

Frozen patterns go stale when habits, routes, or scammers shift while true outcomes arrive days or weeks late. Adapting historical lookup to how steady a series is, tracing real links across accounts or services, and watching live streams for shifts keeps decisions aligned with today.

## 5-Rung Why-Ladder (Fundamental Limit: `feedback_or_delay`)
1. **What changed:** Temporal mining combines stationarity-aware retrieval (SARAF), external multi-domain forecasting libraries (QuiZSF), streaming drift detectors, relational fraud-ring graphs, and distributed trace+log AIOps root-cause analysis.
2. **Why it helps:** Adapting retrieval diversity to stationarity avoids repeating stale windows during regime shifts, while shared device/payment graphs and call traces localize novel fraud rings and upstream cloud faults before labeled examples accumulate.
3. **Why that matters:** Temporal and adversarial domains hit a feedback_or_delay limit: future demand, confirmed chargebacks, and cascading outages reveal ground truth late, while adversaries and external shocks constantly break past stationary assumptions.
4. **Simple picture:** When one house circuit breaker trips and ten lamps go dark, tracing the wiring back to the breaker box finds the single fault instead of repairing ten working lamps.
5. **What would disprove it:** Test forecasters and fraud detectors strictly forward in time (rolling-origin / out-of-time splits) across an external shock or novel scam wave; if performance collapses compared to a random historical split, the model memorized stationary past noise.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** A sailor checking wind shifts every minute to trim the sail, without over-steering on every random two-second ripple.
- **Where the analogy breaks:** A sailor feels wind immediately, whereas confirmed fraud chargebacks or 30-day churn labels arrive weeks after a shift starts, and destroyed roads during real disasters break normal spatial maps.
- **Boundary / counterexample:** Purely historical time-series shapes cannot foresee unannounced external shocks without exogenous event inputs; aggressive streaming updates faster than label delay can over-react to noisy short-term clicks.
- **Transfer puzzle:** A cloud team trains a crash classifier only on last year's error messages, and when a new database memory leak slows down the site, the classifier blames the healthy frontend gateway that logged timeout errors. *Why did log-only classification fail, and what structural signal fixes it?*
  - *Strong answer:* Cascading timeouts create noisy downstream symptoms while novel faults lack past labels (feedback_or_delay + information limits); combining distributed call-trace topology with logs localizes the upstream database leak.
  - *Common misconception:* Believes training on more historical frontend timeout logs will teach a classifier to catch unseen backend leaks.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **Stationarity-Aware Retrieval (SARAF)** (adjusting match-vs-mix based on how steady a series is), **External Zero-Shot Retrieval Base (QuiZSF)** (borrowing wave shapes from a 27-dataset outside library), **Distributed Trace Root-Cause Analysis** (following the call chain past cascading alarms to the first fault)
- **Source:** `research/deep-surveys/time-series-mobility-fraud.md` (SHA-256: `6b49a8b55e7fc2d8…`)
- **What proof does not establish:** Simulated GPS-masking trajectory benchmarks do not prove safety during real physical disasters without independent local map and sensor validation.
