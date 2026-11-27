# AI Crawler Governance and Content-Use Controls

## Begin with the owner's intent

Do not ask ‚ÄúShould we block AI bots?‚Äù as one binary question. Separate the requested outcome:

- Search discovery / citations.
- Model training or model improvement data collection.
- User-triggered fetches when a person asks an AI assistant to open a URL.
- Ad landing-page validation.
- Browser-agent task access (interactive pages, forms, purchases, bookings).

A provider may use different agents and controls for each. Blocking the training crawler can be compatible with allowing its search crawler, depending on the provider. A user-triggered fetch may not obey the same controls as an automatic crawler.

## Current provider distinctions ‚Äî verify before use

| Provider | Search / discovery | Training / model development | User-triggered fetch | Notes |
|---|---|---|---|---|
| Google | Googlebot and Search systems; Search generative-AI controls in Search Console | `Google-Extended` is used for certain non-Search generative AI model-training/grounding choices | Varies by product and access mechanism | `Google-Extended` does not replace Google Search controls. Search generative-AI opt-out is a separate Search Console setting. |
| OpenAI | `OAI-SearchBot` for ChatGPT Search | `GPTBot` in the foundation-model training use | `ChatGPT-User` for user-initiated fetches | OpenAI states these controls are independent; ChatGPT-User is not used to determine Search inclusion and robots rules may not apply to user-initiated fetches. |
| Anthropic | `Claude-SearchBot` for Claude search | `ClaudeBot` for potential model-development/training use | `Claude-User` | Anthropic states each token is independently controlled with robots.txt; it supports `Crawl-delay`. Anthropic announced on 30 Oct 2026 a rollout of an additional machine-readable no-AI-training preference signal based on evolving IETF AIPREF work. Re-check the official format and precedence before configuring it. Explicit ClaudeBot directives take priority per Anthropic's current help article. |
| Perplexity | `PerplexityBot` for search result surfacing | Official documentation says PerplexityBot is not used to crawl content for foundation-model training | `Perplexity-User` for user-requested retrieval | Perplexity says Perplexity-User generally ignores robots.txt. Follow current official IP verification and WAF guidance. |
| Microsoft / Bing | `Bingbot` for Bing crawl/index and Bing AI grounding eligibility | Check current Microsoft policy/control documentation for any distinct model-training usage | Surface-specific | Bing AI Performance is a reporting surface, not a crawler identity. Do not treat all Microsoft user agents as equivalent. |

## Google controls to keep separate

- Search generative-AI control: Search Console setting that manages whether site content is used for grounding/display in Google Search generative-AI features such as AI Overviews and AI Mode.
- `Google-Extended`: robots.txt product token for certain Google generative-AI training/grounding uses outside Google Search; it does not act as the Search generative-AI opt-out.
- `nosnippet`, `max-snippet`, and `data-nosnippet: snippet/passage controls with specific behavior; not interchangeable with `noindex`.
- `noindex`: prevents a page from appearing in Google Search when processed; not a narrowly targeted ‚ÄúAI only¢Äù control.

Use current published IP data: https://openai.com/searchbot.json, https://openai.com/gptbot.json, https://openai.com/chatgpt-user.json, and https://openai.com/adsbot.json. Never rely on user-agent alone for security allowlisting.

## Anthropic controls

The current official help article names `ClaudeBot`, `Claude-SearchBot`, and `Claude-User`; it also states that bots respect robots.txt and that `Crawl-delay` is supported. Anthropic warns that IP blocking can interfere with its ability to read robots.txt. Anthropic's newer machine-readable training-preference rollout is evolving; verify its official syntax/precedence before implementation rather than inventing directives.

## Perplexity controls

The official crawler documentation distinguishes `PerplexityBot` and `Perplexity-User`. It publishes separate IP JSON endpoints and recommends pairing user-agent checks with current IP verification for WAF configuration. It states Perplexity-User is user-requested and generally ignores robots.txt. Verify the exact current documentation and all hosts involved in a request.

## Safe implementation process

1. Record current robots.txt for every relevant host/subdomain.
2. Record meta robots and `X-Robots-Tag` behavior for target templates.
3. Inspect CDN/WAF/security plugins, bot-management settings, authentication, rate limiting, and request logs.
4. Verify each provider's current user-agent names, control semantics, published IP endpoints, and update cadence.
5. Build a matrix showing current setting, desired setting, impact on search/training/user-fetch/agent tasks, and owner decision.
6. Prepare a diff only; do not deploy or alter live controls without approval.
7. Test on staging or a controlled route, validate provider verification where possible, monitor logs, and document rollback.

## Important limitation

A robots.txt declaration expresses crawl preferences and does not authenticate a request, guarantee compliance by every system, guarantee indexation, or bypass a WAF. User-agent strings are spoofable. IP allowlists must be maintained from provider-published sources and should never be copied from stale blog posts. A robots audit script reports explicit directives; it does not simulate every crawler's complete access decision.
