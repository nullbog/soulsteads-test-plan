---
type: "Test Journey"
title: "Web UI controls and real first actions"
description: "Independent acceptance cases for optional browser interfaces, API access and real fixture actions."
tags: ["soulsteads", "test-plan", "journeys", "web-ui"]
timestamp: "2026-12-29T04:00:00Z"
x-soulsteads-path: "journeys/32-web-ui-controls.md"
---

# Web UI controls and real first actions

Run each named variant independently against its exact released artifact or source build. The settings below describe the target behavior to qualify; do not mark a released version as passing based on a different build. Use isolated disposable identities, state, loopback ports and synthetic dependencies. Never include credentials, private addresses, personal data or real messages in evidence.

## WEB-MODE-01: Default, opt-out and re-enable

**User job:** Choose whether a supported service exposes its browser interface and restore it without losing fixture state.

**Products:** Workboard, Skillstore, Forge, Gateway, Model Router

**Role:** Local fixture operator with product-specific credentials and authority to restart the disposable service.

**Human gate:** false

**Automation class:** browser

**Severity:** P1

**Variants:** workboard, skillstore, skillstore-python, forge, gateway, router

### Preconditions / fixtures

- Record the exact build, documented start command, UI URL, API endpoint and process identity for each variant. Use a separate temporary state directory or volume, synthetic credentials and an unused loopback port. Skillstore's Rust and Python servers are separate variants.
- Forge needs an isolated dedicated PostgreSQL database and private home; Router needs a reviewed disposable policy, private operator key and controlled local backend. Gateway uses a synthetic policy and private admin credential. Workboard and Skillstore use their own disposable databases or registries.

### Steps

1. Start the chosen product using its documented default service command, without a UI override. Open the actual UI in a clean browser and record its title, sign-in state, listener and product identity.
2. Sign in with the product's fixture credential where applicable and create or seed one harmless identifiable record through its documented path. Record its ID without recording the credential.
3. Stop the service gracefully and restart the same state with `--no-web-ui`; request the UI document and representative asset, then inspect the still-running service and documented API.
4. Restart with `SOULSTEADS_WEB_UI=false` and no flag; repeat the same UI and API observations. Test a supported true value and an invalid value separately, and verify the explicit disable flag takes precedence where documented.
5. Stop and restart with the default or explicit supported enabled setting, using the original state. Open the actual UI and sign in normally.
6. Find the same fixture record or authoritative state after re-enabling, and verify the API and browser observations agree. Record separate results for each variant and flag/environment lane.

### Expected results

1. The default service presents the chosen product's real browser interface and its normal sign-in or access state on the recorded listener.
2. The harmless fixture has an identifiable source record and no secret is included in the evidence.
3. The flag suppresses the UI document and assets while the product's documented service/API remains available with its existing access controls.
4. The false environment value has the same documented effect; supported true values retain the default, invalid values are refused, and the flag's documented precedence is observed.
5. Re-enabling restores the normal UI and its native sign-in without creating a replacement state store.
6. The same record or source state survives and agrees across supported UI and API observations; each product and configuration lane has its own evidence.

### Negative / recovery cases

- Use a malformed setting only on an isolated startup; record an explicit refusal rather than assuming a secure default. Do not weaken authentication to make an API check succeed.
- If a product's selected build lacks an advertised control, record a target failure; missing database, backend or supported runtime is blocked, not a pass.

### Pass criteria

- Default, flag, environment and re-enable behavior is observed on the exact build, with original fixture state retained.
- Disabled pages/assets are unavailable and the corresponding authenticated service remains usable where its documented contract provides an API.

### Fail criteria

- UI remains reachable after opt-out, setting errors are silently ignored, state is replaced, or authentication is weakened.

### Blocked criteria

- A required disposable product runtime, database, credential, policy or supported browser is unavailable.

### Evidence

- Build provenance, redacted startup configuration, sanitized response statuses, screenshots, fixture ID and restart observations; no bearer keys or passwords.

### Cleanup

- Stop only the test processes and remove only their disposable state after evidence is saved.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## WEB-MODE-02: API-only authorization and retained data

**User job:** Keep using a protected product API after its browser UI has been turned off.

**Products:** Workboard, Skillstore, Forge, Gateway, Model Router

**Role:** Fixture operator and separately scoped authorized API client; an anonymous or invalid client is the negative control.

**Human gate:** false

**Automation class:** journey

**Severity:** P0

**Variants:** workboard, skillstore, skillstore-python, forge, gateway, router

### Preconditions / fixtures

- A fresh, isolated instance with UI disabled, one preexisting harmless fixture record and separate authorized and invalid credentials. Use the product's actual API and permissions: Workboard board/schema, Skillstore registry RPC, Forge operation, Gateway admin or workload API, and Router status or inference API.
- No external target, real agent data or broad credential is required. For a Router inference check use a controlled deterministic fixture backend; unavailable upstream is not a successful inference.

### Steps

1. Start the service with the documented opt-out and check the actual UI page and asset paths from the same approved local network boundary.
2. Call a protected API with no credential and an invalid fixture credential. Record status and sanitized error without retrying with elevated access.
3. Call the same supported operation with its correctly scoped test credential, and read the seeded object or product status. For private-read Skillstore, confirm that mode was explicitly selected.
4. Attempt a harmless operation outside that credential's documented scope or a revoked fixture credential, using only an ordinary supported request.
5. Restart the service with the same state and repeat the authorized read; then re-enable the UI and inspect the same object or state in its native view where supported.
6. Compare actual responses, authentication boundaries and retained fixture identity across both modes; identify any API or browser capability not supported by the selected build.

### Expected results

1. UI documents/assets are unavailable while the intended listener or service stays up under the documented mode.
2. Missing and invalid credentials are rejected according to that API's actual contract and do not expose private data.
3. The scoped credential obtains the intended API result and the seeded fixture or status is identifiable.
4. The unauthorized scope or revoked credential is refused without a fixture mutation.
5. Restart retains the same source state, and the re-enabled native UI shows that state where the product supports it.
6. Observed API and UI state agree without implying an unsupported browser feature or a successful model response from health alone.

### Negative / recovery cases

- Incorrect key, revoked credential, unavailable fixture backend and invalid environment value are separate negative lanes. Restore only the disposable configuration and repeat with the scoped credential.
- Gateway OAuth callbacks and product API routes may remain available by design; do not treat their existence alone as a browser dashboard.

### Pass criteria

- UI suppression, unauthenticated denial, authorized use, scope enforcement and state retention are verified for every applicable variant.

### Fail criteria

- A disabled page remains served, an unauthorized client reads or mutates protected data, or the service loses the fixture on an ordinary restart.

### Blocked criteria

- Scoped fixture credentials, supported API operation or required isolated dependency cannot be provisioned.

### Evidence

- Sanitized request paths, statuses, source record IDs, scope and build identity; never retain authorization headers or response secrets.

### Cleanup

- Revoke disposable credentials if the product supports it, then stop and dispose of the test instance and state.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## WEB-MODE-03: Explicit listener exceptions and connector continuity

**User job:** Understand the products whose web listener or UI opt-out has a different lifecycle.

**Products:** Messaging, Chat Connector, Agent Manager, Agent Computer

**Role:** Local fixture operator; for Computer, an authorized viewer and a separate synthetic agent session.

**Human gate:** false

**Automation class:** journey

**Severity:** P1

**Variants:** messaging, chat-connector, manager, computer

### Preconditions / fixtures

- Messaging has a configured runnable synthetic chat connector and local mock backend; also prepare a separate no-connector configuration. Never send to a real external chat account. The Chat Connector variants use the documented WebChat and approval developer fixtures, not an assumed standalone production server.
- Manager uses a clean private local fixture and its documented explicit console command. Computer uses a disposable workspace, local fixture page and private viewer key, with the documented browser and runtime prerequisites.

### Steps

1. For Messaging, start a configured Workspace normally and verify its browser listener; restart with each documented disable mechanism and perform a harmless synthetic connector round trip.
2. For Messaging, use the no-connector configuration with the UI disabled and run the documented startup validation. Re-enable the UI with the original fixture and check its normal access and retained state.
3. Start each documented Chat Connector WebChat/approval fixture normally, interact with its local UI, then run it with the flag and with the false environment value.
4. Start Manager only through its documented explicit console path, sign in and inspect its private fixture; compare its existing behavior with and without the suite environment setting without assuming a new Manager opt-out.
5. Start Computer without its viewer option and verify no viewer was requested. In a separate supported run, explicitly enable the viewer with its required private key and browser permission, then open the actual managed tab.
6. Restart or close each fixture by its documented route and verify its own expected state and identity; record any unavailable prerequisite as blocked.

### Expected results

1. Messaging normally serves its Workspace, while disabled mode opens no Workspace listener and the runnable synthetic connector still delivers its fixture reply.
2. The no-connector disabled configuration is refused with an actionable startup result; re-enabling restores the native UI and documented retained state.
3. Each developer fixture serves its normal local UI by default and exits cleanly without binding a port when disabled; an embedding application retains responsibility for its own listener.
4. Manager's explicit console and native sign-in behave according to its existing documented exception; no undocumented suite toggle is claimed.
5. Computer's viewer is absent until explicitly requested; the enabled viewer requires its private key and shows the actual managed browser session.
6. Each product follows its own documented shutdown/restart contract without inventing a shared session or server behavior.

### Negative / recovery cases

- Check invalid UI setting on a disposable Messaging or fixture startup. Do not weaken the Computer key, browser permission or Manager authentication.
- A real external provider, unsupported container runtime or absent managed browser is not replaced by a fake passing result.

### Pass criteria

- Each exception is tested according to its actual listener lifecycle and the synthetic connector or viewer evidence is real for that variant.

### Fail criteria

- A disabled listener binds, a connector-only service falsely reports success without a runnable connector, or Manager/Computer is assigned an invented default or authority.

### Blocked criteria

- A supported synthetic connector, local backend, managed browser, private viewer or required runtime is unavailable.

### Evidence

- Redacted process/listener observations, fixture transcript or viewer screenshot, product/build identity and documented startup outcome.

### Cleanup

- Stop the synthetic connectors, browsers and services and remove only their disposable credentials and state.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## WEB-MODE-04: Real browser action in each service

**User job:** Complete a harmless core task in the native browser UI after re-enabling it, and verify the actual result.

**Products:** Workboard, Skillstore, Forge, Gateway, Model Router

**Role:** Product owner/operator plus an independent reviewer or scoped client where the selected product requires one.

**Human gate:** false

**Automation class:** browser

**Severity:** P1

**Variants:** workboard, skillstore, skillstore-python, forge, gateway, router

### Preconditions / fixtures

- Use fresh disposable state and the exact variant's native browser interface, with UI enabled and an authorized fixture identity. Record source or image digest. All actions are local, benign and limited to synthetic resources; never use real accounts or external destinations.
- Workboard: owner and worker/reviewer fixture identities with an empty test project. Skillstore Rust and Python: separate registries, harmless test skill package and distinct submitter/reviewer credentials. Forge: private home, dedicated PostgreSQL and documented no-model example. Gateway: test workload, operator and a controlled pending decision with no external effect. Router: supported authenticated operator console, disposable policy and deterministic local backend; do not infer inference from a health badge.
- The action for each variant is explicit: Workboard creates an issue; each Skillstore server submits and independently reviews a fixture skill; Forge runs a no-model workflow; Gateway denies a benign pending fixture request; Router applies an approved fixture-only alias or policy change and verifies a harmless request. If the exact build has no supported browser action, record the target gap rather than substituting an API-only success.

### Steps

1. Open the actual enabled UI and complete its native sign-in. Identify the account or role, selected fixture and available primary action from the browser.
2. Open the selected variant's core action and inspect its target and required fields. Cancel once before submission and check the fixture's existing source state.
3. Perform the variant-specific action listed in the fixtures exactly once: create the issue, submit and review the skill, run the workflow, deny the pending request, or apply the reviewed Router fixture change and send the harmless request.
4. Read the actual result in the owning native view: exact issue ID; skill version/review; run and report; decision/receipt; or alias/policy and deterministic response marker, respectively.
5. Refresh or reopen the native view, then restart the relevant test service with the same state where the product documents persistence. Compare the result with its owning API or durable source, and distinguish transient execution from durable state.
6. Sign out and verify the normal login boundary. Repeat independently for both Skillstore implementations and each other variant, recording unsupported target functionality separately.

### Expected results

1. The correct product, fixture and authorized native role are visible after normal sign-in.
2. The UI identifies the intended target and inputs; cancel leaves its source state unchanged.
3. Exactly one supported fixture action completes with the appropriate separate reviewer or operator decision; a missing browser capability is reported as a gap.
4. The native UI and actual result identify the same issue, reviewed skill version, Forge report, Gateway denial or Router marker for the selected variant.
5. The durable record survives a supported restart and matches its source; a process status, scheduler entry or health indicator alone is not treated as the action's result.
6. Sign-out returns to the product's documented access boundary and each implementation has separate, redacted evidence.

### Negative / recovery cases

- Trigger one ordinary missing or invalid required field where supported; verify useful feedback and no duplicate or partial effect, then correct it. Gateway denial must not cause the synthetic downstream effect.
- No real model provider, external message, third-party account or uncontrolled write is used. A browser feature not offered by the build is a recorded target gap, not an invitation to invent a control.

### Pass criteria

- The chosen variant's real state-changing browser action, its actual result and the documented persistence or session boundary are independently observed.
- Cancel and invalid input do not mutate the fixture; roles and credentials stay scoped.

### Fail criteria

- A mock screenshot, API call alone, health badge or imported definition is presented as a completed native action; wrong role, duplicate effect, lost state or unauthorized action occurs.

### Blocked criteria

- The selected build, supported browser action, role, fixture backend, isolated database or required reviewer is unavailable. Separately mark an advertised but missing browser control as a target failure.

### Evidence

- Exact product/build and variant, role, sanitized browser captures, before/after source IDs and actual result or receipt. Never include credentials, real skill content or private data.

### Cleanup

- Stop the test services, revoke fixture credentials where supported and dispose only of their isolated records, databases and volumes after evidence is retained.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## WEB-MODE-05: Real action in Workspace, Manager and local viewers

**User job:** Exercise each exceptional UI through a real, bounded fixture action without assuming a shared login or a production web server.

**Products:** Messaging, Chat Connector, Agent Manager, Agent Computer

**Role:** Workspace owner, fixture chat sender, Manager owner and authorized Computer viewer, selected independently per variant.

**Human gate:** false

**Automation class:** browser

**Severity:** P1

**Variants:** messaging, chat-connector, manager, computer

### Preconditions / fixtures

- Messaging: disposable signed-in Workspace and deterministic local mock agent. Chat Connector: its documented local WebChat developer fixture with synthetic room/actor. Manager: private local state, native owner sign-in and a benign test resource eligible for the supported registration flow. Computer: disposable workspace, managed browser with local fixture page, private viewer key and an authorized synthetic agent session.
- Selected action: Messaging sends a unique harmless prompt and receives a fixture reply; Chat Connector submits a local fixture message and sees its response; Manager registers a harmless local fixture resource through a supported review/apply flow; Computer takes control of the actual managed browser, edits harmless fixture text and explicitly returns control. No external chat provider, real machine or third-party destination is used.

### Steps

1. Start the selected variant by its documented explicit or default path and open the real browser interface; sign in or provide private viewer proof where required. Identify the actual role, selected workspace or fixture and relevant listener.
2. Open the supported action and inspect its target and authority. Cancel or back out once where the product provides a confirmation, then verify that no fixture mutation occurred.
3. Complete the variant's selected action once: send the local prompt, submit a WebChat fixture message, approve the local Manager registration, or take over and edit the managed Computer tab before explicitly returning control.
4. Inspect the actual resulting reply/transcript, registered resource, or same-tab changed content and agent control state. Compare the visible result to the fixture's source rather than assuming a click succeeded.
5. Refresh, reopen or restart only as documented for that variant; verify durable state when supported and label the Chat Connector in-memory fixture and any viewer session continuity accurately.
6. Sign out or close the authorized viewer and restore the test fixture. Record each variant independently and treat unsupported UI actions or missing dependencies honestly.

### Expected results

1. The browser shows the intended product, native identity and actual selected fixture; Computer's viewer is opened only after its explicit opt-in and proof.
2. The selected action identifies its scope and target, and cancellation or backing out has no unintended effect.
3. The bounded action produces one real local submission, approved registration or explicit same-browser takeover/edit/handback, as appropriate to the variant.
4. Messaging and WebChat show the expected synthetic reply; Manager shows the exact registered resource; Computer shows the changed content in the same managed tab and restored agent control.
5. Supported durable state remains after restart, while in-memory fixture or browser-session behavior is reported only according to the documented lifecycle.
6. Native sign-out/viewer closure enforces its own boundary, and each variant's real evidence or specific gap is recorded separately.

### Negative / recovery cases

- Use a harmless invalid field or canceled preview when available, and verify no extra submission or registration. Closing the Computer viewer during takeover must follow its documented safe state before explicit handback.
- Do not transmit prompts to real providers, grant real machine access, or substitute an unrelated browser tab for the managed session.

### Pass criteria

- The selected exceptional product completes its actual fixture action in its native UI with correct identity, scope and observable result.

### Fail criteria

- A click without a result is counted as success, an external message or unintended registration occurs, or Computer control silently returns to the agent.

### Blocked criteria

- The documented local UI action, fixture backend, owner role, managed browser or supported runtime is unavailable. Record a missing advertised browser action as a target gap.

### Evidence

- Redacted browser captures, build/variant, fixture action and source result, role, session/control state and persistence observations; no credentials or private content.

### Cleanup

- Stop and dispose of only the test services, fixture messages, workspace and local registrations after retaining sanitized evidence.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## WEB-MODE-06: Isolate concurrent product browser sessions

**User job:** Use multiple product interfaces on the same local host without one product changing another product's session or authority.

**Products:** Workboard, Skillstore, Forge, Gateway, Model Router, Messaging

**Role:** Separate disposable product owners and an unauthenticated browser user.

**Human gate:** false

**Automation class:** browser

**Severity:** P0

**Variants:** chromium, webkit

### Preconditions / fixtures

- Run Messaging and Workboard simultaneously on distinct loopback ports with isolated disposable state, native owner credentials and identifiable private fixture records. Additional independently authenticated products may be tested separately. Record exact builds and URLs; no credentials or cookie values may appear in evidence.
- Use the actual named browser engine in a clean profile. Run WebKit independently only if its supported engine is installed; a user-agent change is not an engine test.

### Steps

1. Open each product in separate tabs of the same clean browser profile and confirm the anonymous access boundary for its private fixture.
2. Sign in to each product with its own owner credential and read its own identifiable private fixture. Alternate between tabs and refresh both.
3. Sign out of one product and revisit its private fixture, then refresh the other product and inspect its fixture without signing in again.
4. Sign back into the first product, then expire or revoke only its session by a documented method. Repeat the private reads in both tabs and record each outcome.
5. Open a separate clean browser profile and attempt the same private reads without credentials; then sign in only to one product and retry both.
6. Repeat with the product roles reversed and record each build, browser engine, port and access result separately.

### Expected results

1. Neither private fixture is disclosed to the clean profile before its native authentication.
2. Each owner sees only its own product's fixture and both authenticated sessions remain usable while alternating tabs.
3. The signed-out session no longer reads its private fixture; the other product's independent session retains its intended access.
4. The expired or revoked session is denied according to its native contract and the other product's session remains usable.
5. The separate profile has no inherited authority; authenticating to one product does not authenticate it to the other.
6. Both directions preserve the documented session and role boundaries, including when products share a host but use different ports.

### Negative / recovery cases

- A missing or revoked session is a negative control. Restore only the disposable owner's normal login; do not alter cookie settings or authentication to obtain a pass.
- If a build lacks a documented way to expire or revoke one session, record that step as blocked rather than treating sign-out as expiry evidence.

### Pass criteria

- Concurrent logins, sign-out, individual session expiry and anonymous controls preserve each product's authority in both directions for the actual selected browser engine.

### Fail criteria

- A product grants another product's authority, discloses a private record anonymously, or its session is unintentionally lost or changed by another product's sign-out or expiry.

### Blocked criteria

- Two supported authenticated products, private fixtures, the selected browser engine or a documented session-expiry method are unavailable.

### Evidence

- Product/build identities, actual browser engine, sanitized URLs and access outcomes, fixture identifiers and redacted screenshots; never retain cookies, passwords or keys.

### Cleanup

- Sign out, stop only the fixture services and remove the disposable profiles and state.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## WEB-MODE-07: Prepare a first Messaging installation without a browser listener

**User job:** Prepare a new installation headlessly, run an approved local connector without exposing Workspace, and enable the first owner browser later.

**Products:** Agent Messaging, Chat Connector

**Role:** Local fixture operator and the separately enrolled Workspace owner.

**Human gate:** false

**Automation class:** journey

**Severity:** P1

**Variants:** flag, environment

### Preconditions / fixtures

- Use a fresh private root, an approved local fixture backend and a documented synthetic connector with no third-party account or real delivery. Record the exact Messaging build, unused loopback port, process identity and original file digests. No owner or browser enrollment exists at the start.
- Prepare the new Workspace with the documented stopped, headless `workspace setup --prepare` path. Keep the backend and connector fixtures independent and never expose the one-time enrollment code in evidence.

### Steps

1. Prepare the installation and inspect the generated state without starting a browser or listener. Validate the connector-free configuration using the selected `--no-web-ui` flag or `SOULSTEADS_WEB_UI=false` lane.
2. Attempt to start the connector-free installation with the selected UI opt-out and inspect the process, Workspace port and state. Restore only the disposable process configuration after refusal.
3. While stopped, configure one documented runnable synthetic connector and its narrow local access. Repeat startup with the same opt-out and perform one unique harmless fixture round trip.
4. Stop the service. Privately issue a one-time owner enrollment code while stopped, restart the same state with the default UI enabled and enroll the first owner in the actual browser.
5. Sign in and inspect the original saved connector and fixture state; verify the enabled UI's anonymous and owner boundaries. Restart again using the selected opt-out and confirm the connector remains usable.
6. Re-enable the UI once more and sign in as the same owner. Compare state, owner identity and fixture counts across all modes.

### Expected results

1. Preparation creates the documented private state without opening a Workspace listener. Startup validation identifies that a disabled UI requires at least one runnable chat connector.
2. Connector-free disabled startup is refused with an actionable result; no Workspace listener or substitute owner is created and prepared state is retained.
3. The supported synthetic connector starts and returns its actual fixture reply while the Workspace listener is absent. A process status alone is not a successful round trip.
4. Default mode restores the native owner enrollment page on the intended loopback listener; the one-time code creates exactly the first owner without replacing the prepared state.
5. Saved configuration survives; anonymous Workspace data is denied and the enrolled owner can sign in. The later opt-out suppresses the listener while the configured fixture connector still works.
6. The same owner and prepared state remain after re-enabling; separate flag and environment runs have independent evidence and no real provider was contacted.

### Negative / recovery cases

- Test an invalid environment value on a separate startup without the disable flag and observe an explicit error. Do not assume invalid-value behavior when an explicit flag takes precedence.
- If the required synthetic connector cannot run, record blocked; do not enable a real account or weaken the startup check.

### Pass criteria

- First-use preparation, connector-free refusal, actual connector-only round trip, first owner enrollment and retained state are demonstrated separately for the selected opt-out lane.

### Fail criteria

- Disabled startup exposes Workspace, accepts a connector-free run as usable, loses prepared state or creates an unrequested owner.

### Blocked criteria

- A supported isolated backend or connector, private enrollment terminal, target build or local browser is unavailable.

### Evidence

- Build and lane, redacted startup results and listener checks, synthetic reply marker digest, enrollment outcome, owner identity comparison and state digests. Never retain an enrollment code, password or private address.

### Cleanup

- Sign out, stop only fixture services, revoke disposable credentials and remove their isolated state and browser profile.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
