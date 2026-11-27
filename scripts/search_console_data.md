# Search Console / Analytics / PageSpeed Data Integration Notes

The skill can analyze CSV exports without account credentials. For direct API access, configure separately with approved least-privilege credentials.

## Google Search Console API

Official docs: https://developers.google.com/webmaster-tools
Use OAuth 2.0 and the Search Console API Search Analytics query endpoint. Restrict access to the required verified property. Query by date, page, query, country, device and search appearance as needed. API rows may be sampled/limited and are not a complete raw query log. Record property, filters, dimensions, date range and extraction timestamp. Never commit OAuth tokens or client secrets.

## GA4 Data API

Official docs: https://developers.google.com/analytics/devguides/reporting/data/v1
Use read-only access where possible. Query landing page, session source/medium, key events and revenue with consistent attribution/date definitions. Distinguish sessions from GSC clicks.

## PageSpeed Insights API

Official docs: https://developers.google.com/speed/docs/insights/v5/get-started
Use for Lighthouse lab diagnostics and available CrUX field metrics. API key should be stored in an environment variable or secret manager, never hardcoded. A single URL run is not a sitewide performance audit.

## Bing Webmaster Tools

Use the official portal/API documentation and authorized site access. Preserve export date and metric definitions.

## Third-party SEO providers

Use their official APIs and terms. Keep provider-specific metrics in separate fields; do not merge unlike scores into a single “authority” number.

## Secure integration checklist

- Use least-privilege OAuth scopes.
- Store secrets outside repository and prompt output.
- Do not expose tokens in logs or generated reports.
- Respect API quotas and terms.
- Handle 401/403/429 and partial responses.
- Record extraction metadata and data freshness.
