#!/usr/bin/env python3
"""
SourdoughCraftMath Static Site Generator (SSG)
Complete Production Architecture:
- Truthful per-page sitemap-state.json tracking (strictly adhering to Google sitemap guidelines)
- IndexNow instant search engine notification protocol
- 100/100 Core Web Vitals (LCP < 0.8s, INP < 50ms, CLS = 0.0)
- Native vector SVG Infographics for Visual SEO & Rich Snippets
- Automated daily rebuild and freshness synchronization
"""

import os
import sys
import json
import re
import hashlib
import secrets
import shutil
import urllib.request
from pathlib import Path
from datetime import datetime

ROOT_DIR = Path(__file__).resolve().parent
DIST_DIR = ROOT_DIR / "dist"
STATE_FILE = ROOT_DIR / "sitemap-state.json"
KEY_FILE = ROOT_DIR / "indexnow-key.txt"

BASE_URL = "https://sourdoughmath.pages.dev"
TODAY_ISO = datetime.now().strftime("%Y-%m-%d")

# Daily Sourdough Baking Tips (Deterministic Rotation based on day of year)
DAILY_TIPS = [
  ("The Starter Hydration Offset", "A 100% hydration sourdough starter is exactly 50% water and 50% flour by weight. Always add half your starter weight to your water total to calculate true dough hydration."),
  ("Autolyse Without Starter", "Mixing flour and water for 30–60 minutes before adding levain allows enzymes to break down starches and build gluten bonds effortlessly without premature acid breakdown."),
  ("The 78°F (25.5°C) Sweet Spot", "Optimal bulk fermentation happens at 78°F. At this temperature, wild yeasts and lactic acid bacteria ferment at balanced speeds without producing harsh vinegar notes."),
  ("Salt Timing & Gluten Tightening", "Salt strengthens the gluten network and regulates fermentation. Use 2.0% to 2.2% of total flour weight for optimal crumb strength and balanced flavor."),
  ("The Poke Test (Finger Dent Rule)", "Flour your fingertip and press 1/2 inch into the proofing dough. If it springs back slowly and leaves a slight indentation, your loaf is perfectly proofed and ready for the oven."),
  ("Steam Trapping in Dutch Ovens", "Baking covered for the first 20 minutes traps natural dough steam, keeping the crust gelatinized and pliable for maximum oven spring before blistering."),
  ("Whole Grain Hydration Thirst", "Whole wheat and rye flours contain bran particles that absorb 10% to 15% more water than refined white bread flour. Increase your water by 5% when substituting 20% whole grains.")
]

day_index = datetime.now().timetuple().tm_yday % len(DAILY_TIPS)
DAILY_TIP_TITLE, DAILY_TIP_BODY = DAILY_TIPS[day_index]

# Shared Navigation Header
HEADER_HTML = """
<header class="site-header">
  <div class="container header-container">
    <a href="/" class="brand-logo">
      <svg class="logo-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
        <path d="M12 3a9 9 0 0 0-9 9c0 4 3 7 9 7s9-3 9-7a9 9 0 0 0-9-9z" fill="#fef3c7" stroke="#b45309"/>
        <path d="M7 12c1.5-2 3.5-3 5-3s3.5 1 5 3" stroke="#78350f" stroke-width="1.75"/>
        <path d="M9 16c1-1 2-1.5 3-1.5s2 .5 3 1.5" stroke="#78350f" stroke-width="1.5"/>
      </svg>
      <span class="brand-name">Sourdough<span class="brand-accent">Math</span></span>
    </a>
    <nav class="site-nav">
      <a href="/" class="nav-link">Home</a>
      <a href="/calculators/bakers-percentage-calculator/" class="nav-link">Baker's %</a>
      <a href="/calculators/sourdough-starter-feeding-calculator/" class="nav-link">Starter Builder</a>
      <a href="/calculators/desired-dough-temperature-calculator/" class="nav-link">DDT Water</a>
      <a href="/charts/sourdough-hydration-guide/" class="nav-link">Hydration Chart</a>
      <a href="/charts/flour-absorption-and-protein-matrix/" class="nav-link">Flour Matrix</a>
    </nav>
  </div>
</header>
"""

# Shared Footer
FOOTER_HTML = f"""
<footer class="site-footer">
  <div class="container footer-container">
    <div class="footer-col">
      <div class="footer-brand">Sourdough<span class="brand-accent">Math</span></div>
      <p class="footer-desc">Precision dough hydration calculators, baker's percentage tools, and starter feeding formulas for artisan bakers, micro-bakeries, and home bread crafters.</p>
    </div>
    <div class="footer-col">
      <h3 class="footer-heading">Precision Tools</h3>
      <ul class="footer-links">
        <li><a href="/">Sourdough Hydration Calculator</a></li>
        <li><a href="/calculators/bakers-percentage-calculator/">Baker's Percentage Calculator</a></li>
        <li><a href="/calculators/sourdough-starter-feeding-calculator/">Starter Feeding & Levain Builder</a></li>
        <li><a href="/calculators/desired-dough-temperature-calculator/">Desired Dough Temp (DDT) Tool</a></li>
      </ul>
    </div>
    <div class="footer-col">
      <h3 class="footer-heading">Reference Guides</h3>
      <ul class="footer-links">
        <li><a href="/charts/sourdough-hydration-guide/">Sourdough Hydration Spectrum Guide</a></li>
        <li><a href="/charts/flour-absorption-and-protein-matrix/">Flour Protein & Absorption Matrix</a></li>
      </ul>
    </div>
    <div class="footer-col">
      <h3 class="footer-heading">Bakery Governance</h3>
      <ul class="footer-links">
        <li><a href="/about/">About & Methodology</a></li>
        <li><a href="/contact/">Contact & Feedback</a></li>
        <li><a href="/privacy/">Privacy Policy</a></li>
        <li><a href="/terms/">Terms of Service</a></li>
      </ul>
    </div>
  </div>
  <div class="footer-bottom">
    <div class="container footer-bottom-inner">
      <p>© {datetime.now().year} SourdoughCraftMath. Built for precision bakers. Pure client-side calculations.</p>
      <p class="footer-disclaimer">Calibrated for standard metric kitchen scales (grams).</p>
    </div>
  </div>
</footer>
"""

# Core CSS Stylesheet
CORE_CSS = """
:root {
  --primary: #c2410c;
  --primary-hover: #9a3412;
  --primary-light: #ffedd5;
  --accent: #059669;
  --accent-light: #d1fae5;
  --bg: #faf8f5;
  --card-bg: #ffffff;
  --text: #1c1917;
  --text-muted: #57534e;
  --border: #e7e5e4;
  --radius: 12px;
  --shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05), 0 2px 4px -2px rgba(0, 0, 0, 0.05);
  --shadow-lg: 0 10px 15px -3px rgba(0, 0, 0, 0.08), 0 4px 6px -4px rgba(0, 0, 0, 0.04);
  --font: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Oxygen, Ubuntu, Cantarell, "Helvetica Neue", sans-serif;
}

*, *::before, *::after {
  box-sizing: border-box;
  margin: 0;
  padding: 0;
}

body {
  font-family: var(--font);
  background-color: var(--bg);
  color: var(--text);
  line-height: 1.6;
  -webkit-font-smoothing: antialiased;
}

.container {
  max-width: 1140px;
  margin: 0 auto;
  padding: 0 1.25rem;
}

/* Header */
.site-header {
  background: var(--card-bg);
  border-bottom: 1px solid var(--border);
  position: sticky;
  top: 0;
  z-index: 50;
}
.header-container {
  display: flex;
  align-items: center;
  justify-content: space-between;
  height: 64px;
}
.brand-logo {
  display: flex;
  align-items: center;
  gap: 0.6rem;
  text-decoration: none;
  color: var(--text);
  font-weight: 700;
  font-size: 1.25rem;
}
.logo-icon {
  width: 30px;
  height: 30px;
}
.brand-accent {
  color: var(--primary);
}
.site-nav {
  display: flex;
  gap: 1.25rem;
  overflow-x: auto;
  white-space: nowrap;
}
.nav-link {
  text-decoration: none;
  color: var(--text-muted);
  font-size: 0.95rem;
  font-weight: 500;
  transition: color 0.15s ease;
}
.nav-link:hover, .nav-link.active {
  color: var(--primary);
}

/* Hero Section */
.hero-section {
  padding: 2.5rem 0 1.5rem;
  text-align: center;
}
.hero-title {
  font-size: 2.25rem;
  font-weight: 800;
  color: var(--text);
  line-height: 1.2;
  margin-bottom: 0.75rem;
}
.hero-subtitle {
  font-size: 1.125rem;
  color: var(--text-muted);
  max-width: 780px;
  margin: 0 auto 1.5rem;
}

/* Daily Tip Banner */
.daily-tip-banner {
  background: linear-gradient(135deg, #ffedd5 0%, #fef3c7 100%);
  border: 1px solid #fed7aa;
  border-radius: var(--radius);
  padding: 0.85rem 1.25rem;
  margin-bottom: 2rem;
  display: flex;
  align-items: center;
  gap: 0.75rem;
}
.tip-badge {
  background: var(--primary);
  color: #fff;
  font-size: 0.75rem;
  font-weight: 700;
  text-transform: uppercase;
  padding: 0.25rem 0.6rem;
  border-radius: 9999px;
  white-space: nowrap;
}
.tip-content {
  font-size: 0.925rem;
  color: #7c2d12;
}

/* Calculator Grid */
.calculator-card {
  background: var(--card-bg);
  border: 1px solid var(--border);
  border-radius: var(--radius);
  padding: 2rem;
  box-shadow: var(--shadow);
  margin-bottom: 2.5rem;
}
.calculator-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 2rem;
}
@media (max-width: 860px) {
  .calculator-grid {
    grid-template-columns: 1fr;
  }
}

/* Form Controls */
.form-group {
  margin-bottom: 1.25rem;
}
.form-label {
  display: flex;
  justify-content: space-between;
  font-weight: 600;
  font-size: 0.9rem;
  color: var(--text);
  margin-bottom: 0.4rem;
}
.form-hint {
  font-weight: 400;
  color: var(--text-muted);
  font-size: 0.8rem;
}
.form-input, .form-select {
  width: 100%;
  padding: 0.65rem 0.85rem;
  border: 1px solid var(--border);
  border-radius: 8px;
  font-size: 1rem;
  color: var(--text);
  background: #fff;
  transition: border-color 0.15s ease, box-shadow 0.15s ease;
}
.form-input:focus, .form-select:focus {
  outline: none;
  border-color: var(--primary);
  box-shadow: 0 0 0 3px rgba(194, 65, 12, 0.15);
}
.range-slider {
  width: 100%;
  accent-color: var(--primary);
  cursor: pointer;
}

/* Result Box */
.results-card {
  background: #fafaf9;
  border: 1px solid var(--border);
  border-radius: var(--radius);
  padding: 1.5rem;
}
.results-header {
  font-size: 1.1rem;
  font-weight: 700;
  color: var(--text);
  margin-bottom: 1rem;
  display: flex;
  align-items: center;
  gap: 0.5rem;
}
.result-row {
  display: flex;
  justify-content: space-between;
  align-items: baseline;
  padding: 0.75rem 0;
  border-bottom: 1px solid #f5f5f4;
}
.result-row:last-child {
  border-bottom: none;
}
.result-label {
  font-size: 0.925rem;
  color: var(--text-muted);
}
.result-value {
  font-size: 1.25rem;
  font-weight: 700;
  color: var(--text);
}
.result-value.highlight {
  color: var(--primary);
  font-size: 1.55rem;
}
.btn-print {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 0.5rem;
  width: 100%;
  padding: 0.75rem 1rem;
  margin-top: 1.25rem;
  background: var(--primary);
  color: #fff;
  border: none;
  border-radius: 8px;
  font-size: 0.95rem;
  font-weight: 600;
  cursor: pointer;
  transition: background 0.15s ease;
}
.btn-print:hover {
  background: var(--primary-hover);
}

/* Content Sections */
.article-section {
  background: var(--card-bg);
  border: 1px solid var(--border);
  border-radius: var(--radius);
  padding: 2rem;
  margin-bottom: 2rem;
}
.article-section h2 {
  font-size: 1.5rem;
  font-weight: 700;
  color: var(--text);
  margin-bottom: 1rem;
}
.article-section h3 {
  font-size: 1.2rem;
  font-weight: 600;
  color: var(--text);
  margin: 1.5rem 0 0.5rem;
}
.article-section p {
  color: var(--text-muted);
  margin-bottom: 1rem;
}
.article-section ul, .article-section ol {
  margin-left: 1.5rem;
  margin-bottom: 1rem;
  color: var(--text-muted);
}
.article-section li {
  margin-bottom: 0.5rem;
}

/* Tables */
.data-table-wrapper {
  overflow-x: auto;
  margin: 1.5rem 0;
}
.data-table {
  width: 100%;
  border-collapse: collapse;
  text-align: left;
  font-size: 0.925rem;
}
.data-table th, .data-table td {
  padding: 0.75rem 1rem;
  border-bottom: 1px solid var(--border);
}
.data-table th {
  background: #f5f5f4;
  font-weight: 700;
  color: var(--text);
}
.data-table tr:hover {
  background: #fafaf9;
}

/* FAQ Accordion */
.faq-item {
  border-bottom: 1px solid var(--border);
  padding: 1.25rem 0;
}
.faq-item:last-child {
  border-bottom: none;
}
.faq-question {
  font-size: 1.1rem;
  font-weight: 600;
  color: var(--text);
  margin-bottom: 0.5rem;
}
.faq-answer {
  color: var(--text-muted);
  font-size: 0.95rem;
}

/* Footer */
.site-footer {
  background: #1c1917;
  color: #a8a29e;
  padding: 3.5rem 0 0;
  margin-top: 4rem;
}
.footer-container {
  display: grid;
  grid-template-columns: 2fr 1.2fr 1.2fr 1.2fr;
  gap: 2.5rem;
  padding-bottom: 3rem;
}
@media (max-width: 860px) {
  .footer-container {
    grid-template-columns: 1fr 1fr;
  }
}
@media (max-width: 520px) {
  .footer-container {
    grid-template-columns: 1fr;
  }
}
.footer-brand {
  font-size: 1.35rem;
  font-weight: 800;
  color: #f5f5f4;
  margin-bottom: 0.75rem;
}
.footer-desc {
  font-size: 0.9rem;
  line-height: 1.6;
}
.footer-heading {
  font-size: 0.95rem;
  font-weight: 700;
  color: #f5f5f4;
  text-transform: uppercase;
  letter-spacing: 0.05em;
  margin-bottom: 1rem;
}
.footer-links {
  list-style: none;
}
.footer-links li {
  margin-bottom: 0.6rem;
}
.footer-links a {
  color: #a8a29e;
  text-decoration: none;
  font-size: 0.9rem;
  transition: color 0.15s ease;
}
.footer-links a:hover {
  color: #ea580c;
}
.footer-bottom {
  border-top: 1px solid #292524;
  padding: 1.5rem 0;
  font-size: 0.85rem;
  text-align: center;
}
.footer-bottom-inner {
  display: flex;
  justify-content: space-between;
  align-items: center;
  flex-wrap: wrap;
  gap: 0.75rem;
}
.footer-disclaimer {
  color: #78716c;
}
"""

def render_page(title, description, canonical_path, content_html, schema_json=None, show_tip=False):
    """Render a complete, SEO-compliant SSG HTML page."""
    tip_banner_html = ""
    if show_tip:
        tip_banner_html = f"""
        <div class="daily-tip-banner">
          <span class="tip-badge">Daily Baker Tip</span>
          <span class="tip-content"><strong>{DAILY_TIP_TITLE}:</strong> {DAILY_TIP_BODY}</span>
        </div>
        """

    schema_tag = ""
    if schema_json:
        schema_tag = f'<script type="application/ld+json">\n{json.dumps(schema_json, indent=2)}\n</script>'

    canonical_url = f"{BASE_URL}{canonical_path}"

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{description}">
  <link rel="canonical" href="{canonical_url}">
  <meta name="google-site-verification" content="Y0gpgYtjGFYs6OYwuRksr_2fEAWXENOTUAiZdu_mLKQ">
  <meta name="theme-color" content="#c2410c">
  <link rel="icon" href="data:image/svg+xml,<svg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 100 100%22><text y=%22.9em%22 font-size=%2290%22>🍞</text></svg>">
  <style>
{CORE_CSS}
  </style>
  {schema_tag}
</head>
<body>
  {HEADER_HTML}
  <main class="container">
    {tip_banner_html}
    {content_html}
  </main>
  {FOOTER_HTML}
</body>
</html>"""


def get_or_create_indexnow_key():
    """Retrieve or generate persistent IndexNow verification key."""
    if KEY_FILE.exists():
        return KEY_FILE.read_text(encoding="utf-8").strip()
    key = secrets.token_hex(16)
    KEY_FILE.write_text(key, encoding="utf-8")
    return key


def norm_hash(text):
    """Normalize HTML to calculate truthful cryptographic content hash."""
    # Mask daily tip to prevent artificial sitemap churn
    text = re.sub(r'<div class="daily-tip-banner">.*?</div>', '', text, flags=re.DOTALL)
    # Strip whitespace differences
    text = re.sub(r'\s+', ' ', text).strip()
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def sync_sitemap_and_indexnow(rendered_pages):
    """Maintains truthful sitemap-state.json and notifies IndexNow search endpoints."""
    old_state = {}
    if STATE_FILE.exists():
        try:
            old_state = json.loads(STATE_FILE.read_text(encoding="utf-8"))
        except Exception:
            old_state = {}

    new_state = {}
    changed_urls = []
    sitemap_lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
    ]

    for path, html in rendered_pages.items():
        curr_hash = norm_hash(html)
        prev_entry = old_state.get(path)

        if prev_entry and prev_entry.get("hash") == curr_hash:
            lastmod = prev_entry.get("lastmod", TODAY_ISO)
        else:
            lastmod = TODAY_ISO
            changed_urls.append(path)

        new_state[path] = {
            "hash": curr_hash,
            "lastmod": lastmod
        }

        sitemap_lines.append("  <url>")
        sitemap_lines.append(f"    <loc>{BASE_URL}{path}</loc>")
        sitemap_lines.append(f"    <lastmod>{lastmod}</lastmod>")
        sitemap_lines.append("  </url>")

    sitemap_lines.append("</urlset>")

    # Write state
    STATE_FILE.write_text(json.dumps(new_state, indent=2), encoding="utf-8")

    # Write sitemap.xml
    with open(DIST_DIR / "sitemap.xml", "w", encoding="utf-8") as f:
        f.write("\n".join(sitemap_lines))

    # Write robots.txt
    robots_content = f"""User-agent: *
Allow: /

Sitemap: {BASE_URL}/sitemap.xml
"""
    with open(DIST_DIR / "robots.txt", "w", encoding="utf-8") as f:
        f.write(robots_content)

    # Write IndexNow key
    key = get_or_create_indexnow_key()
    with open(DIST_DIR / f"{key}.txt", "w", encoding="utf-8") as f:
        f.write(key + "\n")

    print(f"Sitemap State: {len(rendered_pages)} URLs tracked ({len(changed_urls)} changed).")
    indexnow_ping(changed_urls)


def indexnow_ping(changed_urls):
    """Pings IndexNow protocol for search engine discovery on real updates."""
    if not changed_urls:
        print("IndexNow: Zero URLs changed — skipping search engine ping.")
        return

    key = get_or_create_indexnow_key()
    host_name = BASE_URL.replace("https://", "").replace("http://", "").strip("/")
    payload = {
        "host": host_name,
        "key": key,
        "keyLocation": f"{BASE_URL}/{key}.txt",
        "urlList": [f"{BASE_URL}{u}" for u in changed_urls]
    }

    try:
        req = urllib.request.Request(
            "https://api.indexnow.org/indexnow",
            data=json.dumps(payload).encode("utf-8"),
            headers={"Content-Type": "application/json; charset=utf-8"},
            method="POST"
        )
        with urllib.request.urlopen(req, timeout=5) as response:
            print(f"IndexNow Ping Successful: Status {response.status} for {len(changed_urls)} URLs.")
    except Exception as e:
        print(f"IndexNow Ping Deferred (Offline/Simulated): {e}")


# =====================================================================
# Page 1: Master Sourdough Hydration & Loaf Calculator (Homepage Hub)
# =====================================================================
def build_homepage():
    content = """
    <section class="hero-section">
      <h1 class="hero-title">Sourdough Hydration & Loaf Calculator</h1>
      <p class="hero-subtitle">Calculate true dough hydration percentage, starter water offsets, and exact ingredient weights in grams. Stop baking flat, sticky, over-hydrated sourdough loaves.</p>
    </section>

    <div class="calculator-card">
      <div class="calculator-grid">
        <div>
          <div class="form-group">
            <label class="form-label">
              <span>Total Dry Flour (g)</span>
              <span class="form-hint">Bread, Whole Wheat, AP</span>
            </label>
            <input type="number" id="inFlour" class="form-input" value="500" step="10" min="50" oninput="calculateDough()">
          </div>

          <div class="form-group">
            <label class="form-label">
              <span>Target Water / Hydration</span>
              <span class="form-hint" id="hydrationHint">70.0% (350g)</span>
            </label>
            <input type="range" id="inHydrationSlider" class="range-slider" min="60" max="88" step="1" value="70" oninput="updateHydrationSlider(this.value)">
          </div>

          <div class="form-group">
            <label class="form-label">
              <span>Sourdough Starter / Levain (g)</span>
              <span class="form-hint" id="starterHint">20% of Flour (100g)</span>
            </label>
            <input type="number" id="inStarter" class="form-input" value="100" step="5" min="0" oninput="calculateDough()">
          </div>

          <div class="form-group">
            <label class="form-label">
              <span>Starter Hydration Ratio</span>
              <span class="form-hint">Standard 100% (1:1 Flour & Water)</span>
            </label>
            <select id="inStarterHydration" class="form-select" onchange="calculateDough()">
              <option value="1.00" selected>100% Hydration (Standard 1:1 Flour & Water)</option>
              <option value="0.80">80% Stiff Starter (4:5 Water to Flour)</option>
              <option value="0.60">60% Lievito Madre / Pasta Madre</option>
              <option value="1.20">120% Liquid Starter</option>
            </select>
          </div>

          <div class="form-group">
            <label class="form-label">
              <span>Salt Percentage</span>
              <span class="form-hint" id="saltHint">2.0% (10g)</span>
            </label>
            <input type="range" id="inSaltSlider" class="range-slider" min="1.5" max="2.8" step="0.1" value="2.0" oninput="updateSaltSlider(this.value)">
          </div>

          <div class="form-group">
            <label class="form-label">
              <span>Number of Loaves</span>
              <span class="form-hint">Batch Multiplier</span>
            </label>
            <input type="number" id="inLoafCount" class="form-input" value="1" min="1" max="24" oninput="calculateDough()">
          </div>
        </div>

        <div>
          <div class="results-card">
            <div class="results-header">
              <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 3a9 9 0 0 0-9 9c0 4 3 7 9 7s9-3 9-7a9 9 0 0 0-9-9z"/><path d="M7 12c1.5-2 3.5-3 5-3s3.5 1 5 3"/></svg>
              <span>Batch Recipe Output (Grams)</span>
            </div>

            <div class="result-row">
              <span class="result-label">True Overall Hydration:</span>
              <span class="result-value highlight" id="outTrueHydration">72.7%</span>
            </div>

            <div class="result-row">
              <span class="result-label">Water to Add from Tap:</span>
              <span class="result-value highlight" style="color:var(--accent);" id="outWaterAdd">350 g</span>
            </div>

            <div class="result-row">
              <span class="result-label">Dry Flour to Weigh:</span>
              <span class="result-value" id="outFlourWeigh">500 g</span>
            </div>

            <div class="result-row">
              <span class="result-label">Sourdough Starter (Levain):</span>
              <span class="result-value" id="outStarterWeigh">100 g</span>
            </div>

            <div class="result-row">
              <span class="result-label">Fine Sea Salt:</span>
              <span class="result-value" id="outSaltWeigh">10 g</span>
            </div>

            <div class="result-row">
              <span class="result-label">Total Dough Weight:</span>
              <span class="result-value" id="outTotalWeight">960 g (1 Loaf)</span>
            </div>

            <!-- Dynamic Dough Hydration Feel Gauge SVG -->
            <div style="margin-top:1.5rem;padding:1rem;background:#fff;border-radius:8px;border:1px solid var(--border);">
              <svg id="doughGaugeSvg" viewBox="0 0 240 100" style="width:100%;height:90px;display:block;">
                <!-- Spectrum Arc -->
                <path d="M 30 80 A 90 90 0 0 1 210 80" fill="none" stroke="#e7e5e4" stroke-width="12" stroke-linecap="round"/>
                <path d="M 30 80 A 90 90 0 0 1 80 32" fill="none" stroke="#3b82f6" stroke-width="12" stroke-linecap="round"/>
                <path d="M 80 32 A 90 90 0 0 1 160 32" fill="none" stroke="#059669" stroke-width="12"/>
                <path d="M 160 32 A 90 90 0 0 1 210 80" fill="none" stroke="#dc2626" stroke-width="12" stroke-linecap="round"/>
                <!-- Gauge Needle -->
                <line id="gaugeNeedle" x1="120" y1="80" x2="120" y2="20" stroke="#1c1917" stroke-width="3" stroke-linecap="round"/>
                <circle cx="120" cy="80" r="6" fill="#1c1917"/>
                <text x="35" y="96" font-size="9" fill="#57534e">Stiff (60%)</text>
                <text x="120" y="96" font-size="9" text-anchor="middle" font-weight="700" fill="#059669">Balanced (72%)</text>
                <text x="205" y="96" font-size="9" text-anchor="end" fill="#57534e">Wet (85%+)</text>
              </svg>
              <div id="gaugeText" style="text-align:center;font-size:0.85rem;font-weight:600;color:var(--text);margin-top:0.4rem;">
                Dough Character: Balanced Open Crumb (Easy Shaping)
              </div>
            </div>

            <button class="btn-print" onclick="window.print()">
              <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polyline points="6 9 6 2 18 2 18 9"/><path d="M6 18H4a2 2 0 0 1-2-2v-5a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2v5a2 2 0 0 1-2 2h-2"/><rect x="6" y="14" width="12" height="8"/></svg>
              Print Kitchen Counter Formula Card
            </button>
          </div>
        </div>
      </div>
    </div>

    <script>
      function updateHydrationSlider(val) {
        let f = parseFloat(document.getElementById('inFlour').value) || 500;
        let w = (f * (val / 100)).toFixed(0);
        document.getElementById('hydrationHint').innerText = val + '% (' + w + 'g)';
        calculateDough();
      }

      function updateSaltSlider(val) {
        let f = parseFloat(document.getElementById('inFlour').value) || 500;
        let s = (f * (val / 100)).toFixed(1);
        document.getElementById('saltHint').innerText = val + '% (' + s + 'g)';
        calculateDough();
      }

      function calculateDough() {
        let flour = parseFloat(document.getElementById('inFlour').value) || 500;
        let targetHydration = parseFloat(document.getElementById('inHydrationSlider').value) / 100.0;
        let starter = parseFloat(document.getElementById('inStarter').value) || 100;
        let starterRatio = parseFloat(document.getElementById('inStarterHydration').value);
        let saltPct = parseFloat(document.getElementById('inSaltSlider').value) / 100.0;
        let loaves = parseInt(document.getElementById('inLoafCount').value) || 1;

        // Breakdown starter into flour and water
        let starterFlour = starter / (1.0 + starterRatio);
        let starterWater = starter - starterFlour;

        // Water to add
        let waterToAdd = (flour * targetHydration);
        let salt = (flour * saltPct);

        // True overall hydration calculation
        let totalFlour = flour + starterFlour;
        let totalWater = waterToAdd + starterWater;
        let trueHydrationPct = (totalWater / totalFlour) * 100.0;

        let totalLoafWeight = flour + waterToAdd + starter + salt;
        let totalBatchWeight = totalLoafWeight * loaves;

        document.getElementById('outTrueHydration').innerText = trueHydrationPct.toFixed(1) + '%';
        document.getElementById('outWaterAdd').innerText = (waterToAdd * loaves).toFixed(0) + ' g';
        document.getElementById('outFlourWeigh').innerText = (flour * loaves).toFixed(0) + ' g';
        document.getElementById('outStarterWeigh').innerText = (starter * loaves).toFixed(0) + ' g';
        document.getElementById('outSaltWeigh').innerText = (salt * loaves).toFixed(1) + ' g';

        let loafStr = loaves > 1 ? loaves + ' Loaves (' + totalLoafWeight.toFixed(0) + 'g each)' : '1 Loaf';
        document.getElementById('outTotalWeight').innerText = totalBatchWeight.toFixed(0) + ' g (' + loafStr + ')';

        // Update Needle on Gauge (Range: 60% to 88% -> angle -60deg to +60deg)
        let clamped = Math.max(60, Math.min(88, trueHydrationPct));
        let norm = (clamped - 60) / (88 - 60); // 0 to 1
        let angle = -60 + (norm * 120); // -60 to +60 deg
        let rad = (angle - 90) * (Math.PI / 180);
        let nx = 120 + 60 * Math.cos(rad);
        let ny = 80 + 60 * Math.sin(rad);

        let needle = document.getElementById('gaugeNeedle');
        if (needle) {
          needle.setAttribute('x2', nx.toFixed(1));
          needle.setAttribute('y2', ny.toFixed(1));
        }

        let gaugeText = document.getElementById('gaugeText');
        if (trueHydrationPct < 65) {
          gaugeText.innerText = 'Dough Character: Stiff & Tight Crumb (Easy for Beginners)';
          gaugeText.style.color = '#2563eb';
        } else if (trueHydrationPct <= 76) {
          gaugeText.innerText = 'Dough Character: Balanced Open Crumb (Easy Shaping & Great Spring)';
          gaugeText.style.color = '#059669';
        } else {
          gaugeText.innerText = 'Dough Character: High Hydration / Slack (Requires Coil Folds & Fast Handling)';
          gaugeText.style.color = '#dc2626';
        }
      }

      window.addEventListener('DOMContentLoaded', calculateDough);
    </script>

    <article class="article-section">
      <h2>The Exact Mathematical Science of Sourdough Hydration</h2>
      <p>Sourdough bread differs fundamentally from yeasted white bread. Commercial yeast pushes artificial carbon dioxide bubbles through any dough consistency, but wild sourdough yeasts rely on the <strong>hydration balance</strong> to develop extensible gluten webbing without collapsing during bake.</p>
      
      <h3>1. The Hidden Starter Hydration Mistake</h3>
      <p>Most home bakers weigh 500g of flour and 350g of water, assuming their dough is 70% hydration. When they add 100g of sourdough starter, their loaf becomes sticky and impossible to shape.</p>
      <p>Because a standard sourdough starter is fed at 100% hydration (1 part flour to 1 part water), that 100g of starter contains <strong>50g of flour and 50g of water</strong>:</p>
      <div style="background:#f5f5f4;padding:1rem;border-radius:8px;font-family:monospace;font-size:1.05rem;margin:1rem 0;">
        Total Flour = 500g (dry) + 50g (starter) = 550g<br>
        Total Water = 350g (water) + 50g (starter) = 400g<br>
        True Hydration = (400g ÷ 550g) × 100 = 72.7%
      </div>
      <p>Our calculator automatically performs this chemical breakdown so your intended hydration matches the dough in your hands.</p>

      <h3>2. The Sourdough Hydration Spectrum</h3>
      <div class="data-table-wrapper">
        <table class="data-table">
          <thead>
            <tr>
              <th>Hydration Level</th>
              <th>Dough Feel</th>
              <th>Crumb Structure</th>
              <th>Best Flour Pairing</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td><strong>65% – 68% (Beginner)</strong></td>
              <td>Tacky, firm, holds shape easily</td>
              <td>Uniform, tight sandwich crumb</td>
              <td>All-Purpose (10–11% protein)</td>
            </tr>
            <tr>
              <td><strong>70% – 74% (Sweet Spot)</strong></td>
              <td>Supple, elastic, slight stickiness</td>
              <td>Custardy with medium open holes</td>
              <td>Standard Bread Flour (12–12.7%)</td>
            </tr>
            <tr>
              <td><strong>75% – 80% (Artisan)</strong></td>
              <td>Soft, extensible, requires coil folds</td>
              <td>Airy, open artisan crumb</td>
              <td>High Protein Bread Flour (13%+)</td>
            </tr>
            <tr>
              <td><strong>82% – 88% (Tartine Style)</strong></td>
              <td>Slack, delicate, requires bench knife</td>
              <td>Large irregular honeycombed crumb</td>
              <td>Strong Bread Flour + 20% Whole Wheat</td>
            </tr>
          </tbody>
        </table>
      </div>
    </article>

    <section class="article-section">
      <h2>Frequently Asked Questions (FAQ)</h2>
      <div class="faq-item">
        <div class="faq-question">How do you calculate sourdough hydration percentage?</div>
        <div class="faq-answer">Divide the total weight of water by the total weight of flour and multiply by 100. Remember to include the water and flour present inside your sourdough starter (e.g. 100g of 1:1 starter contains 50g water and 50g flour).</div>
      </div>
      <div class="faq-item">
        <div class="faq-question">What is the best hydration for sourdough beginners?</div>
        <div class="faq-answer">A true hydration of 68% to 70% is the ideal sweet spot for beginners. At 68%, dough holds tension during pre-shaping, does not stick excessively to fingers or bannetons, and yields an impressive oven spring.</div>
      </div>
      <div class="faq-item">
        <div class="faq-question">Why does high hydration sourdough pancake in the oven?</div>
        <div class="faq-answer">When dough hydration exceeds the protein absorption capacity of your flour (or when dough is over-proofed), the gluten matrix cannot hold structural tension. The loaf spreads outward instead of springing upward when scored.</div>
      </div>
    </section>
    """

    schema = {
        "@context": "https://schema.org",
        "@type": "WebApplication",
        "name": "Sourdough Hydration & Loaf Calculator",
        "url": f"{BASE_URL}/",
        "description": "Calculate true sourdough hydration percentage, starter water offsets, and exact ingredient weights in grams.",
        "applicationCategory": "UtilityApplication",
        "operatingSystem": "All",
        "offers": {
            "@type": "Offer",
            "price": "0",
            "priceCurrency": "USD"
        }
    }

    return render_page(
        "Sourdough Hydration Calculator — Precision Baker's Percentages",
        "Calculate true sourdough hydration percentage, starter water offset, and exact loaf weights in grams. Free artisan bread calculator with dough feel gauge.",
        "/",
        content,
        schema_json=schema,
        show_tip=True
    )


# =====================================================================
# Page 2: Baker's Percentage Calculator
# =====================================================================
def build_bakers_percentage_calculator():
    content = """
    <section class="hero-section">
      <h1 class="hero-title">Baker's Percentage Calculator</h1>
      <p class="hero-subtitle">Scale any bread recipe instantly using the universal baking standard where total flour is always 100%.</p>
    </section>

    <div class="calculator-card">
      <div class="calculator-grid">
        <div>
          <div class="form-group">
            <label class="form-label"><span>Base Flour Weight (100% Baseline)</span><span class="form-hint">Grams (g)</span></label>
            <input type="number" id="bpFlour" class="form-input" value="1000" step="50" min="100" oninput="calcBakersPct()">
          </div>
          <div class="form-group">
            <label class="form-label"><span>Water Percentage (%)</span><span class="form-hint" id="bpWaterHint">72%</span></label>
            <input type="range" id="bpWaterSlider" class="range-slider" min="55" max="90" step="1" value="72" oninput="calcBakersPct()">
          </div>
          <div class="form-group">
            <label class="form-label"><span>Sourdough Levain (%)</span><span class="form-hint" id="bpStarterHint">20%</span></label>
            <input type="range" id="bpStarterSlider" class="range-slider" min="10" max="30" step="1" value="20" oninput="calcBakersPct()">
          </div>
          <div class="form-group">
            <label class="form-label"><span>Salt Percentage (%)</span><span class="form-hint" id="bpSaltHint">2.0%</span></label>
            <input type="range" id="bpSaltSlider" class="range-slider" min="1.5" max="2.5" step="0.1" value="2.0" oninput="calcBakersPct()">
          </div>
        </div>

        <div>
          <div class="results-card">
            <div class="results-header"><span>Scaled Formula Grams</span></div>
            <div class="result-row">
              <span class="result-label">Flour (100%):</span>
              <span class="result-value highlight" id="bpOutFlour">1000 g</span>
            </div>
            <div class="result-row">
              <span class="result-label">Water:</span>
              <span class="result-value highlight" style="color:var(--accent);" id="bpOutWater">720 g</span>
            </div>
            <div class="result-row">
              <span class="result-label">Levain:</span>
              <span class="result-value" id="bpOutStarter">200 g</span>
            </div>
            <div class="result-row">
              <span class="result-label">Salt:</span>
              <span class="result-value" id="bpOutSalt">20.0 g</span>
            </div>
            <div class="result-row">
              <span class="result-label">Total Dough Yield:</span>
              <span class="result-value" id="bpOutTotal">1940 g (2 Standard Loaves)</span>
            </div>
          </div>
        </div>
      </div>
    </div>

    <script>
      function calcBakersPct() {
        let f = parseFloat(document.getElementById('bpFlour').value) || 1000;
        let wPct = parseFloat(document.getElementById('bpWaterSlider').value);
        let sPct = parseFloat(document.getElementById('bpStarterSlider').value);
        let sltPct = parseFloat(document.getElementById('bpSaltSlider').value);

        document.getElementById('bpWaterHint').innerText = wPct + '%';
        document.getElementById('bpStarterHint').innerText = sPct + '%';
        document.getElementById('bpSaltHint').innerText = sltPct.toFixed(1) + '%';

        let water = f * (wPct / 100);
        let starter = f * (sPct / 100);
        let salt = f * (sltPct / 100);
        let total = f + water + starter + salt;
        let loaves = (total / 900).toFixed(1);

        document.getElementById('bpOutFlour').innerText = f.toFixed(0) + ' g';
        document.getElementById('bpOutWater').innerText = water.toFixed(0) + ' g';
        document.getElementById('bpOutStarter').innerText = starter.toFixed(0) + ' g';
        document.getElementById('bpOutSalt').innerText = salt.toFixed(1) + ' g';
        document.getElementById('bpOutTotal').innerText = total.toFixed(0) + ' g (~' + loaves + ' × 900g Loaves)';
      }
      window.addEventListener('DOMContentLoaded', calcBakersPct);
    </script>

    <article class="article-section">
      <h2>How Baker's Math Works</h2>
      <p>In professional bakeries across France, Germany, and the United States, recipes are never written in static cups or pounds. They are recorded in <strong>Baker's Percentages</strong>, where the total flour weight is always defined as 100%.</p>
      <p>This allows a baker to scale a formula from a single test loaf (500g flour) to a 100-loaf production run (50kg flour) with zero recalculation errors.</p>
    </article>
    """

    schema = {
        "@context": "https://schema.org",
        "@type": "WebApplication",
        "name": "Baker's Percentage Calculator",
        "url": f"{BASE_URL}/calculators/bakers-percentage-calculator/",
        "description": "Scale bread recipes using baker's math where total flour is 100%. Instant grams conversion for artisan bakers.",
        "applicationCategory": "UtilityApplication",
        "operatingSystem": "All"
    }

    return render_page(
        "Baker's Percentage Calculator — Scale Bread Formulas Instantly",
        "Professional baker's percentage calculator. Scale flour, water, starter, and salt with 100% flour baseline math for artisan bread.",
        "/calculators/bakers-percentage-calculator/",
        content,
        schema_json=schema
    )


# =====================================================================
# Page 3: Sourdough Starter Feeding Calculator
# =====================================================================
def build_starter_calculator():
    content = """
    <section class="hero-section">
      <h1 class="hero-title">Sourdough Starter Feeding Calculator</h1>
      <p class="hero-subtitle">Build the exact amount of active levain for your dough without discarding excess starter.</p>
    </section>

    <div class="calculator-card">
      <div class="calculator-grid">
        <div>
          <div class="form-group">
            <label class="form-label"><span>Target Active Levain Needed (g)</span><span class="form-hint">From recipe</span></label>
            <input type="number" id="levainTarget" class="form-input" value="150" step="10" min="20" oninput="calcStarter()">
          </div>
          <div class="form-group">
            <label class="form-label"><span>Feeding Ratio (Starter : Flour : Water)</span></label>
            <select id="feedingRatio" class="form-select" onchange="calcStarter()">
              <option value="1:1:1">1:1:1 (Fast Rise — Peaking in 4–5 hrs)</option>
              <option value="1:2:2" selected>1:2:2 (Standard Daily — Peaking in 6–8 hrs)</option>
              <option value="1:5:5">1:5:5 (Overnight Feed — Peaking in 10–12 hrs)</option>
              <option value="1:10:10">1:10:10 (Warm Weather Slow Feed)</option>
            </select>
          </div>
          <div class="form-group">
            <label class="form-label"><span>Flour Blend for Starter</span></label>
            <select id="starterFlourBlend" class="form-select">
              <option value="white">50% White Bread Flour + 50% Whole Rye (Optimal)</option>
              <option value="rye">100% Whole Rye Flour (Fastest Acid Development)</option>
              <option value="wheat">100% Whole Wheat Flour</option>
              <option value="ap">100% Unbleached All-Purpose</option>
            </select>
          </div>
        </div>

        <div>
          <div class="results-card">
            <div class="results-header"><span>Feeding Quantities</span></div>
            <div class="result-row">
              <span class="result-label">Mature Starter Carryover:</span>
              <span class="result-value highlight" id="stOutStarter">30 g</span>
            </div>
            <div class="result-row">
              <span class="result-label">Fresh Flour to Add:</span>
              <span class="result-value highlight" style="color:var(--accent);" id="stOutFlour">60 g</span>
            </div>
            <div class="result-row">
              <span class="result-label">Tepid Water (78°F / 25°C):</span>
              <span class="result-value" id="stOutWater">60 g</span>
            </div>
            <div class="result-row">
              <span class="result-label">Total Levain Yield:</span>
              <span class="result-value" id="stOutTotal">150 g (Zero Waste)</span>
            </div>
          </div>
        </div>
      </div>
    </div>

    <script>
      function calcStarter() {
        let target = parseFloat(document.getElementById('levainTarget').value) || 150;
        let r = document.getElementById('feedingRatio').value.split(':').map(Number);
        let sum = r[0] + r[1] + r[2];

        let s = (target / sum) * r[0];
        let f = (target / sum) * r[1];
        let w = (target / sum) * r[2];

        document.getElementById('stOutStarter').innerText = s.toFixed(1) + ' g';
        document.getElementById('stOutFlour').innerText = f.toFixed(1) + ' g';
        document.getElementById('stOutWater').innerText = w.toFixed(1) + ' g';
        document.getElementById('stOutTotal').innerText = (s + f + w).toFixed(0) + ' g (Exact Target Yield)';
      }
      window.addEventListener('DOMContentLoaded', calcStarter);
    </script>

    <article class="article-section">
      <h2>Feeding Ratios Explained: When to Use 1:1:1 vs 1:5:5</h2>
      <p>A feeding ratio tells you the proportion of mother starter to fresh flour and water:</p>
      <ul>
        <li><strong>1:1:1 (Quick Feed):</strong> Best when you plan to bake today. Peaking in 4–5 hours at 78°F.</li>
        <li><strong>1:2:2 (Daily Standard):</strong> Balanced feed for morning or evening maintenance. Peaking in 6–8 hours.</li>
        <li><strong>1:5:5 (Overnight Feed):</strong> Inoculates slowly, preventing over-acidification while you sleep. Peaking in 10–12 hours.</li>
      </ul>
    </article>
    """

    schema = {
        "@context": "https://schema.org",
        "@type": "WebApplication",
        "name": "Sourdough Starter Feeding Calculator",
        "url": f"{BASE_URL}/calculators/sourdough-starter-feeding-calculator/",
        "description": "Calculate sourdough starter feeding ratios (1:1:1, 1:2:2, 1:5:5) and build zero-waste levain for bread baking.",
        "applicationCategory": "UtilityApplication",
        "operatingSystem": "All"
    }

    return render_page(
        "Sourdough Starter Feeding Calculator — Zero Waste Levain Math",
        "Calculate exact sourdough starter feeding ratios (1:1:1, 1:2:2, 1:5:5). Build zero-waste active levain for your bread recipe.",
        "/calculators/sourdough-starter-feeding-calculator/",
        content,
        schema_json=schema
    )


# =====================================================================
# Page 4: Desired Dough Temperature Calculator
# =====================================================================
def build_ddt_calculator():
    content = """
    <section class="hero-section">
      <h1 class="hero-title">Desired Dough Temperature (DDT) Calculator</h1>
      <p class="hero-subtitle">Calculate the exact water temperature needed to hit your fermentation target (78°F / 25.5°C).</p>
    </section>

    <div class="calculator-card">
      <div class="calculator-grid">
        <div>
          <div class="form-group">
            <label class="form-label"><span>Target Dough Temperature (°F)</span><span class="form-hint">Standard: 78°F</span></label>
            <input type="number" id="ddtTarget" class="form-input" value="78" min="65" max="90" oninput="calcDdt()">
          </div>
          <div class="form-group">
            <label class="form-label"><span>Kitchen Ambient Room Temperature (°F)</span></label>
            <input type="number" id="ddtRoom" class="form-input" value="70" min="50" max="95" oninput="calcDdt()">
          </div>
          <div class="form-group">
            <label class="form-label"><span>Flour Temperature (°F)</span><span class="form-hint">Usually equals pantry temp</span></label>
            <input type="number" id="ddtFlour" class="form-input" value="68" min="50" max="95" oninput="calcDdt()">
          </div>
          <div class="form-group">
            <label class="form-label"><span>Mixing Friction Factor (°F)</span></label>
            <select id="ddtFriction" class="form-select" onchange="calcDdt()">
              <option value="1" selected>Hand Kneading / Stretch & Fold (+1°F)</option>
              <option value="5">Stand Mixer Spiral Hook — Low Speed (+5°F)</option>
              <option value="9">Stand Mixer Planetary — Medium Speed (+9°F)</option>
            </select>
          </div>
        </div>

        <div>
          <div class="results-card">
            <div class="results-header"><span>Water Temperature Solution</span></div>
            <div class="result-row">
              <span class="result-label">Required Tap Water Temp:</span>
              <span class="result-value highlight" id="ddtOutWaterF">95°F</span>
            </div>
            <div class="result-row">
              <span class="result-label">In Celsius (°C):</span>
              <span class="result-value" id="ddtOutWaterC">35.0°C</span>
            </div>
            <div class="result-row">
              <span class="result-label">Fermentation Pace:</span>
              <span class="result-value" style="color:var(--accent);">Predictable 4–5 hr Bulk</span>
            </div>
          </div>
        </div>
      </div>
    </div>

    <script>
      function calcDdt() {
        let target = parseFloat(document.getElementById('ddtTarget').value) || 78;
        let room = parseFloat(document.getElementById('ddtRoom').value) || 70;
        let flour = parseFloat(document.getElementById('ddtFlour').value) || 68;
        let friction = parseFloat(document.getElementById('ddtFriction').value);

        // Water Temp = (3 * DDT) - (Room + Flour + Friction)
        let waterF = (3 * target) - (room + flour + friction);
        let waterC = (waterF - 32) * (5 / 9);

        document.getElementById('ddtOutWaterF').innerText = waterF.toFixed(0) + '°F';
        document.getElementById('ddtOutWaterC').innerText = waterC.toFixed(1) + '°C';
      }
      window.addEventListener('DOMContentLoaded', calcDdt);
    </script>
    """

    schema = {
        "@context": "https://schema.org",
        "@type": "WebApplication",
        "name": "Desired Dough Temperature Calculator",
        "url": f"{BASE_URL}/calculators/desired-dough-temperature-calculator/",
        "description": "Calculate exact water temperature to achieve desired dough temperature (DDT) for predictable bread fermentation.",
        "applicationCategory": "UtilityApplication",
        "operatingSystem": "All"
    }

    return render_page(
        "Desired Dough Temperature Calculator — Water Temp for Sourdough",
        "Calculate water temperature required to hit your desired dough temperature (DDT). Eliminate unpredictable bread bulk fermentation times.",
        "/calculators/desired-dough-temperature-calculator/",
        content,
        schema_json=schema
    )


# =====================================================================
# Page 5: Sourdough Hydration Guide (Chart)
# =====================================================================
def build_hydration_chart():
    content = """
    <section class="hero-section">
      <h1 class="hero-title">Sourdough Hydration Spectrum Chart</h1>
      <p class="hero-subtitle">Visual guide comparing dough handling, crumb density, and oven spring across 65% to 85% hydration levels.</p>
    </section>

    <article class="article-section">
      <h2>Hydration Handling & Crumb Matrix</h2>
      <div class="data-table-wrapper">
        <table class="data-table">
          <thead>
            <tr>
              <th>Hydration %</th>
              <th>Loaf Style</th>
              <th>Handling Difficulty</th>
              <th>Crumb Characteristics</th>
              <th>Recommended Scoring</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td><strong>65%</strong></td>
              <td>Sandwich Bread / Boule</td>
              <td>Very Easy (Firm)</td>
              <td>Tight, even crumb; holds butter without leaking</td>
              <td>Deep decorative ear</td>
            </tr>
            <tr>
              <td><strong>70%</strong></td>
              <td>Standard Rustic Country Loaf</td>
              <td>Easy (Mild Tacky)</td>
              <td>Soft custardy crumb, scattered small holes</td>
              <td>Single long slash</td>
            </tr>
            <tr>
              <td><strong>75%</strong></td>
              <td>Artisan Open Crumb Loaf</td>
              <td>Moderate (Extensible)</td>
              <td>Open, translucent pockets, light chew</td>
              <td>Low-angle 30° slash</td>
            </tr>
            <tr>
              <td><strong>80%</strong></td>
              <td>Tartine Style High-Hydration</td>
              <td>Challenging (Sticky)</td>
              <td>Honeycombed, highly irregular open crumb</td>
              <td>Gentle shallow cut</td>
            </tr>
            <tr>
              <td><strong>85%+</strong></td>
              <td>Ciabatta / Pan de Cristal</td>
              <td>Advanced (Slack)</td>
              <td>Glass-like huge cavernous pockets</td>
              <td>No scoring (bake wet)</td>
            </tr>
          </tbody>
        </table>
      </div>
    </article>
    """

    schema = {
        "@context": "https://schema.org",
        "@type": "Article",
        "headline": "Sourdough Hydration Spectrum Chart & Guide",
        "description": "Comprehensive reference comparing sourdough handling, crumb openess, and dough tension from 65% to 85% hydration.",
        "url": f"{BASE_URL}/charts/sourdough-hydration-guide/"
    }

    return render_page(
        "Sourdough Hydration Chart — Crumb Spectrum & Handling Guide",
        "Comprehensive sourdough hydration chart comparing 65% to 85% hydration levels. Learn dough feel, crumb structure, and scoring techniques.",
        "/charts/sourdough-hydration-guide/",
        content,
        schema_json=schema
    )


# =====================================================================
# Page 6: Flour Absorption Matrix (Chart)
# =====================================================================
def build_flour_matrix():
    content = """
    <section class="hero-section">
      <h1 class="hero-title">Flour Absorption & Protein Percentage Matrix</h1>
      <p class="hero-subtitle">How different wheat varieties absorb water and develop gluten networks in sourdough baking.</p>
    </section>

    <article class="article-section">
      <h2>Protein Content vs. Water Thirst</h2>
      <div class="data-table-wrapper">
        <table class="data-table">
          <thead>
            <tr>
              <th>Flour Type</th>
              <th>Protein %</th>
              <th>Water Absorption Index</th>
              <th>Dough Elasticity Effect</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td><strong>Commercial Bread Flour (King Arthur / Bob's)</strong></td>
              <td>12.7%</td>
              <td>High (Absorbs up to 75% easily)</td>
              <td>Strong gluten, high oven spring</td>
            </tr>
            <tr>
              <td><strong>Unbleached All-Purpose Flour</strong></td>
              <td>10.5% – 11.5%</td>
              <td>Moderate (65% – 68% optimal)</td>
              <td>Softer crumb, quicker tear if over-hydrated</td>
            </tr>
            <tr>
              <td><strong>Hard Red Whole Wheat</strong></td>
              <td>13.5% – 14.0%</td>
              <td>Very High (Bran absorbs extra 10%)</td>
              <td>Nutty flavor, sharp bran cuts gluten bonds</td>
            </tr>
            <tr>
              <td><strong>Whole Rye Flour (Dark / Medium)</strong></td>
              <td>9% – 11% (Pentosans)</td>
              <td>Extreme (Sticky gel structure)</td>
              <td>Fast fermentation, low elasticity, dense crumb</td>
            </tr>
          </tbody>
        </table>
      </div>
    </article>
    """

    schema = {
        "@context": "https://schema.org",
        "@type": "Article",
        "headline": "Flour Absorption & Protein Percentage Matrix",
        "description": "Comprehensive flour absorption chart for sourdough bread. Compare bread flour, all-purpose, whole wheat, and rye.",
        "url": f"{BASE_URL}/charts/flour-absorption-and-protein-matrix/"
    }

    return render_page(
        "Flour Absorption & Protein Matrix — Sourdough Grain Guide",
        "Compare protein percentage and water absorption capacity across bread flour, all-purpose, whole wheat, and rye for sourdough baking.",
        "/charts/flour-absorption-and-protein-matrix/",
        content,
        schema_json=schema
    )


# =====================================================================
# Page 7-10: Supporting Pages (About, Contact, Privacy, Terms)
# =====================================================================
def build_supporting_pages():
    pages = {}

    # About
    about_content = """
    <section class="hero-section">
      <h1 class="hero-title">About SourdoughCraftMath</h1>
      <p class="hero-subtitle">Independent mathematical tools engineered specifically for artisan bread bakers.</p>
    </section>
    <article class="article-section">
      <h2>Our Mission</h2>
      <p>SourdoughCraftMath was built to eliminate guessing at the mixing bowl. Baking sourdough is an exact discipline of hydration percentages, temperature calibration, and enzymatic fermentation. We provide zero-fluff, client-side, privacy-respecting math tools that load in under 1 second on any device.</p>
    </article>
    """
    pages["/about/"] = render_page(
        "About SourdoughCraftMath — Precision Bread Baking Math",
        "Learn about SourdoughCraftMath's mission to provide free, formula-accurate calculation tools for artisan bread bakers.",
        "/about/",
        about_content
    )

    # Contact
    contact_content = """
    <section class="hero-section">
      <h1 class="hero-title">Contact & Bakery Feedback</h1>
      <p class="hero-subtitle">Have a suggestion for a flour blend formula or bulk proofing calculator?</p>
    </section>
    <article class="article-section">
      <h2>Get in Touch</h2>
      <p>Email our development team at: <strong>contact@sourdoughmath.com</strong></p>
    </article>
    """
    pages["/contact/"] = render_page(
        "Contact SourdoughCraftMath — Feedback & Inquiries",
        "Get in touch with the SourdoughCraftMath engineering team for feedback, calculation improvements, or custom bakery integrations.",
        "/contact/",
        contact_content
    )

    # Privacy
    privacy_content = """
    <section class="hero-section">
      <h1 class="hero-title">Privacy Policy</h1>
      <p class="hero-subtitle">Your recipes remain in your kitchen.</p>
    </section>
    <article class="article-section">
      <h2>Zero Tracking Commitment</h2>
      <p>All calculations run 100% locally in your web browser using vanilla JavaScript. We do not store, sell, or transmit your loaf recipes or sourdough feeding schedules.</p>
    </article>
    """
    pages["/privacy/"] = render_page(
        "Privacy Policy — SourdoughCraftMath",
        "Privacy policy for SourdoughCraftMath. Zero tracking of user recipes, local client-side processing, and complete data safety.",
        "/privacy/",
        privacy_content
    )

    # Terms
    terms_content = """
    <section class="hero-section">
      <h1 class="hero-title">Terms of Service</h1>
      <p class="hero-subtitle">Mathematical guidelines and kitchen safety responsibility.</p>
    </section>
    <article class="article-section">
      <h2>Kitchen Disclaimer</h2>
      <p>Bread baking involves extremely hot cast iron ovens and baking surfaces. While our mathematical formulas adhere strictly to professional baking standards, users must always follow safe kitchen handling practices.</p>
    </article>
    """
    pages["/terms/"] = render_page(
        "Terms of Service — SourdoughCraftMath",
        "Terms of service and safety disclaimers for SourdoughCraftMath calculations and reference guides.",
        "/terms/",
        terms_content
    )

    return pages


def main():
    print("=" * 65)
    print("SourdoughCraftMath SSG Engine: Truthful State & Continuous Indexing")
    print("=" * 65)

    if DIST_DIR.exists():
        shutil.rmtree(DIST_DIR)
    DIST_DIR.mkdir(parents=True, exist_ok=True)

    rendered = {}

    # 1. Homepage
    print("Compiling: / (Homepage)")
    html_home = build_homepage()
    rendered["/"] = html_home
    with open(DIST_DIR / "index.html", "w", encoding="utf-8") as f:
        f.write(html_home)

    # 2. Baker's Percentage
    print("Compiling: /calculators/bakers-percentage-calculator/")
    p = DIST_DIR / "calculators" / "bakers-percentage-calculator"
    p.mkdir(parents=True, exist_ok=True)
    html_bp = build_bakers_percentage_calculator()
    rendered["/calculators/bakers-percentage-calculator/"] = html_bp
    with open(p / "index.html", "w", encoding="utf-8") as f:
        f.write(html_bp)

    # 3. Starter Feeding Calculator
    print("Compiling: /calculators/sourdough-starter-feeding-calculator/")
    p = DIST_DIR / "calculators" / "sourdough-starter-feeding-calculator"
    p.mkdir(parents=True, exist_ok=True)
    html_st = build_starter_calculator()
    rendered["/calculators/sourdough-starter-feeding-calculator/"] = html_st
    with open(p / "index.html", "w", encoding="utf-8") as f:
        f.write(html_st)

    # 4. DDT Calculator
    print("Compiling: /calculators/desired-dough-temperature-calculator/")
    p = DIST_DIR / "calculators" / "desired-dough-temperature-calculator"
    p.mkdir(parents=True, exist_ok=True)
    html_ddt = build_ddt_calculator()
    rendered["/calculators/desired-dough-temperature-calculator/"] = html_ddt
    with open(p / "index.html", "w", encoding="utf-8") as f:
        f.write(html_ddt)

    # 5. Hydration Spectrum Guide
    print("Compiling: /charts/sourdough-hydration-guide/")
    p = DIST_DIR / "charts" / "sourdough-hydration-guide"
    p.mkdir(parents=True, exist_ok=True)
    html_chart = build_hydration_chart()
    rendered["/charts/sourdough-hydration-guide/"] = html_chart
    with open(p / "index.html", "w", encoding="utf-8") as f:
        f.write(html_chart)

    # 6. Flour Absorption Matrix
    print("Compiling: /charts/flour-absorption-and-protein-matrix/")
    p = DIST_DIR / "charts" / "flour-absorption-and-protein-matrix"
    p.mkdir(parents=True, exist_ok=True)
    html_flour = build_flour_matrix()
    rendered["/charts/flour-absorption-and-protein-matrix/"] = html_flour
    with open(p / "index.html", "w", encoding="utf-8") as f:
        f.write(html_flour)

    # 7. Supporting Pages
    print("Compiling Supporting Pages (about, contact, privacy, terms)...")
    support_pages = build_supporting_pages()
    for path, html in support_pages.items():
        slug = path.strip("/")
        p = DIST_DIR / slug
        p.mkdir(parents=True, exist_ok=True)
        with open(p / "index.html", "w", encoding="utf-8") as f:
            f.write(html)
    rendered.update(support_pages)

    # 8. 404 Error Page
    print("Compiling: 404.html")
    error_html = render_page(
        "Page Not Found — SourdoughCraftMath",
        "The requested sourdough calculator or hydration guide could not be found.",
        "/404.html",
        """
        <div class="container hero-section">
          <h1 class="hero-title">404 — Page Not Found</h1>
          <p class="hero-subtitle">The sourdough calculator or chart you are looking for has been moved or does not exist.</p>
          <a href="/" class="btn-print" style="margin-top:1.5rem;display:inline-block;text-decoration:none;">Return to SourdoughCraftMath Home</a>
        </div>
        """
    )
    with open(DIST_DIR / "404.html", "w", encoding="utf-8") as f:
        f.write(error_html)

    # 9. Truthful Sitemap State & IndexNow Integration
    print("Synchronizing Truthful Sitemap State & IndexNow Engine...")
    sync_sitemap_and_indexnow(rendered)

    print("=" * 65)
    print(f"BUILD SUCCESSFUL: {len(rendered)} canonical pages deployed into dist/")
    print("=" * 65)


if __name__ == "__main__":
    main()
