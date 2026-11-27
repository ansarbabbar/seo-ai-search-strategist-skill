# SEO AI Search Strategist V3.0

A workspace-scoped SEO and AI-search operations skill for Google Antigravity. It supports WordPress, Laravel, Next.js/React, and custom-coded websites, with dedicated workflows for technical SEO, keyword research, competitors, content, AI-search measurement, crawler governance, agent-ready UX, migrations, and reporting.

## Install in Antigravity

Clone this repository into the workspace skill directory:

```bash
git clone https://github.com/ansarbabbar/seo-ai-search-strategist.git .agents/skills/seo-ai-search-strategist
```

Or download the V3.0 release ZIP and extract its contents into:

```text
<workspace-root>/.agents/skills/seo-ai-search-strategist/
```

Antigravity 2.0 and its CLI also support global skill installation under `~/.gemini/config/skills/seo-ai-search-strategist/`. For a shared project skill, prefer the workspace `.agents/skills/` location and commit it to version control. Invoke it with `/seo-ai-search-strategist` where slash-command invocation is supported, or let Antigravity select it from the task description. Reload skills or start a new session after installation when needed.

## What V3 adds

- Current AI-search measurement playbooks for Google's Search generative-AI performance report and Bing Webmaster Tools AI Performance.
- Explicit separation of AI search crawlers, model-training crawlers, user-triggered fetchers, referral analytics, and browser-agent task success.
- Provider-specific crawler governance for Google, OpenAI, Anthropic, Perplexity, and Bing, with owner approval required before access-control changes.
- Agent-ready UX audit guidance grounded in DOM, accessibility-tree, and rendered-page behavior.
- Improved ecommerce/local search guidance, evidence tracking, and implementation QA.
- New read-only diagnostic scripts and unit tests.
- Corrected V2 manifest/reference drift; all listed files exist in this V3 package.

## First run

Start with a read-only baseline:

```text
/seo-ai-search-strategist
Run a read-only SEO and AI-search baseline for this workspace. Identify the site stack, key templates, SEO metadata/schema owners, robots and sitemap configuration, and available measurement sources. Inspect representative routes. Separate standard search performance, AI citations/impressions, crawler activity, and agent task usability. Do not modify files. Return evidence, limitations, and a prioritized roadmap.
```

## Package map

- `SKILL.md` — primary instructions and decision tree.
- `references/` — platform, stack, content, technical, AI search, crawler, and agent UX knowledge.
- `workflows/` — task-specific execution playbooks.
- `scripts/` — bounded diagnostics and data normalizers; inspect `--help` before running.
- `tests/` — standard-library unit tests.
- `schemas/` — JSON schemas for evidence and AI-visibility observations.
- `templates/` — reusable audit, migration, reporting, keyword, competitor, backlink, and AI benchmark templates.

## Safety and limitations

The scripts do not connect automatically to private Search Console, Analytics, Bing, backlink, or AI-platform accounts. Analyze user-supplied exports unless an authorized API integration is separately configured. Network scripts are diagnostic helpers, not full search-engine crawlers. A robots.txt parser does not prove that a provider can fetch a page through a CDN/WAF, and a self-declared bot user-agent does not prove request authenticity.

The skill defaults to read-only audits. It requires explicit authorization before changing production code, robots.txt, WAF rules, DNS, feeds, indexation directives, redirects, or publishing content. It does not guarantee rankings, indexing, AI citations, referrals, or agent completion.

## Version

V3.0.0 — 27 November 2026.
