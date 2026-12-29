---
type: "Soulsteads Test Case"
title: "SEC-05: Secret redaction"
description: "Executable Soulsteads test case SEC-05."
tags: ["soulsteads", "test-case", "security", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "SEC-05"
x-soulsteads-source: "journeys/13-security-and-abuse.md"
x-soulsteads-phase: "security"
x-soulsteads-order: 71
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: ["SEC-04"]
x-soulsteads-evidence: ["log", "screenshot", "observed-result"]
x-soulsteads-products: ["All diagnostic and export surfaces"]
x-soulsteads-role: "Operator and independent support reviewer"
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# SEC-05: Secret redaction

Source: [journeys/13-security-and-abuse.md](../journeys/13-security-and-abuse.md)

Depends on: [SEC-04](SEC-04.md)

**User job:** Keep secrets out of evidence

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** All diagnostic and export surfaces

**Role:** Operator and independent support reviewer

**Severity:** P0

### Preconditions / fixtures

- Approved isolated product instances with nonsecret fixture labels and harmless errors, empty sensitive inputs during captures. No actual production keys or support uploads.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Define which ordinary UI/log/export fields are intended as shareable support evidence and which must remain private.
2. Generate a normal incomplete-form validation error and a harmless local unavailable-service status; capture the visible error and remediation.
3. Inspect only normal product support export, audit and visible URL outputs for exposed sensitive fields, leaving values unrecorded.
4. Compare owner and worker diagnostic views where supported; verify sensitive fields are absent or appropriately masked.
5. Review all collected artifacts locally before sharing and retain only sanitized copies with exact build and failure categories.

### Expected results

1. The fixture checklist explicitly separates the fields intended for support from the values that must remain private.
2. Each failure gives an actionable field or service name and a safe recovery step without reproducing private input.
3. The export, audit row and visible address contain no usable credential. Any sensitive field is recorded by category only.
4. Each role sees only its authorized diagnostic detail. Neither view reveals secret values or an unrelated identity's private data.
5. Each retained artifact has its build, category and review outcome. The sanitized set omits private originals.

### Negative / recovery cases

- Trigger validation with synthetic input, then download the supported report. Preserve the field label and error category while omitting the synthetic value everywhere.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Evidence preserves actionable failure category and object identity without sensitive values
- Fields expected private are masked or absent across supported evidence surfaces
- Sanitization review precedes any sharing

### Fail criteria

- Visible sensitive data is admitted to ordinary diagnostics or export
- Redaction removes all actionable context or raw artifacts shared without review
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Redacted field inventory, sanitized error captures, local review result and evidence IDs; do not save or share raw secret-bearing outputs.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
