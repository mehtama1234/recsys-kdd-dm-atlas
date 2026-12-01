# Deep Survey: Why should language agents call exact tools and check middle steps instead of guessing?

> **Wave:** 1 · **Domain:** `recsys-kdd-dm-atlas` · **Fundamental Limit:** `boundary_constraint` · **Covered Records:** 1,552
> **Verified Local Sources:** `reports/pillars/foundation-models-agents-reasoning.md`, `data/trends.json`, `data/dossiers.json`, `data/industrial_production_registry.json`, `audits/mml_v2_audit.json`

## 1. Scope & Verified Corpus Counts

- **Foundation Models, Agents & Reasoning** (`reports/pillars/foundation-models-agents-reasoning.md`): **1,552** deduplicated records · Maturity: `Breakout` · Lead: `Co-Evolving` · Industry share: **17.5%** · Velocity (2025–26 vs 2022–23): **2.41x**
  - *LLM Post-Training & Alignment*: 1053 records (3.5% → 14.39%, 4.07x velocity, 18.9% industry, `Breakout`)
  - *Tool-Using & Analytical Agents*: 51 records (0.15% → 0.75%, 4.0x velocity, 33.3% industry, `Scaling / Productionizing`)
  - *Multi-Agent Coordination & Simulation*: 42 records (0.15% → 0.62%, 3.35x velocity, 4.8% industry, `Mature`)
  - *Structured Reasoning & QA*: 245 records (3.07% → 3.24%, 1.05x velocity, 13.5% industry, `Mature`)
  - *Domain & Scientific Foundation Models*: 161 records (1.9% → 2.16%, 1.13x velocity, 12.4% industry, `Mature`)

## 2. Core Mechanism & Causal Shift

- **What changed:** AI workflows combine preference post-training (RLHF/DPO), step-by-step decomposition, multi-agent critique roles, and tool-using analytical agents evaluated on both process and outcome (FDABench).
- **Why it helps:** Delegating database joins and arithmetic to deterministic tools eliminates mental calculation errors, while intermediate scratchpads spread multi-step logic across sequential passes.
- **Fundamental limit (`boundary_constraint`):** Pure next-word prediction hits a boundary_constraint limit: fixed-depth forward passes cannot reliably simulate exact database aggregation, live external state, or deep multi-step logic without external tools and verified intermediate steps.

## 3. Evidence Boundaries & Disproof Criterion

- **Boundary / counterexample:** On single-table fixed queries, a clean deterministic SQL template beats open-ended multi-turn agents in speed, cost, and reliability; multi-agent voting with identical model copies wastes compute without fixing shared blind spots.
- **What local evidence does not establish:** FDABench's automated report judge was validated against 3 experts on 200 tasks; judge reliability outside those tested task regimes remains uncertain.
- **Disproof test:** Perturb an intermediate reasoning step or return an empty database table from a renamed column; if the final answer ignores the broken middle step or fabricates '$0 revenue' without flagging the schema error, tool and reasoning checks are cosmetic.
