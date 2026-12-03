#!/usr/bin/env python3
"""Validate public tracker data: schema, quotes, URLs, dates, and excluded IDs.

Fails CI (and local runs) if an entry is missing required fields, lacks a direct
primary quote for the claim and timeframe, has a bad source URL, has an invalid
resolve-by date, re-introduces an ID from data/excluded.json, or has duplicate IDs.

    python3 scripts/validate_predictions.py
    python3 scripts/validate_predictions.py path/to/predictions.json
"""
from __future__ import annotations

import json
import re
import sys
from datetime import date, datetime
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parent.parent
SCHEMA_PATH = ROOT / "schema" / "predictions.schema.json"
EXCLUDED_PATH = ROOT / "data" / "excluded.json"
DEFAULT_DATA = ROOT / "data" / "predictions.json"

# resolve_by must be a full calendar date; date_made may be YYYY or YYYY-MM.
RESOLVE_BY_RE = re.compile(r"^\d{4}-(0[1-9]|1[0-2])-(0[1-9]|[12]\d|3[01])$")
DATE_MADE_RE = re.compile(r"^\d{4}(-(0[1-9]|1[0-2])(-(0[1-9]|[12]\d|3[01]))?)?$")

# Markers that mean the quote field is a press paraphrase, not a direct primary quote.
# Applied only to `quote` (and a leading editorial parenthetical), never to status notes
# (e.g. AP-013's "according to plan" would otherwise be a false positive).
PARAPHRASE_RE = re.compile(
    r"(?i)\b("
    r"according to|reportedly|reported that|paraphrase|press paraphrase|"
    r"per TechCrunch|per The Guardian|per Reuters|per Bloomberg|"
    r"not a direct quote|sources say|as reported by"
    r")\b|'s wording\b"
)

# Secondary press aggregators / syndicates — not a primary source. Hosts are matched
# after stripping a leading www. None of the current live entries use these.
AGGREGATOR_HOSTS = {
    "news.google.com",
    "news.yahoo.com",
    "news.msn.com",
    "msn.com",
    "apple.news",
    "flipboard.com",
    "smartnews.com",
    "ground.news",
    "newsbreak.com",
}

# Required by the public schema; listed here so missing-field errors stay readable
# even when jsonschema is not installed.
SCHEMA_REQUIRED = [
    "id", "section", "person", "affiliation", "affiliation_at_prediction", "category",
    "theme", "claim_type", "claim", "quote", "resolution_criteria", "date_made",
    "resolve_by", "date_added", "status", "verification", "status_note", "source_title",
    "source_url", "grading_type",
]


class ValidationError(ValueError):
    """Raised with every problem found, one per line."""


def load_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def load_excluded(path: Path = EXCLUDED_PATH):
    """Return the excluded document, or a structured empty default if the file is absent."""
    if not path.exists():
        return {"updated": None, "inclusion_rule": None, "excluded": []}
    data = load_json(path)
    if not isinstance(data, dict) or not isinstance(data.get("excluded"), list):
        raise ValidationError(f"{path}: must be an object with an `excluded` array")
    return data


def excluded_ids(excluded=None, path: Path = EXCLUDED_PATH):
    data = excluded if excluded is not None else load_excluded(path)
    ids = []
    for i, item in enumerate(data.get("excluded") or []):
        if isinstance(item, dict) and item.get("id"):
            ids.append(item["id"])
        else:
            raise ValidationError(f"{path}: excluded[{i}] is missing an id")
    return ids


def _date_key(d: str) -> str:
    """Pad partial dates so YYYY-MM compares as the start of the month."""
    if len(d) == 4:
        return d + "-01-01"
    if len(d) == 7:
        return d + "-01"
    return d


def _valid_calendar_date(d: str) -> bool:
    """True if d is a real calendar date (YYYY-MM-DD, or a paddable YYYY / YYYY-MM)."""
    key = _date_key(d)
    try:
        datetime.strptime(key, "%Y-%m-%d")
        date.fromisoformat(key)
        return True
    except ValueError:
        return False


def is_parenthetical_nonquote(quote: str) -> bool:
    """True if the quote is wrapped entirely in (...) or [...] or opens with an editorial aside."""
    if not isinstance(quote, str):
        return False
    s = quote.strip()
    if len(s) >= 2 and ((s[0] == "(" and s[-1] == ")") or (s[0] == "[" and s[-1] == "]")):
        return True
    # Leading editorial parenthetical, e.g. "(TechCrunch's wording, from its interview) ..."
    if s.startswith("(") or s.startswith("["):
        close = ")" if s.startswith("(") else "]"
        end = s.find(close)
        if end > 1:
            inner = s[1:end]
            if PARAPHRASE_RE.search(inner) or re.search(r"(?i)\b(wording|paraphrase|press report)\b", inner):
                return True
    return False


def paraphrase_markers(text: str):
    """Return the press-paraphrase marker strings found in text."""
    if not isinstance(text, str) or not text:
        return []
    return [m.group(0) for m in PARAPHRASE_RE.finditer(text)]


def source_url_issues(url, pid: str):
    issues = []
    label = f"{pid}: "
    if not isinstance(url, str) or not url.strip():
        issues.append(label + "missing source_url")
        return issues
    url = url.strip()
    if not url.startswith("https://"):
        issues.append(label + "source_url must be https")
        return issues
    parsed = urlparse(url)
    if not parsed.netloc or parsed.scheme != "https":
        issues.append(label + "invalid source_url")
        return issues
    host = parsed.netloc.lower()
    if host.startswith("www."):
        host = host[4:]
    if host in AGGREGATOR_HOSTS:
        issues.append(
            label + f"source_url host {parsed.netloc!r} looks like a press aggregator, "
            "not a primary source"
        )
    return issues


def check_quote(p: dict, pid: str):
    issues = []
    quote = p.get("quote")
    if not isinstance(quote, str) or not quote.strip():
        issues.append(f"{pid}: quote is missing or empty")
        return issues
    if is_parenthetical_nonquote(quote):
        issues.append(
            f"{pid}: quote looks like a parenthetical non-quote or editorial aside, "
            "not a direct primary quote"
        )
    markers = paraphrase_markers(quote)
    if markers:
        shown = ", ".join(repr(m) for m in markers)
        issues.append(
            f"{pid}: quote contains press-paraphrase marker(s) {shown}; "
            "entries need a direct primary quote for both the claim and the timeframe"
        )
    return issues


def check_dates(p: dict, pid: str):
    issues = []
    resolve_by = p.get("resolve_by")
    date_made = p.get("date_made")
    if not isinstance(resolve_by, str) or not resolve_by.strip():
        issues.append(f"{pid}: missing resolve_by")
    elif not RESOLVE_BY_RE.match(resolve_by):
        issues.append(f"{pid}: resolve_by must be YYYY-MM-DD")
    elif not _valid_calendar_date(resolve_by):
        issues.append(f"{pid}: resolve_by is not a valid calendar date")
    if isinstance(date_made, str) and date_made.strip():
        if not DATE_MADE_RE.match(date_made):
            issues.append(f"{pid}: date_made must be YYYY, YYYY-MM or YYYY-MM-DD")
        elif not _valid_calendar_date(date_made):
            issues.append(f"{pid}: date_made is not a valid calendar date")
        elif (
            isinstance(resolve_by, str)
            and RESOLVE_BY_RE.match(resolve_by)
            and DATE_MADE_RE.match(date_made)
            and _valid_calendar_date(resolve_by)
            and _valid_calendar_date(date_made)
            and _date_key(resolve_by) < _date_key(date_made)
        ):
            issues.append(f"{pid}: resolve_by before date_made")
    return issues


def check_entry(p: dict, pid: str):
    issues = []
    missing = [k for k in SCHEMA_REQUIRED if k not in p or p[k] is None or p[k] == ""]
    # verification is required by the schema but must be JSON null while pending
    if "verification" in missing and p.get("status") == "pending" and "verification" in p and p["verification"] is None:
        missing.remove("verification")
    for k in missing:
        issues.append(f"{pid}: missing {k}")
    issues.extend(check_quote(p, pid))
    issues.extend(source_url_issues(p.get("source_url"), pid))
    issues.extend(check_dates(p, pid))
    return issues


def check_schema(data: dict, schema: dict):
    try:
        import jsonschema
    except ImportError:
        return ["jsonschema is not installed; pip install jsonschema"]
    validator = jsonschema.Draft202012Validator(schema)
    issues = []
    for err in validator.iter_errors(data):
        path = ".".join(str(p) for p in err.absolute_path) or "<root>"
        issues.append(f"schema: {path}: {err.message}")
    return issues


def validate_dataset(data, excluded=None, schema=None, excluded_path: Path = EXCLUDED_PATH):
    """Return a list of problem strings (empty list = clean)."""
    issues = []
    if not isinstance(data, dict) or "predictions" not in data:
        return ["data must be an object with a predictions array"]
    preds = data["predictions"]
    if not isinstance(preds, list):
        return ["predictions must be an array"]

    if schema is None and SCHEMA_PATH.exists():
        schema = load_json(SCHEMA_PATH)
    if schema is not None:
        issues.extend(check_schema(data, schema))

    try:
        excl_ids = excluded_ids(excluded, excluded_path)
    except ValidationError as e:
        issues.append(str(e))
        excl_ids = []
    excl_set = set(excl_ids)

    seen = {}
    for n, p in enumerate(preds):
        if not isinstance(p, dict):
            issues.append(f"#{n}: entry is not an object")
            continue
        pid = p.get("id") or f"#{n}"
        if pid in excl_set:
            issues.append(f"{pid}: id is listed in data/excluded.json and must not be re-introduced")
        if pid in seen:
            issues.append(f"{pid}: duplicate id (also at {seen[pid]})")
        else:
            seen[pid] = f"#{n}"
        issues.extend(check_entry(p, pid))
    return issues


def validate_files(data_path: Path = DEFAULT_DATA, excluded_path: Path = EXCLUDED_PATH,
                   schema_path: Path = SCHEMA_PATH):
    if not data_path.exists():
        raise ValidationError(f"{data_path} does not exist")
    data = load_json(data_path)
    schema = load_json(schema_path) if schema_path.exists() else None
    excluded = load_excluded(excluded_path)
    return validate_dataset(data, excluded=excluded, schema=schema, excluded_path=excluded_path)


def main(argv):
    data_path = Path(argv[1]) if len(argv) > 1 else DEFAULT_DATA
    try:
        issues = validate_files(data_path)
    except (OSError, json.JSONDecodeError, ValidationError) as e:
        sys.exit(f"validation failed: {e}")
    if issues:
        sys.stderr.write("Validation failed:\n" + "\n".join(issues) + "\n")
        sys.exit(1)
    n = len(load_json(data_path)["predictions"])
    print(f"OK — {n} entries passed schema, quote, URL, date and exclusion checks")


if __name__ == "__main__":
    main(sys.argv)
