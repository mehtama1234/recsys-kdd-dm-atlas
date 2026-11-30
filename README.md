# RecSys, KDD & Data Mining Intelligence Atlas

A unified, end-to-end research & industry intelligence atlas covering **recommendation systems, knowledge discovery (KDD), search, and data mining** across **academia**, **conference industry tracks**, **industrial research labs**, and **deployed production systems** (2022–2026).

**Live Site:** https://mehtama1234.github.io/recsys-kdd-dm-atlas/

## What This Unifies

- **Upstream Academic & Review Corpora:**
  - `recsys-kdd-research` (4,396 canonical catalog records, 185 reviews including 20 full papers + 1,352 six-conference expansion records across UMAP, ECML-PKDD, ECIR, CHI, SDM, FAccT)
  - `data-mining-conferences-2026` (1,938 papers across WWW, WSDM, SIGIR, and KDD with 1,537 deep essays)
- **2022–2025 Multi-Year Baselines:** arXiv-indexed venue baselines across RecSys, KDD, WWW, WSDM, SIGIR, CIKM, and ICDM for longitudinal share & velocity tracking
- **Industrial Labs & Deployed Production Systems:** Org-tagged arXiv system papers + curated deployed production registry across 15+ labs (Meta, Google/YouTube, ByteDance, Kuaishou, Alibaba, Tencent, Netflix, Spotify, Pinterest, Amazon, LinkedIn, DoorDash, Uber, Airbnb, Snap, Meituan, Microsoft, NVIDIA)
- **One Canonical Ontology ([ontology/taxonomy.json](ontology/taxonomy.json)):** **9 Pillars** and **48 Subthemes** with explicit inclusion boundaries, eliminating the legacy `Other` bucket

## Pipeline & Verification

All core pipeline, analysis, site-build, and validation scripts use **Python 3 standard library only**:

```bash
python3 scripts/ingest/merge_upstream.py
python3 scripts/ingest/fetch_industrial_labs.py
python3 scripts/ingest/fetch_multiyear_baselines.py
python3 scripts/classify/assign_ontology.py
python3 scripts/analyze/compute_trends.py
python3 scripts/analyze/build_dossiers.py
python3 scripts/site/build_site.py
python3 scripts/validate/check_all.py
```

Validation and GitHub Pages deployment are automated in `.github/workflows/ci.yml`.
