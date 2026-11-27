#!/usr/bin/env python3
"""Inventory robots.txt directives for common search and AI agents.

This is a transparent directive inventory, not a complete robots evaluator.
It does not authenticate crawlers or test CDN/WAF behavior.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Iterable
from urlib.error import URLError
from urllib.parse import urlparse
from urllib.request import Request, urlopen

AGENTS = [
    ("Googlebot", "Google Search crawler"),
    ("Google-Extended", "Google generative-AI content-use control token; usually not a request user-agent"),
    ("Bingbot", "Bing Search crawler"),
    ("OAI-SearchBot", "OpenAI / ChatGPT Search crawler"),
    ("GPTBot", "OpenAI model-training crawler"),
    ("ChatGPT-User", "OpenAI user-initiated page fetch"),
    ("OAI-AdsBot", "OpenAI ad landing-page validator"),
    ("ClaudeBot", "Anthropic model-training crawler"),
    ("Claude-SearchBot", "Anthropic search crawler"),
    ("Claude-User", "Anthropic user-initiated fetch"),
    ("PerplexityBot", "Perplexity search crawler"),
    ("Perplexity-User", "Perplexity user-initiated fetch"),
 ]


@dataclass
class Group:
    user_agents: list[str] = field(default_factory=list)
    directives: list[dict[str, str]] = field(default_factory=list)

    @property
    def has_rules(self) -> bool:
        return any(d["directive"].lower() not in {"user-agent", "sitemap"} for d in self.directives)


def parse_robots(text: str) -> tuple[list[Group], list[str]]:
    """Parse groups and global sitemap lines while preserving directive order."""
    groups: list[Group] = []
    global_sitemaps: list[str] = []
    current: Group | None = None

    for raw_line in text.splitlines():
        line = raw_line.split("#", 1)[0].strip()
        if not line or ":" not in line:
            continue
        key, value = line.split(":", 1)
        key, value = key.strip().lower(), value.strip()
        if not value and key != "disallow":
            continue

        if key == "user-agent":
            if current is None:
                current = Group()
            elif current.has_rules:
                groups.append(current)
                current = Group()
            current.user_agents.append(value)
            continue

        if key == "sitemap" and current is None:
            global_sitemaps.append(value)
            continue

        if current is None:
            # Directives before the first user-agent are not attributed to a group.
            continue
        current.directives.append({"directive": key, "value": value})

    if current and current.user_agents:
        groups.append(current)
    return groups, global_sitemaps


def applicable_groups(agent: str, groups: Iterable[Group]) -> tuple[list[Group], str]:
    """Return exact-agent groups where present, otherwise wildcard groups."""
    all_groups = list(groups)
    exact = [g for g in all_groups if any(u.casefold() == agent.casefold() for u in g.user_agents)]
    wildcard = [g for g in all_groups if any(u.strip() == "*" for u in g.user_agents)]
    return (exact, "exact") if exact else (wildcard, "wildcard fallback")


def load_source(source: str, timeout: float, max_bytes: int) -> tuple[str, str]:
    parsed = urlparse(source)
    if parsed.scheme in {"http", "https"} and parsed.netloc:
        request = Request(source, headers={"User-Agent": "SEO-AI-Search-Strategist/3.0 (+robots audit)"})
        with urlopen(request, timeout=timeout) as response:
            raw = response.read(max_bytes + 1)
        if len(raw) > max_bytes:
            raise ValueError(f"robots.txt exceeds the {max_bytes:,}-byte safety limit")
        return raw.decode("utf-8-sig", errors="replace"), source
    path = Path(source)
    raw = path.read_bytes()
    if len(raw) > max_bytes:
        raise ValueError(f"Input file exceeds the {max_bytes:,}-byte safety limit")
    return raw.decode("utf-8-sig", errors="replace"), str(path.resolve())


def build_report(text: str, source: str) -> dict:
    groups, global_sitemaps = parse_robots(text)
    agents = []
    for token, purpose in AGENTS:
        selected, selection = applicable_groups(token, groups)
        rules = []
        for group_index, group in enumerate(selected, start=1):
            rules.append({
                "selected_group": group_index,
                "user_agents": group.user_agents,
                "directives": group.directives,
                "fully_disallowed": any(
                    d["directive"] == "disallow" and d["value"] == "/"
                    for d in group.directives
                ),
                "crawl_delay": [d["value"] for d in group.directives if d["directive"] == "crawl-delay"],
            })
        agents.append({
            "agent_token": token,
            "purpose": purpose,
            "matching_rule_source": selection if selected else "no matching group",
            "matching_groups": rules,
        })
    return {
        "report_version": "1.0",
        "checked_at": datetime.now(timezone.utc).isoformat(),
        "source": source,
        "source_sha256": hashlib.sha256(text.encode("utf-8")).hexdigest(),
        "group_count": len(groups),
        "global_sitemaps": global_sitemaps,
        "agents": agents,
        "limitations": [
            "This is a directive inventory, not a complete RFC 9309 access-decision simulator.",
            "Provider-specific behavior and robots interpretation must be checked in current official documentation.",
            "User-agent strings are spoofable; this report does not authenticate requests or validate source IPs.",
            "This report cannot inspect CDN/WAF rules, authentication, meta robots, X-Robots-Tag, or indexation.",
            "Google-Extended is a product control token and is not generally a crawler request user-agent.",
        ],
    }


def render_text(report: dict) -> str:
    lines = [f"Robots AI access audit: {report['source']}", f"Checked: {report['checked_at']}", f"Groups found: {report['group_count']}", ""]
    for item in report["agents"]:
        lines.append(f"{item['agent_token']} — {item['purpose']}")
        if not item["matching_groups"]:
            lines.append("  No explicit matching group and no wildcard fallback found.")
            continue
        lines.append(f"  Selected: {item['matching_rule_source']}")
        for group in item["matching_groups"]:
            if not group["directives"]:
                lines.append("  (No directives in selected group)")
            for directive in group["directives"]:
                lines.append(f"  {directive['directive']}: {directive['value']}")
            if group["fully_disallowed"]:
                lines.append("  WARNING: selected group includes Disallow: /")
    lines.extend(["", "Limitations:"])
    lines.extend(f"- {note}" for note in report["limitations"])
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", help="Path to robots.txt or an explicit robots.txt URL")
    parser.add_argument("--output", "-o", help="Output JSON path; defaults to stdout in JSON mode")
    parser.add_argument("--format", choices=("json", "text"), default="json")
    parser.add_argument("--timeout", type=float, default=15.0)
    parser.add_argument("--max-bytes", type=int, default=1_000_000)
    args = parser.parse_args()

    if args.timeout <= 0 or args.max_bytes <= 0:
        parser.error("--timeout and --max-bytes must be positive")
    try:
        text, resolved_source = load_source(args.source, args.timeout, args.max_bytes)
        report = build_report(text, resolved_source)
    except (OSError, URLError, TimeoutError, ValueError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2

    output = json.dumps(report, indent=2, ensure_ascii=False) if args.format == "json" else render_text(report)
    if args.output:
        Path(args.output).write_text(output + "\n", encoding="utf-8")
        print(f"Wrote {args.format} report to {args.output}")
    else:
        print(output)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
