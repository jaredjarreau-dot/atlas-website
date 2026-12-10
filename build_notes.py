"""
build_notes.py — Atlas Strategies Field Notes Publisher
Usage: python build_notes.py

Reads .md files from _notes/, generates:
  - field-notes/[slug].html  (one per post)
  - field-notes.html          (index, regenerated on every run)

Requires: pip install markdown
"""

import os
import html, re
import glob
from datetime import datetime

try:
    import markdown
except ImportError:
    raise SystemExit("Missing dependency: run `pip install markdown` then retry.")

# ── CONFIG ────────────────────────────────────────────────────
NOTES_DIR   = "_notes"
OUTPUT_DIR  = "field-notes"
INDEX_FILE  = "field-notes.html"
CALENDAR_URL = "https://calendar.app.google/XVKTM5rpDtDagXVy5"
SITE = "https://atlas-strategies.co"
OG_IMAGE = f"{SITE}/images/share-card.png"   # 1200x627 social preview (Nov 23, 2026)
# Static pages for sitemap.xml (referral-thanks and rva-survey are noindex, so they're left out).
STATIC_PAGES = ["/", "/referrals.html", "/referral-terms.html", "/field-notes.html"]

# Google Analytics (GA4), same tag as index.html. Inserted into every generated page.
GA_TAG = """    <!-- Google tag (gtag.js) -->
    <script async src="https://www.googletagmanager.com/gtag/js?id=G-JEK20X5L8E"></script>
    <script>
        window.dataLayer = window.dataLayer || [];
        function gtag(){dataLayer.push(arguments);}
        gtag('js', new Date());
        gtag('config', 'G-JEK20X5L8E');
    </script>"""

def seo_head(title, description, path, kind="website", published=None):
    """Canonical URL, Open Graph / social preview tags and JSON-LD for one page (added Nov 2026, SEO phase 1)."""
    import json
    url = f"{SITE}{path}"
    esc = lambda t: html.escape(t, quote=True)
    tags = [
        f'    <link rel="canonical" href="{url}">',
        f'    <meta property="og:type" content="{kind}">',
        f'    <meta property="og:title" content="{esc(title)}">',
        f'    <meta property="og:description" content="{esc(description)}">',
        f'    <meta property="og:url" content="{url}">',
        f'    <meta property="og:image" content="{OG_IMAGE}">',
        '    <meta property="og:site_name" content="Atlas Strategies">',
        '    <meta name="twitter:card" content="summary">',
    ]
    if kind == "article":
        ld = {"@context": "https://schema.org", "@type": "Article", "headline": title, "description": description,
              "url": url, "image": OG_IMAGE,
              "author": {"@type": "Person", "name": "Jared Jarreau", "url": SITE},
              "publisher": {"@type": "Organization", "name": "Atlas Strategies", "url": SITE, "logo": OG_IMAGE}}
        if published:
            ld["datePublished"] = published
        tags.append('    <script type="application/ld+json">' + json.dumps(ld) + "</script>")
    return "\n".join(tags)


# seo_description (optional frontmatter): a shorter search snippet (~155 characters) for the meta and social
# description tags. The page and its card keep using summary.
# Default call-to-action box. A note can override with cta_heading / cta_text in its frontmatter
# (cta_heading: "" drops the heading).
CTA_HEADING = "Discuss your compensation architecture"
CTA_TEXT = "Ready to build something defensible, clear, and built to last? Let&rsquo;s get into the workshop."

# ── FRONTMATTER PARSER ────────────────────────────────────────

def parse_frontmatter(raw):
    """Split YAML-ish frontmatter from markdown body. Returns (meta dict, body str)."""
    meta = {}
    body = raw

    if raw.startswith("---"):
        parts = raw.split("---", 2)
        if len(parts) >= 3:
            for line in parts[1].strip().splitlines():
                if ":" in line:
                    key, _, val = line.partition(":")
                    meta[key.strip()] = val.strip().strip('"')
            body = parts[2].strip()

    return meta, body

# ── DATE FORMATTING ───────────────────────────────────────────

def format_date(date_str):
    for fmt in ("%Y-%m-%d", "%B %d, %Y", "%b %d, %Y"):
        try:
            return datetime.strptime(str(date_str), fmt)
        except ValueError:
            continue
    return None

def display_date(dt):
    return dt.strftime("%B %-d, %Y") if dt else "—"

def sort_key(dt):
    return dt if dt else datetime.min

# ── TEMPLATES ─────────────────────────────────────────────────

ARTICLE_TEMPLATE = """\
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <meta name="description" content="{meta_description}">
    <title>{page_title} | Atlas Strategies</title>
    <link rel="stylesheet" href="../style.css">
{seo_head}
{ga_tag}
</head>
<body>

<a class="skip-link" href="#main-content">Skip to main content</a>

<header class="fn-article-hero">
    <div class="container">
        <div class="fn-breadcrumb">
            <a href="/">Atlas Strategies</a>
            <span>/</span>
            <a href="/field-notes.html">Field Notes</a>
        </div>
        <h1 class="fn-article-title">{title}</h1>
        <p class="fn-article-meta">{date} &middot; By <a href="/#about">Jared Jarreau</a>{series_meta}</p>
    </div>
</header>

<main id="main-content">
    <div class="fn-article-body">

        {body_html}

        <div class="fn-cta-box">
            {cta_heading_html}<p>{cta_text}</p>
            <a href="{calendar_url}" class="btn btn-primary" target="_blank" rel="noopener noreferrer"
               aria-label="Schedule a Discovery Session (opens in new tab)">
                Schedule a Discovery Session
            </a>
        </div>

    </div>
</main>

<footer id="footer-bar" role="contentinfo">
    <span class="footer-bar-center">&copy; 2026 Atlas Strategies. All rights reserved.</span>
    <span class="footer-swam">SWaM Certified Small Business</span>
    <a href="/field-notes.html" class="footer-fn-link">Field Notes</a>
    <a href="/referrals.html" class="footer-fn-link">Refer a Client</a>
</footer>

</body>
</html>
"""

INDEX_TEMPLATE = """\
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <meta name="description" content="Field Notes from Atlas Strategies — long-form insights on compensation architecture, job design, and skills-based organizations.">
    <title>Field Notes | Atlas Strategies</title>
    <link rel="stylesheet" href="style.css">
{seo_head}
{ga_tag}
</head>
<body>

<a class="skip-link" href="#main-content">Skip to main content</a>

<header class="fn-page-hero">
    <a href="/" class="fn-back-link">&#8592; Atlas Strategies</a>
    <h1 class="fn-page-title">Field <em>Notes</em></h1>
    <p class="fn-page-sub">Long-form thinking on compensation architecture, job design, and the future of skills-based organizations.</p>
</header>

<main id="main-content">
    <div class="fn-feed">
{cards}
    </div>
</main>

<footer id="footer-bar" role="contentinfo">
    <span class="footer-bar-center">&copy; 2026 Atlas Strategies. All rights reserved.</span>
    <span class="footer-swam">SWaM Certified Small Business</span>
    <a href="/field-notes.html" class="footer-fn-link">Field Notes</a>
    <a href="/referrals.html" class="footer-fn-link">Refer a Client</a>
</footer>

</body>
</html>
"""

CARD_TEMPLATE = """\
        <article class="fn-card">
            <span class="fn-date">{date}</span>
{series_html}            <h2 class="fn-card-title">
                <a href="/field-notes/{slug}.html">{title}</a>
            </h2>
            <p class="fn-card-summary">{summary}</p>
            <a href="/field-notes/{slug}.html" class="fn-read-more">Read More &#8594;</a>
        </article>
"""

# ── BUILD ─────────────────────────────────────────────────────

def build():
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    md_files = glob.glob(os.path.join(NOTES_DIR, "*.md"))
    if not md_files:
        print(f"No .md files found in {NOTES_DIR}/")
        return

    posts = []

    for path in md_files:
        with open(path, encoding="utf-8") as f:
            raw = f.read()

        meta, body = parse_frontmatter(raw)

        title   = meta.get("title", "Untitled")
        slug    = meta.get("slug") or re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")
        summary = meta.get("summary", "")
        dt      = format_date(meta.get("date", ""))
        date_str = display_date(dt)

        body_html = markdown.markdown(body, extensions=["extra", "nl2br"])

        cta_heading = meta.get("cta_heading", CTA_HEADING)
        series = meta.get("series", "")
        article_html = ARTICLE_TEMPLATE.format(
            series_meta=f" &middot; {series}" if series else "",
            title=title,
            summary=summary,
            date=date_str,
            body_html=body_html,
            calendar_url=CALENDAR_URL,
            ga_tag=GA_TAG,
            page_title=meta.get("seo_title", title),
            meta_description=html.escape(meta.get("seo_description", summary), quote=True),
            seo_head=seo_head(meta.get("seo_title", title), meta.get("seo_description", summary), f"/{OUTPUT_DIR}/{slug}.html", "article",
                              dt.strftime("%Y-%m-%d") if dt else None),
            cta_heading_html=f"<h3>{cta_heading}</h3>\n            " if cta_heading else "",
            cta_text=meta.get("cta_text", CTA_TEXT),
        )

        out_path = os.path.join(OUTPUT_DIR, f"{slug}.html")
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(article_html)

        print(f"  ✓ {out_path}")

        # The index card can use a shorter title/summary than the article itself
        posts.append({
            "title": meta.get("card_title", title),
            "slug": slug,
            "summary": meta.get("card_summary", summary),
            "date_str": date_str,
            "dt": dt,
            "order": int(meta.get("order", 99)),
            "series": series,
        })

    # Sort newest first; posts sharing a date use the optional `order:` field (1 = top)
    posts.sort(key=lambda p: p["order"])
    posts.sort(key=lambda p: sort_key(p["dt"]), reverse=True)

    cards = "".join(
        CARD_TEMPLATE.format(
            date=p["date_str"],
            slug=p["slug"],
            title=p["title"],
            summary=p["summary"],
            series_html=f'            <p class="fn-series">{p["series"]}</p>\n' if p["series"] else "",
        )
        for p in posts
    )

    index_html = INDEX_TEMPLATE.format(cards=cards, ga_tag=GA_TAG, seo_head=seo_head(
        "Field Notes | Atlas Strategies",
        "Field Notes from Atlas Strategies — long-form insights on compensation architecture, job design, and skills-based organizations.",
        "/field-notes.html"))
    with open(INDEX_FILE, "w", encoding="utf-8") as f:
        f.write(index_html)

    print(f"  ✓ {INDEX_FILE}  ({len(posts)} article{'s' if len(posts) != 1 else ''})")
    # sitemap.xml: static pages + every field note (regenerated on each build)
    urls = [f"{SITE}{u}" for u in STATIC_PAGES] + [f"{SITE}/{OUTPUT_DIR}/{p['slug']}.html" for p in posts]
    with open("sitemap.xml", "w", encoding="utf-8") as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n')
        f.writelines(f"  <url><loc>{u}</loc></url>\n" for u in urls)
        f.write("</urlset>\n")
    print(f"  ✓ sitemap.xml  ({len(urls)} URLs)")
    print("\nDone. Deploy the field-notes/ directory, field-notes.html and sitemap.xml.")

if __name__ == "__main__":
    build()
