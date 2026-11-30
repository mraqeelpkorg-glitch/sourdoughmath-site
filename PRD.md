# Product Requirements Document (PRD) — SourdoughCraftMath

**Project:** SourdoughCraftMath — Precision Sourdough Hydration, Baker's Percentage & Starter Suite  
**Repository:** `sourdoughmath-site`  
**Operating System:** [Google SEO Agent Operating System](https://github.com/mraqeelpkorg-glitch/google-seo-agent-operating-system)  
**Evidence Standard:** Strict Tagging (`[GOOGLE-DOCUMENTED]`, `[THIRD-PARTY-DATA]`, `[SERP-OBSERVATION]`)  
**Deployment Target:** Cloudflare Pages (Production SSG)  

---

## 1. Executive Summary & Market Analysis

### 1.1 The Baker's Calculation Dilemma
Artisan sourdough baking requires strict mathematical discipline. Unlike commercial yeasted sandwich bread, wild yeast fermentation and open crumb structure rely on exact baker's percentages, flour protein absorption capacities, and water temperature calibration:
1. **The Hidden Starter Hydration Fallacy:** Sourdough starter at 100% hydration consists of equal weights flour and water. Failing to account for starter water inflates true dough hydration by 2% to 4%, turning structured dough into a slack pancake.
2. **Desired Dough Temperature (DDT) Omission:** Fermentation speed doubles with every 10°F rise in dough temperature. Calculating water temperature relative to ambient room and dry flour temperature is mandatory for repeatable 78°F bulk fermentation.

### 1.2 Live Ahrefs Verified Search Demand `[THIRD-PARTY-DATA]`
* `sourdough calculator`: **KD 4 (Easy)**, US 2,100 – 2,600/mo, Global 3,400/mo, TP 1,800.
* `sourdough hydration calculator`: **KD 3 (Easy)**, US 1,400/mo (Forecast 2,300), Global 2,200/mo, TP 1,100.
* `sourdough starter calculator`: **KD 2 (Easy)**, US 1,000/mo, Global 1,400/mo, TP 800.
* `sourdough ratio calculator`: **KD 0 (Super Easy)**, US 600/mo, Global 800/mo, TP 500.
* `bakers percentage calculator`: **KD 4 (Easy)**, US 450/mo, Global 700/mo, TP 400.
* `sourdough hydration chart`: **KD 2 (Easy)**, US 450/mo, Global 600/mo, TP 350.

Top competitor `sourdoughcalculator.info` holds Google position #1 across the entire cluster with a Domain Rating of only **DR 6** and a **single-page static site** (`[SERP-OBSERVATION]`).

---

## 2. Core Architectural Principles (`[GOOGLE-DOCUMENTED]`)

1. **100% Pre-rendered SSG:** Pure HTML5 and vanilla JavaScript compiled via Python with zero hydration delays.
2. **Above-the-Fold People-First Utility:** Instant interactive calculation views within `0px to 600px` viewport. Zero recipe-blog biographical filler.
3. **Truthful Sitemaps & `norm_hash`:** Masked daily baking tips prevent fake `lastmod` timestamps.
4. **IndexNow Instant Discovery:** Automated pings to Bing and IndexNow endpoints on real content mutations.
5. **Rigorous SEO Quality Gates:** 100% pass rate in `tests/test_seo_gates.py` for canonical URLs, title/meta lengths, schema, and headings.

---

## 3. Mathematical Foundations

### 3.1 True Hydration Formula (Including Starter)
$$\text{Flour}_{\text{starter}} = \frac{W_{\text{starter}}}{2}, \quad \text{Water}_{\text{starter}} = \frac{W_{\text{starter}}}{2}$$
$$\text{Total Flour} = W_{\text{flour}} + \text{Flour}_{\text{starter}}$$
$$\text{Total Water} = W_{\text{water}} + \text{Water}_{\text{starter}}$$
$$\mathbf{\text{True Hydration \%}} = \left( \frac{\text{Total Water}}{\text{Total Flour}} \right) \times 100$$

### 3.2 Desired Dough Temperature (DDT) Water Formula
$$\text{Water Temp} = (3 \times \text{DDT}) - (\text{Room Temp} + \text{Flour Temp} + \text{Friction Factor})$$

---

## 4. Site Architecture & URL Mapping

| URL Slug | Page Type | Primary Target Keyword | Ahrefs KD | Monthly US Vol |
|---|---|---|---|---|
| `/` | Master Hub / Loaf Suite | `sourdough calculator`, `sourdough hydration calculator` | **KD 3–4** | **3,500 / mo** |
| `/calculators/bakers-percentage-calculator/` | Professional Tool | `bakers percentage calculator`, `baker percentage` | **KD 4** | **450 / mo** |
| `/calculators/sourdough-starter-feeding-calculator/` | Maintenance Tool | `sourdough starter calculator`, `starter feeding ratio` | **KD 2** | **1,000 / mo** |
| `/calculators/desired-dough-temperature-calculator/` | Fermentation Tool | `desired dough temperature calculator`, `ddt calculator` | **KD 1** | **250 / mo** |
| `/charts/sourdough-hydration-guide/` | Visual Spectrum Matrix | `sourdough hydration chart`, `sourdough hydration guide` | **KD 2** | **450 / mo** |
| `/charts/flour-absorption-and-protein-matrix/` | Technical Reference | `flour absorption chart`, `bread flour protein percentage` | **KD 1** | **200 / mo** |
| Supporting (`/about/`, `/contact/`, `/privacy/`, `/terms/`) | Studio Trust | Google Search Central E-E-A-T Quality Signals | — | Required |
