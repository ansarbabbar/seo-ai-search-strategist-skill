# AI Crawler Governance Workflow

1. Establish the owner's preference separately for Search visibility, model training use, user-triggered fetching, ads validation, and browser-agent actions.
2. Read the current official crawler documentation for every selected provider. Verify current token names, purpose, robots behavior, IP publication, and applicable product-level settings.
3. Inventory each site host and subdomain. Fetch or inspect robots.txt, meta robots, X-Robots-Tag, CDN/WAF rules, authentication, rate limits, and relevant access logs.
4. Run `python scripts/robots_ai_access_audit.py --help`; use it as a directive inventory, not a definitive crawler-permission simulator.
5. Create a decision matrix listing: provider/agent, purpose, current setting, desired setting, effect, verification method, and owner decision.
6. Explain that training opt-outs and search discovery can be independent, and user-triggered fetches can have different robots behavior. Do not recommend a blanket allow or block.
7. Prepare a proposed robots/WAF/config diff and rollback plan. Obtain explicit approval before any live change.
8. Test the approved change per host and path. Check robots retrieval, status codes, WAF logs, request identity, and provider documentation.
9. Recheck after provider control or IP-range updates. Do not hardcode provider IPs into long-lived configs.
10. Report residual uncertainty: a rules file does not authenticate a request, force compliance by every system, or guarantee search inclusion.
