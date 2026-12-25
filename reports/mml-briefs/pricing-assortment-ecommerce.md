# Pricing, Assortment & E-Commerce Conversion

> **Status:** `draft_awaiting_meaning_review` · **Claims allowed:** `false` · **Kind:** `conference_topic` · **ID:** `conference_topic:pricing-assortment-ecommerce`

## Provenance

- **Source:** `reports/pillars/causal-auctions-ads-marketplaces.md`
- **SHA-256:** `33826074eaf867f9f11b1b75f749a3180f78e79b669483e268194f9151492d45`
- **Inspection scope:** `selected_sections_read`
- **Sections inspected:** Pillar overview and 'Pricing, Assortment & E-Commerce Conversion' section in reports/pillars/causal-auctions-ads-marketplaces.md (114 records, Scaling / Productionizing, Industry-Led).

## 5-Rung Why-Ladder

1. **What changed.** E-commerce rankers model price elasticity, multi-step conversion funnels (click → cart → purchase → non-return), and fine-grained SKU assortment instead of optimizing raw product clicks.
2. **Why it helps.** Distinguishing curiosity clicks from real purchase willingness and accounting for total price (including fees and shipping) aligns ranking with net completed transactions and customer satisfaction.
3. **Why that matters (a gap between the measure and the goal).** Retail ranking hits a gap between the measure and the goal. Cheap-looking or clickbait listings draw high click rates, but fail to convert or lead to many returns. Their clicks are far from their true purchase value.
4. **Where you see it.** A clothing site sees that a flashy $500 jacket gets many clicks but few sales. Its ranking tracks each step: click, add to cart, purchase, and no return. It also counts the full price, including fees and shipping. Products that people buy and keep move up. Products that only draw curious clicks move down.
5. **Disproof test.** Track post-purchase return rates, host/seller acceptance, and net bookings alongside click-through rate. If a ranker boosts clicks while net completed orders or trip quality drop, the funnel proxy points the wrong way.

## MML Layer 1 — Everyday Words First

- **Declared everyday words (6).** `click`, `buy`, `price`, `keep`, `window`, `fit`

**Question & purpose.** Why do online stores get hurt if they rank products only by how many people click on them?

**Plain answer.** People click flashy items out of curiosity without planning to buy. Others buy, then return items when hidden fees or poor fit disappoint them. Ranking by real price fit and orders people keep shows buyers what they actually want.

**Answer-changing condition.** Ranking on every step matters when buying is rarer and costlier than a click. If every click already is a finished action, click rate is close enough.

## MML Layer 2 — Real Example, Limits & Transfer

**Where you see it.** You browse a home-rental site and see a low nightly price. At checkout a large cleaning fee appears, and you close the tab. Many guests do the same. These listings get lots of views but almost no completed bookings.

**What this example does not show.** In travel and durable goods, such as Airbnb stays or furniture, true satisfaction feedback arrives weeks or months after checkout. The ranking must act long before it learns whether buyers were happy.

**Transfer puzzle.** An e-commerce ranker adds a strong boost for high-click-rate items and sees clicks jump 14%, while completed purchases fall 3% and returns rise. What caused the split?

- **Strong.** Clicks are a weak proxy for completed, kept purchases (a gap between the measure and the goal). Optimizing clicks promotes curiosity-bait or mispriced items instead of price-elastic, high-conversion, low-return SKUs.
- **Partial.** Notes clicks don't equal purchases without connecting it to price elasticity and post-purchase return signals.
- **Misconception.** Assumes higher product page clicks always translate proportionally into higher net revenue.

## MML Layer 3 — Precise Terms & Evidence Boundaries

### Precise Terms Anchored to Plain Meanings

- **Conversion Rate (CVR) & Funnel Modeling** — *tracking from click to cart to kept order*. Modeling multi-stage purchase probabilities and post-purchase quality rather than clicks alone.
- **Price Elasticity** — *how sharply buying drops as price rises*. Sensitivity of purchase probability to total displayed price, fees, and comparable alternatives.
- **Assortment / SKU Ranking** — *choosing which product variants to surface*. Selecting and ordering products across price tiers and attributes (e.g., Airbnb search ranking).

### Supported Evidence (Pinned to Source)

- The unified 2022–2026 atlas counts 114 records for Pricing, Assortment & E-Commerce Conversion. Of these, 80 are from academia, 15 from industry tracks, 17 from industrial labs and 2 from engineering blogs. The topic's share moved from 1.9% (2022–23) to 1.32% (2025–26). Velocity is 0.7x and the industry share is 29.8% (stage: Scaling / Productionizing; lead: Industry-Led).

### Exemplar papers, as recorded

- Industrial-lab & industry-track exemplars in source dossier: Airbnb Search Ranking: Real-Time Personalization, Pricing Elasticity & Marketplace Conversion (KDD 2024, deployed_system); Beyond Item-Level Prediction: Fine-Grained CVR Modeling with Price SKU in E-Commerce Recommendation (WWW 2026, deep_essay); Cheaper is Better: A Discount-Aware Network for Conversion Rate Prediction in E-commerce Recommendation System (SIGIR 2026, deep_essay).
- Academic frontier exemplars in source dossier: MMRM: A Multiplex Multimodal Representation Model for Product Ranking in E-commerce Search (SIGIR 2026, deep_essay); TemporalExpertNet: Cross-Temporal Knowledge Reuse for Promotion-Aware CVR Prediction (WSDM 2026, deep_essay); Using Brand Knowledge Bases and LLM Agents to Enhance E-commerce Retailers' Catalog Quality (WSDM 2026, deep_essay).

### Boundaries & Limits

- All counts come from the unified atlas corpus, not from a complete count of every proceedings paper. The corpus joins upstream 2024–2026 conference catalogs, 2022–2025 arXiv-indexed baselines and a curated industrial registry.
- Author-reported online or benchmark gains in linked papers were not independently reproduced.

### Exemplar limits, as recorded

- Recorded exemplar limit (Airbnb Search Ranking: Real-Time Personalization, Pricing El): Long booking-to-stay lag delays ground-truth satisfaction feedback by weeks or months.
- Recorded exemplar limit (Beyond Item-Level Prediction: Fine-Grained CVR Modeling with): The abstract does not specify the price-grouping rule, feature set, dataset size, category breakdown, A/B sample size, or which outcome each online test measures. Grouping by price can discard size, color, bundle, brand,
