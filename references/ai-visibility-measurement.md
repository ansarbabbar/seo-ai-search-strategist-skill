# AI Search Visibility Measurement

## Measurement taxonomy

| Signal | What it measures | What it does not prove |
|---|---|---|
| Google Search generative-AI impressions | How often eligible site URLs were shown in supported Google Search generative-AI features in the report | Clicks, sessions, citations on other providers, rank position, or conversion |
| Bing AI Performance citations | Aggregated appearances of site URLs as cited sources in supported Bing/Copilot AI experiences | Traffic, clicks, rank, authority, importance, or every individual answer |
| Controlled prompt observation | A captured answer and its source links under recorded test conditions | Stable ranking, broad share of voice, or causality |
| Referral analytics | Sessions/conversions that analytics can attribute to identifiable AI referrers | All AI-influenced visits or unclicked brand exposure |
| Server/CDN crawler logs | Requests and response behavior from claimed or verified bots | Search inclusion, ranking, citation, or training use |
| Agent journey test | Whether an agent can complete a defined journey using the tested interface | Search visibility or general agent success across platforms |

## Google Search Console

Use the dedicated generative-AI performance report where available. Capture Search and Discover surfaces separately, the selected time range, property, country, page, device, and report type. Keep the export timestamp and filters. The report is an additional view of Search performance, not an independent universal AI citation metric. If it is absent, check eligibility/volume and Search generative-AI controls before concluding there is a technical problem.

The Search Analytics API supports its documented search performance dimensions/filters. Do not assume every UI-specific generative-AI report field is exposed via the API. Check current API documentation before automating.

## Bing Webmaster Tools

Export the AI Performance data available to the property. Retain separate files/tables for citation timeline, cited pages, and grounding queries. Grounding queries are aggregated phrases, not complete end-user prompts. Citation Share, topic, intent, or comparison features may have preview/availability constraints; label them as such and verify current access in the UI. The report's aggregates may be sampled or differ between views.

## Other provider benchmark

Use a stable prompt set and fixed test schedule. Maintain a separate row per provider, product, locale, prompt, repeat, and test timestamp. Keep answer capture separate from page citations. Use a citation URL parser only as a convenience; manually confirm the cited page and relevance.

## Referral measurement

Use analytics dimensions that are actually present in the user's property. Group identifiable AI referrers by source/medium and track landing pages, engaged sessions, key events, conversions, and revenue where configured. Document attribution window, channel grouping, cross-domain setup, consent behavior, and any known referrer stripping. Do not make a generic guess for “AI traffic” when no reliable referrer is present.

## Change analysis

Maintain an annotation log: publication/update date, page/URL, change type, changed elements, rollout period, and validation evidence. Compare equivalent time periods and account for demand changes, seasonality, site migrations, reporting changes, model updates, and competitor changes. Phrase results as association unless a controlled experiment supports causal attribution.

## Composite scores

Prefer a dashboard with independent measures. If a stakeholder requests one combined score, first define the intended decision, units, denominators, provider coverage, missing-data policy, weights, normalization, freshness, and sensitivity. Publish component values alongside it and state that the score is a custom operational index, not a platform metric or ranking factor.
