# V2.0 Diagnostic Scripts

Python 3.9+; standard library only. No credentials or API keys are embedded.

Run `python script.py --help` before use. Network scripts request only URLs you explicitly supply. Use only domains you own or have permission to test. Keep request rates conservative; do not bypass access controls, CAPTCHAs, WAFs or robots policies. Scripts are diagnostics, not a replacement for a full crawler, browser rendering, Search Console, or human review.

## Included
- `sitemap_inventory.py`: fetch sitemap XML/index and export URLs.
- `site_crawler.py`: bounded same-host crawl with max URL/depth controls.
- `page_seo_audit.py`: extract title, description, canonical, robots, H1, headings, links, image alt and JSON-LD presence from HTML response.
- `url_status_check.py`: check explicit URL list for status, final URL, content type, redirects.
- `keyword_cluster.py`: normalize and group keyword CSV rows using token similarity; manual intent/SERP review is mandatory.
- `backlink_csv_analyzer.py`: summarize backlink export by referring domain and flag patterns for manual review; no automated toxicity verdict.

All outputs are CSV/JSON in the current directory unless specified.
