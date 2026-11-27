# Technical SEO Engineering

Audit HTTP behavior, crawlability, indexability, canonicalization, robots, sitemaps, internal discovery, rendering, architecture, internationalization, structured data, performance and security.

## HTTP and URL behavior
- Check HTTPS, host normalization, redirects, chains/loops, status codes, query variants, case, slash and encoding.
- Missing pages should return real 404/410 where appropriate; avoid blanket 200 and redirect-to-home behavior.
- HEAD may differ from GET. Test GET responses and rendered output.
- Respect CDN/WAF and production safety.

## Indexability
Inspect status, meta robots, X-Robots-Tag, canonical, sitemap inclusion, internal links, duplicates, soft 404s, pagination, filters and parameter URLs. Canonical is a hint; align redirects, internal links and sitemap URLs.

## Robots and sitemap
Robots controls crawling, not guaranteed deindexing. Sitemaps should contain canonical, indexable, useful 200 URLs. `lastmod` must represent meaningful changes. Inclusion does not guarantee indexing.

## JavaScript/rendering
Compare raw HTML and rendered DOM. Ensure primary content, metadata, schema and links are available. Check hydration, client navigation, route-specific metadata, loading/error states, status codes and anchor hrefs.

## Architecture
Map page types, URL taxonomy, depth, orphan pages, breadcrumbs, contextual links, facets, archives and crawl traps.

## Performance
Use field data (CrUX/GSC) for real-user outcomes and lab data for diagnosis. Current Core Web Vitals are LCP, INP and CLS. Diagnose by template/device; don't promise ranking gains from a lab score.

## International
Use a coherent URL strategy, correct reciprocal hreflang, self references, language-specific content and canonical alignment. Hreflang does not replace canonicalization.

## Security
Bot UAs can be spoofed. Verify crawlers when necessary. Do not broadly whitelist bots or disable WAF protections without approval.
