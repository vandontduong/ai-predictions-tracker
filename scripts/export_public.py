#!/usr/bin/env python3
"""Maintainer helper: build the public data/predictions.json from a private working file.

Usage: python3 scripts/export_public.py SOURCE.json data/predictions.json

Keeps only the public schema (see schema/predictions.schema.json) and drops internal-only
fields. Every source record must carry its own `section`; there is no ID-based fallback.
"""
import json
import sys

SECTIONS = {"density", "scaling", "research", "agi", "math", "worldmodels"}
FIELDS = ["id", "section", "person", "affiliation", "affiliation_at_prediction", "category", "theme",
          "claim_type", "claim", "quote", "resolution_criteria", "date_made", "date_precision", "resolve_by",
          "date_added", "stated_confidence", "confidence_short", "status", "verification", "date_graded",
          "status_note", "status_source_url", "source_title", "source_url", "source_type", "last_checked",
          "grading_type", "stated_probability", "market_url", "market_label", "archive_url"]
# Fields kept in the public file even when null, so the schema stays explicit.
OPTIONAL = {"stated_probability", "market_url", "market_label", "archive_url", "verification", "date_graded"}
STALE_PREFIX = "Nearest upcoming deadline. Not graded yet. "


class ExportError(ValueError):
    pass


def export(src):
    errors = []
    out = {"as_of": src["meta"]["as_of"], "predictions": []}
    for p in src["predictions"]:
        pid = p.get("id", "?")
        if p.get("section") not in SECTIONS:
            errors.append(f"{pid}: section {p.get('section')!r} is missing or not one of {sorted(SECTIONS)}")
            continue
        q = dict(p)
        note = q.get("status_note")
        if isinstance(note, str):
            q["status_note"] = note.replace(STALE_PREFIX, "")
        out["predictions"].append({k: q.get(k) for k in FIELDS if q.get(k) is not None or k in OPTIONAL})
    if errors:
        raise ExportError("\n".join(errors))
    return out


def main(argv):
    if len(argv) != 3:
        sys.exit(__doc__)
    with open(argv[1], encoding="utf-8") as f:
        src = json.load(f)
    try:
        out = export(src)
    except ExportError as e:
        sys.exit(f"export failed:\n{e}")
    with open(argv[2], "w", encoding="utf-8") as f:
        json.dump(out, f, indent=2, ensure_ascii=False)
        f.write("\n")
    print(f"Wrote {len(out['predictions'])} predictions to {argv[2]}")


if __name__ == "__main__":
    main(sys.argv)
