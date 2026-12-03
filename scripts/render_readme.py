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
              ("industry", "Industry leaders"), ("independent-researcher", "Independent researchers")]
REQUIRED = ["id", "section", "person", "affiliation", "affiliation_at_prediction", "category", "theme", "claim_type",
            "claim", "quote", "resolution_criteria", "date_made", "resolve_by", "date_added", "status", "source_title",
            "source_url", "grading_type"]
THEMES = ["AGI timeline", "Automated AI research", "Software-engineering automation", "Automation of work",
          "Open & small models", "Compute & infrastructure", "AI for mathematics", "Robotics & embodied AI",
          "New architectures"]
STATUSES = ["pending", "hit", "miss", "partial"]
VERIFICATION = {"independent": "independently verified", "self_reported": "self-reported", "disputed": "disputed"}
CLAIM_TYPES = {"forecast": "Forecast", "goal_or_hope": "Goal or hope", "conditional": "Conditional"}
PRECISIONS = {"day", "month", "year"}
GRADING = {"objective": "🎯 Objective", "interpretive": "🧭 Interpretive"}
DASHBOARD = "https://vandontduong.github.io/ai-predictions-tracker/"
PRIVATE_KEYS = {"internal_ref", "notes_private", "private_notes"}
BADGE = {"pending": "⏳ Pending", "hit": "✅ Hit", "miss": "❌ Miss", "partial": "🟡 Partial"}
# Goals / public targets (claim_type == "goal_or_hope") are tracked for accountability, not graded as forecasts.
GOAL_BADGE = {"pending": "⏳ Pending", "hit": "✅ Target met", "miss": "❌ Missed target", "partial": "🟡 Partially met"}
TYPE_LABEL = {"forecast": "Forecast", "goal_or_hope": "Goal / target", "conditional": "Conditional"}
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
MIN_RATE_N = 10   # below this many binary-graded items, hit rates are shown as "h / n (too early)"
MIN_BRIER_N = 10  # numeric Brier is suppressed until this many resolved hit/miss items with p != 0.5
DATE_RE = re.compile(r"^\d{4}(-(0[1-9]|1[0-2])(-(0[1-9]|[12]\d|3[01]))?)?$")
ISO_RE = re.compile(r"^\d{4}-(0[1-9]|1[0-2])-(0[1-9]|[12]\d|3[01])$")
PRIVATE_PATTERNS = [
    (re.compile(r"(?<![\w.:])/(workspace|home|cursor|root|tmp)/|internal_ref"), "internal path or field"),
    (re.compile(r"\bP-\d+\b"), "private P-NN id"),
]


class ValidationError(ValueError):
    """Raised with every problem found, one per line."""


def fmt(d):
    parts = d.split("-")
    if len(parts) == 1:
        return parts[0]
    if len(parts) == 2:
        return f"{MONTHS[int(parts[1]) - 1]} {parts[0]}"
    return f"{MONTHS[int(parts[1]) - 1]} {int(parts[2])}, {parts[0]}"


def is_goal(p):
    return p["claim_type"] == "goal_or_hope"


def badge(p):
    """Status badge: Hit/Miss/Partial for forecasts, Target met/Missed target/Partially met for goals."""
    return (GOAL_BADGE if is_goal(p) else BADGE)[p["status"]]


def esc(t):
    return t.replace("|", "\\|").replace("\n", " ")


def html_esc(t):
    return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def base_person(p):
    return re.sub(r"\s*\(.*\)\s*$", "", p["person"]).strip()


def lab(p):
    return re.split(r"\s*[\(;]", p["affiliation"], maxsplit=1)[0].strip()


def conf(p):
    if p.get("confidence_short"):
        return p["confidence_short"]
    c = p.get("stated_confidence", "")
    return "—" if not c or c.lower().startswith("none stated") else c


def privacy_issues(text):
    """Return a list of private-data labels found in text (empty list = clean)."""
    return [label for rx, label in PRIVATE_PATTERNS if rx.search(text)]


def _date_key(d):
    """Pad partial dates so YYYY-MM compares as the start of the month."""
    return (d + "-01-01")[:10] if len(d) == 4 else (d + "-01" if len(d) == 7 else d)


def validate(preds):
    """Check every entry; raise ValidationError listing all problems (no assert, safe under -O)."""
    errs, ids = [], set()
    secs, cats = {s[0] for s in SECTIONS}, {c[0] for c in CATEGORIES}
    for n, p in enumerate(preds):
        pid = p.get("id") or f"#{n}"
        e = lambda msg: errs.append(f"{pid}: {msg}")  # noqa: E731
        missing = [k for k in REQUIRED if not p.get(k)]
        for k in missing:
            e(f"missing {k}")
        if missing:
            continue
        if not re.fullmatch(r"AP-\d{3}", p["id"]):
            e("id must look like AP-001")
        if p["id"] in ids:
            e("duplicate id")
        ids.add(p["id"])
        checks = [("status", STATUSES), ("section", secs), ("category", cats), ("theme", THEMES),
                  ("claim_type", CLAIM_TYPES), ("grading_type", GRADING)]
        for k, allowed in checks:
            if p[k] not in allowed:
                e(f"bad {k} {p[k]!r}")
        for k in ("date_made", "resolve_by"):
            if not DATE_RE.match(p[k]):
                e(f"{k} must be YYYY, YYYY-MM or YYYY-MM-DD")
        for k in ("date_added", "last_checked", "date_graded"):
            if p.get(k) is not None and not ISO_RE.match(p[k]):
                e(f"{k} must be YYYY-MM-DD")
        if p.get("date_precision") is not None and p["date_precision"] not in PRECISIONS:
            e("bad date_precision")
        if DATE_RE.match(p["date_made"]) and DATE_RE.match(p["resolve_by"]) and \
                _date_key(p["resolve_by"]) < _date_key(p["date_made"]):
            e("resolve_by before date_made")
        if not p["source_url"].startswith(("https://", "http://")):
            e("bad source_url")
        sp = p.get("stated_probability")
        if sp is not None and (isinstance(sp, bool) or not isinstance(sp, (int, float)) or not 0 <= sp <= 1):
            e("stated_probability must be a number in [0, 1]")
        for k in ("market_url", "archive_url", "status_source_url"):
            if p.get(k) and not p[k].startswith("https://"):
                e(f"bad {k}")
        if p.get("archive_url") and not p["archive_url"].startswith("https://web.archive.org/web/"):
            e("archive_url must be a Wayback snapshot")
        if p.get("market_url") and not p.get("market_label"):
            e("market_url needs a market_label")
        v = p.get("verification")
        if p["status"] == "pending":
            if v is not None:
                e("pending entries must have verification null")
        else:
            if v not in VERIFICATION:
                e("graded entries need verification independent|self_reported|disputed")
            if not p.get("status_note"):
                e("graded entries need a status_note")
            if not p.get("date_graded"):
                e("graded entries need date_graded")
        if PRIVATE_KEYS & set(p):
            e("private field present")
        for label in privacy_issues(json.dumps(p, ensure_ascii=False)):
            e(f"private data ({label})")
    if errs:
        raise ValidationError("\n".join(errs))


def table_rows(items, verified=False):
    head = "| Made | Resolves by | Person (Lab) | Prediction | Type | Theme | Grading | Confidence | Status |"
    rule = "|---|---|---|---|---|---|---|---|---|"
    if verified:
        head, rule = head + " Verification |", rule + "---|"
    rows = [head, rule]
    for p in items:
        r = (f"| {fmt(p['date_made'])} | {fmt(p['resolve_by'])} | {esc(base_person(p))} ({esc(lab(p))}) | "
             f"[{esc(p['claim'])}]({p['source_url']}) | {TYPE_LABEL[p['claim_type']]} | {esc(p['theme'])} | {GRADING[p['grading_type']]} | "
             f"{esc(conf(p))} | {badge(p)} |")
        if verified:
            r += f" {VERIFICATION.get(p.get('verification'), '—')} |"
        rows.append(r)
    return rows


def detail(p):
    said_as = ""
    if p.get("affiliation_at_prediction") and p["affiliation_at_prediction"] != p["affiliation"]:
        said_as = f" (said as: {p['affiliation_at_prediction']})"
    graded = ""
    if p["status"] != "pending":
        graded = (f" · verification: **{VERIFICATION.get(p.get('verification'), 'unknown')}**"
                  + (f" · graded {fmt(p['date_graded'])}" if p.get("date_graded") else ""))
    meta = (f"**{base_person(p)}**, {p['affiliation']}{said_as}  \n"
            f"Made {fmt(p['date_made'])} · resolves by {fmt(p['resolve_by'])} · added {fmt(p['date_added'])} · "
            f"stated confidence: {p.get('stated_confidence') or 'none stated'} · {badge(p)}{graded}  \n"
            f"Grading: **{GRADING[p['grading_type']]}** · claim type: **{CLAIM_TYPES[p['claim_type']]}**"
            + (" (scored separately from forecasts)" if is_goal(p) else "")
            + (f" · stated probability: **{p['stated_probability']:.2f}**" if p.get("stated_probability") is not None else ""))
    src = f"[{p['source_title']}]({p['source_url']})"
    if p.get("source_type"):
        src += f" ({p['source_type']})"
    quote = "\n> ".join(p["quote"].splitlines())
    lines = ["<details>", f"<summary><b>{p['id']}</b> · {html_esc(base_person(p))}: {html_esc(p['claim'])}</summary>", "",
             meta, "", f"> {quote}", "",
             f"**Resolution criteria:** {p['resolution_criteria']}", "",
             f"**Status:** {p.get('status_note') or 'Not yet resolved.'}", "", f"**Source:** {src}"]
    if p.get("status_source_url"):
        lines.append(f"  \n**Resolution source:** {p['status_source_url']}")
    if p.get("archive_url"):
        lines.append(f"  \n**Archived source:** [Wayback Machine snapshot]({p['archive_url']})")
    if p.get("market_url"):
        lines.append(f"  \n**Live tracker / market:** [{p['market_label']}]({p['market_url']})")
    lines += ["", "</details>", ""]
    return lines


def count(items):
    return OrderedDict((s, sum(1 for p in items if p["status"] == s)) for s in STATUSES)


def binary_eligible(p):
    """Hit/miss items that count toward a binary hit rate: calls stated below 50% are scored by Brier only."""
    sp = p.get("stated_probability")
    return p["status"] in ("hit", "miss") and not (sp is not None and sp < 0.5)


def is_prospective(p):
    """Graded after it was added: the outcome was unknown when the tracker logged it."""
    return p["status"] != "pending" and bool(p.get("date_graded")) and p["date_added"] < p["date_graded"]


def calibration(items):
    """Headline stats.

    - rate_all / rate_ind: hit / (hit + miss) over binary-eligible items, including self-reported outcomes
      or independent-only.
    - brier: mean (p - outcome)^2 over resolved hit/miss items with a stated probability other than 0.5
      (a 0.5 call scores 0.25 either way). Reported only once n_brier >= MIN_BRIER_N.
    - Partial grades are excluded from both.
    """
    binary = [p for p in items if binary_eligible(p)]
    ind = [p for p in binary if p.get("verification") == "independent"]
    hits = sum(p["status"] == "hit" for p in binary)
    hits_ind = sum(p["status"] == "hit" for p in ind)
    prob = [p for p in items if p["status"] in ("hit", "miss") and p.get("stated_probability") is not None
            and p["stated_probability"] != 0.5]
    brier = (sum((p["stated_probability"] - (p["status"] == "hit")) ** 2 for p in prob) / len(prob)) if prob else None
    graded = [p for p in items if p["status"] != "pending"]
    return {"hit": hits, "graded": len(binary), "rate": hits / len(binary) if binary else None,
            "hit_ind": hits_ind, "graded_ind": len(ind), "rate_ind": hits_ind / len(ind) if ind else None,
            "n_prob": len(prob), "brier": brier, "brier_shown": brier is not None and len(prob) >= MIN_BRIER_N,
            "resolved": len(graded), "prospective": sum(is_prospective(p) for p in graded),
            "low_prob_excluded": sum(1 for p in items if p["status"] in ("hit", "miss") and not binary_eligible(p)),
            "self_reported": sum(p.get("verification") == "self_reported" for p in graded)}


def goal_summary(items):
    """Goals / public targets: met / missed / partially met counts, independent-only vs incl. self-reported.

    No hit rate is computed: these are tracked for accountability and kept out of the forecast hit rate.
    """
    goals = [p for p in items if is_goal(p)]
    res = [p for p in goals if p["status"] != "pending"]
    ind = [p for p in res if p.get("verification") == "independent"]
    n = lambda xs, s: sum(1 for p in xs if p["status"] == s)  # noqa: E731
    return {"total": len(goals), "pending": n(goals, "pending"), "resolved": len(res),
            "met": n(res, "hit"), "missed": n(res, "miss"), "partial": n(res, "partial"),
            "resolved_ind": len(ind), "met_ind": n(ind, "hit"), "missed_ind": n(ind, "miss"),
            "self_reported": sum(1 for p in res if p.get("verification") == "self_reported")}


def split_items(items):
    """(forecasts, goals): forecasts are every claim_type other than goal_or_hope (forecast + conditional)."""
    return [p for p in items if not is_goal(p)], [p for p in items if is_goal(p)]


def rate_text(h, n):
    if not n:
        return "—"
    if n < MIN_RATE_N:
        return f"{h} / {n} (too early)"
    return f"{h / n:.0%} ({h}/{n})"


def brier_text(k):
    if k["brier_shown"]:
        return f"{k['brier']:.3f} (n={k['n_prob']})"
    return f"n={k['n_prob']} (shown at n≥{MIN_BRIER_N} non-0.5)"


def cal_text(k):
    """(independent-only rate, incl. self-reported rate, brier) strings."""
    return rate_text(k["hit_ind"], k["graded_ind"]), rate_text(k["hit"], k["graded"]), brier_text(k)


def _resolve_key(p):
    return (_date_key(p["resolve_by"]), p["id"])


def render(data):
    preds = data["predictions"]
    validate(preds)
    pending = sorted([p for p in preds if p["status"] == "pending"], key=_resolve_key)
    resolved = sorted([p for p in preds if p["status"] != "pending"], key=_resolve_key, reverse=True)
    c = count(preds)
    gt = {g: sum(1 for p in preds if p["grading_type"] == g) for g in GRADING}
    forecasts, goals = split_items(preds)
    k = calibration(forecasts)
    gsum = goal_summary(preds)
    cf, cg = count(forecasts), count(goals)
    rate_ind, rate_all, brier = cal_text(k)
    ct = {t: sum(1 for p in preds if p["claim_type"] == t) for t in CLAIM_TYPES}
    out = ["# AI Predictions Tracker", "",
           f"**[📊 Open the interactive dashboard →]({DASHBOARD})** "
           "Filter by person, lab, theme, status and grading type, see a timeline, and link straight to any prediction "
           f"(for example [`#AP-021`]({DASHBOARD}#AP-021)).", "",
           "A scoreboard of **dated, falsifiable AI predictions** from neolab founders, frontier-lab leaders, industry "
           "leaders and independent researchers. Every row links to a primary source (a blog post, essay, transcript, "
           "video, earnings call or X post) with a direct quote for both the claim and the timeframe, and is graded after its deadline.", "",
           f"*Last updated {fmt(data['as_of'])}.* "
           "[Scoreboard](#scoreboard) · [Resolved](#resolved-predictions) · [Pending](#pending-predictions) · "
           "[Forecaster tally](#forecaster-tally) · [Full details](#full-details) · "
           "[Criteria & methodology](#inclusion-criteria--methodology) · [Contribute](#how-to-contribute)", "",
           "## Scoreboard", "",
           "**Forecasts** (formal predictions, including conditional ones) and **Goals / public targets** (stated company "
           "goals, roadmap aims and hopes) are scored separately. See the methodology below.", "",
           "| Total tracked | ⏳ Pending | Resolved forecasts | Resolved goals / targets |", "|:-:|:-:|:-:|:-:|",
           f"| **{len(preds)}** | **{c['pending']}** | **{k['resolved']}** | **{gsum['resolved']}** |", "",
           f"### Forecasts ({len(forecasts)} tracked, {cf['pending']} pending)", "",
           "| ✅ Hit | ❌ Miss | 🟡 Partial | Hit rate, independent only | Hit rate, incl. self-reported | Brier score |",
           "|:-:|:-:|:-:|:-:|:-:|:-:|",
           f"| **{cf['hit']}** | **{cf['miss']}** | **{cf['partial']}** | {rate_ind} | {rate_all} | {brier} |", "",
           f"### Goals / public targets ({gsum['total']} tracked, {gsum['pending']} pending)", "",
           "| ✅ Target met | ❌ Missed target | 🟡 Partially met | Met / resolved, independent only | "
           "Met / resolved, incl. self-reported |",
           "|:-:|:-:|:-:|:-:|:-:|",
           f"| **{gsum['met']}** | **{gsum['missed']}** | **{gsum['partial']}** | {gsum['met_ind']} / {gsum['resolved_ind']} | "
           f"{gsum['met']} / {gsum['resolved']} |", "",
           f"**Resolved:** {k['resolved'] + gsum['resolved']} total ({k['resolved']} forecasts, {gsum['resolved']} goals / targets) · "
           f"{k['prospective'] + calibration(goals)['prospective']} prospective (added before the outcome was known) · "
           f"{k['resolved'] + gsum['resolved'] - k['prospective'] - calibration(goals)['prospective']} retrospective "
           f"(backfilled after the fact) · {k['self_reported'] + gsum['self_reported']} self-reported outcome"
           f"{'s' if k['self_reported'] + gsum['self_reported'] != 1 else ''} "
           f"({k['self_reported']} forecast, {gsum['self_reported']} goal / target). "
           f"**Claim types:** {ct['forecast']} forecasts · {ct['conditional']} conditional · {ct['goal_or_hope']} goals or hopes. "
           f"**Grading:** {gt['objective']} 🎯 objective · {gt['interpretive']} 🧭 interpretive · "
           f"{sum(1 for p in preds if p.get('stated_probability') is not None)} with a stated probability.", "",
           "*Objective* entries resolve against a concrete external benchmark, ship date, formal ruling or bet terms; "
           "*interpretive* entries need a judgment call. The forecast hit rate is hit / (hit + miss); partial grades and "
           f"calls stated below 50% are left out (those are scored only by Brier). Rates show as *h / n (too early)* until n ≥ {MIN_RATE_N}. "
           "The *independent only* rate counts outcomes confirmed by a third party; *incl. self-reported* also counts "
           "outcomes confirmed only by the forecaster or their own company. Brier score uses resolved forecast hit/miss items with an "
           "explicit stated probability other than 50% (a 50% call scores 0.25 either way; lower is better) and is shown "
           f"once n ≥ {MIN_BRIER_N}. Goals / targets get no hit rate or Brier score.", "",
           "| Who | Total | Pending | Forecast hit | Forecast miss | Forecast partial | Target met | Missed target | Partially met |",
           "|---|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|"]
    for key, title in CATEGORIES:
        sub = [p for p in preds if p["category"] == key]
        fs, gs = split_items(sub)
        kf, kg = count(fs), count(gs)
        out.append(f"| {title} | {len(sub)} | {kf['pending'] + kg['pending']} | {kf['hit']} | {kf['miss']} | "
                   f"{kf['partial']} | {kg['hit']} | {kg['miss']} | {kg['partial']} |")
    out += ["", "## Resolved predictions", "",
            "Most recently due first. *Made* is when the prediction was said or published; *Resolves by* is the grading "
            "deadline; *Verification* says whether a third party confirmed the outcome. Grades are judgment calls; the note "
            "for each (including the date of any later self-grade) is in [Full details](#full-details).", ""]
    out += table_rows(resolved, verified=True) if resolved else ["*Nothing resolved yet.*"]
    out += ["", "## Pending predictions", "",
            "Sorted by resolve-by date, nearest first. *Made* is when it was said; *Resolves by* is the deadline. "
            "Click a prediction to open its primary source.", ""]
    out += table_rows(pending)
    groups = OrderedDict()
    for p in preds:
        g = groups.setdefault(base_person(p), {"lab": lab(p), "items": []})
        g["items"].append(p)
    ordered = sorted(groups.items(), key=lambda kv: (-len(kv[1]["items"]),
                     -sum(1 for p in kv[1]["items"] if p["status"] != "pending"), kv[0]))
    out += ["", "## Forecaster tally", "",
            "Forecast hit / miss / partial and the forecast hit rate are kept apart from goal / target outcomes "
            "(*Target met*, *Missed target*, *Partially met*), so a missed roadmap target never counts against a person's "
            "forecast record. The forecast hit rate includes self-reported outcomes and uses the same exclusions as the scoreboard.", "",
            "| Person | Lab | Tracked | Pending | Forecast hit | Forecast miss | Forecast partial | Forecast hit rate | "
            "Target met | Missed target | Partially met | Brier (forecasts) |",
            "|---|---|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|"]
    for name, g in ordered:
        fs, gs = split_items(g["items"])
        kf, kg = count(fs), count(gs)
        cal = calibration(fs)
        r = f"{cal['hit']}/{cal['graded']}" if cal["graded"] else "—"
        b = f"{cal['brier']:.3f}" if cal["brier_shown"] else "—"
        out.append(f"| {esc(name)} | {esc(g['lab'])} | {len(g['items'])} | {kf['pending'] + kg['pending']} | {kf['hit']} | "
                   f"{kf['miss']} | {kf['partial']} | {r} | {kg['hit']} | {kg['miss']} | {kg['partial']} | {b} |")
    out += ["", f"**Calibration (forecasts only, all forecasters):** hit rate {rate_ind} independent only, {rate_all} "
            f"incl. self-reported; Brier {brier}. Goals / targets: {gsum['met']} met, {gsum['missed']} missed, {gsum['partial']} partially met."]
    out += ["", "## Full details", "",
            "Verbatim quotes, resolution criteria and status notes. Expand any prediction. "
            "Grouped by theme; newest first within each group.", ""]
    for key, title, blurb in SECTIONS:
        items = sorted([p for p in preds if p["section"] == key],
                       key=lambda p: (_date_key(p["date_made"]), p["id"]), reverse=True)
        if not items:
            continue
        out += [f"### {title}", "", f"*{blurb}*", ""]
        for p in items:
            out += detail(p)
    out += ["## Inclusion criteria & methodology", "",
            "AI forecasts are everywhere but rarely written in a form that can be graded. This list keeps only claims that "
            "someone can later score as a hit or a miss. An entry must have:", "",
            "1. **A named person or lab** speaking publicly, with a public primary source (their own blog, essay, paper, "
            "official post, recorded interview or transcript, video, earnings call, or X post).",
            "2. **A concrete resolution condition** that an outside observer can check.",
            "3. **A target date or window**, stated by the author or clearly implied by their wording.",
            "4. **A direct primary quote** for both the claim and the timeframe (from a transcript, video, essay, blog, "
            "earnings call, or X post), and an honest note on whether a confidence level was stated. Unquoted press "
            "paraphrases are not enough, even when a fragment of the claim is quoted.", "",
            "Vague claims (\"AGI soon\"), unquoted press paraphrases, second-hand restatements and non-public material are not included. "
            "Each entry is tagged `objective` or `interpretive`, and `stated_probability` is filled only when the author "
            "gave an explicit number (a stated median counts as 0.50). Where a verified live tracker or prediction market "
            "exists it is linked as `market_url`, and sources carry a Wayback Machine `archive_url` when a snapshot exists. "
            "Resolved items keep their original wording. `Resolves by` is the author's date, or the end of the window they "
            "described. Items are reviewed monthly after their deadline, and a grade carries a linked source wherever one exists.", "",
            "**Outcome vs. verification.** `status` records what happened (`hit`, `miss`, or `partial` when a "
            "multi-part claim was only partly met). `verification` records who confirmed it: `independent` (a third party, "
            "public benchmark or record), `self_reported` (only the forecaster or their own company) or `disputed`. "
            "A self-reported outcome is not downgraded to partial; it is counted in the *incl. self-reported* hit rate and "
            "left out of the *independent only* rate.", "",
            "**Forecasts vs. goals / public targets.** Formal forecasts (`forecast`, and `conditional` claims that hold "
            "only under a stated condition) are graded **Hit**, **Miss** or **Partial** and feed the hit rate and Brier score. "
            "Goals, roadmap aims and hedged or second-hand paraphrases of a company's release target (`goal_or_hope`) are "
            "tracked for accountability but not graded on the same curve: a resolved goal is labelled **Target met**, "
            "**Missed target** or **Partially met**, and is counted separately in the scoreboard and forecaster tally. "
            "The underlying `status` values (`hit`, `miss`, `partial`, `pending`) are unchanged.", "",
            "**Other fields.** `claim_type` separates real forecasts (`forecast`) from stated company goals or hopes "
            "(`goal_or_hope`, e.g. \"we have set internal goals\", \"hopefully\") and claims that hold only under a stated "
            "condition (`conditional`). `affiliation_at_prediction` records who the speaker represented when they said it, "
            "while `affiliation` is their current role. `date_added` is when the entry joined the tracker and `date_graded` "
            "when it was graded, so a resolved entry counts as *prospective* only if it was logged before its outcome was "
            "known. Every entry joined on or before Dec 2, 2026, so all current grades are retrospective.", "",
            "Data lives in [`data/predictions.json`](data/predictions.json) and follows "
            "[`schema/predictions.schema.json`](schema/predictions.schema.json). Entries archived because they lacked a "
            "direct primary quote for the claim or the timeframe are listed in [`data/excluded.json`](data/excluded.json) "
            "and are not re-added unless a direct primary quote surfaces. This README is generated from the live data by "
            "[`scripts/render_readme.py`](scripts/render_readme.py). New or edited entries must also pass "
            "[`scripts/validate_predictions.py`](scripts/validate_predictions.py).", "",
            "## How to contribute", "",
            "Open a [prediction submission issue](../../issues/new?template=submit-prediction.yml), or send a pull request "
            "that appends an object to `data/predictions.json` (copy an existing entry for the schema) and then runs:", "",
            "```bash", "python3 scripts/validate_predictions.py  # schema, quotes, URLs, dates, excluded IDs",
            "python3 scripts/render_readme.py          # regenerate README.md",
            "python3 scripts/render_readme.py --check  # validate schema and README freshness",
            "python3 -m unittest discover -s tests     # unit tests", "```", "",
            "CI runs the validator, the README check and the tests on every pull request and on every push to `main`, "
            "and a weekly job checks links, Wayback snapshots and overdue pending items. To propose a grade, open an issue "
            "with the evidence link.", "",
            "## License", "", "[MIT](LICENSE)", ""]
    return "\n".join(out)


def main(argv):
    with open(ROOT / "data" / "predictions.json", encoding="utf-8") as f:
        data = json.load(f)
    try:
        text = render(data)
    except ValidationError as e:
        sys.exit(f"Validation failed:\n{e}")
    readme = ROOT / "README.md"
    if "--check" in argv:
        if not readme.exists() or readme.read_text(encoding="utf-8") != text:
            sys.exit("README.md is stale; run scripts/render_readme.py")
        print("OK")
    else:
        readme.write_text(text, encoding="utf-8")
        print(f"Wrote {readme}")


if __name__ == "__main__":
    main(sys.argv)
