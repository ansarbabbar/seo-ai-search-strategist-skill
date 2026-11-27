import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from ai_bot_log_analyzer import classify_user_agent, parse_log_line, summarize


class BotLogAnalyzerTests(unittest.TestCase):
    def test_classifier_separates_search_and_training(self):
        self.assertEqual(classify_user_agent("Mozilla GPTBot/1.0"), ("GPTBot", "model_training"))
        self.assertEqual(classify_user_agent("Mozilla OAI-SearchBot/1.0"), ("OAI-SearchBot", "search_crawler"))
        self.assertIsNone(classify_user_agent("Mozilla/5.0"))

    def test_parse_common_log_format(self):
        line = '192.0.2.1 - - [27/Nov/2026:10:11:12 +0000] "GET /robots.txt HTTP/1.1" 200 321 "-" "Mozilla/5.0 GPTBot/1.0"'
        event = parse_log_line(line)
        self.assertEqual(event["claimed_bot"], "GPTBot")
        self.assertEqual(event["category"], "model_training")
        self.assertEqual(event["date"], "2026-11-27")

    def test_summary_never_claims_origin_verified(self):
        lines = [
            '192.0.2.1 - - [27/Nov/2026:10:11:12 +0000] "GET /a HTTP/1.1" 200 321 "-" "OAI-SearchBot/1.0"',
            '192.0.2.2 - - [27/Nov/2026:10:12:12 +0000] "GET /a HTTP/1.1" 200 321 "-" "OAI-SearchBot/1.0"',
        ]
        rows, matched, unmatched = summarize(lines)
        self.assertEqual(matched, 2)
        self.assertEqual(unmatched, 0)
        self.assertEqual(rows[0]["unique_source_ip_count"], 2)
        self.assertFalse(rows[0]["origin_verified"])


if __name__ == "__main__":
    unittest.main()
