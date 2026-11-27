import argparse
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from ai_visibility_normalizer import normalize_rows


class VisibilityNormalizerTests(unittest.TestCase):
    def setUp(self):
        self.args = argparse.Namespace(
            source="bing-ai-performance", date_column="Date", url_column="Page",
            query_column="Grounding query", intent_column="Intent", country_column="Country",
            device_column="Device", metric_column="Citations", metric_name="bing_ai_citations",
        )

    def test_normalizes_values_and_keeps_source_fields(self):
        rows = [{"Date": "2026-11-01", "Page": "https://example.com/a", "Grounding query": "best tool",
                 "Intent": "Commercial", "Country": "US", "Device": "Desktop", "Citations": "1,234"}]
        result = normalize_rows(rows, self.args)
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]["metric_value"], 1234.0)
        self.assertEqual(result[0]["metric_name"], "bing_ai_citations")
        self.assertEqual(result[0]["source"], "bing-ai-performance")
        self.assertIn("Citations", result[0]["raw_record"])

    def test_rejects_non_numeric_metrics(self):
        with self.assertRaisesRegex(ValueError, "not numeric"):
            normalize_rows([{"Date": "2026-11-01", "Page": "x", "Grounding query": "q", "Intent": "i",
                             "Country": "US", "Device": "Desktop", "Citations": "unknown"}], self.args)

    def test_rejects_missing_columns(self):
        with self.assertRaisesRegex(ValueError, "Missing input columns"):
            normalize_rows([{"Date": "2026-11-01", "Citations": "2"}], self.args)


if __name__ == "__main__":
    unittest.main()
