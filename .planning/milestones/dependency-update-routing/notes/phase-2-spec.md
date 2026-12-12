# Phase 2 · Route an opt-in revision notice

## 2. Provenance

2026-12-11. The [plan](dependency-update-routing-plan.md) §§0–10 and the R1 record govern this phase. R1 supplies an independent oracle for history. It cannot choose who should receive a notice.

## 3. Obligations

- Plan §§0–3 and issue 112 require fixed authority, declared contracts and active assignments. Component edges only suggest readers. Preserve the same worker instructions across treatments.
- Plan §§4–6 and §9 require pinned steering, recovery from loss, duplicate delivery and forks, checks before use and integration, and the same verified bytes on resumption in either harness. Run the named controls in §8.
- Plan §§7, 8 and 10 limit the pilot to a coordinator, leaving trials, promotion or retirement to R3 and R4. Keep the independent reviewer outside worker communication. R1 has no unresolved scoring obligation.

## 4. Standing design rules

- **A. Authority** — the driver creates assignments, confirms candidates and publishes authenticated producer results. A worker report or intent cannot change current state or approve work.
- **B. Evidence** — pin exact raw bytes with SHA-256. Verify the authoritative artifact at publication, consumption and integration. Preserve superseded publications.
- **C. Comparison** — provide one implementation for the trial to call. No model requests here.
- **A script change comes with a test** — tests/test_dependency_routing.py exercises Pilot.suggest, assign, publish, receive, verify and integrate in tests/dependency_routing_pilot.py with the tests named below. Use a minimal API with no framework.
- **The plugins are rebuilt, and released under a new version**, **Shared skills stay general** and **The page that describes it is updated too** — this pilot lives in tests with its instructions, no product skill, website or plugin input changes.
- **A wording change says what prompted it** — record the lost-notice and restart examples that require use-time verification.
- **Both agents read the same file** — test the same portable notice and instructions for Claude Code and Codex. R4 owns the real harness checks.
- **Captures on the site are real output** — no site output.

## 5. Goal

Run the §8 tests with exit 0. Dispatch at most one notice per event and active affected assignment. A worker cannot integrate bytes after a successor is published without verifying the new revision.

## 6. Pilot contract

Use a test-only Python coordinator driven serially in a single process. Document the normal entry point and one end-to-end example in tests/fixtures/dependency_routing/PILOT.md. The authoritative store lives with the driver, including across a worker restart. No peer messaging. No authority in payloads.

- Pilot(root, contracts) binds a trusted root and a mapping from contract to producer, producer component and declared consumer IDs. Use immutable assignment identifiers. Preserve active and inactive state via assign. Reject unknown or ambiguous contracts and actor identities. No routing on guessed names.
- suggest reads caller → callee pairs in component_uses and component_runs, maps active callers of the producer component to workers and deduplicates. Return suggestions only. Explicit declarations remain effective even without static edges. Confirmed additions are driver decisions. Never expand recipients on a worker request.
- publish accepts the driver-observed producer identity, contract, globally unique event ID, predecessor revision, relative immutable path and expected SHA-256. Use digest-pinned paths. Verify bytes within the root, refusing missing, escaping or tampered artifacts. Reject a wrong producer, fork, conflicting ID reuse or broken predecessor before any state change. Initial publication has no predecessor. Identical retries have no effects even after a successor. Keep every revision. Reject ambiguous digest reuse. Relay via a driver-supplied callable, one immutable or copied JSON-compatible notice per active assigned affected reader. No send to producer, inactive, independent or unconfirmed workers. Include ID, contract, recipient, old and new revision, locator and action. A lost notice leaves authoritative state current.
- receive validates the receipt against driver history, current assignment and recipient. Reject forgery and never roll back on duplicate or delayed delivery. Acknowledgement alone cannot authorize use. verify reads the current authoritative bytes again and returns them and the digest, including after resume and reassignment without an inbox. Disallow stale assignment evidence. integrate requires the actual reported digest, matching verification of that revision by this assignment and current byte check. A newer publication invalidates earlier verification. Refuse an actor outside the contract. The driver must reverify immediately before dependent work.
- Choose simple Python signatures and one clear refusal exception. Inputs are driver-owned except for the reported digest, event fields and supplied artifacts. The driver uses the existing harness steering channel as callback. Provide fixture examples for dropped, delayed and resumed deliveries. The pilot is intentionally process-local.

## 7. Decisions

D1 use a library entry under tests until the R3 comparison decides distribution. D2 use the plan's digest option and a trusted serial driver. A full driver restart, durable messaging and peer transport would expand the scope. D3 use named behavioral assertions in prose. This phase drives an internal Python API, with no new on-disk interchange format or installed command. Demonstrate negative controls before implementation.

## 8. Verification selection

- Run `uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_dependency_routing.py -q`. Exercise test_pilot_recipients (reverse edge, missing edge, explicit confirmation and opt-in), test_pilot_order (fork, retries, forged or missed and late notices, no mutation after refusal), test_pilot_recovery (new worker, lost ACK, both harness labels, changed artifact and verification at use and integration). Include producer and consumer identity mismatches, competing contracts, inactive assignments, forged locators and scope fields. Reuse the R1 replay to assert one dependent end-to-end history. First run red against the absence of the pilot. Keep the original controls green.
- Apply the R1 verification table for strict and changed index, plugin check, staged and reachability against the new phase base and notes/phase-2/reach-start.json. Require exit 0 for all. Recheck on any affected source, fixture, interpreter, config, comparison or staged change. Preserve the investigation report. Slow cadence stays at milestone-close CI on main.

## 9. Out of scope

No shared instructions, external messaging, new service, production activation or live comparison. R3 separately freezes its commands before observing results.

## 10. Size

Estimate 130–200 pilot lines and 100–200 new test and instruction lines. Measure the actual change at the record.

## 11. Approval

Record the delegated decision and digest before implementation. Require the private measured turn, independent diff review, findings dispositions and refactoring review before the numbered record.


### Delegated approval · 2026-12-11

Approved under auto=true, D1–D3 confirmed. Phase base fb06f861. The six recorded searches in .devtools/components/decisions/b074bb4684d34ed8a4ca412f3b7e1120.json covered 30 of 30 indexed modules. Reverse edges in components.index use caller, callee. Reuse that convention. The review packet checks verify bytes but lack live assignments. Keep this new module outside the shipped helpers. The R1 oracle provides a separate answer key. No live slots before R3.
