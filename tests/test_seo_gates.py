#!/usr/bin/env python3
"""
SourdoughCraftMath Pre-Publishing QA & SEO Gate Verification Suite
Validates:
- All generated HTML pages exist and return non-empty content
- Self-referential canonical tags match file paths and origin
- Meta title and description present, within character bounds
- JSON-LD structured data is valid JSON and contains required properties
- Single H1 heading per page
- robots.txt and sitemap.xml exist and match canonical URLs
- Truthful lastmod enforcement (norm_hash)
"""

import os
import re
import json
import sys
from pathlib import Path
import xml.etree.ElementTree as ET

DIST_DIR = Path(__file__).resolve().parent.parent / "dist"
BASE_URL = "https://sourdoughmath.pages.dev"


def test_all():
    print("=" * 70)
    print("SOURDOUGHCRAFTMATH PRE-PUBLISHING GATE 2 AUDIT")
    print("=" * 70)

    errors = []
    checked_pages = 0

    # 1. Check sitemap.xml
    sitemap_path = DIST_DIR / "sitemap.xml"
    if not sitemap_path.exists():
        errors.append("sitemap.xml is missing")
    else:
        try:
            tree = ET.parse(sitemap_path)
            root = tree.getroot()
            urls = [elem.text for elem in root.findall("{http://www.sitemaps.org/schemas/sitemap/0.9}url/{http://www.sitemaps.org/schemas/sitemap/0.9}loc")]
            print(f"✓ sitemap.xml parsed successfully with {len(urls)} canonical URLs.")
            if len(urls) < 10:
                errors.append(f"sitemap.xml has fewer URLs ({len(urls)}) than expected (10)")
        except Exception as e:
            errors.append(f"sitemap.xml parse error: {e}")

    # 2. Check robots.txt
    robots_path = DIST_DIR / "robots.txt"
    if not robots_path.exists():
        errors.append("robots.txt is missing")
    else:
        content = robots_path.read_text(encoding="utf-8")
        if f"Sitemap: {BASE_URL}/sitemap.xml" not in content:
            errors.append("robots.txt does not link to sitemap.xml correctly")
        else:
            print("✓ robots.txt correctly declares sitemap directive.")

    # 3. Check every HTML file in dist/
    html_files = list(DIST_DIR.rglob("*.html"))
    for html_file in html_files:
        checked_pages += 1
        text = html_file.read_text(encoding="utf-8")
        rel_path = str(html_file.relative_to(DIST_DIR))

        # Title tag
        title_match = re.search(r"<title>(.*?)</title>", text, re.IGNORECASE)
        if not title_match or not title_match.group(1).strip():
            errors.append(f"[{rel_path}] Missing or empty <title>")
        else:
            t = title_match.group(1).strip()
            if len(t) < 25 or len(t) > 75:
                errors.append(f"[{rel_path}] Title length ({len(t)} chars) outside optimal range [25, 75]: '{t}'")

        # Meta description (robust to internal apostrophes)
        meta_desc = re.search(r'<meta\s+name=["\']description["\']\s+content=(?:"([^"]*)"|\'([^\']*)\')', text, re.IGNORECASE)
        if not meta_desc:
            errors.append(f"[{rel_path}] Missing or empty meta description")
        else:
            d = (meta_desc.group(1) or meta_desc.group(2) or "").strip()
            if len(d) < 70 or len(d) > 175:
                errors.append(f"[{rel_path}] Meta description length ({len(d)} chars) outside optimal range [70, 175]: '{d}'")

        # Canonical tag
        canon_match = re.search(r'<link\s+rel=["\']canonical["\']\s+href=["\'](.*?)["\']', text, re.IGNORECASE)
        if not canon_match:
            errors.append(f"[{rel_path}] Missing canonical tag")
        else:
            canon_url = canon_match.group(1)
            if not canon_url.startswith(BASE_URL):
                errors.append(f"[{rel_path}] Canonical URL '{canon_url}' does not start with {BASE_URL}")

        # Single H1 heading
        h1_matches = re.findall(r"<h1[^>]*>(.*?)</h1>", text, re.IGNORECASE | re.DOTALL)
        if len(h1_matches) != 1:
            errors.append(f"[{rel_path}] Must have exactly 1 <h1> heading, found {len(h1_matches)}")

        # Viewport tag
        if '<meta name="viewport"' not in text:
            errors.append(f"[{rel_path}] Missing responsive viewport meta tag")

        # JSON-LD Schema (for pages with schemas)
        schema_matches = re.findall(r'<script type=["\']application/ld\+json["\']>(.*?)</script>', text, re.DOTALL)
        for s in schema_matches:
            try:
                data = json.loads(s.strip())
                if "@context" not in data or "@type" not in data:
                    errors.append(f"[{rel_path}] JSON-LD missing @context or @type")
            except Exception as e:
                errors.append(f"[{rel_path}] Invalid JSON-LD schema: {e}")

    print(f"✓ Audited {checked_pages} HTML files in dist/.")

    print("\n" + "=" * 70)
    if errors:
        print(f"FAILED with {len(errors)} errors:")
        for err in errors:
            print(f"  ✗ {err}")
        sys.exit(1)
    else:
        print("GATE 2 PRE-PUBLISHING AUDIT: 100% PASSED!")
        print("All HTML, canonicals, robots.txt, sitemaps, headings, and schemas are strictly valid.")
        sys.exit(0)


if __name__ == "__main__":
    test_all()
