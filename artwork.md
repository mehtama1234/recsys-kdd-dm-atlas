# Artwork

Every house drawing and chart on the site, and where it came from.

- **Reused**: taken as it is from the house kit or from another page.
- **Adapted**: a house drawing changed for this page.
- **New**: drawn for this site.

Labels follow the house rule. Charts name their source. Illustrative is used only for drawings that show no numbers.

All drawings are built in `scripts/site/house.py` with the vendored house drawing kit (`vendor/house-kit/drawkit`). Icons come from `publish/kit/glyphs/icons`.

## Landing page (`publish/index.html`)

| Drawing | Kind | Origin | Source in the code | Label | Data |
| --- | --- | --- | --- | --- | --- |
| Fig. 1 · How the atlas is put together | Isometric scene, one rust focus (the machine that merges and sorts) | New | `atlas_drawing()` | Illustrative | none: the drawing shows no numbers |
| Fig. 2 · Records per pillar, to scale | Bar chart drawn to scale | New | `bar_chart()`, `chart_figure()` | Measured | `data/trends.json` |
| Icons on the nine pillar cards | Line icons, in ink | Reused | `PILLAR_ICONS` in `scripts/site/build_site.py`; `icon()` | none: icons mark the pillar and carry no numbers | none |

## Pillar pages (`publish/pillars/*.html`, nine pages)

Each pillar page has the same three pieces, filled from that pillar's own data.

| Drawing | Kind | Origin | Source in the code | Label | Data |
| --- | --- | --- | --- | --- | --- |
| Fig. 1 · A pillar and its subthemes | Isometric scene: a cabinet with one drawer per subtheme; the largest subtheme's drawer is pulled out, the one rust focus | Adapted from the landing page's cabinet (`atlas_drawing()`) | `pillar_drawing()` | Illustrative | none shown: all drawers are the same size. The caption says the open drawer is the largest subtheme by record count and points to Fig. 2, which carries the counts from `data/trends.json` |
| Fig. 2 · Records per subtheme, to scale | Bar chart drawn to scale | Reused (the landing chart's builder) | `bar_chart()`, `chart_figure()` | Measured | `data/trends.json` |
| Pillar icon, beside the "Pillar" kicker | Line icon, in ink | Reused | `PILLAR_ICONS`; `icon()` | none | none |

| Pillar | Icon |
| --- | --- |
| Data, Graphs & Representations | nodes |
| Retrieval, Search & Ranking | lines |
| Recommender Systems & Personalization | badge |
| Foundation Models, Agents & Reasoning | chip |
| Time Series, Spatio-Temporal & Anomaly/Fraud | pulse |
| Causal Inference, Auctions, Ads & Marketplaces | question |
| Evaluation, Experimentation & Offline-to-Online | check |
| Trust, Safety, Privacy, Fairness & Governance | shield |
| Systems, Scaling & Production Infrastructure | database |

## Other pages

| Page | Drawing | Kind | Origin | Source in the code | Label | Data |
| --- | --- | --- | --- | --- | --- | --- |
| Guides (`publish/mml.html`) | Fig. 1 · The five-rung why-ladder | Isometric scene | New | `ladder_drawing()` | Illustrative | none |
| Guides | Fig. 2 · Guides per fundamental limit, to scale | Bar chart drawn to scale | New | `bar_chart()` | Measured | the packets' `fundamental_limit` field |
| Labs (`publish/labs.html`) | Fig. 1 · Small benches on one floor, one per fundamental limit | Isometric scene | New | `labs_drawing()` | Illustrative | none |
| Labs | Fig. 2 · Lab 1 proof run, bars out of 100% | Bar chart drawn to scale | New | `bar_chart()` | Simulated | `data/proofs.json`, seed 42 |
| Library (`publish/library/`) | One long shelf of documents, thick surveys to thin briefs | Isometric scene | New | `library_drawing()` | Illustrative | none |
