#!/usr/bin/env python3
"""Maintainer helper: build the public data/predictions.json from a private working file.

Usage: python3 scripts/export_public.py SOURCE.json data/predictions.json
Drops internal-only fields and keeps only the public schema.
"""
import json, sys

SECTION = {
    "AP-001": "density", "AP-002": "density", "AP-003": "density", "AP-005": "density",
    "AP-004": "research", "AP-008": "research", "AP-009": "research", "AP-010": "research",
    "AP-011": "research", "AP-014": "research",
    "AP-012": "agi", "AP-013": "agi", "AP-015": "agi",
    "AP-016": "agi", "AP-017": "agi", "AP-018": "research", "AP-019": "research", "AP-020": "scaling",
    "AP-006": "worldmodels", "AP-007": "worldmodels",
    "AP-021": "research", "AP-022": "research", "AP-023": "agi", "AP-024": "math", "AP-025": "math",
    "AP-026": "agi", "AP-027": "worldmodels", "AP-028": "research",
    "AP-029": "agi", "AP-030": "agi", "AP-031": "research", "AP-032": "research", "AP-033": "agi",
    "AP-034": "scaling", "AP-035": "scaling", "AP-036": "scaling", "AP-037": "scaling", "AP-038": "agi",
    "AP-039": "math", "AP-040": "agi", "AP-041": "research", "AP-042": "worldmodels",
}
FIELDS = ["id", "section", "person", "affiliation", "category", "theme", "claim", "quote",
          "resolution_criteria", "date_made", "date_precision", "resolve_by", "stated_confidence", "confidence_short",
          "status", "status_note", "status_source_url", "source_title", "source_url",
          "source_type", "last_checked", "grading_type", "stated_probability", "market_url", "market_label",
          "archive_url"]
# Optional fields kept in the public file even when null, so the schema is explicit.
OPTIONAL = {"stated_probability", "market_url", "market_label", "archive_url"}

src = json.load(open(sys.argv[1]))
out = {"as_of": src["meta"]["as_of"], "predictions": []}
for p in src["predictions"]:
    q = dict(p, section=SECTION.get(p["id"], "other"))
    q["status_note"] = q["status_note"].replace("Nearest upcoming deadline. Not graded yet. ", "")
    out["predictions"].append({k: q.get(k) for k in FIELDS if q.get(k) is not None or k in OPTIONAL})
json.dump(out, open(sys.argv[2], "w"), indent=2, ensure_ascii=False)
open(sys.argv[2], "a").write("\n")
