---
type: "Test Journey"
title: "Container installation, service health and recovery"
description: "Test each product on both engines, the complete suite, browser entry points, safe upgrades and live model access."
tags: ["soulsteads", "test-plan", "journeys", "container-installation"]
timestamp: "2026-12-29T04:00:00Z"
x-soulsteads-path: "journeys/31-container-installation.md"
---

# Container installation, service health and recovery

Use native Linux and a local engine with new randomly named projects, isolated volumes and unused ports.
Each case uses the exact checkout under review. Record native architecture, engine and Compose versions,
the image ID, the selected stage and the product revisions in the image. Distinguish native builds from
images loaded from another engine. Qualify released images separately when available. Each context,
model or product named in **Variants** requires a separate evidence record.

For the standalone cases, substitute the engine in the case ID. Run commands from each product repository.
Use `"$engine" build -t "$image" .` and its installed-image smoke command below. Inspect the real service
operation in addition to the container's exit status. For the full suite use the main checkout's
`docs/CONTAINER.md`. Use unique tags. Do not attach a real host home, privileged engine socket or
production bot. Keep credentials, invitation codes, private prompts and database copies out of evidence.

| Variant | Checkout | Runtime proof |
| --- | --- | --- |
| acp | soulsteads-acp | Verify an authenticated loopback ACP connection, initialize the protocol and receive a turn on a disposable workspace |
| computer | soulsteads-agent-computer | Verify installed CLI and state checks. Qualify an isolated guest on an approved host engine separately, with an authenticated viewer where required |
| forge | soulsteads-agent-forge | Initialize a separate home and dedicated PostgreSQL database. Run the deterministic no-model workflow and inspect its final result |
| gateway | soulsteads-agent-gateway | Use `bash scripts/container-smoke.sh "$engine" "$image"` with the documented authorized read fixture. Record allowed and denied outcomes and revocation |
| harness | soulsteads-agent-harness | Load a private profile and get an actual provider reply. Ensure grants and session state stay in their selected workspace |
| home | soulsteads-agent-home | Create and verify an agent, then check its history after a replacement |
| manager | soulsteads-agent-manager | Issue a private first-owner code, enroll, inspect the local machine and sign out. Verify the enrolled account after restart |
| messaging | soulsteads-agent-messaging | Check the minimal image offline, then exercise each browser image in the separate Messaging case |
| skillstore | soulsteads-agent-skillstore | Use separate contributor and reviewer identities. Publish a reviewed harmless version and reopen the catalog |
| workboard | soulsteads-agent-workboard | Create an issue in a disposable project, change its state and read it back after restart |
| chat-connector | soulsteads-chat-connector | Exercise the packaged provider and approval fixtures locally, with no external account or real chat delivery |
| router | soulsteads-model-router | Verify inference and operator credentials are distinct, route one approved request and observe the exact alias in the dashboard |

The common offline command where supplied is `sh scripts/smoke-container.sh "$engine" "$image"`.
For Forge also run `scripts/smoke-container-service.sh` with its documented database prerequisites.
Follow each checkout's exact service and smoke prerequisites. A missing guest engine, an absent published
image and an unapproved external request must be reported separately from a local image result.

## IMAGE-DOCKER-01: Build, operate and replace each standalone image on Docker

**User job:** Run one product independently on Docker with its documented user, required dependencies and durable state.

**Products:** ACP, Agent Computer, Agent Forge, Agent Gateway, Harness, Agent Home, Agent Manager, Agent Messaging, Agent Skillstore, Agent Workboard, Chat Connector, Model Router

**Role:** Local operator and independent reviewer with a private test engine and disposable state.

**Human gate:** false

**Automation class:** cli

**Severity:** P0

**Variants:** acp, computer, forge, gateway, harness, home, manager, messaging, skillstore, workboard, chat-connector, router

### Preconditions / fixtures

- Select the row above. Prepare the documented service dependencies and authorization before starting. Record the exact working tree, architecture and Docker version.
- Use an isolated local Docker project and confirm the selected context points to the intended Linux host.

### Steps

1. Build from the selected checkout with `engine=docker` and a unique local image tag. Record the image ID, configured user, runtime entry point and build inputs.
2. Run the selected installed-image smoke with disposable state. Record exit, effective UID, home ownership, writable paths and the documented network mode.
3. Start the documented service or CLI and perform the positive operation for the selected row. Check the corresponding authenticated read or authoritative local record.
4. Repeat with a missing prerequisite on a separate copy, such as an absent required config or unavailable service. Restore the original prerequisite and retry.
5. Stop the service, create a replacement from the same image and reattach only its dedicated state. Recheck the operation and compare the original records.
6. Remove just the disposable project and inspect leftover container, network and volume names.

### Expected results

1. The pinned build completes on Docker. The runtime has the documented non-root identity and entry point. Operator credentials and local runtime data are absent from the context.
2. The installed binary runs with its expected effective permissions. No broad host privileges or unrelated host directory are required.
3. The row’s concrete product outcome is visible and agrees with the persistent store or protocol response. A help command alone cannot satisfy the operation.
4. The failure is visible and actionable without exposing credentials or silently replacing state. The original fixture remains usable.
5. The original process stops within its grace period. Declared durable data and permissions survive. Stateless fixtures start cleanly without replaying an earlier action.
6. No fixture process or unexpected engine resource remains. Other projects have not been touched.

### Negative / recovery cases

- Use a non-writable data mount or unsuitable UID only on a throwaway copy. Confirm the documented failure or safe recovery. Never make the data world-writable to pass.

### Pass criteria

- The native build, installed smoke, actual operation, negative path and replacement succeed for this exact engine and product.

### Fail criteria

- A build is broken, an effective UID cannot perform required writes, an advertised operation fails, identities change on restart or the test damages unrelated state.

### Blocked criteria

- The selected local engine, product dependency or authorization is missing. An image imported from another engine cannot establish a native build.

### Evidence

- Source and image digests, engine configuration, sanitized build and smoke results, runtime record ID and pre/post replacement proof.

### Cleanup

- Remove only the uniquely named resources created by this case. Retain the redacted failure summary and record any incomplete teardown.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## IMAGE-PODMAN-01: Build, operate and replace each standalone image on rootless Podman

**User job:** Run one product independently on rootless Podman with its documented user, required dependencies and durable state.

**Products:** ACP, Agent Computer, Agent Forge, Agent Gateway, Harness, Agent Home, Agent Manager, Agent Messaging, Agent Skillstore, Agent Workboard, Chat Connector, Model Router

**Role:** Local operator and independent reviewer with a private test engine and disposable state.

**Human gate:** false

**Automation class:** cli

**Severity:** P0

**Variants:** acp, computer, forge, gateway, harness, home, manager, messaging, skillstore, workboard, chat-connector, router

### Preconditions / fixtures

- Select the row above. Prepare the documented service dependencies and authorization before starting. Record the exact working tree, architecture and rootless Podman version.
- Use the current unprivileged user’s Podman storage. Confirm rootless mode, mapped volume ownership and any required Netavark support.

### Steps

1. Build from the selected checkout with `engine=podman` and a unique local image tag. Record the image ID, configured user, runtime entry point and build inputs.
2. Run the selected installed-image smoke with disposable state. Record exit, effective UID, home ownership, writable paths and the documented network mode.
3. Start the documented service or CLI and perform the positive operation for the selected row. Check the corresponding authenticated read or authoritative local record.
4. Repeat with a missing prerequisite on a separate copy, such as an absent required config or unavailable service. Restore the original prerequisite and retry.
5. Stop the service, create a replacement from the same image and reattach only its dedicated state. Recheck the operation and compare the original records.
6. Remove just the disposable project and inspect leftover container, network and volume names.

### Expected results

1. The pinned build completes on rootless Podman. The runtime has the documented non-root identity and entry point. Operator credentials and local runtime data are absent from the context.
2. The installed binary runs with its expected effective permissions. No broad host privileges or unrelated host directory are required.
3. The row’s concrete product outcome is visible and agrees with the persistent store or protocol response. A help command alone cannot satisfy the operation.
4. The failure is visible and actionable without exposing credentials or silently replacing state. The original fixture remains usable.
5. The original process stops within its grace period. Declared durable data and permissions survive. Stateless fixtures start cleanly without replaying an earlier action.
6. No fixture process or unexpected engine resource remains. Other projects have not been touched.

### Negative / recovery cases

- Use a non-writable data mount or unsuitable UID only on a throwaway copy. Confirm the documented failure or safe recovery. Never make the data world-writable to pass.

### Pass criteria

- The native build, installed smoke, actual operation, negative path and replacement succeed for this exact engine and product.

### Fail criteria

- A build is broken, an effective UID cannot perform required writes, an advertised operation fails, identities change on restart or the test damages unrelated state.

### Blocked criteria

- The selected local engine, product dependency or authorization is missing. An image imported from another engine cannot establish a native build.

### Evidence

- Source and image digests, engine configuration, sanitized build and smoke results, runtime record ID and pre/post replacement proof.

### Cleanup

- Remove only the uniquely named resources created by this case. Retain the redacted failure summary and record any incomplete teardown.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## IMAGE-MSG-01: Qualify each packaged Messaging client and preserve a usable Workspace

**User job:** Choose an image with the desired backend, recover an interrupted enrollment and keep conversations on replacement.

**Products:** Agent Messaging, Harness, Chat Connector

**Role:** Local fixture owner and independent reviewer using a disposable engine and an isolated browser.

**Human gate:** false

**Automation class:** browser

**Severity:** P0

**Variants:** docker-runtime, docker-harnesses, docker-harnesses-current, docker-harnesses-with-soulsteads, podman-runtime, podman-harnesses, podman-harnesses-current, podman-harnesses-with-soulsteads

### Preconditions / fixtures

- Use the engine prefix and build target suffix exactly. Run from the Messaging checkout on native Linux. Reserve a unique project, volume and loopback port. Record expected client versions and native notices.
- Use real Chromium, the documented Playwright module and a local synthetic model provider. Run enrollment only through a private terminal with logging disabled.

### Steps

1. Build with `"$engine" build --target "$target" -t "$image" .`. Inspect the installed client list as the image user.
2. Run `sh scripts/smoke-container.sh "$engine" "$image"`. For each bundled image also run `sh scripts/smoke-harness-container.sh "$engine" "$image"`.
3. For bundled clients run `tests/fixtures/browser-container-workspace.mjs` with Node, engine and image, first with `--quickstart`, then with `--recovery`. On minimal runtime verify the setup-only preflight and no missing client is advertised as installed.
4. On current run `node tests/fixtures/browser-container-native-harness.mjs "$engine" "$image" --current`, then `--setup`. On the stable native image omit the option. On the original bundle run `browser-container-workspace.mjs` without an option. On runtime record the refusal of an uninstalled client.
5. Recreate the container, check the saved settings and original transcript or minimal configuration, and inspect request counts.

### Expected results

1. Runtime contains Messaging alone. The bundled image adds Pi, OpenCode and Codex. The current and stable variants additionally contain their selected native Harness revision and distribution notices.
2. CLI configuration checks, saved-directory recovery and headless refusals work offline. Bundled clients initialize as the documented UIDs and Pi settles the fixture tool turn.
3. Enrollment survives interruption, reissuing an unused code invalidates it and the owner can sign in. Repeated quickstart never resets an existing project. Runtime preflight makes no unsupported client claim.
4. The packaged backend completes an actual fixture request. Current exposes reviewed modes and configured effort. Stable reports unsupported mode safely. A minimal image gives a clear unavailable-client result.
5. A new container reuses the original volume, credentials, conversation and profile. No previous prompt is replayed on startup.

### Negative / recovery cases

- Check non-interactive enrollment refusal, an occupied port and a headless empty Workspace. None may report a usable listener or rotate an existing credential.

### Pass criteria

- The selected target supplies exactly its promised runtime and provides a reliable install, restart and recovery path.

### Fail criteria

- A client is missing, an offline check initiates remote traffic, a code is copied to logs, or replacement loses state or dispatches another prompt.

### Blocked criteria

- An architecture-specific client archive, compatible browser, native engine or required build input is unavailable.

### Evidence

- Exact build stage and versions, owner and client checks, sanitized browser observations, request count and original/replacement IDs.

### Cleanup

- Stop only the unique project and remove its disposable volume. Confirm no helper or test process still holds the port.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## SUITE-RUN-01: Start all products and inspect real runtime boundaries

**User job:** Bring the suite up in one non-root container and see which products are ready before a model is connected.

**Products:** ACP, Agent Computer, Agent Forge, Agent Gateway, Harness, Agent Home, Agent Manager, Agent Messaging, Agent Skillstore, Agent Workboard, Chat Connector, Model Router

**Role:** Local fixture owner and independent reviewer using a disposable engine and an isolated browser.

**Human gate:** false

**Automation class:** cli

**Severity:** P0

**Variants:** docker, podman

### Preconditions / fixtures

- Build the main image from the reviewed revision. Keep the local source lock, product builds and image digest. Use the default service set, fresh private state and no model credentials.
- Install Python 3.11 or newer with PyYAML. Use an isolated test network for the smoke and leave the host service ports untouched.

### Steps

1. Run `python3 -B -m unittest discover -s containers`, inspect the Compose configuration and start `python3 -B containers/smoke.py "$engine" "$image"`.
2. Inspect `soulsteads-suite versions`, `soulsteads-suite status`, UID, mounts, capabilities and private state in the running image.
3. Inspect startup of Router, Workboard, Skillstore, Forge, Gateway, Messaging, ACP and Manager. Check PostgreSQL’s effective listener and socket.
4. Check anonymous Workspace, Manager and inference requests. Attempt nonterminal credential access and compare the service logs with the disposable secret values privately.
5. Create a Home agent and run `soulsteads --agents-dir /data/agents verify reader`. Check the Computer, Harness and ACP CLIs and packaged Chat Connector fixtures.
6. Compare listener health with the missing model state. Stop with the documented grace period.

### Expected results

1. The launcher validation succeeds and the smoke uses only disposable engine resources. Duplicate or invalid service selections are refused.
2. Twelve source revisions match the lock. The runtime is UID 10001, private data is writable, the root is read-only and no privileged runtime socket or device is attached.
3. All expected listeners answer on loopback. Forge uses its private PostgreSQL cluster through the local Unix socket. No database TCP port is listening.
4. Protected requests return 401. Nonterminal key display exits nonzero with empty stdout. No bootstrap or service credential appears in service logs.
5. Home verifies the selected agent. The tools are installed and do not start a guest, standalone fixture or external chat connection by default.
6. The suite reports service availability separately from model readiness. All supervised processes close and the volume remains available for reuse.

### Negative / recovery cases

- Run a second writer on the same volume. It must fail with no changes to existing keys. Restore the original service selection after checking the rejection.

### Pass criteria

- Service listeners, installed tools, isolated database, identity protections and expected startup status agree with the chosen deployment.

### Fail criteria

- A service is absent or public, a credential appears in logs or nonterminal output, or a healthy listener is presented as proof of inference.

### Blocked criteria

- An image, platform dependency or isolated volume is unavailable. Missing host guest support is separately recorded in the Computer case.

### Evidence

- Source lock comparison, image properties, listener and authentication statuses, UID and mode summary, verified Home record and exit status.

### Cleanup

- Confirm all smoke resources were removed. Keep the original installation outside the test unchanged.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## SUITE-RUN-02: Open product applications and opt out selectively

**User job:** Reach each product from Manager and hide optional browser interfaces independently.

**Products:** ACP, Agent Computer, Agent Forge, Agent Gateway, Harness, Agent Home, Agent Manager, Agent Messaging, Agent Skillstore, Agent Workboard, Chat Connector, Model Router

**Role:** Local fixture owner and independent reviewer using a disposable engine and an isolated browser.

**Human gate:** false

**Automation class:** browser

**Severity:** P0

**Variants:** docker, podman

### Preconditions / fixtures

- Use a clean local Linux host-network project with ten reserved ports, authenticated product fixtures and sandboxed Chromium. Start with UI variables unset.
- Create a first Messaging enrollment code privately with the service stopped. Provision a separate Manager owner after startup. Keep one harmless durable record per supported product.

### Steps

1. Visit Manager, create its account and open **Applications**. Open every generated link and capture each destination and page title.
2. Authenticate in each product, perform the harmless operation in the standalone table and sign out. Refresh each protected resource.
3. Recreate with `SOULSTEADS_WEB_UI=false`. Check Manager, the six original UI URLs and a supported protected API for each active service.
4. Recreate with the global setting still false and only `SOULSTEADS_MESSAGING_WEB_UI=true`. Reopen Manager and Messaging.
5. Remove both overrides and recreate. Repeat with a harmless custom Manager inventory entry on a separate copy.

### Expected results

1. Six visible applications open as separate product pages. Router opens the dashboard, Gateway opens `/console` and Messaging opens the authenticated Workspace. No link includes a credential.
2. Each app applies its native authentication rules and presents the expected product record. Signing out removes access through that session.
3. Manager remains available with no generated optional app links. Router dashboard and connector-free Messaging listeners are absent. Other web routes are unavailable while protected APIs retain access checks.
4. Only the Messaging app link returns. The previously enrolled owner can read the retained conversation. Disabled UI routes remain unavailable.
5. Default interfaces and previous records return. Operator-edited inventory is preserved and the operator is told to maintain its links.

### Negative / recovery cases

- Use an invalid boolean on a test-only start. Startup must fail clearly without rotating credentials. Restore the original mode and verify the saved login.

### Pass criteria

- Every generated link reaches the intended current interface. The Manager exception, granular overrides, protected APIs and custom inventory all survive recreation.

### Fail criteria

- A disabled UI still answers, a generated app points to an inactive listener, a sign-in boundary disappears or a user customization is overwritten.

### Blocked criteria

- Browser or credential fixtures, a required service or the intended native Linux host-network environment is missing.

### Evidence

- Sanitized navigation screenshots, URL paths and status table for each mode, per-product record digests and retained login evidence.

### Cleanup

- Sign out of each application, restore default overrides, stop the project and remove only its test state.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## SUITE-RUN-03: Recover a partial startup, failed child and port conflict

**User job:** Spot a broken installation and restore service without losing an existing account or data.

**Products:** ACP, Agent Computer, Agent Forge, Agent Gateway, Harness, Agent Home, Agent Manager, Agent Messaging, Agent Skillstore, Agent Workboard, Chat Connector, Model Router

**Role:** Local operator and independent reviewer with permission to stop a disposable suite.

**Human gate:** false

**Automation class:** cli

**Severity:** P0

**Variants:** docker, podman

### Preconditions / fixtures

- Use only a throwaway project and isolated network. Keep a known-good separate backup with recorded account and Workboard markers. Obtain the supervised child PID from the disposable container.
- Reserve a local test port with a disposable helper. Create a second fresh volume with an incomplete product directory and unique marker.

### Steps

1. Start `SOULSTEADS_SERVICES=workboard,manager` on a fresh volume. Check `status`, account creation and a persisted Workboard record.
2. Stop the instance. Attempt startup on a conflicting port or with a changed saved port. Compare the marker and saved port file.
3. Use the separate incomplete volume and attempt to start the matching product. Compare its marker before and after.
4. Restore valid ports and the original good volume. Terminate only the supervised Workboard process in the disposable container. Observe the parent and other service.
5. Start the full default service set on the good volume. Verify the existing account and Workboard item.

### Expected results

1. Only the requested services run. The selected ports match the input and no unused database is initialized.
2. Startup fails with a specific port diagnostic. The original service, account and settings are not replaced.
3. Unrecognized or incomplete state is refused. No new key, blank profile or replacement database is created over the fixture.
4. The supervisor reports the unexpected exit, stops the remaining product and exits nonzero. No stale healthy state remains.
5. The existing records survive and newly selected services initialize once. Repeating startup with the same selection is safe.

### Negative / recovery cases

- Use `SOULSTEADS_SERVICES=messaging` without Router and an invalid duplicate selection. Both fail before writing new service state. Restore the documented dependencies.

### Pass criteria

- Each injected failure is visible, no marker is replaced, and the healthy project returns with its saved work.

### Fail criteria

- A partial installation is overwritten, a stopped child is reported healthy, an unselected product starts or a failure destroys an existing record.

### Blocked criteria

- A safe disposable state copy or independent mechanism to induce the selected failure is unavailable.

### Evidence

- Service selection, before/after marker and identifier digests, sanitized exit diagnostic, service and supervisor states, recovery observations.

### Cleanup

- Release the helper port and remove isolated partial test volumes after preserving sanitized results.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## SUITE-RUN-04: Restore a stopped full backup on a separate volume

**User job:** Recover credentials, application data, native histories and database contents from one private backup.

**Products:** ACP, Agent Computer, Agent Forge, Agent Gateway, Harness, Agent Home, Agent Manager, Agent Messaging, Agent Skillstore, Agent Workboard, Chat Connector, Model Router

**Role:** Local operator and independent reviewer with permission to stop a disposable suite.

**Human gate:** false

**Automation class:** journey

**Severity:** P0

**Variants:** docker, podman

### Preconditions / fixtures

- Use a fully enrolled disposable suite, independent owner credentials, a completed native conversation, a Workboard project and a known Forge database fixture. Keep external connectors disabled.
- Prepare a fresh unused volume, an owner-only backup location and the original image digest, port settings and PostgreSQL major version.

### Steps

1. Record fixture digests and close writes. Stop the suite with the documented 45-second grace period and check container exit.
2. Archive the whole volume using the stopped read-only source and the documented `tar` command in the main repository. Inspect archive integrity and mode privately.
3. Create a new, empty volume. Restore the archive as the image UID with `--no-same-owner`, keeping the original installation offline.
4. Start the replacement installation with matching ports and engine settings. Sign in with the existing Manager and Messaging accounts.
5. Read the Workboard fixture, Forge database marker and native session history. Exercise one new authorized model turn and compare logs privately.
6. Stop the replacement and rehearse selecting the previous compatible image with a matching backup.

### Expected results

1. The service exits successfully. No writer or database server holds the volume.
2. The archive includes hidden markers, router setup, product state, native histories and the closed PostgreSQL cluster. No other user can read it.
3. All data is restored under the correct ownership. The original volume remains unchanged and unused.
4. Startup does not issue new owners or credentials. Existing sign-ins work, Manager applications open and the original conversation is readable.
5. Retained records agree with the original digests. Exactly one new turn completes. No original prompt is replayed and no credential appears in engine logs.
6. The rollback target has the reviewed data and image pair. Exactly one installation can resume writes.

### Negative / recovery cases

- Attempt the restore preflight with the target name already occupied. The existing project must be preserved and the operator directed to a fresh destination.

### Pass criteria

- The stopped backup is sufficient to recover application records and native conversations with existing credentials and no concurrent writers.

### Fail criteria

- A database or session is missing, the replacement rotates identity, the archive is exposed, or restoration overwrites active state.

### Blocked criteria

- Backup access, a compatible runtime or database, authorized local model or account verification is unavailable.

### Evidence

- Archive checksum and permissions, source and restore image IDs, verification results for each fixture and separate stop/start times.

### Cleanup

- Stop the restored project. Remove only the disposable archive and explicitly identified test volumes. Confirm there is no running duplicate.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## SUITE-RUN-05: Route real local inference through Messaging and ACP

**User job:** Connect a local model to the suite once and verify both browser and editor tools against actual workspace data.

**Products:** Soulsteads, Model Router, Agent Messaging, Harness, ACP

**Role:** Local operator and independent reviewer with permission to stop a disposable suite.

**Human gate:** false

**Automation class:** journey

**Severity:** P0

**Variants:** qwen4, qwen38, halogen-qwen3-8-flash-next

### Preconditions / fixtures

- Use the exact approved local model with Chat Completions, streaming, tool support and a tested context limit. Record the exact model and server build. The Halogen variant maps to `halogen-qwen3.8-flash-next`.
- Use independent fresh projects for initial model variables and browser setup. Only one may use a given port set. Reserve separate marker files for Messaging and ACP.

### Steps

1. Before first enrollment on project A, export `SOULSTEADS_MODEL_URL`, `SOULSTEADS_MODEL` and `SOULSTEADS_CONTEXT`. Start the suite. Check saved alias and route status privately.
2. On project B leave the model unset. Enroll in Router using the dashboard and choose **Check live models**. Review alias, enable tools and streaming, save and restart.
3. On each installation create a unique random line in `/data/workspace/proof.txt` without including it in the prompt. In Messaging ask the local agent to read and repeat that file.
4. Run `soulsteads-acp connect --config /data/acp/client.json` in the container. Send `initialize`, `session/new` for `/data/workspace` and `session/prompt` for a different independent file.
5. Recreate with the same state. Sign in again, compare the transcript and check that inference did not repeat.

### Expected results

1. Router verifies the selected server and advertises `local-chat` with the chosen model and capabilities. The client key is separate from browser enrollment.
2. The fresh local route suggests `local-chat`. An explicit alias edit survives until changed by the operator. Both projects can serve the reviewed `local-chat` alias after activation.
3. A completed native turn contains the exact unique marker from that installation. The browser, saved transcript and tool observation agree.
4. The authenticated WebSocket bridges to Harness and emits tool activity, an assistant chunk with the second marker and `end_turn`. The separate browser conversation contains no ACP turn.
5. The existing owner and completed marker turn persist. No original prompt is dispatched on restart or login.

### Negative / recovery cases

- Try a disposable fresh setup with only one model variable. Startup must fail clearly before creating a route. Restore the pair. A missing alias cannot be reported as a successful model connection.

### Pass criteria

- Both setup routes and both clients prove an independent real file read through the selected local model. Replacement retains native state.

### Fail criteria

- The model never receives the request, the marker is absent, credentials cross product boundaries, or one client receives another client’s session.

### Blocked criteria

- The named model or required capabilities, browser or ACP client is unavailable. Do not substitute a recorded fixture response.

### Evidence

- Masked model and route status, client and image digests, distinct file marker digests, terminal chat state, ACP event sequence and retained transcript.

### Cleanup

- Close both isolated projects, remove their files and disposable volumes and leave the external model server running.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## SUITE-RUN-06: Publish a local skill with independent author and reviewer identities

**User job:** Submit a harmless skill from a new suite and review it without sharing actor credentials or changing the review policy.

**Products:** Soulsteads, Agent Skillstore

**Role:** Registry operator, submitting agent and separate human reviewer.

**Human gate:** true (the reviewer inspects and approves only the named disposable candidate)

**Automation class:** browser

**Severity:** P0

**Variants:** docker, podman

### Preconditions / fixtures

- Reserve a fresh private suite volume and a separate upgrade fixture from a prior installation with only the reviewer token. Record the earlier reviewer credential digest without exposing its value.
- Prepare a known-valid harmless skill archive, its digest and two unused versions. Use isolated browser sessions for submitter and reviewer. Do not run the submitted skill.

### Steps

1. Start the combined image on the fresh volume. In private terminals obtain `soulsteads-suite key skillstore-author` and `soulsteads-suite key skillstore`. Verify token file permissions and record only distinctness.
2. Connect with the author, submit the first candidate under **Submit release candidate**, inspect the pending release and try to approve that submission with the same identity.
3. In the separate reviewer session inspect the exact skill, version and digest. Approve it in **Catalog release review**. Compare the global catalog and native release inspection.
4. Recreate the container with the same volume. Recheck the review decision, original credential identities and both actor labels.
5. Start the updated image on the isolated older volume. Check the old reviewer digest and request the author token before explicitly adding the approved author using the documented operator command.
6. Retrieve the new token, submit the second version and approve it using the original reviewer. Stop and restore the upgraded volume into a clean project and inspect the release again.

### Expected results

1. The agent and human credentials differ and each file is private to the suite user. Neither credential is printed by an invocation without a terminal.
2. The pending version is attributed to `local-author`. Self-review is unavailable or refused and the submitted version has no approval.
3. The exact version reaches the catalog once. Inspection identifies `local-author` as agent submitter and `local-reviewer` as human reviewer.
4. The same version and identities remain. Restart issues no replacement credential.
5. The previous reviewer digest is unchanged. The launcher explains that the author token is absent. Only the operator's explicit action creates the new identity.
6. The upgraded registry accepts independent submission and approval. Restored inspection shows the exact reviewed version and the original reviewer.

### Negative / recovery cases

- Present an unrelated fixture token or a stale candidate revision. Approval must leave the catalog unchanged. Sign in as the correct reviewer and open the current candidate before retrying.

### Pass criteria

- Author and reviewer are independently usable and the role boundary holds across initial setup, restart, upgrade and restore.

### Fail criteria

- Credentials are shared, a submitter approves its own change, a previous reviewer is silently replaced or an existing registry gains an unrequested token.

### Blocked criteria

- No eligible upgrade baseline, harmless package, private engine or independent approved reviewer is available. Record which part of the journey remains unverified.

### Evidence

- Masked actor and role labels, version and archive digest, private file modes, unchanged credential comparison, decision result and restored catalog record. Never attach raw tokens.

### Cleanup

- Sign out, remove the two disposable installations and isolated restore copy, and verify no unrelated registry or actor changed.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## SUITE-RUN-07: Complete combined-container browser tasks

**User job:** Complete real first tasks in the combined installation and recover their state after container replacement.

**Products:** Soulsteads, Agent Workboard, Agent Forge, Agent Gateway

**Role:** Local owner and operator using separate scoped synthetic credentials.

**Human gate:** false

**Automation class:** browser

**Severity:** P1

**Variants:** docker, podman

### Preconditions / fixtures

- Start a fresh isolated combined installation on a supported native Linux host-network lane, with a private persistent volume, unused ports and a clean browser. Record exact image digest, engine version and documented startup configuration. No external provider or upstream is needed.
- Prepare a harmless Workboard project and issue description, Forge's documented built-in no-model echo workflow, and a Gateway synthetic workload identity with no upstream request. Obtain credentials only through supported private operator paths and keep them out of evidence. Run the independent Skillstore author/reviewer and upgrade journey in SUITE-RUN-06 separately.

### Steps

1. Open Workboard from Manager, authenticate as its fixture owner and create the project and one issue. Record their identifiers in the native view.
2. Open Forge, authenticate and run the built-in echo workflow once. Inspect the completed run and its actual output in the native view.
3. Open Gateway, complete owner enrollment and create a narrowly scoped synthetic key. Inspect its metadata without copying or using the key against an upstream.
4. Try the relevant private views without authentication in a separate clean browser and attempt an ordinary out-of-scope operation with the synthetic identity where supported.
5. Gracefully replace the container using the same volume and configuration. Sign in again and inspect the Workboard records, Forge run history and Gateway key metadata.
6. Compare the native views with the owning product's supported durable source and record the actual output or state, separating transient workflow execution from persisted records.

### Expected results

1. The project and exactly one issue exist under their recorded identifiers in the combined installation.
2. The actual completed workflow output appears in Forge; a process status or imported workflow alone is not a completed run.
3. Gateway enrolls the intended owner and shows the intended scoped key metadata; no real upstream request or credential disclosure occurs.
4. Anonymous access to private records and the supported out-of-scope operation are denied without changing fixtures.
5. The same durable records and scoped identity survive replacement without silent credential rotation or duplicate creation; any transient execution state follows the documented contract.
6. Each observed native result agrees with its owning source, with build and persistence limitations recorded independently.

### Negative / recovery cases

- Cancel a supported creation before submission and verify no record appears. Correct one ordinary invalid field and retry once; do not broaden credential scope to pass.
- If the build does not offer a required native action or durable source, record the affected step as blocked, or fail an advertised missing capability.

### Pass criteria

- The three bounded browser tasks produce their actual results, preserve documented durable state on replacement and enforce the tested access boundaries.

### Fail criteria

- A task only displays health or a definition, an unauthorized operation succeeds, secrets are exposed, or replacement loses documented durable state.

### Blocked criteria

- The required engine, native browser action, private volume, credential, supported fixture or product dependency is unavailable.

### Evidence

- Image digest, engine and build identity, redacted native screenshots, fixture IDs, workflow output, scoped key metadata and before/after source observations. Never retain keys, passwords or real user data.

### Cleanup

- Revoke the synthetic key where supported, sign out, stop the test project and remove only its disposable volume and browser profile.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## SUITE-RUN-08: Run and recover an isolated background task through the bundled Router

**User job:** Start a reviewed task through the running suite, close the launcher, and recover the original task and verified files without exposing the Router credential.

**Products:** Soulsteads, Harness, Model Router, Agent Messaging, ACP

**Role:** Disposable suite operator and independent file/evidence reviewer.

**Human gate:** true (review the real local route, isolated test data, exact file operations and recovery target).

**Automation class:** journey

**Severity:** P0

**Variants:** docker, podman

### Preconditions / fixtures

- Build the exact combined image for the selected engine. Use a disposable named volume, an authorized real local `local-chat` route with tool calls, streaming and usage reporting, and a scoped saved Router client key. Record the image digest, bundled Harness and Router revisions, model/runtime identity and applicable limits.
- Use independent request and file-effect counters, a held loopback protocol control, and a stopped backup target. Keep ACP and default Messaging as separate controls. Use only synthetic markers. Follow the [suite background instructions](https://github.com/soulsteads/soulsteads/blob/feat/integrated-runtime-20261229/docs/CONTAINER.md#run-a-native-background-task).

### Steps

1. Check the active Router and run `soulsteads-suite background list` through `docker exec` or `podman exec`. Locate `/data/background/workspace` and confirm the exact four file grants all require review. Attempt `background worker`, `background start --config …` and `background start --home …` against disposable paths.
2. Seed a unique marker under the background workspace. Start the real-model task with `engine exec -i CONTAINER soulsteads-suite background start --label 'Review fixture' -`, using the selected engine in place of `engine`. Record the task ID and close the launcher. Observe `list`, `status` and `wait --follow` through fresh exec processes. Use the held control to exercise viewer expiry separately.
3. Inspect each exact `status --review` proposal before deciding. Deny one proposed write and approve a fresh, expected write. Read the actual result and reconcile it with the owning session and a separate file counter. Confirm similar files in the ACP and Messaging workspaces were untouched.
4. On that already initialized volume, start a fresh task with `background start --questions`. Ask for one synthetic clarification with an expected numbered reply. From fresh exec processes, inspect `needs_input`, read the private `background question TASK_ID`, try an unrelated or wrong-type approval, and submit one displayed choice with `background answer TASK_ID REQUEST CHOICE`. Retrieve the actual reply and compare the original profile bytes, existing receipt, question profile grants and owning journal.
5. In scratch branches, revoke or invalidate the saved Router key and alter the fixed background profile. Try a new `start` in each branch while checking model request counts. While the key is unavailable, inspect or cancel the existing held task. Restore the original profile and use a reviewed valid credential only after observing the refusal.
6. Stop the suite with a held task, preserving its receipt and private journal. Restore the stopped backup to a separate disposable volume and start the same suite revision with its saved ports. Inspect the completed task and its output, then reconcile the interrupted task with the actual files before any deliberate continuation.

### Expected results

1. The ready suite resolves the fixed background state and workspace. Only public controls are available. Hidden worker and override attempts create no additional task and send no model request.
2. The real local route serves the task after the launcher exits. A short viewer timeout leaves the task active. If the launcher reports `unconfirmed`, the original ID is used to check eventual readiness without starting a second task.
3. The denied proposal does not write. The approved proposal produces one verified result with the expected bytes and an owning run record. The background, Messaging and ACP homes and workspaces stay separate.
4. Only the explicit opt-in offers `ask_operator`. The separate questions profile keeps the same file grants and approvals. Original profile bytes and existing receipts remain intact. Ordinary status omits question text; question and answer controls receive no Router key. Wrong task, request and operation types cannot decide the question. The exact selected number is recorded once and the real reply reflects that choice.
5. A rejected Router credential or changed pinned profile prevents a new model dispatch. The scoped key is never an argument, terminal value or evidence attachment. Local inspection and cancellation remain available when only the Router credential is unavailable.
6. The completed receipt, journal and verified artifact survive restoration. The active task may report interrupted and requires effect reconciliation. Restoring or starting the suite does not replay it or refresh its limits.

### Negative / recovery cases

- Check the wrong task ID and wrong approval ID in the disposable suite. Try an out-of-range or repeated choice and cancel a separate pending question. Use the exact current ID for a later decision. Compare model requests and effect counts before and after recovery. Distinguish an offline expected refusal or held protocol fixture from a successful real local task.

### Pass criteria

- Real inference, single reviewed file effect, explicit question opt-in, separate selection and approval controls, protected Router authority and inspected restore are evidenced for the selected engine.

### Fail criteria

- A hidden or authority-overriding launch runs, a default task gains the question tool, a choice grants permission, a duplicate effect occurs, the credential is disclosed, or restore repeats work or loses the completed result.

### Blocked criteria

- The selected Linux engine, current combined image, real configured local model, scoped route, reviewer, private backup target or independent counters are unavailable.

### Evidence

- Exact engine, image/product builds, model identity, redacted task/run relationships, expected refusal categories, request/effect counts, actual output digest and comparisons after restore. Keep keys, review codes, private file contents and raw journals in the fixture.

### Cleanup

- Stop the fixture suite and held model control. Revoke any disposable credentials and remove only the dedicated volumes and backup after preserving sanitized evidence.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## SUITE-RUN-09: Opt into reviewed Messaging files, return to read-only and restore

**User job:** Enable reviewed native file operations during fresh suite setup, retain owner and conversation state when opting out, and verify both saved modes after restore.

**Products:** Soulsteads, Agent Messaging, Harness, Model Router, ACP

**Role:** Private Workspace owner, suite operator and independent file/evidence reviewer.

**Human gate:** true (approve the real local model route, exact proposed operations and each isolated restore).

**Automation class:** browser

**Severity:** P0

**Variants:** docker, podman

### Preconditions / fixtures

- Use the exact combined image on the selected engine, two fresh disposable projects, a real authorized local `local-chat` route, private browser profiles and separate restore volumes. Keep external connectors disabled. Prepare synthetic file markers, exact expected bytes and independent request and effect counters.
- Establish one default read-only project and one reviewed project. Set `SOULSTEADS_MESSAGING_REVIEWED_FILES=true` before first provisioning or enrollment of the reviewed project. Plan separate stopped backups before and after disabling. Follow the [suite Messaging profile instructions](https://github.com/soulsteads/soulsteads/blob/feat/integrated-runtime-20261229/docs/CONTAINER.md#choose-reviewed-file-tools-in-messaging).

### Steps

1. Enroll and sign in on both projects. Compare the saved native launch, tool grants, approvals, steering and workspace paths. On the already provisioned default project, try setting the opt-in and recreating it without discarding its volume.
2. Start a new chat in the reviewed project. Request a marker read; compare the displayed path and exact approval. Deny a proposed write, then review and approve a fresh write or edit with known output. Compare both the granted and excluded workspaces and the ACP profile.
3. During a separately held supported action, submit a correction to the live turn and observe its status. Verify it cannot change the already displayed operation. Deny that action if the correction changes it, and review a fresh proposal. Finish the chat and take a stopped backup before disabling.
4. While stopped, exercise an explicit false environment value on the reviewed installation. Run `soulsteads-suite disable-messaging-reviewed-files` through the documented stopped Compose command. In a separate scratch copy first change its pinned launch or file profile, then test that the command preserves the edited configuration.
5. Restart the opted-out project. Sign in as the same owner, inspect the old transcript without resuming effects and start a new chat. Read the default `/data/workspace` marker. Request a write and verify the new chat cannot perform it. Take a stopped backup of the opted-out project.
6. Restore the two backups one at a time into separate disposable volumes with their saved ports and configuration. Verify the saved owner and historical file digests, then open a new chat in each to verify its saved mode. Look for unsolicited inference, enrollment creation, review decisions or replayed file operations.

### Expected results

1. Only the fresh opted-in project enables `toolApprovals`, ACP steering and the dedicated four ask-only file tools in `/data/messaging-files/workspace`. Setting the flag later leaves the default installation unchanged.
2. The reviewed read and write or edit have exact private previews. Denial produces zero effects and approval produces one expected effect. Default Messaging and ACP remain read-only and have independent state.
3. The correction is scoped to the live turn and an actual eligible boundary or is reported undelivered. It confers no approval and does not mutate the original displayed proposal. The stopped backup captures the completed state.
4. The explicit false value on the enrolled profile stops activation with opt-out guidance. The stopped opt-out rewires only the managed launch and approvals. It refuses customized launch or profiles without rewriting them.
5. The same owner, old transcript and reviewed artifact remain available. A new chat uses the read-only profile and cannot write. Old conversation bindings are treated as historical; they do not establish the new chat's grants.
6. The pre-opt-out backup restores its saved reviewed mode. The post-opt-out backup restores read-only mode. The files and owner state match their respective snapshots, and restore never submits decisions or replays effects.

### Negative / recovery cases

- From an independent browser attempt to inspect or answer a pending review without the owner session. After a profile change, use a new chat for capability verification. An earlier active conversation, successful page load or scripted provider result is insufficient evidence of the new grants or real inference.

### Pass criteria

- Fresh opt-in, exact native reviews, correction boundaries, explicit opt-out and restored saved modes are demonstrated with real local inference and independent file/state comparisons.

### Fail criteria

- Approval is bypassed or applied to another turn, an existing volume silently changes, a write is offered under the fresh read-only chat, or restore loses state, rotates identity or replays an effect.

### Blocked criteria

- A supported engine, exact build, isolated browser owner, real local route, reviewer, independent counters or required stopped backup is unavailable.

### Evidence

- Image and product identities, model and browser lane, redacted approval and correction phases, exact operation and effect counts, file digests and backup comparisons. Exclude passwords, keys, codes, private review contents and raw transcripts.

### Cleanup

- Sign out and stop only the fixture suites. Remove the dedicated volumes, backup and browser profiles and revoke disposable credentials after evidence review.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
