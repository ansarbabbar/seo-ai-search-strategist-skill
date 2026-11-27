import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from robots_ai_access_audit import applicable_groups, build_report, parse_robots


class RobotsAuditTests(unittest.TestCase):
    def test_consecutive_agents_share_one_group(self):
        groups, sitemaps = parse_robots(
            "User-agent: OAI-SearchBot\nUser-agent: GPTBot\nDisallow: /private\n"
        )
        self.assertEqual(len(groups), 1)
        self.assertEqual(groups[0].user_agents, ["OAI-SearchBot", "GPTBot"])
        self.assertEqual(groups[0].directives[0]["value"], "/private")
        self.assertEqual(sitemaps, [])

    def test_exact_group_takes_precedence_over_wildcard(self):
        groups, _ = parse_robots(
            "User-agent: *\nDisallow: /\n\nUser-agent: OAI-SearchBot\nAllow: /\n"
        )
        selected, method = applicable_groups("OAI-SearchBot", groups)
        self.assertEqual(method, "exact")
        self.assertEqual(selected[0].directives[0]["directive"], "allow")
        fallback, fallback_method = applicable_groups("GPTBot", groups)
        self.assertEqual(fallback_method, "wildcard fallback")
        self.assertEqual(fallback[0].directives[0]["value"], "/")

    def test_global_sitemap_is_preserved(self):
        groups, sitemaps = parse_robots(
            "Sitemap: https://example.com/sitemap.xml\nUser-agent: *\nDisallow: /tmp\n"
        )
        self.assertEqual(sitemaps, ["https://example.com/sitemap.xml"])
        self.assertEqual(len(groups), 1)

    def test_report_contains_limitations_and_google_extended(self):
        report = build_report("User-agent: *\nDisallow: /drafts\n", "test robots")
        tokens = {item["agent_token"] for item in report["agents"]}
        self.assertIn("Google-Extended", tokens)
        self.assertTrue(any("does not authenticate" in note for note in report["limitations"]))


if __name__ == "__main__":
    unittest.main()
