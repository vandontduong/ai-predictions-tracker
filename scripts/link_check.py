#!/usr/bin/env python3
"""Weekly maintenance report: dead links, missing Wayback snapshots and overdue pending predictions.

    python3 scripts/link_check.py [--out report.md] [--today YYYY-MM-DD] [--no-network]

Never edits data. Exit code is 0 unless --strict is given and problems were found.
Only 404/410 and DNS failures count as dead. Bot blocks (401/403/429), timeouts, TLS errors and 5xx are
listed as "unverified" because many sites (X, YouTube, some news sites) reject automated checks.
"""
import argparse
import datetime as dt
import json
import pathlib
import sys
import urllib.error
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor

ROOT = pathlib.Path(__file__).resolve().parent.parent
UA = "Mozilla/5.0 (compatible; ai-predictions-tracker-linkcheck/1.0; +https://github.com/vandontduong/ai-predictions-tracker)"
URL_FIELDS = ("source_url", "archive_url", "status_source_url", "market_url")
DEAD_CODES = {404, 410}


def probe(url, timeout=20):
    """Return (status_code or None, error string or '')."""
    for method in ("HEAD", "GET"):
        req = urllib.request.Request(url, method=method, headers={"User-Agent": UA})
        try:
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return r.status, ""
        except urllib.error.HTTPError as e:
            if method == "HEAD" and e.code in (400, 403, 404, 405, 501):
                continue
            return e.code, ""
        except Exception as e:  # DNS, TLS, timeout
            if method == "HEAD":
                continue
            reason = getattr(e, "reason", e)
            return None, "dns" if "Name or service not known" in str(reason) or "getaddrinfo" in str(reason) \
                else type(reason).__name__
    return None, "unreachable"


def wayback(url, timeout=20):
    api = "https://archive.org/wayback/available?url=" + urllib.parse.quote(url, safe="")
    try:
        with urllib.request.urlopen(urllib.request.Request(api, headers={"User-Agent": UA}), timeout=timeout) as r:
            snap = json.load(r).get("archived_snapshots", {}).get("closest") or {}
        return snap.get("url", "").replace("http://", "https://", 1) if snap.get("available") else ""
    except Exception:
        return None


def date_key(d):
    return (d + "-01-01")[:10] if len(d) == 4 else (d + "-01" if len(d) == 7 else d)


def run(preds, today, network=True):
    dead, unverified, missing_archive, overdue = [], [], [], []
    for p in preds:
        if p["status"] == "pending" and date_key(p["resolve_by"]) < today:
            overdue.append(p)
    if network:
        urls = sorted({p[k] for p in preds for k in URL_FIELDS if p.get(k)})
        with ThreadPoolExecutor(max_workers=8) as pool:
            seen = dict(zip(urls, pool.map(probe, urls)))
        for p in preds:
            for k in URL_FIELDS:
                u = p.get(k)
                if not u:
                    continue
                code, err = seen[u]
                if code is not None and code < 400:
                    continue
                # Only a 404/410 or a DNS failure counts as dead; timeouts, TLS resets, 5xx and bot blocks
                # are transient or unverifiable and are listed for a manual look instead.
                is_dead = code in DEAD_CODES or err == "dns"
                (dead if is_dead else unverified).append((p["id"], k, u, code or err))
        for p in preds:
            if not p.get("archive_url"):
                missing_archive.append((p["id"], p["source_url"], wayback(p["source_url"])))
    else:
        missing_archive = [(p["id"], p["source_url"], None) for p in preds if not p.get("archive_url")]
    return dead, unverified, missing_archive, overdue


def report(dead, unverified, missing_archive, overdue, today):
    lines = [f"## Weekly link & deadline check ({today})", ""]
    lines += [f"**{len(dead)}** dead links · **{len(unverified)}** unverified (bot-blocked or transient) · "
              f"**{len(missing_archive)}** entries without a Wayback snapshot · **{len(overdue)}** pending past resolve-by", ""]
    if overdue:
        lines += ["### Pending predictions past their resolve-by date", ""]
        lines += [f"- [ ] **{p['id']}** {p['person']}: resolve-by {p['resolve_by']} — grade it" for p in overdue] + [""]
    if dead:
        lines += ["### Dead links", ""] + [f"- **{i}** `{k}` {u} ({c})" for i, k, u, c in dead] + [""]
    if missing_archive:
        lines += ["### Missing `archive_url`", ""]
        for i, u, snap in missing_archive:
            hint = f"snapshot available: {snap}" if snap else ("no snapshot yet" if snap == "" else "not checked")
            lines.append(f"- **{i}** {u} — {hint}")
        lines.append("")
    if unverified:
        lines += ["<details><summary>Unverified links: bot-blocked or transient errors (check by hand if needed)</summary>", ""]
        lines += [f"- **{i}** `{k}` {u} ({c})" for i, k, u, c in unverified] + ["", "</details>", ""]
    return "\n".join(lines)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out")
    ap.add_argument("--today", default=dt.date.today().isoformat())
    ap.add_argument("--no-network", action="store_true")
    ap.add_argument("--strict", action="store_true")
    a = ap.parse_args()
    preds = json.loads((ROOT / "data" / "predictions.json").read_text(encoding="utf-8"))["predictions"]
    dead, unverified, missing, overdue = run(preds, a.today, network=not a.no_network)
    text = report(dead, unverified, missing, overdue, a.today)
    if a.out:
        pathlib.Path(a.out).write_text(text, encoding="utf-8")
    print(text)
    needs_action = bool(dead or overdue or any(s for _, _, s in missing))
    print(f"needs_action={'true' if needs_action else 'false'}")
    sys.exit(1 if a.strict and needs_action else 0)


if __name__ == "__main__":
    main()
