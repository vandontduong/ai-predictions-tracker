#!/usr/bin/env python3
"""Render README.md from data/predictions.json.

    python3 scripts/render_readme.py          # rewrite README.md
    python3 scripts/render_readme.py --check  # validate; exit 1 if README is stale
"""
import json, re, sys, pathlib
from datetime import date

ROOT = pathlib.Path(__file__).resolve().parent.parent
SECTIONS = [
    ("density", "Capability Density & Local Research",
     "Open-weight catch-up, small-model capability and compute democratization."),
    ("research", "Autonomous AI Research & Coding",
     "AI-written code, software-engineering automation and automated AI researchers."),
    ("agi", "AGI / Transformative AI Timelines",
     "Dated probability estimates and public bets on general capability."),
    ("worldmodels", "World Models, Robotics & New Paradigms",
     "Architectural shifts beyond autoregressive LLMs, and embodied AI."),
]
REQUIRED = ["id", "section", "person", "affiliation", "category", "theme", "claim", "quote",
            "resolution_criteria", "date_made", "resolve_by", "status", "source_title", "source_url"]
STATUSES = {"pending", "hit", "miss", "partial"}
BADGE = {"pending": "⏳ Pending", "hit": "✅ Hit", "miss": "❌ Miss", "partial": "🟡 Partial"}
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]


def fmt(d):
    parts = d.split("-")
    if len(parts) == 1:
        return parts[0]
    if len(parts) == 2:
        return f"{MONTHS[int(parts[1]) - 1]} {parts[0]}"
    return f"{MONTHS[int(parts[1]) - 1]} {int(parts[2])}, {parts[0]}"


def anchor(t):
    a = re.sub(r"[^\w\s-]", "", t.lower().replace("&", ""))
    return re.sub(r"\s", "-", a.strip()).replace("--", "-") if "  " not in a else re.sub(r"\s", "-", a.strip())


def validate(preds):
    ids = set()
    secs = {s[0] for s in SECTIONS}
    for p in preds:
        for k in REQUIRED:
            assert p.get(k), f"{p.get('id')}: missing {k}"
        assert p["id"] not in ids, f"duplicate id {p['id']}"
        ids.add(p["id"])
        assert p["status"] in STATUSES, f"{p['id']}: bad status"
        assert p["section"] in secs, f"{p['id']}: bad section"
        assert p["source_url"].startswith("http"), f"{p['id']}: bad url"
        assert p["resolve_by"] >= p["date_made"], f"{p['id']}: resolve_by before date_made"
        blob = json.dumps(p)
        assert "/workspace" not in blob and "internal_ref" not in blob, f"{p['id']}: private data"


def entry(p):
    conf = p.get("stated_confidence", "none stated")
    lines = [
        f"**{p['claim']}**  ",
        f"{p['person']}, {p['affiliation']}.  ",
        f"*Made {fmt(p['date_made'])} · resolves by {fmt(p['resolve_by'])} · stated confidence: {conf} · "
        f"{BADGE[p['status']]}*  ",
        f"> {p['quote']}  ",
        f"*Resolution:* {p['resolution_criteria']}  ",
        f"*Status:* {p['status_note']}  ",
    ]
    links = f"[[{p['source_type'] if p.get('source_type') else 'source'}: {p['source_title']}]({p['source_url']})]"
    if p.get("status_source_url"):
        links += f" [[resolution source]({p['status_source_url']})]"
    lines.append(links)
    return "\n".join(lines) + "\n"


def render(data):
    preds = data["predictions"]
    validate(preds)
    pending = sorted([p for p in preds if p["status"] == "pending"], key=lambda p: p["resolve_by"])
    resolved = sorted([p for p in preds if p["status"] != "pending"], key=lambda p: p["resolve_by"], reverse=True)
    n = lambda s: sum(1 for p in preds if p["status"] == s)
    out = ["# AI Predictions Tracker", "",
           "A curated, community-maintainable list of **dated, falsifiable predictions** about AI progress "
           "made by neolab founders, frontier-lab leaders and independent researchers, each linked to the "
           "original blog post, essay, interview or talk where it was made.", "",
           f"*Last updated {fmt(data['as_of'])}.*", "",
           "### Background", "",
           "AI forecasts are everywhere, but they are rarely written down in a form that can be graded. "
           "This list keeps only claims that someone can later score as a hit or a miss, so it works as a calibration "
           "scoreboard rather than a collection of quotes. Where possible a link goes to the primary source.", "",
           "### Inclusion criteria", "",
           "An entry must have:", "",
           "1. **A named person or lab** speaking publicly, with a public primary source (their own blog, essay, "
           "paper, official post, or a recorded interview/transcript).",
           "2. **A concrete resolution condition**: something an outside observer can check.",
           "3. **A target date or window**, stated by the author or clearly implied by their wording.",
           "4. **A verbatim quote** and an honest note on whether a confidence level was stated.", "",
           "Vague claims (\"AGI soon\"), second-hand paraphrases and non-public material are not included. "
           "Entries are never edited after the fact to look better; resolved items keep the original wording.", "",
           "### Format", "",
           "Within each category, entries are listed in reverse chronological order by the date the prediction was "
           "made (newest first). Resolved predictions are moved to [Resolved predictions](#resolved-predictions).", "",
           "### Scoreboard", "",
           f"{len(preds)} predictions tracked: **{n('pending')} pending**, **{n('hit')} hit**, "
           f"**{n('miss')} miss**, **{n('partial')} partial**.", "",
           "**Next deadlines**", "",
           "| Resolves by | Person | Prediction | Confidence |", "|---|---|---|---|"]
    for p in pending[:5]:
        out.append(f"| {fmt(p['resolve_by'])} | {p['person']} | {p['claim']} | {p.get('stated_confidence', '-')} |")
    out += ["", "### Categories", ""]
    for key, title, _ in SECTIONS:
        out.append(f"[{title}](#{anchor(title)})  ")
    out += ["[Resolved predictions](#resolved-predictions)  ",
            "[Methodology](#methodology)  ", "[How to contribute](#how-to-contribute)", ""]
    for key, title, blurb in SECTIONS:
        out += [f"### {title}", "", f"*{blurb}*", ""]
        items = sorted([p for p in pending if p["section"] == key], key=lambda p: p["date_made"], reverse=True)
        for p in items:
            out.append(entry(p))
        if not items:
            out += ["*Nothing pending.*", ""]
    out += ["### Resolved predictions", "",
            "Graded predictions, most recently due first. Grades are judgment calls; each carries a short note "
            "explaining the call so you can disagree with it.", ""]
    for p in resolved:
        out.append(entry(p))
    out += ["### Methodology", "",
            "- **Sources:** primary only. Where a quote comes from a podcast or interview, the link goes to the "
            "recording or its transcript.",
            "- **Dates:** `date made` is when the claim was published; `resolve by` is the author's date, or the end of "
            "the window they described. Month-only dates are shown as months.",
            "- **Grading:** items are reviewed monthly after their deadline. A grade needs a linked public source "
            "wherever one exists; self-reported milestones are flagged as such.",
            "- **Confidence:** only stated when the author gave one. Point estimates and \"median\" claims are noted as such.",
            "- **Data:** everything is in [`data/predictions.json`](data/predictions.json); this README is generated from it by "
            "[`scripts/render_readme.py`](scripts/render_readme.py).", "",
            "### How to contribute", "",
            "Pull requests and issues are welcome. To add a prediction, append an object to `data/predictions.json` "
            "(copy an existing entry for the schema), then run:", "",
            "```bash", "python3 scripts/render_readme.py          # regenerate README.md",
            "python3 scripts/render_readme.py --check  # validate schema and README freshness", "```", "",
            "Please include the exact quote, a link to the primary source, and a resolution condition. "
            "To propose a grade, open an issue with the evidence link.", "",
            "### License", "", "[MIT](LICENSE)", ""]
    return "\n".join(out)


if __name__ == "__main__":
    data = json.load(open(ROOT / "data" / "predictions.json"))
    text = render(data)
    readme = ROOT / "README.md"
    if "--check" in sys.argv:
        if not readme.exists() or readme.read_text() != text:
            sys.exit("README.md is stale; run scripts/render_readme.py")
        print("OK")
    else:
        readme.write_text(text)
        print(f"Wrote {readme}")
