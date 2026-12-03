"""Unit tests for the tracker pipeline. Run: python3 -m unittest discover -s tests"""
import copy
import importlib.util
import json
import pathlib
import subprocess
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import export_public  # noqa: E402
import link_check  # noqa: E402
import render_readme as rr  # noqa: E402
import validate_predictions as vp  # noqa: E402

DATA = json.loads((ROOT / "data" / "predictions.json").read_text(encoding="utf-8"))
SCHEMA = json.loads((ROOT / "schema" / "predictions.schema.json").read_text(encoding="utf-8"))
HAVE_JSONSCHEMA = importlib.util.find_spec("jsonschema") is not None
PUBLIC_FILES = ["README.md", "index.html", "data/predictions.json", "data/excluded.json",
                "schema/predictions.schema.json",
                ".github/ISSUE_TEMPLATE/submit-prediction.yml", ".github/workflows/check.yml",
                ".github/workflows/link-check.yml", "scripts/link_check.py",
                "scripts/validate_predictions.py"]


def entry(**kw):
    p = copy.deepcopy(next(p for p in DATA["predictions"] if p["status"] == "pending"))
    p.update(kw)
    return p


def graded(status, verification="independent", sp=None, pid="AP-900"):
    return entry(id=pid, status=status, verification=verification, stated_probability=sp,
                 date_graded="2026-12-02", status_note="graded")


class TestValidate(unittest.TestCase):
    def test_current_data_is_valid(self):
        rr.validate(DATA["predictions"])

    def bad(self, p, needle):
        with self.assertRaises(rr.ValidationError) as cm:
            rr.validate([p])
        self.assertIn(needle, str(cm.exception))

    def test_negative_cases(self):
        self.bad(entry(id="AP-1"), "id must look like")
        self.bad(entry(section="other"), "bad section")
        self.bad(entry(theme="Something new"), "bad theme")
        self.bad(entry(claim_type="guess"), "bad claim_type")
        self.bad(entry(date_made="2026-13"), "date_made")
        self.bad(entry(date_made="2030-01-01", resolve_by="2029-12-31"), "resolve_by before")
        self.bad(entry(stated_probability=1.5), "stated_probability")
        self.bad(entry(stated_probability=True), "stated_probability")
        self.bad(entry(archive_url="https://example.com/x"), "Wayback")
        self.bad(entry(verification="independent"), "verification null")
        self.bad(entry(status="hit", verification=None, date_graded="2026-12-02", status_note="x"), "verification")
        self.bad(entry(internal_ref="x"), "private field")

    def test_reports_all_errors_at_once(self):
        with self.assertRaises(rr.ValidationError) as cm:
            rr.validate([entry(section="nope", theme="nope")])
        self.assertGreaterEqual(len(str(cm.exception).splitlines()), 2)

    def test_duplicate_ids(self):
        with self.assertRaises(rr.ValidationError):
            rr.validate([entry(), entry()])

    def test_detail_without_status_note(self):
        p = entry()
        p.pop("status_note", None)
        self.assertTrue(any("Not yet resolved" in line for line in rr.detail(p)))


class TestPrivacy(unittest.TestCase):
    def test_detector(self):
        slash = "/"
        for leak in ["see " + slash + "workspace" + slash + "x.json", "P" + "-12 note", "internal" + "_ref"]:
            self.assertTrue(rr.privacy_issues(leak), leak)
        for ok in ["AP-021", "https://example.com/" + "workspace/page", "a public June 2024 essay"]:
            self.assertFalse(rr.privacy_issues(ok), ok)

    def test_public_files_are_clean(self):
        for rel in PUBLIC_FILES:
            path = ROOT / rel
            if path.exists():
                self.assertEqual(rr.privacy_issues(path.read_text(encoding="utf-8")), [], rel)


class TestStats(unittest.TestCase):
    def test_rates_and_exclusions(self):
        items = [graded("hit", pid="AP-901"), graded("miss", pid="AP-902"),
                 graded("hit", "self_reported", pid="AP-903"), graded("partial", pid="AP-904"),
                 graded("miss", sp=0.3, pid="AP-905")]
        k = rr.calibration(items)
        self.assertEqual((k["hit"], k["graded"]), (2, 3))          # partial and the 30% call left out
        self.assertEqual((k["hit_ind"], k["graded_ind"]), (1, 2))  # self-reported left out
        self.assertEqual(k["low_prob_excluded"], 1)
        self.assertEqual(rr.rate_text(1, 2), "1 / 2 (too early)")
        self.assertEqual(rr.rate_text(7, 10), "70% (7/10)")

    def test_brier_ignores_half_and_waits_for_n(self):
        items = [graded("hit", sp=0.5, pid="AP-910")] + [graded("hit", sp=0.8, pid=f"AP-{920 + i}") for i in range(3)]
        k = rr.calibration(items)
        self.assertEqual(k["n_prob"], 3)
        self.assertAlmostEqual(k["brier"], 0.04)
        self.assertFalse(k["brier_shown"])
        self.assertIn("n=3", rr.brier_text(k))
        many = [graded("miss", sp=0.9, pid=f"AP-{930 + i}") for i in range(10)]
        k = rr.calibration(many)
        self.assertTrue(k["brier_shown"])
        self.assertEqual(rr.brier_text(k), "0.810 (n=10)")

    def test_prospective(self):
        p = graded("hit")
        self.assertFalse(rr.is_prospective(p))
        p["date_added"] = "2026-01-01"
        self.assertTrue(rr.is_prospective(p))

    def test_fmt(self):
        self.assertEqual(rr.fmt("2026"), "2026")
        self.assertEqual(rr.fmt("2026-03"), "Mar 2026")
        self.assertEqual(rr.fmt("2026-03-07"), "Mar 7, 2026")


class TestForecastGoalSplit(unittest.TestCase):
    def goal(self, status, verification="independent", pid="AP-960"):
        p = graded(status, verification, pid=pid)
        p["claim_type"] = "goal_or_hope"
        return p

    def forecast(self, status, verification="independent", pid="AP-970"):
        p = graded(status, verification, pid=pid)
        p["claim_type"] = "forecast"
        return p

    def test_badges(self):
        self.assertEqual(rr.badge(self.goal("hit")), "✅ Target met")
        self.assertEqual(rr.badge(self.goal("miss")), "❌ Missed target")
        self.assertEqual(rr.badge(self.goal("partial")), "🟡 Partially met")
        self.assertEqual(rr.badge(self.goal("pending")), "⏳ Pending")
        self.assertEqual(rr.badge(self.forecast("hit")), "✅ Hit")
        self.assertEqual(rr.badge(self.forecast("miss")), "❌ Miss")
        self.assertEqual(rr.badge(self.forecast("partial")), "🟡 Partial")
        c = self.forecast("miss")
        c["claim_type"] = "conditional"
        self.assertEqual(rr.badge(c), "❌ Miss")

    def test_split_items_and_goal_summary(self):
        items = [self.forecast("hit", "self_reported", "AP-971"), self.forecast("miss", pid="AP-972"),
                 self.goal("hit", pid="AP-961"), self.goal("hit", "self_reported", "AP-962"),
                 self.goal("miss", pid="AP-963"), self.goal("pending", None, "AP-964")]
        items[-1].update(status="pending", verification=None)
        fs, gs = rr.split_items(items)
        self.assertEqual((len(fs), len(gs)), (2, 4))
        g = rr.goal_summary(items)
        self.assertEqual((g["met"], g["missed"], g["partial"], g["pending"]), (2, 1, 0, 1))
        self.assertEqual((g["met_ind"], g["resolved_ind"], g["self_reported"]), (1, 2, 1))
        # a missed goal never enters the forecast hit rate
        k = rr.calibration(fs)
        self.assertEqual((k["hit"], k["graded"]), (1, 2))

    def test_live_counts(self):
        preds = DATA["predictions"]
        fs, gs = rr.split_items(preds)
        self.assertEqual(len(fs) + len(gs), len(preds))
        self.assertTrue(all(p["claim_type"] != "goal_or_hope" for p in fs))
        self.assertTrue(all(p["claim_type"] == "goal_or_hope" for p in gs))
        k, g = rr.calibration(fs), rr.goal_summary(preds)
        self.assertEqual(k["resolved"], sum(1 for p in fs if p["status"] != "pending"))
        self.assertEqual(g["resolved"], sum(1 for p in gs if p["status"] != "pending"))

    def test_readme_renders_split(self):
        text = rr.render(DATA)
        for needle in ("### Forecasts (", "### Goals / public targets (", "Target met", "Missed target",
                       "Forecast hit rate", "Forecasts vs. goals / public targets"):
            self.assertIn(needle, text)
        resolved = text.split("## Resolved predictions")[1].split("## Pending predictions")[0]
        for line in resolved.splitlines():
            if "| Goal / target |" in line:
                self.assertNotRegex(line, r"✅ Hit|❌ Miss \||🟡 Partial")
                self.assertRegex(line, r"Target met|Missed target|Partially met")
            elif "| Forecast |" in line or "| Conditional |" in line:
                self.assertNotRegex(line, r"Target met|Missed target|Partially met")

    def test_dashboard_labels_goals(self):
        html = (ROOT / "index.html").read_text(encoding="utf-8")
        for needle in ("Target met", "Missed target", "Partially met", 'id="f-type"', "Resolved goals / public targets",
                       "Resolved forecasts", "Calibration (forecasts only)"):
            self.assertIn(needle, html)


class TestRender(unittest.TestCase):
    def test_readme_is_fresh(self):
        self.assertEqual(rr.render(DATA), (ROOT / "README.md").read_text(encoding="utf-8"))

    def test_check_cli(self):
        r = subprocess.run([sys.executable, str(ROOT / "scripts" / "render_readme.py"), "--check"],
                           capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stderr)

    def test_multiline_quote(self):
        p = entry(quote="line one\nline two")
        self.assertIn("> line one\n> line two", "\n".join(rr.detail(p)))


class TestExport(unittest.TestCase):
    def src(self, **kw):
        p = dict(entry(), internal_ref="secret", notes="x", **kw)
        return {"meta": {"as_of": "2026-12-02"}, "predictions": [p]}

    def test_drops_private_fields_and_keeps_section(self):
        out = export_public.export(self.src())
        p = out["predictions"][0]
        self.assertNotIn("internal_ref", p)
        self.assertNotIn("notes", p)
        self.assertEqual(p["section"], entry()["section"])
        for k in export_public.OPTIONAL:
            self.assertIn(k, p)

    def test_missing_section_fails(self):
        s = self.src()
        s["predictions"][0].pop("section")
        with self.assertRaises(export_public.ExportError):
            export_public.export(s)
        s["predictions"][0]["section"] = "other"
        with self.assertRaises(export_public.ExportError):
            export_public.export(s)

    def test_cli_round_trip(self):
        with tempfile.TemporaryDirectory() as d:
            src, dst = pathlib.Path(d, "src.json"), pathlib.Path(d, "out.json")
            src.write_text(json.dumps(self.src()), encoding="utf-8")
            r = subprocess.run([sys.executable, str(ROOT / "scripts" / "export_public.py"), str(src), str(dst)],
                               capture_output=True, text=True)
            self.assertEqual(r.returncode, 0, r.stderr)
            rr.validate(json.loads(dst.read_text(encoding="utf-8"))["predictions"])

    def test_fields_match_schema(self):
        props = set(SCHEMA["$defs"]["prediction"]["properties"])
        self.assertEqual(set(export_public.FIELDS), props)


@unittest.skipUnless(HAVE_JSONSCHEMA, "pip install jsonschema")
class TestSchema(unittest.TestCase):
    def test_data_matches_schema(self):
        import jsonschema
        jsonschema.Draft202012Validator.check_schema(SCHEMA)
        jsonschema.validate(DATA, SCHEMA)

    def test_schema_rejects_unknown_field(self):
        import jsonschema
        d = copy.deepcopy(DATA)
        d["predictions"][0]["surprise"] = 1
        with self.assertRaises(jsonschema.ValidationError):
            jsonschema.validate(d, SCHEMA)

    def test_enums_agree_with_renderer(self):
        props = SCHEMA["$defs"]["prediction"]["properties"]
        self.assertEqual(set(props["theme"]["enum"]), set(rr.THEMES))
        self.assertEqual(set(props["section"]["enum"]), {s[0] for s in rr.SECTIONS})
        self.assertEqual(set(props["category"]["enum"]), {c[0] for c in rr.CATEGORIES})
        self.assertEqual(set(props["claim_type"]["enum"]), set(rr.CLAIM_TYPES))
        self.assertEqual(set(props["status"]["enum"]), set(rr.STATUSES))


class TestLinkCheck(unittest.TestCase):
    def test_overdue_and_offline_report(self):
        preds = [entry(id="AP-950", resolve_by="2026-01-31"), entry(id="AP-951", resolve_by="2099-12-31"),
                 graded("miss", pid="AP-952")]
        dead, unverified, missing, overdue = link_check.run(preds, "2026-12-02", network=False)
        self.assertEqual([p["id"] for p in overdue], ["AP-950"])
        self.assertIn("AP-950", link_check.report(dead, unverified, missing, overdue, "2026-12-02"))

    def test_month_precision_deadline(self):
        self.assertEqual(link_check.date_key("2027-01"), "2027-01-01")




class TestExcludedArchive(unittest.TestCase):
    def test_excluded_json_is_valid_and_disjoint(self):
        path = ROOT / "data" / "excluded.json"
        self.assertTrue(path.exists(), "data/excluded.json is missing")
        doc = json.loads(path.read_text(encoding="utf-8"))
        self.assertIn("updated", doc)
        self.assertIn("inclusion_rule", doc)
        self.assertIsInstance(doc.get("excluded"), list)
        ids = [item["id"] for item in doc["excluded"]]
        self.assertEqual(ids, ["AP-005", "AP-033"])
        live = {p["id"] for p in DATA["predictions"]}
        self.assertTrue(set(ids).isdisjoint(live), "excluded IDs must not appear in data/predictions.json")
        self.assertEqual(rr.privacy_issues(path.read_text(encoding="utf-8")), [])
        for item in doc["excluded"]:
            self.assertEqual(item.get("date_excluded"), "2026-12-03")
            self.assertEqual(item.get("exclusion_reason"), "No direct primary quote for timeframe")
            self.assertTrue(item.get("exclusion_note"))
            self.assertNotIn("internal_ref", item)


class TestValidatePredictions(unittest.TestCase):
    def live(self, **kw):
        p = copy.deepcopy(DATA["predictions"][0])
        p.update(kw)
        return p

    def issues_for(self, p, excluded=None):
        data = {"as_of": DATA["as_of"], "predictions": [p]}
        excl = excluded if excluded is not None else {"excluded": []}
        # Skip the live schema file's array-of-all-entries context; still schema-check this payload.
        schema = SCHEMA if HAVE_JSONSCHEMA else None
        return vp.validate_dataset(data, excluded=excl, schema=schema)

    def test_live_data_passes(self):
        self.assertEqual(len(DATA["predictions"]), 40)
        issues = vp.validate_dataset(DATA)
        self.assertEqual(issues, [], issues)

    def test_cli_ok(self):
        r = subprocess.run([sys.executable, str(ROOT / "scripts" / "validate_predictions.py")],
                           capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("40 entries", r.stdout)

    def test_empty_quote(self):
        issues = self.issues_for(self.live(quote="   "))
        self.assertTrue(any("quote is missing or empty" in i for i in issues), issues)

    def test_parenthetical_nonquote(self):
        issues = self.issues_for(self.live(quote="(The company expects to ship this next year.)"))
        self.assertTrue(any("parenthetical non-quote" in i for i in issues), issues)

    def test_press_paraphrase_marker(self):
        issues = self.issues_for(self.live(quote="According to the report, the model will ship in 2027."))
        self.assertTrue(any("press-paraphrase marker" in i for i in issues), issues)

    def test_missing_resolve_by(self):
        p = self.live()
        p["resolve_by"] = ""
        issues = self.issues_for(p)
        self.assertTrue(any("missing resolve_by" in i or "resolve_by must be YYYY-MM-DD" in i for i in issues), issues)

    def test_invalid_source_url(self):
        issues = self.issues_for(self.live(source_url="http://example.com/claim"))
        self.assertTrue(any("source_url must be https" in i for i in issues), issues)

    def test_aggregator_source_url(self):
        issues = self.issues_for(self.live(source_url="https://news.google.com/articles/foo"))
        self.assertTrue(any("press aggregator" in i for i in issues), issues)

    def test_excluded_id_reintroduction(self):
        issues = self.issues_for(self.live(id="AP-005"), excluded={"excluded": [{"id": "AP-005"}]})
        self.assertTrue(any("excluded.json" in i for i in issues), issues)

    def test_leading_editorial_parenthetical(self):
        issues = self.issues_for(self.live(
            quote="(TechCrunch's wording, from its interview) the first model ships early next year."
        ))
        self.assertTrue(any("parenthetical" in i or "paraphrase" in i for i in issues), issues)

    def test_bracket_repair_in_real_quote_is_ok(self):
        # AP-025-style editorial insertion of a missed word must not be flagged.
        issues = self.issues_for(self.live(quote="[I] think definitely by 2028, we'll have it, possibly 2027."))
        quote_issues = [i for i in issues if "quote" in i or "parenthetical" in i or "paraphrase" in i]
        self.assertEqual(quote_issues, [], quote_issues)

    def test_export_skips_excluded_ids(self):
        src = {"meta": {"as_of": "2026-12-03"}, "predictions": [self.live(id="AP-005"), self.live(id="AP-100")]}
        # Give the second row a unique id already set; first would be re-introduced.
        out = export_public.export(src, excluded_ids={"AP-005"})
        self.assertEqual([p["id"] for p in out["predictions"]], ["AP-100"])


if __name__ == "__main__":
    unittest.main()
