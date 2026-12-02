#!/usr/bin/env python3
"""Render README.md from data/predictions.json.

    python3 scripts/render_readme.py          # rewrite README.md
    python3 scripts/render_readme.py --check  # validate; exit 1 if README is stale
"""
import json, re, sys, pathlib
from collections import OrderedDict

ROOT = pathlib.Path(__file__).resolve().parent.parent
SECTIONS = [
    ("density", "Capability Density & Local Research",
     "Open-weight catch-up, small-model capability and compute democratization."),
    ("scaling", "Compute, Scaling & Benchmarks",
     "Trend-based forecasts of compute, cost and benchmark progress."),
    ("research", "Autonomous AI Research & Coding",
     "AI-written code, software-engineering automation, agents and automated AI researchers."),
    ("agi", "AGI / Transformative AI Timelines",
     "Dated probability estimates and public bets on general capability."),
    ("math", "AI for Mathematics",
     "Dated calls on AI solving open problems and Millennium Prize problems."),
    ("worldmodels", "World Models, Robotics & New Paradigms",
     "Architectural shifts beyond autoregressive LLMs, and embodied AI."),
]
CATEGORIES = [("neolab", "Neolab founders"), ("frontier-lab", "Frontier-lab leaders"),
              ("independent-researcher", "Independent researchers")]
REQUIRED = ["id", "section", "person", "affiliation", "category", "theme", "claim", "quote",
            "resolution_criteria", "date_made", "resolve_by", "status", "source_title", "source_url"]
STATUSES = ["pending", "hit", "miss", "partial"]
BADGE = {"pending": "⏳ Pending", "hit": "✅ Hit", "miss": "❌ Miss", "partial": "🟡 Partial"}
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]


def fmt(d):
    parts = d.split("-")
    if len(parts) == 1:
        return parts[0]
    if len(parts) == 2:
        return f"{MONTHS[int(parts[1]) - 1]} {parts[0]}"
    return f"{MONTHS[int(parts[1]) - 1]} {int(parts[2])}, {parts[0]}"


def esc(t):
    return t.replace("|", "\\|").replace("\n", " ")


def base_person(p):
    return re.sub(r"\s*\(.*\)\s*$", "", p["person"]).strip()


def lab(p):
    return re.split(r"\s*[\(;]", p["affiliation"], maxsplit=1)[0].strip()


def conf(p):
    if p.get("confidence_short"):
        return p["confidence_short"]
    c = p.get("stated_confidence", "")
    return "—" if not c or c.lower().startswith("none stated") else c


def validate(preds):
    ids, secs, cats = set(), {s[0] for s in SECTIONS}, {c[0] for c in CATEGORIES}
    for p in preds:
        for k in REQUIRED:
            assert p.get(k), f"{p.get('id')}: missing {k}"
        assert p["id"] not in ids, f"duplicate id {p['id']}"
        ids.add(p["id"])
        assert p["status"] in STATUSES, f"{p['id']}: bad status"
        assert p["section"] in secs, f"{p['id']}: bad section"
        assert p["category"] in cats, f"{p['id']}: bad category"
        assert p["source_url"].startswith("http"), f"{p['id']}: bad url"
        assert p["resolve_by"] >= p["date_made"], f"{p['id']}: resolve_by before date_made"
        blob = json.dumps(p)
        assert "/workspace" not in blob and "internal_ref" not in blob, f"{p['id']}: private data"
        if p["status"] != "pending":
            assert p.get("status_note"), f"{p['id']}: graded entries need a status_note"


def table_rows(items):
    rows = ["| Resolves by | Person (Lab) | Prediction | Theme | Confidence | Status |",
            "|---|---|---|---|---|---|"]
    for p in items:
        rows.append(f"| {fmt(p['resolve_by'])} | {esc(base_person(p))} ({esc(lab(p))}) | "
                    f"[{esc(p['claim'])}]({p['source_url']}) | {esc(p['theme'])} | {esc(conf(p))} | "
                    f"{BADGE[p['status']]} |")
    return rows


def detail(p):
    meta = (f"**{base_person(p)}**, {p['affiliation']}  \n"
            f"Made {fmt(p['date_made'])} · resolves by {fmt(p['resolve_by'])} · "
            f"stated confidence: {p.get('stated_confidence', 'none stated')} · {BADGE[p['status']]}")
    src = f"[{p['source_title']}]({p['source_url']})"
    if p.get("source_type"):
        src += f" ({p['source_type']})"
    lines = ["<details>", f"<summary><b>{p['id']}</b> · {base_person(p)}: {p['claim']}</summary>", "",
             meta, "", f"> {p['quote']}", "",
             f"**Resolution criteria:** {p['resolution_criteria']}", "",
             f"**Status:** {p['status_note']}", "", f"**Source:** {src}"]
    if p.get("status_source_url"):
        lines.append(f"  \n**Resolution source:** {p['status_source_url']}")
    lines += ["", "</details>", ""]
    return lines


def count(items):
    return OrderedDict((s, sum(1 for p in items if p["status"] == s)) for s in STATUSES)


def render(data):
    preds = data["predictions"]
    validate(preds)
    pending = sorted([p for p in preds if p["status"] == "pending"], key=lambda p: (p["resolve_by"], p["id"]))
    resolved = sorted([p for p in preds if p["status"] != "pending"], key=lambda p: p["resolve_by"], reverse=True)
    c = count(preds)
    out = ["# AI Predictions Tracker", "",
           "A scoreboard of **dated, falsifiable AI predictions** from neolab founders, frontier-lab leaders and "
           "independent researchers. Every row links to the original blog post, essay, transcript or report where the "
           "claim was made, and is graded after its deadline.", "",
           f"*Last updated {fmt(data['as_of'])}.* "
           "[Scoreboard](#scoreboard) · [Resolved](#resolved-predictions) · [Pending](#pending-predictions) · "
           "[Forecaster tally](#forecaster-tally) · [Full details](#full-details) · "
           "[Criteria & methodology](#inclusion-criteria--methodology) · [Contribute](#how-to-contribute)", "",
           "## Scoreboard", "",
           "| Total tracked | ⏳ Pending | ✅ Hit | ❌ Miss | 🟡 Partial |", "|:-:|:-:|:-:|:-:|:-:|",
           f"| **{len(preds)}** | **{c['pending']}** | **{c['hit']}** | **{c['miss']}** | **{c['partial']}** |", "",
           "| Who | Total | Pending | Hit | Miss | Partial |", "|---|:-:|:-:|:-:|:-:|:-:|"]
    for key, title in CATEGORIES:
        sub = [p for p in preds if p["category"] == key]
        k = count(sub)
        out.append(f"| {title} | {len(sub)} | {k['pending']} | {k['hit']} | {k['miss']} | {k['partial']} |")
    out += ["", "## Resolved predictions", "",
            "Most recently due first. Grades are judgment calls; the note for each is in [Full details](#full-details).", ""]
    out += table_rows(resolved) if resolved else ["*Nothing resolved yet.*"]
    out += ["", "## Pending predictions", "",
            "Sorted by resolve-by date, nearest first. Click a prediction to open its primary source.", ""]
    out += table_rows(pending)
    # forecaster tally
    groups = OrderedDict()
    for p in preds:
        g = groups.setdefault(base_person(p), {"lab": lab(p), "items": []})
        g["items"].append(p)
    ordered = sorted(groups.items(), key=lambda kv: (-len(kv[1]["items"]),
                     -sum(1 for p in kv[1]["items"] if p["status"] != "pending"), kv[0]))
    out += ["", "## Forecaster tally", "",
            "| Person | Lab | Tracked | Pending | Hit | Miss | Partial |", "|---|---|:-:|:-:|:-:|:-:|:-:|"]
    for name, g in ordered:
        k = count(g["items"])
        out.append(f"| {esc(name)} | {esc(g['lab'])} | {len(g['items'])} | {k['pending']} | {k['hit']} | "
                   f"{k['miss']} | {k['partial']} |")
    out += ["", "## Full details", "",
            "Verbatim quotes, resolution criteria and status notes. Expand any prediction. "
            "Grouped by theme; newest first within each group.", ""]
    for key, title, blurb in SECTIONS:
        items = sorted([p for p in preds if p["section"] == key], key=lambda p: p["date_made"], reverse=True)
        if not items:
            continue
        out += [f"### {title}", "", f"*{blurb}*", ""]
        for p in items:
            out += detail(p)
    out += ["## Inclusion criteria & methodology", "",
            "AI forecasts are everywhere but rarely written in a form that can be graded. This list keeps only claims that "
            "someone can later score as a hit or a miss. An entry must have:", "",
            "1. **A named person or lab** speaking publicly, with a public primary source (their own blog, essay, paper, "
            "official post, or a recorded interview or transcript). Where only a press report exists, the entry says so.",
            "2. **A concrete resolution condition** that an outside observer can check.",
            "3. **A target date or window**, stated by the author or clearly implied by their wording.",
            "4. **A verbatim quote** and an honest note on whether a confidence level was stated.", "",
            "Vague claims (\"AGI soon\"), second-hand paraphrases and non-public material are not included. "
            "Resolved items keep their original wording. `Resolves by` is the author's date, or the end of the window they "
            "described. Items are reviewed monthly after their deadline; a grade carries a linked source wherever one exists, "
            "and self-reported milestones are flagged as such. Data lives in [`data/predictions.json`](data/predictions.json); "
            "this README is generated from it by [`scripts/render_readme.py`](scripts/render_readme.py).", "",
            "## How to contribute", "",
            "Open a [prediction submission issue](../../issues/new?template=submit-prediction.yml), or send a pull request "
            "that appends an object to `data/predictions.json` (copy an existing entry for the schema) and then runs:", "",
            "```bash", "python3 scripts/render_readme.py          # regenerate README.md",
            "python3 scripts/render_readme.py --check  # validate schema and README freshness", "```", "",
            "CI runs the check on every pull request. To propose a grade, open an issue with the evidence link.", "",
            "## License", "", "[MIT](LICENSE)", ""]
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
