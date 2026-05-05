#!/usr/bin/env python3
import argparse
import csv
import json
import sys
from collections import Counter
from pathlib import Path

FIELD_SIZE_LIMIT = 1024 * 1024 * 64
csv.field_size_limit(FIELD_SIZE_LIMIT)

SOURCE_RULES = [
    {
        "source_type": "gsc_csv",
        "label": "Google Search Console",
        "required_any": [{"query"}, {"page"}, {"date"}, {"country"}, {"device"}, {"search appearance"}],
        "signals": {"clicks", "impressions", "ctr", "position"},
        "metrics": {"clicks", "impressions", "ctr", "position"},
        "expected_columns": {"clicks", "impressions", "ctr", "position"},
        "known_headers": {"query", "page", "date", "country", "device", "search appearance", "clicks", "impressions", "ctr", "position"},
    },
    {
        "source_type": "ga4_csv",
        "label": "GA4",
        "required_any": [{"landing page"}, {"landing page + query string"}, {"page path"}, {"session source / medium"}, {"source / medium"}, {"default channel group"}],
        "signals": {"sessions", "engaged sessions", "total users", "views", "event count", "conversions", "key events", "engagement rate", "bounce rate", "average engagement time", "total revenue"},
        "metrics": {"sessions", "engaged sessions", "total users", "views", "event count", "conversions", "key events", "engagement rate", "bounce rate", "average engagement time", "total revenue"},
        "expected_columns": {"sessions"},
        "known_headers": {
            "landing page", "landing page + query string", "page path", "session source / medium", "source / medium",
            "default channel group", "sessions", "engaged sessions", "total users", "views", "event count", "conversions",
            "key events", "engagement rate", "bounce rate", "average engagement time", "total revenue",
        },
    },
    {
        "source_type": "crawler_csv",
        "label": "Crawler export",
        "required_any": [{"address"}, {"url"}],
        "signals": {"status code", "indexability", "canonical link element 1", "title 1", "meta description 1", "h1-1", "word count"},
        "metrics": {"status code", "word count", "crawl depth", "inlinks"},
        "expected_columns": {"status code", "indexability"},
        "known_headers": {
            "address", "url", "status code", "indexability", "indexability status", "canonical link element 1",
            "title 1", "title 1 length", "meta description 1", "meta description 1 length", "h1-1",
            "word count", "crawl depth", "inlinks", "outlinks", "response time", "content type",
        },
    },
    {
        "source_type": "ahrefs_csv",
        "label": "Ahrefs",
        "required_any": [{"keyword"}, {"url"}],
        "signals": {"volume", "kd", "traffic", "position", "serp features", "parent topic"},
        "metrics": {"volume", "kd", "traffic", "position"},
        "expected_columns": {"volume", "position"},
        "known_headers": {"keyword", "url", "volume", "kd", "traffic", "position", "serp features", "parent topic", "cpc"},
    },
    {
        "source_type": "semrush_csv",
        "label": "Semrush",
        "required_any": [{"keyword"}, {"position"}],
        "signals": {"search volume", "keyword difficulty", "traffic %", "cpc", "url", "previous position"},
        "metrics": {"search volume", "keyword difficulty", "traffic %", "cpc", "position", "previous position"},
        "expected_columns": {"position", "search volume"},
        "known_headers": {"keyword", "position", "previous position", "search volume", "keyword difficulty", "traffic %", "cpc", "url", "serp features"},
    },
]
SOURCE_RULE_BY_TYPE = {rule["source_type"]: rule for rule in SOURCE_RULES}

HEADER_ALIASES = {
    "queries": "query",
    "top queries": "query",
    "pages": "page",
    "landing page": "landing page",
    "landing page + query string": "landing page + query string",
    "page path and screen class": "page path",
    "page path + query string": "page path",
    "session default channel group": "default channel group",
    "first user default channel group": "default channel group",
    "first user source / medium": "source / medium",
    "address": "address",
    "status": "status code",
    "status codes": "status code",
    "canonical": "canonical link element 1",
    "title": "title 1",
    "meta description": "meta description 1",
    "h1": "h1-1",
    "keywords": "keyword",
    "current position": "position",
    "pos.": "position",
    "search vol.": "search volume",
    "volume": "volume",
    "keyword difficulty": "keyword difficulty",
}

COMMON_METRICS = {
    "clicks", "impressions", "ctr", "position", "sessions", "engaged sessions", "total users",
    "views", "event count", "conversions", "key events", "engagement rate", "bounce rate", "average engagement time", "total revenue", "status code", "word count", "crawl depth", "inlinks",
    "volume", "search volume", "kd", "keyword difficulty", "traffic", "traffic %", "cpc", "previous position",
}


def normalize_header(value):
    normalized = " ".join((value or "").strip().lower().replace("﻿", "").split())
    return HEADER_ALIASES.get(normalized, normalized)


def make_unique_headers(headers):
    counts = Counter()
    unique = []
    duplicates = []
    for original in headers:
        base = normalize_header(original) or "unnamed"
        counts[base] += 1
        if counts[base] == 1:
            unique.append(base)
        else:
            unique_name = f"{base}_{counts[base]}"
            unique.append(unique_name)
            duplicates.append(base)
    return unique, sorted(set(duplicates))


def detect_dialect(sample):
    try:
        return csv.Sniffer().sniff(sample, delimiters=",\t;|")
    except csv.Error:
        class DefaultDialect(csv.excel):
            delimiter = ","
        return DefaultDialect


def classify(headers):
    header_set = set(headers)
    best = {"source_type": "generic_csv", "label": "Generic CSV", "confidence": "low", "score": 0, "matched_headers": []}
    for rule in SOURCE_RULES:
        required_hit = any(group <= header_set for group in rule["required_any"])
        matched = sorted(header_set & rule["signals"])
        score = len(matched) + (2 if required_hit else 0)
        if score > best["score"]:
            best = {
                "source_type": rule["source_type"],
                "label": rule["label"],
                "confidence": "high" if required_hit and len(matched) >= 2 else "medium",
                "score": score,
                "matched_headers": matched,
            }
    if best["score"] == 0:
        best["confidence"] = "low"
    best.pop("score", None)
    return best


def column_coverage(headers, likely_source):
    rule = SOURCE_RULE_BY_TYPE.get(likely_source["source_type"])
    if not rule:
        return {"unknown_columns": [], "missing_expected_columns": [], "missing_required_columns": []}

    header_set = set(headers)
    required_groups = rule["required_any"]
    required_satisfied = any(group <= header_set for group in required_groups)
    missing_required = []
    if not required_satisfied:
        missing_required = sorted({header for group in required_groups for header in group if header not in header_set})

    return {
        "unknown_columns": sorted(header_set - rule["known_headers"]),
        "missing_expected_columns": sorted(rule["expected_columns"] - header_set),
        "missing_required_columns": missing_required,
    }


def profile_file(path, max_sample_rows=5):
    if not path.exists():
        raise FileNotFoundError(str(path))
    if not path.is_file():
        raise IsADirectoryError(str(path))

    raw = path.read_bytes()
    if not raw:
        return {
            "path": str(path),
            "encoding": "utf-8-sig",
            "dialect": {"delimiter": ","},
            "row_count": 0,
            "column_count": 0,
            "headers": [],
            "original_headers": [],
            "duplicate_headers": [],
            "likely_source": {"source_type": "generic_csv", "label": "Generic CSV", "confidence": "low", "matched_headers": []},
            "detected_metrics": [],
            "unknown_columns": [],
            "missing_expected_columns": [],
            "missing_required_columns": [],
            "sample_rows": [],
            "warnings": ["empty file"],
        }

    text = raw.decode("utf-8-sig", errors="replace")
    dialect = detect_dialect(text[:8192])
    reader = csv.reader(text.splitlines(), dialect)
    try:
        original_headers = next(reader)
    except StopIteration:
        original_headers = []
    headers, duplicates = make_unique_headers(original_headers)
    rows = []
    total_rows = 0
    short_rows = 0
    long_rows = 0
    for row in reader:
        if not any(cell.strip() for cell in row):
            continue
        total_rows += 1
        if len(row) < len(headers):
            short_rows += 1
        if len(row) > len(headers):
            long_rows += 1
        if len(rows) < max_sample_rows:
            rows.append({headers[i] if i < len(headers) else f"extra_{i + 1}": value for i, value in enumerate(row)})

    warnings = []
    if duplicates:
        warnings.append("duplicate headers normalized")
    if short_rows:
        warnings.append(f"{short_rows} rows have fewer fields than headers")
    if long_rows:
        warnings.append(f"{long_rows} rows have more fields than headers")
    if not headers:
        warnings.append("missing header row")

    likely_source = classify(headers)
    coverage = column_coverage(headers, likely_source)
    detected_metrics = sorted(set(headers) & COMMON_METRICS)
    if likely_source["source_type"] == "generic_csv":
        warnings.append("unknown source schema; confirm column meanings before analysis")
    if coverage["unknown_columns"]:
        warnings.append("unknown columns present for likely source")
    if coverage["missing_expected_columns"]:
        warnings.append("expected columns missing for likely source")
    if coverage["missing_required_columns"]:
        warnings.append("required columns missing for likely source")

    return {
        "path": str(path),
        "encoding": "utf-8-sig",
        "dialect": {"delimiter": getattr(dialect, "delimiter", ",")},
        "row_count": total_rows,
        "column_count": len(headers),
        "headers": headers,
        "original_headers": original_headers,
        "duplicate_headers": duplicates,
        "likely_source": likely_source,
        "detected_metrics": detected_metrics,
        "unknown_columns": coverage["unknown_columns"],
        "missing_expected_columns": coverage["missing_expected_columns"],
        "missing_required_columns": coverage["missing_required_columns"],
        "sample_rows": rows,
        "warnings": warnings,
    }


def to_markdown(profile):
    lines = [
        f"# CSV Profile: {profile['path']}",
        "",
        f"- Likely source: {profile['likely_source']['label']} ({profile['likely_source']['confidence']})",
        f"- Rows: {profile['row_count']}",
        f"- Columns: {profile['column_count']}",
        f"- Delimiter: `{profile['dialect']['delimiter']}`",
        f"- Detected metrics: {', '.join(profile['detected_metrics']) or 'none'}",
        f"- Unknown columns: {', '.join(profile['unknown_columns']) or 'none'}",
        f"- Missing expected columns: {', '.join(profile['missing_expected_columns']) or 'none'}",
        f"- Missing required columns: {', '.join(profile['missing_required_columns']) or 'none'}",
        f"- Warnings: {', '.join(profile['warnings']) or 'none'}",
        "",
        "## Headers",
        "",
    ]
    lines.extend(f"- `{header}`" for header in profile["headers"])
    lines.extend(["", "## Sample rows", ""])
    if profile["sample_rows"]:
        for idx, row in enumerate(profile["sample_rows"], 1):
            lines.append(f"### Row {idx}")
            for key, value in row.items():
                lines.append(f"- `{key}`: {value}")
            lines.append("")
    else:
        lines.append("No sample rows.")
    return "\n".join(lines).rstrip() + "\n"


def write_output(content, output_path):
    if output_path:
        Path(output_path).write_text(content)
    else:
        sys.stdout.write(content)


def main(argv=None):
    parser = argparse.ArgumentParser(description="Profile SEO/AEO CSV exports without interpreting them as trusted data.")
    parser.add_argument("input", help="CSV/TSV file to profile")
    parser.add_argument("--json", action="store_true", help="Emit JSON output")
    parser.add_argument("--markdown", action="store_true", help="Emit Markdown output")
    parser.add_argument("--max-sample-rows", type=int, default=5, help="Number of sample rows to include")
    parser.add_argument("--output", help="Optional output path; stdout is used by default")
    args = parser.parse_args(argv)

    if args.max_sample_rows < 0:
        parser.error("--max-sample-rows must be >= 0")

    profile = profile_file(Path(args.input), args.max_sample_rows)
    emit_json = args.json or not args.markdown
    content = json.dumps(profile, indent=2, ensure_ascii=False) + "\n" if emit_json else to_markdown(profile)
    write_output(content, args.output)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
