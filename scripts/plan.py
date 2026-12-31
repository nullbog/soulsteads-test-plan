"""Canonical Markdown cases shared by the Harness manifest, OKF files and run reports."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HEADING = re.compile(r"^## ([A-Z][A-Z0-9-]*-\d+): (.+)$", re.M)
FIELDS = {
    "preconditions": "Preconditions / fixtures",
    "steps": "Steps",
    "expected_results": "Expected results",
    "negative_recovery": "Negative / recovery cases",
    "pass_criteria": "Pass criteria",
    "fail_criteria": "Fail criteria",
    "blocked_criteria": "Blocked criteria",
    "evidence": "Evidence",
    "cleanup": "Cleanup",
}
AUTOMATION = {"cli", "api", "browser", "human", "journey", "static", "chat"}


def numbered(text):
    """Parse an ordered Markdown list, including indented continuation lines."""
    groups = re.split(r"^(\d+)\. +", text, flags=re.M)
    if groups[0].strip() or len(groups) < 3:
        raise ValueError("expected a numbered list")
    result = []
    for number, entry in zip(groups[1::2], groups[2::2]):
        if int(number) != len(result) + 1 or not entry.strip():
            raise ValueError(f"expected a nonempty item {len(result) + 1}")
        result.append(entry.strip())
    return result


def observations(steps, results):
    actions = numbered(steps)
    expected = numbered(results)
    if len(actions) != len(expected):
        raise ValueError(f"{len(actions)} steps but {len(expected)} expected results")
    items = []
    for i, (action, outcome) in enumerate(zip(actions, expected), 1):
        if outcome == action or outcome.strip(" .").lower() in {"tbd", "pass", "ok", "as expected", "todo"}:
            raise ValueError(f"step {i} needs a separate observable result")
        items.append({"step": i, "action": action, "expected": outcome})
    return items


def source_paths(root):
    # Preserve the original 214 concepts, then the UI acceptance lane, then later additions.
    def order(path):
        match = re.match(r"(\d+)-", path.name) if path.parent.name == "journeys" else None
        return max(0, int(match[1]) - 28) if match else 0, path

    paths = (path for path in root.rglob("*.md") if path.name != "index.md"
             and "tests" not in path.relative_to(root).parts
             and not any(part.startswith(".") for part in path.relative_to(root).parts))
    return sorted(paths, key=order)


def defaults(tid, path):
    phases = {"WEB-": "discovery", "START-": "onboarding", "MGR-": "manager",
              "CHATAPP-": "chat", "SEC-": "security", "HARNESS-": "harness"}
    phase = next((name for prefix, name in phases.items() if tid.startswith(prefix)), path.stem)
    if tid in ("WEB-01", "ONBOARD-01", "MGR-ONBOARD-01"):
        kind, evidence = "human", ["url", "screenshot", "tester-observation"]
    elif tid == "HARNESS-RUN-01":
        kind, evidence = "static", ["manifest", "validation-log"]
    elif tid == "HARNESS-RUN-04":
        kind, evidence = "browser", ["screenshot", "dom-snapshot", "console-log"]
    elif tid.startswith(("CHATAPP-", "MSG-")):
        kind, evidence = "chat", ["transcript", "screenshot"]
    elif (tid.startswith(("WEB-", "MGR-UI-", "UI-", "A11Y-", "MOB-", "UX-", "BOARD-",
                          "SKILL-", "FORGE-", "GATE-", "ROUTER-")) or re.fullmatch(r"MGR-\d+", tid)):
        kind, evidence = "browser", ["screenshot", "dom-snapshot", "console-log", "observed-result"]
    elif tid.startswith("CONTRACT-"):
        kind, evidence = "api", ["api-response", "log", "observed-result"]
    elif tid.startswith(("ACP-", "HARNESS-01", "HOME-", "CHAT-")):
        kind, evidence = "cli", ["terminal", "log", "observed-result"]
    elif tid == "FEATURE-01":
        kind, evidence = "static", ["url", "screenshot"]
    else:
        kind, evidence = "journey", ["log", "screenshot", "observed-result"]
    return phase, kind, evidence


def field(text, name):
    match = re.search(rf"^\*\*{re.escape(name)}:\*\* (.+)$", text, re.M)
    return match[1] if match else ""


def section(text, name):
    match = re.search(rf"^### {re.escape(name)}\n\n(.*?)(?=\n### |\Z)", text, re.M | re.S)
    return match[1].strip() if match else ""


def parse_case(tid, title, body, source, order, previous, fixtures):
    related = re.match(r"\[([A-Z][A-Z0-9-]*-\d+)\]", field(body, "Related journey"))
    identity = related[1] if related else tid
    phase, kind, evidence = defaults(identity, source)
    gate = identity.startswith(("CHATAPP-", "SEC-", "ADMIN-")) or identity == "WEB-01"
    explicit = field(body, "Human gate")
    if explicit:
        match = re.match(r"^(true|false)\b", explicit)
        if not match:
            raise ValueError("invalid human gate")
        gate = match[1] == "true"
    deps = [previous] if previous and not tid.startswith(("MGR-UI-", "UI-DETAIL-")) else []
    timestamp = "2026-12-24T23:04:00Z"
    severity = field(body, "Severity")
    role = field(body, "Role").strip()
    products = field(body, "Products").strip()
    if not role or not products or not re.fullmatch("P[0-3]", severity):
        raise ValueError("each case requires Products, Role and a severity from P0 to P3")
    variants = []
    if field(body, "Automation class"):
        kind = field(body, "Automation class")
        if kind not in AUTOMATION or not explicit:
            raise ValueError("invalid automation class or missing human gate")
        deps = []  # These cases have independent fixture prerequisites.
        evidence = ["observed-result", "build-provenance", "redacted-log"]
        if kind in ("browser", "human", "journey"):
            evidence.insert(0, "screenshot")
        if kind == "chat":
            evidence.insert(0, "transcript")
        if tid.startswith("UI-ACCEPT-"):
            phase = "ui-first-acceptance"
            timestamp = "2026-12-24T23:15:00Z"
        else:
            timestamp = "2026-12-29T04:00:00Z"
            phase = source.stem
        declared_variants = field(body, "Variants")
        if declared_variants or not tid.startswith("UI-ACCEPT-"):
            variants = [v.strip() for v in declared_variants.split(",")]
            if len(set(variants)) != len(variants) or any(not re.fullmatch(r"[a-z0-9-]+", v) for v in variants):
                raise ValueError("supply distinct, named test variants")
    elif tid.startswith("UI-ACCEPT-") or re.match(r"^(?:[3-9]\d|\d{3,})-", source.name):
        raise ValueError("missing explicit automation class")
    fields = {key: section(body, label) for key, label in FIELDS.items()}
    for key, value in fields.items():
        if not value:
            raise ValueError(f"missing {FIELDS[key]} section")
    job = field(body, "User job")
    if not job:
        raise ValueError("missing user job")
    metadata = {
        "type": "Soulsteads Test Case", "title": f"{tid}: {title}",
        "description": f"Executable Soulsteads test case {tid}.",
        "tags": ["soulsteads", "test-case", phase, kind], "timestamp": timestamp,
        "x-soulsteads-test-id": tid, "x-soulsteads-source": str(source),
        "x-soulsteads-phase": phase, "x-soulsteads-order": order,
        "x-soulsteads-automation-class": kind, "x-soulsteads-human-gate": gate,
        "x-soulsteads-depends-on": deps, "x-soulsteads-evidence": evidence,
        "x-soulsteads-products": [p.strip() for p in products.split(",")],
        "x-soulsteads-role": role, "x-soulsteads-severity": severity,
        "x-soulsteads-fixture-preflight-required": True,
        "x-soulsteads-result-schema": "templates/harness-test-task.md",
    }
    if tid in fixtures:
        metadata["x-soulsteads-fixture-requirements"] = fixtures[tid]
    if variants:
        metadata["x-soulsteads-variants"] = variants
    item = {
        "test_id": tid, "title": title, "file": str(source), "concept_file": f"tests/{tid}.md",
        "user_job": job, **fields, "automation_class": kind, "human_gate": gate, "depends_on": deps,
        "fixture_preflight_required": True, "fixture_requirements": fixtures.get(tid, {}),
        "observations": observations(fields["steps"], fields["expected_results"]),
        "variants": variants, "severity": severity, "products": products, "role": role,
    }
    frontmatter = "\n".join(f"{key}: {json.dumps(value)}" for key, value in metadata.items())
    concept = f"---\n{frontmatter}\n---\n\n# {tid}: {title}\n\nSource: [{source}](../{source})\n"
    if deps:
        concept += f"\nDepends on: [{deps[0]}]({deps[0]}.md)\n"
    return item, concept + "\n" + body.strip() + "\n"


def cases(root=ROOT):
    fixtures = json.loads((root / "reference/dispatch-prerequisites.json").read_text())["cases"]
    result = {}
    for path in source_paths(root):
        text = path.read_text()
        headings = list(HEADING.finditer(text))
        previous = None
        for i, match in enumerate(headings):
            tid, title = match.groups()
            if tid in result:
                raise ValueError(f"{tid}: duplicate test ID")
            end = headings[i + 1].start() if i + 1 < len(headings) else len(text)
            body = text[match.end():end].strip()
            try:
                result[tid] = parse_case(tid, title, body, path.relative_to(root),
                                         len(result) + 1, previous, fixtures)
            except ValueError as error:
                raise ValueError(f"{tid}: {error}") from error
            previous = tid
    if not result:
        raise ValueError("no cases found")
    return result


def manifest(root=ROOT):
    result = []
    for item, expected in cases(root).values():
        path = root / item["concept_file"]
        if not path.is_file() or path.read_text() != expected:
            raise ValueError(f"{item['test_id']}: missing or stale concept. Run scripts/generate_okf_tests.py")
        result.append(item)
    return {"count": len(result), "tests": result}
