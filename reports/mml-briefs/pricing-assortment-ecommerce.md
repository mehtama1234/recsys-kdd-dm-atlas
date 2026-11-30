# Pricing, Assortment & E-Commerce Conversion

> **Status:** `draft_awaiting_meaning_review` · **Claims allowed:** `false` · **Kind:** `conference_topic` · **ID:** `conference_topic:pricing-assortment-ecommerce`

## Provenance

- **Source:** `reports/pillars/causal-auctions-ads-marketplaces.md`
- **SHA-256:** `33826074eaf867f9f11b1b75f749a3180f78e79b669483e268194f9151492d45`
- **Inspection scope:** `selected_sections_read`
- **Sections inspected:** Pillar overview and 'Pricing, Assortment & E-Commerce Conversion' section in reports/pillars/causal-auctions-ads-marketplaces.md (114 records, Scaling / Productionizing, Industry-Led).

## 5-Rung Why-Ladder

1. **What changed:** E-commerce rankers model price elasticity, multi-step conversion funnels (click → cart → purchase → non-return), and fine-grained SKU assortment instead of optimizing raw product clicks.
2. **Why it helps:** Distinguishing curiosity clicks from real purchase willingness and accounting for total price (including fees and shipping) aligns ranking with net completed transactions and customer satisfaction.
3. **Why that matters (`incentive_or_proxy_gap`):** Retail ranking hits an incentive_or_proxy_gap limit: cheap-looking or clickbait listings draw high click rates but fail to convert or trigger high returns, diverging sharply from true purchase value.
4. **Simple picture:** Putting a flashy $500 jacket in the store window draws lots of people inside to look, but stocking well-priced coats people actually buy and keep pays the rent.
5. **Disproof test:** Track post-purchase return rates, host/seller acceptance, and net bookings alongside click-through rate; if a ranker boosts clicks while net completed orders or trip quality drop, the funnel proxy is misaligned.

## MML Layer 1 — Everyday Words First

- **Declared everyday words (6):** `click`, `buy`, `price`, `keep`, `window`, `fit`

**Question & purpose:** Why do online stores get burned if they rank products solely by how many people click on them?

**Plain answer:** People click on flashy items out of curiosity without buying, or return items whose hidden fees or fit disappoint them. Ranking by real price fit and completed, kept orders aligns the shelf with what buyers actually want.

**Answer-changing condition:** Full-funnel ranking matters when buying is rarer and costlier than clicking. If every click already represents a finished action, click rate is close enough.

## MML Layer 2 — Analogy, Boundary & Transfer

**Familiar situation:** A home-rental host noticing that low headline prices with huge hidden cleaning fees get lots of views but almost zero completed bookings.

**What the analogy does not preserve:** A host sees bookings directly within days, whereas in travel or durable goods (like Airbnb stays or furniture), true satisfaction feedback arrives weeks or months after checkout.

**Transfer puzzle:** An e-commerce ranker adds a strong boost for high-click-rate items and sees clicks jump 14%, while completed purchases fall 3% and returns rise. What caused the split?

- **Strong:** Clicks are a weak proxy for completed, kept purchases (incentive_or_proxy_gap); optimizing clicks promotes curiosity-bait or mispriced items instead of price-elastic, high-conversion, low-return SKUs.
- **Partial:** Notes clicks don't equal purchases without connecting it to price elasticity and post-purchase return signals.
- **Misconception:** Assumes higher product page clicks always translate proportionally into higher net revenue.

## MML Layer 3 — Precise Terms & Evidence Boundaries

### Precise Terms Anchored to Plain Meanings

- **Conversion Rate (CVR) & Funnel Modeling** — *tracking from click to cart to kept order*: Modeling multi-stage purchase probabilities and post-purchase quality rather than clicks alone.
- **Price Elasticity** — *how sharply buying drops as price rises*: Sensitivity of purchase probability to total displayed price, fees, and comparable alternatives.
- **Assortment / SKU Ranking** — *choosing which product variants to surface*: Selecting and ordering products across price tiers and attributes (e.g., Airbnb search ranking).

### Supported Evidence (Pinned to Source)

- Unified 2022–2026 atlas counts for Pricing, Assortment & E-Commerce Conversion: 114 records (80 academia, 15 industry track, 17 industrial lab, 2 engineering blog); share shifted from 1.9% (2022–23) to 1.32% (2025–26) (0.7x velocity, 29.8% industry share, Scaling / Productionizing, Industry-Led).
- Industrial-lab & industry-track exemplars in source dossier: Airbnb Search Ranking: Real-Time Personalization, Pricing Elasticity & Marketplace Conversion (KDD 2024, deployed_system); Beyond Item-Level Prediction: Fine-Grained CVR Modeling with Price SKU in E-Commerce Recommendation (WWW 2026, deep_essay); Cheaper is Better: A Discount-Aware Network for Conversion Rate Prediction in E-commerce Recommendation System (SIGIR 2026, deep_essay).
- Academic frontier exemplars in source dossier: MMRM: A Multiplex Multimodal Representation Model for Product Ranking in E-commerce Search (SIGIR 2026, deep_essay); TemporalExpertNet: Cross-Temporal Knowledge Reuse for Promotion-Aware CVR Prediction (WSDM 2026, deep_essay); Using Brand Knowledge Bases and LLM Agents to Enhance E-commerce Retailers' Catalog Quality (WSDM 2026, deep_essay).

### Boundaries & Limits

- All counts reflect the unified atlas corpus (upstream 2024–2026 conference catalogs + 2022–2025 arXiv-indexed baselines + curated industrial registry) rather than an exhaustive proceedings census.
- Author-reported online or benchmark gains in linked papers were not independently reproduced.
- Recorded exemplar limit (Airbnb Search Ranking: Real-Time Personalization, Pricing El): Long booking-to-stay lag delays ground-truth satisfaction feedback by weeks or months.
- Recorded exemplar limit (Beyond Item-Level Prediction: Fine-Grained CVR Modeling with): The abstract does not specify the price-grouping rule, feature set, dataset size, category breakdown, A/B sample size, or which outcome each online test measures. Grouping by price can discard size, color, bundle, brand,
