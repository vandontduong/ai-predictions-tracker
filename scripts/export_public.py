#!/usr/bin/env python3
"""Maintainer helper: build the public data/predictions.json from a private working file.

Usage: python3 scripts/export_public.py SOURCE.json data/predictions.json

Keeps only the public schema (see schema/predictions.schema.json) and drops internal-only
fields. Every source record must carry its own `section`; there is no ID-based fallback.
IDs listed in data/excluded.json are skipped so archived entries are not re-added.
"""
import json
import pathlib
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



ROOT = pathlib.Path(__file__).resolve().parent.parent
EXCLUDED_PATH = ROOT / "data" / "excluded.json"


def load_excluded_ids(path=EXCLUDED_PATH):
    """IDs archived in data/excluded.json; export skips these so they are not re-added."""
    if not path.exists():
        return set()
    data = json.loads(path.read_text(encoding="utf-8"))
    return {item["id"] for item in data.get("excluded", []) if isinstance(item, dict) and item.get("id")}


class ExportError(ValueError):
    pass


def export(src, excluded_ids=None):
    errors = []
    excluded = set(excluded_ids or ())
    out = {"as_of": src["meta"]["as_of"], "predictions": []}
    for p in src["predictions"]:
        pid = p.get("id", "?")
        if pid in excluded:
            continue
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
    excluded = load_excluded_ids()
    try:
        out = export(src, excluded_ids=excluded)
    except ExportError as e:
        sys.exit(f"export failed:\n{e}")
    src_ids = [p.get("id") for p in src.get("predictions", [])]
    skipped = [i for i in src_ids if i in excluded]
    with open(argv[2], "w", encoding="utf-8") as f:
        json.dump(out, f, indent=2, ensure_ascii=False)
        f.write("\n")
    msg = f"Wrote {len(out['predictions'])} predictions to {argv[2]}"
    if skipped:
        msg += f" (skipped excluded: {', '.join(skipped)})"
    print(msg)


if __name__ == "__main__":
    main(sys.argv)
