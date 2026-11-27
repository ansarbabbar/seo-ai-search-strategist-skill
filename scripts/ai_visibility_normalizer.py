#!/usr/bin/env python3
"""Normalize one provider CSV export without merging unlike AI/search metrics."""
from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path

OUTPUT_FIELDS = [
    "source", "source_row", "reported_date", "page_url", "query", "intent",
    "country", "device", "metric_name", "metric_value", "metric_value_raw", "raw_record",
]


def clean(row: dict, column: str | None) -> str:
    return (row.get(column, "") or "").strip() if column else ""


def normalize_rows(rows: list[dict], args: argparse.Namespace) -> list[dict]:
    if not rows:
        raise ValueError("Input CSV has no data rows")
    headers = set(rows[0].keys())
    required = {args.metric_column}
    for optional in (args.date_column, args.url_column, args.query_column, args.intent_column, args.country_column, args.device_column):
        if optional:
            required.add(optional)
    missing = sorted(required - headers)
    if missing:
        raise ValueError("Missing input columns: " + ", ".join(missing))

    output = []
    for number, row in enumerate(rows, start=2):
        raw = clean(row, args.metric_column)
        if raw == "":
            continue
        metric_value = raw.replace(",", "").strip()
        try:
            number_value = float(metric_value)
        except ValueError as exc:
            raise ValueError(f"Row {number}: metric value {raw!r} is not numeric") from exc
        output.append({
            "source": args.source,
            "source_row": number,
            "reported_date": clean(row, args.date_column),
            "page_url": clean(row, args.url_column),
            "query": clean(row, args.query_column),
            "intent": clean(row, args.intent_column),
            "country": clean(row, args.country_column),
            "device": clean(row, args.device_column),
            "metric_name": args.metric_name,
            "metric_value": number_value,
            "metric_value_raw": raw,
            "raw_record": json.dumps(row, ensure_ascii=False, sort_keys=True),
        })
    return output


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="Provider CSV export")
    parser.add_argument("--source", required=True, help="Provider/report label, e.g. gsc-genai or bing-ai-performance")
    parser.add_argument("--date-column", default="", help="Column containing report date")
    parser.add_argument("--url-column", default="", help="Column containing page URL")
    parser.add_argument("--query-column", default="", help="Column containing query/grounding phrase")
    parser.add_argument("--intent-column", default="", help="Column containing intent label")
    parser.add_argument("--country-column", default="", help="Column containing country")
    parser.add_argument("--device-column", default="", help="Column containing device")
    parser.add_argument("--metric-column", required=True, help="Column containing a numeric metric")
    parser.add_argument("--metric-name", required=True, help="Explicit metric name, e.g. gsc_ai_impressions or bing_ai_citations")
    parser.add_argument("--output", "-o", default="ai-visibility-normalized.csv")
    args = parser.parse_args()

    try:
        with open(args.input, newline="", encoding="utf-8-sig") as handle:
            rows = list(csv.DictReader(handle))
        normalized = normalize_rows(rows, args)
        if not normalized:
            raise ValueError("No rows had a non-empty metric value")
        with open(args.output, "w", newline="", encoding="utf-8") as handle:
            writer = csv.DictWriter(handle, fieldnames=OUTPUT_FIELDS)
            writer.writeheader()
            writer.writerows(normalized)
    except (OSError, csv.Error, ValueError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2

    print(f"Normalized {len(normalized)} rows from {args.source} as {args.metric_name} -> {args.output}")
    print("Note: metric values remain provider-specific; do not sum unlike metric_name values.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
