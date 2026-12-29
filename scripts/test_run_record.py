"""Offline, synthetic record checks. No fixture in this file establishes a product result."""
from copy import deepcopy
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

sys.dont_write_bytecode = True
from check_dispatch_readiness import assess, read_json
from plan import ROOT, manifest
from run_record import evaluate, receipt_templates, skeleton, summary


class RunRecords(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.contract = read_json(ROOT / "reference/dispatch-prerequisites.json")
        cls.plan = {item["test_id"]: item for item in manifest()["tests"]}

    def complete(self, tid="MSG-NATIVE-02", variant="qwen38", *, lane=None):
        case = self.plan[tid]
        record = skeleton(deepcopy(case), variant)
        rule = case["fixture_requirements"]
        scope = record["scope"]
        scope.update(run_id="sample-run", fixture_id="fixture-1", baseline="source",
                     lane=lane or scope["lane"] or rule.get("allowed_lanes", ["local"])[0],
                     device="physical-phone" if rule.get("physical_phone_required") else "desktop")
        if rule.get("lane_build"):
            scope["builds"][scope["lane"]] = ""
        scope["builds"].setdefault("fixture", "")
        for key in scope["builds"]:
            scope["builds"][key] = "build-" + key
        scope["roles"].setdefault("operator", "")
        for role in scope["roles"]:
            scope["roles"][role] = "person-" + role
        record.update(performed_by="person-operator", reviewed_by="person-reviewer")
        record["receipts"] = deepcopy(receipt_templates(record, case))
        for i, row in enumerate(record["receipts"]):
            row.update(status="approved" if row["kind"] == "human-gate" else "pass",
                       reviewed_by="person-reviewer", evidence=[f"synthetic/preflight/{i}"])
        for i, row in enumerate(record["observations"] + record["checks"]):
            row.update(result="pass", actual=f"synthetic observation {i}", evidence=[f"synthetic/{i}"])
        return record

    def result(self, record):
        return evaluate(record, self.plan[record["test_id"]], self.contract)["result"]

    def report(self, *records, tid="MSG-NATIVE-02"):
        return summary({tid: self.plan[tid]}, self.contract, records)

    def test_all_cases_round_trip_with_complete_fixture_declarations(self):
        for case in self.plan.values():
            for variant in case["variants"] or [None]:
                with self.subTest(case=case["test_id"], variant=variant):
                    record = self.complete(case["test_id"], variant)
                    self.assertEqual(self.result(record), "pass")
                    self.assertEqual({c["section"] for c in record["checks"]},
                                     {"pass_criteria", "fail_criteria", "cleanup", "negative_recovery"})

    def test_pending_blocked_and_observed_failure_precedence(self):
        record = skeleton(self.plan["MSG-NATIVE-02"], "qwen4")
        self.assertEqual(self.result(record), "pending")
        record["blocker"] = "Contact fixture owner to stage the missing profile"
        self.assertEqual(self.result(record), "blocked")
        record = self.complete()
        record["checks"][-1].update(result="blocked")
        with self.assertRaisesRegex(ValueError, "missing prerequisite"):
            self.result(record)
        record["blocker"] = "Owner needs a separate device"
        self.assertEqual(self.result(record), "blocked")
        next(row for row in record["checks"] if row["section"] == "fail_criteria")["result"] = "fail"
        with self.assertRaisesRegex(ValueError, "defect"):
            self.result(record)
        record["defect"] = "synthetic/defect-123"
        self.assertEqual(self.result(record), "fail")

    def test_missing_or_edited_evidence_and_wrong_scope(self):
        for section in ("observations", "checks"):
            for field, value in (("actual", "as expected"), ("actual", " "), ("evidence", []),
                                 ("evidence", [""]), ("result", "waived")):
                with self.subTest(section=section, field=field), self.assertRaises(ValueError):
                    record = self.complete()
                    record[section][0][field] = value
                    self.result(record)
            record = self.complete()
            record[section].pop()
            with self.assertRaisesRegex(ValueError, "wrong number"):
                self.result(record)
        for key in ("role", "products", "severity", "preconditions", "title", "blocked_criteria"):
            with self.subTest(key=key), self.assertRaisesRegex(ValueError, "stale"):
                record = self.complete()
                record[key] = "different"
                self.result(record)
        for key in ("action", "expected", "step"):
            with self.subTest(key=key), self.assertRaisesRegex(ValueError, "changed"):
                record = self.complete()
                record["observations"][0][key] = "modified"
                self.result(record)
        record = self.complete()
        record["observations"][0]["actual"] = record["observations"][0]["expected"]
        with self.assertRaisesRegex(ValueError, "what was observed"):
            self.result(record)
        record = self.complete()
        record["scope"]["builds"] = {}
        with self.assertRaisesRegex(ValueError, "exact run scope"):
            self.result(record)

    def test_declared_variants_and_engine_model_and_build_scope(self):
        for tid, variant in (("WEB-01", "extra"), ("HARN-LIVE-03", None), ("CHAT-SCOPE-01", "other")):
            with self.subTest(tid=tid), self.assertRaisesRegex(ValueError, "declared variant"):
                skeleton(self.plan[tid], variant)
        for tid, variant, mutation, reason in (
            ("SUITE-RUN-02", "podman", lambda s: s.update(lane="docker"), "match the selected lane"),
            ("IMAGE-MSG-01", "docker-runtime", lambda s: s.update(lane="podman"), "selected engine"),
            ("IMAGE-MSG-01", "podman-harnesses", lambda s: s["builds"].pop("podman"), "selected engine"),
            ("IMAGE-PODMAN-01", "messaging", lambda s: s["builds"].pop("messaging"), "matching product"),
            ("MSG-NATIVE-03", "qwen4", lambda s: s.update(model="qwen38"), "exact served model"),
            ("WEB-MODE-02", "router", lambda s: s["roles"].pop("api-client"), "fixture roles missing"),
        ):
            with self.subTest(tid=tid, variant=variant):
                record = self.complete(tid, variant)
                mutation(record["scope"])
                for receipt in record["receipts"]:
                    receipt["scope"] = deepcopy(record["scope"])
                with self.assertRaisesRegex(ValueError, reason):
                    self.result(record)

    def test_gates_duplicate_conflicted_or_wrong_variant_receipts_and_ordering(self):
        for op in ("missing", "replay", "conflict", "wrong-scope", "empty-evidence"):
            record = self.complete()
            gate = next(r for r in record["receipts"] if r["kind"] == "human-gate")
            if op == "missing":
                record["receipts"].remove(gate)
            elif op in ("replay", "conflict"):
                record["receipts"].append({**gate, "status": "fail" if op == "conflict" else "approved"})
            elif op == "wrong-scope":
                gate["scope"]["variant"] = "qwen4"
            else:
                gate["evidence"] = []
            with self.subTest(op=op), self.assertRaisesRegex(ValueError, "human decision"):
                self.result(record)
        record = self.complete("WEB-02", None)
        order = next(r for r in record["receipts"] if r["kind"] == "ordering-result")
        order["status"] = "waived"
        self.assertEqual(self.result(record), "pass")
        order["status"] = "blocked"
        with self.assertRaisesRegex(ValueError, "ordering prerequisite"):
            self.result(record)

    def test_pass_requires_independent_review_and_no_open_issue(self):
        for key, value in (("reviewed_by", ""), ("reviewed_by", "person-operator"),
                           ("reviewed_by", "person-other"), ("performed_by", "PERSON-REVIEWER"),
                           ("performed_by", ""), ("defect", "open-123")):
            record = self.complete()
            record[key] = value
            with self.subTest(key=key, value=value), self.assertRaises(ValueError):
                self.result(record)
        record = self.complete()
        record["checks"][0]["result"] = "pending"
        self.assertEqual(self.result(record), "pending")

    def test_partial_or_duplicate_variant_is_not_a_complete_pass(self):
        self.assertEqual(self.report()["unreported"], 3)
        one = self.complete()
        result = self.report(one)
        self.assertFalse(result["complete_pass"])
        self.assertEqual(result["by_severity"]["P0"], {"pass": 1, "unreported": 2})
        self.assertEqual(len(result["missing"]), 2)
        with self.assertRaisesRegex(ValueError, "duplicate"):
            self.report(one, one)
        with self.assertRaisesRegex(ValueError, "out-of-scope"):
            self.report(self.complete("WEB-01", None))
        rows = [self.complete(variant=v) for v in self.plan["MSG-NATIVE-02"]["variants"]]
        for r in rows:
            r["scope"]["builds"]["model-runtime"] = "build-" + r["scope"]["model"]
            for receipt in r["receipts"]:
                receipt["scope"] = deepcopy(r["scope"])
        report = self.report(*rows)
        self.assertTrue(report["complete_pass"])
        self.assertEqual(len(report["model_builds"]), 3)

    def test_distinct_run_baseline_or_build_inputs_cannot_be_combined(self):
        for key in ("run_id", "baseline", "harness"):
            second = self.complete(variant="qwen4")
            target = second["scope"]["builds"] if key == "harness" else second["scope"]
            target[key] = "different"
            for receipt in second["receipts"]:
                receipt["scope"] = deepcopy(second["scope"])
            self.assertEqual(self.result(second), "pass")
            with self.subTest(key=key), self.assertRaisesRegex(ValueError, "mixed|conflicting"):
                self.report(self.complete(), second)

    def test_cli_validates_pending_preparation_and_bad_json(self):
        def command(*args, code):
            result = subprocess.run([sys.executable, "-B", ROOT / "scripts/run_record.py", *args],
                                    capture_output=True, text=True)
            self.assertEqual(result.returncode, code, result.stderr)
            self.assertNotIn("Traceback", result.stderr)
            return json.loads(result.stdout) if result.stdout else None
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "case.json"
            for bad in ("{", "[]", '{"test_id":"WEB-01","test_id":"WEB-01"}'):
                path.write_text(bad)
                command("check", path, code=2)
            record = command("create", "MSG-NATIVE-02", "--variant", "qwen38", code=0)
            path.write_text(json.dumps(record))
            self.assertEqual(command("check", path, code=1)["result"], "pending")
            command("prepare", path, code=2)
            complete = self.complete()
            record["scope"] = complete["scope"]
            path.write_text(json.dumps(record))
            pending = command("prepare", path, code=0)
            self.assertTrue(all(row["status"] == "pending" for row in pending["receipts"]))
            self.assertFalse(assess(self.plan["MSG-NATIVE-02"], self.contract,
                                    pending["scope"], pending["receipts"])["dispatchable"])
            path.write_text(json.dumps(complete))
            command("prepare", path, code=2)
            command("check", path, code=0)
            self.assertEqual(command("summary", "--case", "MSG-NATIVE-02", path, code=1)["unreported"], 2)


if __name__ == "__main__":
    unittest.main()
