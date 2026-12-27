---
type: "Test Plan Document"
title: "Personal assistant vertical qualification"
description: "Reproducible published-release evidence for continued managed work after an authenticated HTTP client disconnect."
tags: ["soulsteads", "test-plan", "personal-assistant", "fixture"]
timestamp: "2026-12-26T22:30:00Z"
x-soulsteads-path: "docs/personal-vertical-qualification.md"
---

# Personal assistant vertical qualification

Can a person submit a small task, disconnect, and return to a completed result that somebody independently reviewed? This fixture exercises three actual published products on Linux x86_64. It is a controlled **API qualification**, not the entire personal-assistant browser journey.

## Exact releases

Use the official archives from the linked GitHub releases, and verify each archive against its published `SHA256SUMS` and the pinned digest below. Extract only the listed executable into a disposable private directory; make it executable. Do not install the products or run their installers over an existing setup.

| Product/release | Tagged commit | Archive filename | Archive SHA-256 |
| --- | --- | --- | --- |
| [Messaging v0.7.0](https://github.com/soulsteads/soulsteads-agent-messaging/releases/tag/v0.7.0) | `0bc73955341f8702fa385a3b9320f077fe4d006a` | `soulsteads-agent-messaging-v0.7.0-linux-x86_64.tar.gz` | `700fc449de731091f72675c21985e68a0847ce11c74e040301b8b49a72d42275` |
| [Messaging v0.8.0 (prerelease canary)](https://github.com/soulsteads/soulsteads-agent-messaging/releases/tag/v0.8.0) | `361d54644df7b93352349eab28c7806a93dec431` | `soulsteads-agent-messaging-v0.8.0-linux-x86_64.tar.gz` | `c72ed1a414ff7a84680cff6cb3b99ea70f74348869a232cb0a42c40ddfa453ef` |
| [Harness v0.3.0](https://github.com/soulsteads/soulsteads-agent-harness/releases/tag/v0.3.0) | `83362bfecdc0f75c77616d772f115a5956c30812` | `soulsteads-harness-0.3.0-linux-amd64.tar.gz` | `aea0deb4513416cb966df64493e5c967e255cf2659fbc7a93290f01877214e6c` |
| [Harness v0.2.0 (Manager catalog control)](https://github.com/soulsteads/soulsteads-agent-harness/releases/tag/v0.2.0) | `726f4c2b5638e6c5c1953430af17d1c84e8aa1ca` | `soulsteads-harness-0.2.0-linux-amd64.tar.gz` | `7e5fc14a871b8119b8a6269049757813a1dd38e39c17e2439dea3700b6bb7e91` |
| [Workboard v0.5.0](https://github.com/soulsteads/soulsteads-agent-workboard/releases/tag/v0.5.0) | `0f531205e95c93ebf9b0315d888373fef56da2ba` | `soulsteads-agent-workboard-linux-x86_64.tar.gz` | `24df7ab7f52292b6a3bcff2b7483242bde33898a4f176368b05e63d3fe688a01` |

The three products' archive members are, respectively (Messaging uses the same member name for both versions), `soulsteads-agent-messaging-linux-x86_64/soulsteads-messaging`, `soulsteads-harness`, and `soulsteads-agent-workboard-linux-x86_64/soulsteads-workboard`. The fixture rejects a nonmatching executable digest or reported version before starting services. Binary digests are pinned in the script.

## Run the controlled fixture

Prerequisites: Linux x86_64, a compatible runtime (tested Debian/glibc 2.41), Python 3.11+ standard library, executable copies of the verified releases, and local loopback socket access. No credentials, existing Soulsteads installation, live model provider, or external chat account is needed. Do not use `sudo`.

```bash
python3 scripts/qualify_personal_vertical.py \
  --messaging /absolute/path/to/soulsteads-messaging \
  --harness /absolute/path/to/soulsteads-harness \
  --workboard /absolute/path/to/soulsteads-workboard
```

The script uses a temporary private home, Workboard SQLite database, generated disposable keys, random loopback ports and a restricted process environment. It starts only its own local services, closes them, and removes its temporary state. Its output contains synthetic IDs, digests and result counts, not credentials or raw logs. Retain the JSON result as evidence with the environment and exact script revision.

The default pins Messaging v0.7.0. For a separately isolated v0.8.0 prerelease run, use `--messaging-version 0.8.0` and its exact executable. The hosted Linux canary on this draft branch invokes `scripts/run_personal_vertical_release.py` in two independent default-Harness API jobs; it checks each pinned SHA256SUMS, archive and executable before the fixture runs. The hosted [December 27 API run](https://github.com/nullbog/soulsteads-test-plan/actions/runs/52165811932) passed both lanes on commit `089098a95bd550b5a92231f11a233950b5ee0670`, Ubuntu Linux x86_64, glibc 2.39, Python 3.12.3. Both lanes checked exact official archives, SHA256SUMS, binary hashes and reported versions; each observed Workboard Done, independent review, Harness verified, four provider stages, one journaled file write, one recovered completed turn, and unauthenticated HTTP 401. Idle restart preserved every durable field, with `activityAvailable` changed and live goal projection cleared. [Stable job](https://github.com/nullbog/soulsteads-test-plan/actions/runs/52165811932/job/161309123296), [prerelease job](https://github.com/nullbog/soulsteads-test-plan/actions/runs/52165811932/job/161309123024). These HTTP jobs do not themselves qualify browser closure. The independent browser evidence follows below. Manager's current catalog uses Messaging v0.7.0 and Harness v0.2.0, so neither this Harness v0.3.0 control nor the v0.8.0 canary is a Manager-catalog qualification. A distinct exact-version HTTP control below tests that older Harness binary explicitly.

### What actually happens

1. Provision a Workboard epic and distinct worker/reviewer keys. Configure a real Harness Workboard goal explicitly, with a viewer key, scoped writer MCP capability, the exact epic and artifact path, and a requirement to wait for review.
2. Issue and use a real Messaging private-workspace owner key, then admit one harmless task through authenticated HTTP. The POST returns 202. Close the sending HTTP socket before allowing the controlled local model response.
3. The actual Messaging service keeps its owned ACP/Harness turn running. Harness writes the synthetic report via its real tool, discovers the real Workboard MCP operation, and submits the file manifest. The local model is scripted; the products, transport, database, file and MCP operations are not mocked.
4. A separately authenticated Workboard reviewer verifies the actual file SHA-256, approves the exact submission, and transitions the issue to Done. The real Harness goal reaches verified state.
5. Reauthenticate through a fresh HTTP client. The saved conversation has one completed turn with the admitted ID. A no-cookie request is denied.
6. Restart only **idle Messaging**, reauthenticate, and read the same completed transcript. Durable turn fields are unchanged. Dynamic activity availability may change, and the live goal projection is cleared on restart. No additional model call or file write is observed.

## Manager catalog-version API control

The catalog currently pins Messaging v0.7.0, Harness v0.2.0 and Workboard v0.5.0. This separate lane checks these three official archives and executable hashes, using the **same** independent-review/durable-result acceptance assertions. It does not assert that the older Harness behaves identically until execution passes:

```bash
python3 scripts/run_personal_vertical_release.py --messaging-version 0.7.0 --harness-version 0.2.0
```

The exact Harness v0.2.0 archive SHA-256 matches the Manager first-use test pin. The official SHA256SUMS digest is `406aa3381a31f3c9ffc80308267a378100a8a89e4d7bbcba56eda376588e118d`, and its sole regular `soulsteads-harness` archive member has SHA-256 `1b6f9b9d006550527e1b72c2191c52512147366bc0c0defc2e10dcf3be57da98`. No catalog pin change or installer invocation. This test alone is **not** Manager receipt-path installation, managed configuration/start, ordinary onboarding, or UI qualification.

**Observed December 27, 2026:** [Manager catalog-version API job 161332523831](https://github.com/nullbog/soulsteads-test-plan/actions/runs/52173075994/job/161332523831), exact fixture source `1045000750ffeab5f895fba776fcb55cc5e40689`, Ubuntu Linux x86_64, glibc 2.39, Python 3.12.3. All three official archive, executable and version pins matched; the original acceptance assertions were unchanged. One admitted task (`8a3fc06c-8360-4b47-a04a-71e8f8086144`) completed with Harness session `a119a665-5839-4a5f-90c5-f9b4b21c72ea` and independent Workboard review submission `e6941543-ab9f-4b08-8272-9bf6fff59ae7`. Workboard was Done, Harness goal verified, artifact manifest matched SHA-256 `382e00a6e01e356121c67626008e53ca165cd315d69d6058fe0484517cb2f770`; four provider stages, one write, one result, unauthenticated 401. Idle restart preserved the durable transcript; only `activityAvailable` changed and volatile goal projection cleared. The previous default-Harness API controls and prerelease browser also passed on this [same source run](https://github.com/nullbog/soulsteads-test-plan/actions/runs/52173075994). This exact-version control does not prove Manager installed the binaries or configured/started them; the next test must use the three actual Manager receipt paths without repinning.

## Separate actual-browser canary

Run `python3 scripts/run_personal_vertical_release.py --messaging-version 0.8.0 --client browser` on Linux where preinstalled Chrome and ChromeDriver launch normally with the browser sandbox intact. Nothing is downloaded from a browser package registry. The test uses the same scoped synthetic native fixture and separate state, not ordinary first-time guided owner enrollment. A real browser signs in with the disposable workspace key and submits exactly one prompt through the visible composer. It observes the actual HTTP 202 admission and waits for the controlled provider request to enter its gate. It then genuinely closes the last browser tab before releasing the first scripted model response. A separate Workboard reviewer still verifies exact bytes and approves the submission. A fresh profile signs in, reads the visible transcript and verifies exactly one completed turn for the admitted ID, not a replay. Idle restart is separately checked by authenticated API readback as before.

The browser runner must fail or report blocked if Chrome/ChromeDriver is unavailable, normal sandboxed launch fails, submission/closure cannot be observed, visible transcript or result counts differ, or any existing release/receipt assertions fail. No API fallback qualifies browser closure. Physical phone/foldable, Manager receipt installation/onboarding, actual external chat or model provider, named multiuser and live ACP loss remain separate unqualified lanes.

**Observed browser result, December 27, 2026:** [Hosted run 52166674072, browser job 161311971624](https://github.com/nullbog/soulsteads-test-plan/actions/runs/52166674072/job/161311971624), exact fixture source commit `245bb5185edf71d2a57ad902dca8ac5925f57d82`, Ubuntu Linux x86_64 (glibc 2.39, Python 3.12.3), preinstalled Chrome and ChromeDriver both 158.0.8127.88. The browser launched normally; the test asserted that explicit sandbox-disabling flags were absent. The actual headless tab submitted one prompt, observed HTTP 202, then closed while the provider was gated. A distinct real Workboard reviewer approved the manifest and marked the issue Done; the Harness goal was verified. A new browser profile signed in and rendered the original prompt and reply once each. The same admitted turn (`32244c3e-c3a3-46cb-b1ee-44478c3a29e0`) was recovered with review submission `06b56e43-eada-496d-9f23-7130e592fcb0`. Four provider calls, one write, one result; artifact SHA-256 `382e00a6e01e356121c67626008e53ca165cd315d69d6058fe0484517cb2f770`. The unauthenticated read returned 401. Idle restart retained durable fields and cleared dynamic goal projection. Both [stable API](https://github.com/nullbog/soulsteads-test-plan/actions/runs/52166674072/job/161311897649) and [prerelease API](https://github.com/nullbog/soulsteads-test-plan/actions/runs/52166674072/job/161311897390) controls passed on the same source revision.

Earlier browser attempts failed before admission or provider requests; the diagnostic run reported a WebDriver navigation error at numeric loopback. The fixture's hostname-blocking rule was corrected to exempt only `127.0.0.1` as well as localhost, with no sandbox weakening. These are fixture-driver failures, not observed user-facing product defects.

## Pass criteria

- All three official executable hashes and versions match.
- The first local provider response occurs after the sending HTTP connection closes, without a second turn submission.
- Actual file contents and Workboard artifact manifest agree; the independent reviewer approves the exact submission and Harness verifies the goal.
- A fresh authenticated client receives exactly one completed turn for the same admitted task; unauthenticated access is denied.
- Four controlled model steps, one journaled file-write attempt, and no replay during idle Messaging restart; every durable transcript field is unchanged.
- The result JSON explicitly reports the dynamic goal projection clearing and the unqualified lanes.

## Fail criteria

- A mismatched executable, service failure, timeout, lost or duplicated turn, extra provider request, incorrect artifact manifest, missing review or goal verification, unauthorized read, altered durable transcript, or unexpected replay fails this fixture.
- A driver unavailable in the environment is a blocked lane, not a passed browser test. A successful controlled HTTP run cannot qualify external delivery or live-process recovery.

## Observed qualification and boundaries

On December 26, 2026 the exact releases passed the controlled Linux run. Artifact SHA-256: `382e00a6e01e356121c67626008e53ca165cd315d69d6058fe0484517cb2f770`. The provider completed write, MCP discovery, MCP submission and final-response stages. The no-cookie request returned 401; the single saved turn survived idle restart and goal projection cleared. An earlier run reached verified review but exposed an overly strict fixture assertion comparing a volatile activity field; the corrected assertion compares every durable field and explicitly identifies the volatile field.

**Not yet qualified:** physical mobile device/foldable, two named human users/workspace separation, recipient delivery to a real messaging app, PostgreSQL, Manager provisioning/status, automatic task-to-goal dispatch, and recovery across loss of a *running* Messaging/Harness ACP session. The December 26 local browser attempt was blocked by an unavailable Chromium executable and HTTP 403 downloading the headless shell; the separate December 27 hosted headless Chrome result above is an actual browser run, not a physical phone test. One controlled result is not a general exactly-once delivery guarantee.

The published [Messaging workspace guide](https://github.com/soulsteads/soulsteads-agent-messaging/blob/v0.7.0/docs/PRIVATE-WORKSPACE.md) describes the optional live goal projection. The published [Harness goal guide](https://github.com/soulsteads/soulsteads-agent-harness/blob/v0.3.0/docs/WORKBOARD-GOALS.md) explains the explicit goal setup; [its protocol guide](https://github.com/soulsteads/soulsteads-agent-harness/blob/v0.3.0/docs/PROTOCOLS.md) distinguishes loss of the ACP connection from loss of a browser client and describes explicit recovery. The [Workboard demo](https://github.com/soulsteads/soulsteads-agent-workboard/blob/v0.5.0/docs/demo.md) covers independent review and evidence.

## Next implementation slice (proposal, not shipped)

- Add an explicitly authorized durable job correlation record: admitted task, principal/workspace, Harness run/goal/session, Workboard issue and exact artifact/submission revision. Do not automatically provision identities, grant credentials, or retry an uncertain dispatch.
- Add a scoped completion outbox with recipient grant checked separately at dispatch and reconciliation. Record attempted, confirmed and unknown delivery outcomes. Unknown outcomes require explicit reconciliation; do not replay them silently. Prove restart behavior on the same correlation record and one controlled recipient acknowledgment.
- Optionally expose the authorized current stage, provenance and observation timestamp through Manager as read-only operational status. The journey must work without Manager as an execution dependency.
- Subsequently qualify physical browser/device disconnect, live ACP/service interruption, two humans/two workspaces with grant revocation/reinvitation, and optional PostgreSQL using separate real fixtures. Until those lanes pass, preserve the distinction between this standalone SQLite release proof and future managed multiuser operation.
