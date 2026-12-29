#!/usr/bin/env python3
"""Create and check a run record for each case and variant without executing products."""
import argparse
from collections import Counter
import json
from pathlib import Path
import re
import sys

sys.dont_write_bytecode = True
from check_dispatch_readiness import (assess, nonempty, read_json, required_receipts,
                                      scope_valid)
from plan import ROOT, manifest

CHECKS = ("negative_recovery", "pass_criteria", "fail_criteria", "cleanup")
STATES = ("pass", "fail", "blocked", "pending")
CASE_FIELDS = ("test_id", "title", "file", "user_job", "role", "products", "severity",
               "automation_class", "human_gate", "depends_on", "fixture_requirements",
               "preconditions", "blocked_criteria")
NOTES = ("performed_by", "reviewed_by", "blocker", "defect", "notes")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def skeleton(case, variant=None):
    variants = case["variants"]
    require(variant in (variants or [None]), "choose a declared variant: " + ", ".join(variants))
    rule = case["fixture_requirements"]
    scope = {"run_id": "", "fixture_id": "", "baseline": "", "builds": {},
             "lane": "", "roles": {}, "device": ""}
    if variant:
        scope["variant"] = variant
    if rule.get("variant_model"):
        scope["model"] = rule["variant_model"][variant]
    if rule.get("variant_is_lane"):
        scope["lane"] = variant
    elif rule.get("variant_lane_prefix"):
        scope["lane"] = variant.split("-", 1)[0]
    elif len(rule.get("allowed_lanes", [])) == 1:
        scope["lane"] = rule["allowed_lanes"][0]
    scope["roles"] = dict.fromkeys(rule.get("required_roles", []), "")
    scope["builds"] = dict.fromkeys(rule.get("required_build_keys", []), "")
    if rule.get("variant_build"):
        scope["builds"][variant] = ""
    if rule.get("lane_build") and scope["lane"]:
        scope["builds"][scope["lane"]] = ""
    blank = {"result": "pending", "actual": ""}
    observations = [{**item, **blank, "evidence": []} for item in case["observations"]]
    checks = []
    for section in CHECKS:
        for text in re.split(r"^- ", case[section], flags=re.M):
            if text.strip():
                checks.append({"section": section, "criterion": text.strip(), **blank, "evidence": []})
    return {
        "version": 1, **{k: case[k] for k in CASE_FIELDS}, "scope": scope,
        "evidence_required": case["evidence"], "receipts": [], "observations": observations,
        "checks": checks, **dict.fromkeys(NOTES, ""),
    }


def receipt_templates(record, case):
    """Supply empty receipts after the operator has identified the actual fixture."""
    scope = record["scope"]
    require(scope_valid(scope), "fill in the exact scope before preparing receipts")
    require(not record["receipts"], "keep existing receipts, do not replace prior decisions")
    return [{"kind": kind, "name": name, "scope": scope, "status": "pending",
             "reviewed_by": "", "evidence": []}
            for kind, name, _ in required_receipts(case, case["fixture_requirements"])]


def meaningful(text):
    return nonempty(text) and text.lower().strip(" .") not in (
        "ok", "passed", "pass", "as expected", "tbd", "todo", "n/a", "pending", "-", "none")


def check_rows(rows, template, section):
    require(isinstance(rows, list) and len(rows) == len(template), f"wrong number of {section}")
    for i, (row, base) in enumerate(zip(rows, template), 1):
        where = f"{section} {i}"
        require(isinstance(row, dict) and set(row) == set(base), f"wrong fields at {where}")
        for key in base.keys() - {"result", "actual", "evidence"}:
            require(row[key] == base[key] and type(row[key]) is type(base[key]),
                    f"changed {key} at {where}")
        state, actual, links = row["result"], row["actual"], row["evidence"]
        require(state in STATES, f"invalid status at {where}")
        require(isinstance(links, list) and all(meaningful(link) for link in links),
                f"invalid evidence at {where}")
        require(isinstance(actual, str), f"invalid observation at {where}")
        if state != "pending":
            require(meaningful(actual) and actual.strip() != base.get("expected", base.get("criterion")),
                    f"record what was observed at {where}")
            require(links, f"missing evidence at {where}")
        yield state


def evaluate(record, case, contract):
    require(isinstance(record, dict) and isinstance(record.get("scope"), dict), "missing scope")
    scope = record["scope"]
    template = skeleton(case, scope.get("variant"))
    require(set(record) == set(template), "unexpected or missing run fields")
    require(set(scope) == set(template["scope"]), "unexpected or missing scope fields")
    for key in (*CASE_FIELDS, "version", "evidence_required"):
        require(record[key] == template[key] and type(record[key]) is type(template[key]),
                f"wrong or stale {key}")
    for key in NOTES:
        require(isinstance(record[key], str), f"invalid {key}")
    for key, value in scope.items():
        if key in ("roles", "builds"):
            require(isinstance(value, dict) and all(nonempty(k) and isinstance(v, str)
                                                   for k, v in value.items()), f"invalid {key}")
        else:
            require(isinstance(value, str), f"invalid {key}")
    require(isinstance(record["receipts"], list) and all(isinstance(r, dict) for r in record["receipts"]),
            "receipts must be a list of objects")
    counts = Counter()
    for section in ("observations", "checks"):
        counts.update(check_rows(record[section], template[section], section))
    gate = assess(case, contract, scope, record["receipts"])
    # Incomplete fixtures may block a case before any product is reached.
    # A later blocker must not conceal a failure already observed.
    if counts["pass"] or counts["fail"]:
        require(scope_valid(scope), "observed results require exact run scope")
        require(meaningful(record["performed_by"]), "missing executor")
    if counts["fail"]:
        require(meaningful(record["defect"]), "link the failed observation to a defect")
        outcome = "fail"
    elif counts["blocked"] or record["blocker"].strip():
        require(meaningful(record["blocker"]), "name the missing prerequisite and next step")
        outcome = "blocked"
    elif counts["pending"]:
        outcome = "pending"
    else:
        require(gate["dispatchable"], "missing approvals or fixtures: " + ", ".join(gate["blocked"]))
        reviewer = record["reviewed_by"].strip()
        require(meaningful(reviewer) and reviewer.casefold() != record["performed_by"].strip().casefold(),
                "missing independent reviewer")
        require(scope["roles"].get("reviewer", reviewer) == reviewer, "reviewer does not match the fixture")
        require(not record["defect"].strip(), "a pass cannot have an unresolved defect")
        outcome = "pass"
    return {"test_id": case["test_id"], "variant": scope.get("variant"), "severity": case["severity"],
            "result": outcome, "counts": dict(counts), "prerequisites": gate["blocked"]}


def summary(cases, contract, records):
    planned = {(tid, variant) for tid, case in cases.items() for variant in (case["variants"] or [None])}
    rows, seen, scope_ids, builds, models = [], set(), {}, {}, {}
    for record in records:
        require(isinstance(record, dict) and isinstance(record.get("test_id"), str), "missing test ID")
        tid = record["test_id"]
        require(tid in cases, "unknown or out-of-scope case " + tid)
        row = evaluate(record, cases[tid], contract)
        key = (tid, row["variant"])
        require(key not in seen, f"duplicate result for {key}, report retests separately")
        scope = record["scope"]
        for name in ("run_id", "baseline"):
            if nonempty(scope[name]):
                require(scope_ids.setdefault(name, scope[name]) == scope[name], f"mixed {name} values")
        for product, build in scope["builds"].items():
            if not nonempty(build):
                continue
            if product == "model-runtime" and scope.get("model"):
                require(models.setdefault(scope["model"], build) == build, "conflicting model build")
            else:
                require(builds.setdefault(product, build) == build, f"conflicting build for {product}")
        seen.add(key)
        rows.append(row)
    counts = Counter(row["result"] for row in rows)
    missing = [{"test_id": tid, "variant": v} for tid, v in sorted(planned - seen)]
    priorities = {case["severity"]: Counter() for case in cases.values()}
    for row in rows:
        priorities[row["severity"]][row["result"]] += 1
    for row in missing:
        priorities[cases[row["test_id"]]["severity"]]["unreported"] += 1
    return {**scope_ids, "builds": builds, "model_builds": models, "planned": len(planned),
            "counts": {key: counts[key] for key in STATES}, "by_severity": dict(sorted(priorities.items())),
            "unreported": len(missing), "missing": missing, "results": rows,
            "complete_pass": counts["pass"] == len(planned) and bool(planned)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="action", required=True)
    create = commands.add_parser("create", help="print a blank run record")
    create.add_argument("test_id")
    create.add_argument("--variant")
    check = commands.add_parser("check", help="verify one record and derive the result")
    check.add_argument("path", type=Path)
    prepare = commands.add_parser("prepare", help="add pending receipts to a scoped blank record")
    prepare.add_argument("path", type=Path)
    report = commands.add_parser("summary", help="compare records against the whole plan or selected cases")
    report.add_argument("--case", action="append", dest="ids")
    report.add_argument("paths", nargs="*", type=Path)
    args = parser.parse_args()
    try:
        cases = {r["test_id"]: r for r in manifest()["tests"]}
        contract = read_json(ROOT / "reference/dispatch-prerequisites.json")
        code = 0
        if args.action == "create":
            payload = skeleton(cases[args.test_id], args.variant)
        elif args.action in ("check", "prepare"):
            data = read_json(args.path)
            require(isinstance(data, dict), "expected a single record")
            case = cases[data["test_id"]]
            payload = evaluate(data, case, contract)
            if args.action == "prepare":
                data["receipts"] = receipt_templates(data, case)
                payload = data
            else:
                code = 0 if payload["result"] == "pass" else 1
        else:
            if args.ids:
                cases = {tid: cases[tid] for tid in args.ids}
            payload = summary(cases, contract, [read_json(path) for path in args.paths])
            code = 0 if payload["complete_pass"] else 1
        print(json.dumps(payload, indent=2, ensure_ascii=False))
        return code
    except (OSError, KeyError, ValueError, TypeError) as error:
        print(f"Invalid run record or plan: {error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
