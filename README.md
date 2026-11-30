# SourdoughCraftMath — Precision Sourdough Hydration & Baker's Percentage Suite

[![Daily SEO & Sitemap Sync](https://github.com/mraqeelpkorg-glitch/sourdoughmath-site/actions/workflows/daily-sync.yml/badge.svg)](https://github.com/mraqeelpkorg-glitch/sourdoughmath-site/actions/workflows/daily-sync.yml)
[![Truthful Lastmod Policy](https://img.shields.io/badge/SEO-Truthful%20Lastmod%20Enforced-brightgreen.svg)](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

An ultra-fast, zero-dependency, server-side rendered (SSG) mathematical calculation suite engineered for artisan sourdough bakers, micro-bakeries, and home bread enthusiasts.

Governed strictly by the [Google SEO Agent Operating System](https://github.com/mraqeelpkorg-glitch/google-seo-agent-operating-system).

---

## Architecture & Features

- **100% Pre-rendered SSG:** Pure HTML5 and vanilla JavaScript compiled via Python with zero hydration overhead.
- **Dynamic Vector Dough Gauge:** Real-time interactive SVGs showing dough hydration feel (slack vs workable vs stiff) and crumb openness.
- **Truthful Sitemaps (`norm_hash`):** Strict verification preventing fake `lastmod` timestamps on unchanged content.
- **IndexNow Integration:** Instant push notifications to Bing, Yandex, and IndexNow endpoints on truthful content updates.
- **Comprehensive Quality Gates:** 100% automated SEO test coverage (`tests/test_seo_gates.py`) validating canonicals, meta lengths, JSON-LD schemas, and heading structures.

## Local Development & Build

```bash
# Clone the repository
git clone https://github.com/mraqeelpkorg-glitch/sourdoughmath-site.git
cd sourdoughmath-site

# Run the build engine
python3 build.py

# Execute SEO Quality Gate Tests
python3 tests/test_seo_gates.py

# Preview the built site locally
cd dist && python3 -m http.server 8080
```
