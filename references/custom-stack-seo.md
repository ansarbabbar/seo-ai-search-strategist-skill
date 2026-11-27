# Custom-Coded Website SEO

Map server, language, router, templates, rendering, CMS, edge/CDN, database, deployment and release process before recommendations.

Build a central SEO contract for each indexable route: status, title, description, canonical, robots, hreflang, Open Graph, schema, primary content and crawlable links. Keep output server-rendered or pre-rendered when feasible for high-value pages.

Ensure:
- Correct status codes and no blanket 200 for missing routes.
- Consistent canonical host/protocol/path normalization.
- Sitemap contains only canonical, indexable 200 URLs.
- Robots directives are not contradictory.
- Internal links are real anchors with stable hrefs.
- Route-specific metadata and structured data are correct.
- Query parameters and filters have a deliberate indexation strategy.
- Tests cover representative route types and edge cases.

Use the existing framework conventions and avoid adding dependencies without a clear need.
