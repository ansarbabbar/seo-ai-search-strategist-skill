# SEO AI Search Strategist V2.0

Advanced workspace-scoped Antigravity skill for SEO research, technical diagnostics, implementation planning, GEO/AI visibility benchmarking, competitor intelligence, and reporting.

## Install

Copy this folder into the target repository:

```text
<workspace-root>/
└── .agents/
    └── skills/
        └── seo-ai-search-strategist/
            ├── SKILL.md
            ├── references/
            ├── workflows/
            ├── templates/
            ├── scripts/
            └── schemas/
```

Antigravity workspace skills are loaded from `<workspace-root>/.agents/skills/<skill-folder>/`. They can be committed to the project repository for team reuse. Invoke with `/seo-ai-search-strategist` where slash invocation is supported, or let the agent select it automatically based on the task. If newly added skills are not detected, reload skills or start a new agent session.

## What's new in V2.0

- Competitor and SERP intelligence workflow.
- Keyword discovery, clustering, intent classification and URL mapping workflow.
- Technical SEO automation scripts for sitemap inventory, crawl checks, on-page extraction, metadata audits, and internal-link discovery.
- Backlink CSV analysis and opportunity triage.
- GEO/AI visibility prompt benchmark protocol and scorecard.
- Content gap, topical map, content decay and editorial planning workflows.
- Search Console / Analytics / PageSpeed data integration guidance.
- Safer implementation, privacy, approval, reproducibility and QA gates.
- Expanded templates, schemas and evidence standards.

## First run

Start with a read-only audit:

```text
/seo-ai-search-strategist
Run a read-only SEO discovery and baseline for this project. Identify the stack, templates, current metadata/schema/sitemap/robots implementation, crawlable routes, and measurement data available. Do not modify files. Report evidence, gaps, and a prioritized plan.
```

## Useful task prompts

- "Build a keyword universe from these Search Console and keyword-tool exports. Cluster by intent and map clusters to existing or proposed URLs."
- "Analyze these competitor URLs and SERP exports. Identify content gaps and defensible differentiation. Do not invent keyword metrics."
- "Run a read-only technical crawl of the staging domain. Check status codes, titles, descriptions, canonicals, robots, headings, images and internal links."
- "Analyze this backlink export. Separate relevant editorial links, neutral links, suspicious patterns and outreach opportunities. Do not recommend disavow from a vendor toxicity score alone."
- "Create a controlled AI visibility baseline for these 30 prompts across the selected engines and locale. Record citations and methodology."
- "Implement the approved metadata and sitemap fixes on a branch, test representative routes, and report before/after."

## Script safety

Read `scripts/README.md`. Run each script with `--help` first. Network scripts only check URLs explicitly provided. Use only domains you own or have permission to test; keep concurrency low and obey rate limits. Never commit credentials.

## Limitations

This package does not itself connect Search Console, Analytics, backlink platforms, or AI engines. It can analyze exports and public site data. API access requires separately configured OAuth/API credentials and approved integrations. The skill does not grant production access or guarantee rankings, indexing, rich results, or AI citations.
