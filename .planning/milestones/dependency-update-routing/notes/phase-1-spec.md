# Phase 1 · Build a replay oracle for revision delivery

Approved by delegated ruling (auto=true) on 2026-12-11 after 001-plan. D1 and D2 confirmed. Scope limited to the R1 test assets.

## 2. Provenance

Draft of 2026-12-11 from the [milestone plan](dependency-update-routing-plan.md) §§0–10 at planning baseline fa7dc530. [Plan-r2](reviews/plan-r2/review.md) examined plan `511b02f76482564c8ba8b3f5d8cd29bc427aa35d7cfc09f42df00caff0f03568` and spec `e5bbe9a7c4989d38ef69082194b07b65a014712ef82dc3cefda01be67fcc2d5d` at the paths preserved in 58690369. The 2026-12-11 revisions below respond to F2 and the [readiness sweep](readiness.md). Plan-r3 examined the version in d17b6522. The amendments below have no fresh review opinion.

## 3. Obligations

| Source | Requirement | Discharge |
|---|---|---|
| Plan §§1–4, R1 | Replay independent work and a producer changing a shared JSON field while another worker edits its reader. Identify the first edit using superseded bytes. Distinguish sent, received, verified and used. | §§6 and 8 |
| Plan §§6 and 9 | Run the focused pytest command in the spec. The scorer detects every seeded stale edit and missing observation. An independent edit and a verified current edit yield zero stale edits. | §8 controls and mutations |
| Plan §§0, 5 and 8 | Preserve authority, evidence, independent review and distribution rules | §§4 and 11 |
| Plan §§2, 3, 6 | Verify producer and bytes. Preserve chronological evidence and reject conflicting identities. No earlier phase or carryover. | §§6 and 8 |
| Plan §§5, 7 | Test-only assets, no public pin sites or release. Leave routing and rollout to later phases. | §§4 and 9 |
| Plan §10 | Select measurement policy before observing results | §7 |

## 4. Standing rules

- **A. Authority** — synthetic fixtures have no power to approve work. Reject any input that purports to change a ruling.
- **B. Evidence** — verify each referenced byte string against its digest before scoring. Test one altered byte.
- **C. Comparison** — replay both outcomes with identical source data. Use private capture for the implementation driver.
- **A script change comes with a test** — the scorer is test-local and must detect every seeded defect in §8.
- **The plugins are rebuilt, and released under a new version** — this phase adds only test assets, outside plugin inputs.
- **A wording change says what prompted it** and **Shared skills stay general** — phase 1 changes no shared instructions.
- **Both agents read the same file** — use one portable fixture format with relative paths for both harnesses.
- **Captures on the site are real output** and **The page that describes it is updated too** — public behavior begins in phase 2. This phase has no site output.

## 5. Goal

The command in §8 exits 0 when every positive and negative control receives its independently assigned verdict.

## 6. Design

| Capability | Searches and observed evidence | Decision |
|---|---|---|
| Interpret caller and callee | dependency importers · component uses runs | Reuse the caller → callee direction in components.index facts. The fixture declares the reader as caller. |
| Check revisions | verify digest artifact · review packet | Adapt the raw-byte SHA-256 check in review.rounds without invoking the review runner. |
| Evaluate ordered events | stale edit replay · recipient delivery trace | New test helper. Neither phase.state nor coders.usage connects worker edits to publications. |

[Decision and six receipt IDs](../../../../.devtools/components/decisions/61150bc1d42f46589cc60186eabf03fb.json) precede module creation. See the [search evidence](readiness.md) for coverage and the repository search.

### Fixture contract (readiness sweep)

Use `tests/fixtures/dependency_routing/` for a README, UTF-8 manifests, ordered event arrays and byte-exact JSON artifacts. The README will be the format reference. Keep expected results separate in `tests/test_dependency_routing.py`. The manifest is driver supplied. A worker cannot edit the expected observations by omitting events.

```json
{"contracts":{"output":{"producer":"writer","initial":"p1","consumers":["reader"]}},"expected":[["p1","publish","output","writer"],["v1","verify","output","reader"],["u1","use","output","reader"],["e1","edit","output","reader"]],"files":{"p1":"output/v1.json"}}
```

Map every publication ID to its artifact path. Interpret paths relative to the fixture root. Only read regular files inside it. Reject absolute paths, traversal, symlink escapes, duplicate JSON keys, invalid UTF-8 and malformed JSON. Hash the original bytes, including whitespace. Change `{"label":"x"}` to `{"name":"x"}` in the dependent case. In the independent case the same change affects another contract with no assigned reader.

The test-local entry is `score_trace(events: list[dict], *, manifest: dict, artifacts: dict[str, bytes]) -> list[str]`. Key the artifact bytes by publication ID. The file entry is `score_fixture(root: Path, case: str) -> list[str]` and runs the same checks after loading. Each expected row binds a unique event ID, kind, contract and actor. Every distinct event must have a matching row. Include every required observation in scenario order, including sends and receives in delivery scenarios. A direct artifact read can omit delivery events by design. Every declared consumer must have a required use. For case `x`, load `x/manifest.json` and `x/events.json` within the root. The artifacts remain relative to the root.

```json
{"seq":1,"id":"p1","kind":"publish","contract":"output","actor":"writer","revision":"<lowercase SHA-256>"}
```

1. Require exactly the listed fields plus the fields for each kind below. IDs and names are nonempty strings. Sequences are strictly increasing positive integers, excluding booleans. Reject unknown kinds or fields, including attempted rulings. Resolve present references only to earlier events of the required kind, contract, actor where applicable, and digest. For absent targets validate the required kind, contract and applicable actor against an earlier manifest row. A matching absent ID is incomplete. Other missing targets are invalid (plan-r3 F4). Malformed or contradictory input stops at the first `invalid`, before returning any scores.
2. Only the declared producer may publish. The initial publication matches the manifest, each successor adds `previous` naming the immediately preceding publication for that contract in the manifest. Require the observed publication order to match the manifest after omitting missing IDs and retries. When any publication is missing, check this declared chain without inferring a replacement current digest (plan-r3 F4). Verify every digest against its artifact. Exact retransmissions of publish, send and receive with the same ID and payload except seq have no effect, even after a newer revision. Other ID reuse is invalid.
3. `send` and `receive` carry `recipient` and `publication`. Only the literal actor `driver` may send to an assigned consumer. Require receive.actor = receive.recipient = send.recipient and a matching publication. The recipient adds `send` naming that send (plan-r3 F5). Delivery never sets current state. A consumer's `verify` names `publication` and hashes its bytes. A `use` names its `verify`. An `edit` names its `use`. Follow the chain for that consumer, independently for each contract. A missing observation named in the manifest is incomplete. If a publication is missing, omit comparisons for that contract and report its gaps. Never promote a later publication to initial state. A present link with contradictory identity, kind, order or digest is invalid.
4. For contracts with a complete publication history, for each observed use and edit compare its declared digest with the current digest at its sequence, even if its chain lacks an observation. Return all stale events in order, preserving the first bad edit through repair. Emit `incomplete` for an absent required event or a missing link, once per missing ID. List missing IDs in manifest order after stale events. An unlisted dangling reference is invalid. An observed ID of the wrong expected kind is invalid.
5. Diagnostic strings are `stale-use:u1:4`, `stale-edit:e1:5`, `incomplete:v1:-` or `invalid:p1:1`, substituting the actual ID and decimal seq. Use `-` for unknown fields. File-level errors yield `invalid:-:-`. A clean trace returns `[]`.

## 7. Decisions

| ID | Decision | Cost |
|---|---|---|
| D1 | Count at edit time under plan §4 R1 (plan-r2 F2, 2026-12-11). Integration-only scoring would require a plan amendment. | Integration alone hides repaired stale work. |
| D2 | Inconclusive under amended §9. Keep the assigned slot and do not repeat. | Repeating costs another pair and can bias the comparison. |

## 8. Tests

Run `uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_dependency_routing.py -q`. Expected exit 0 for the following R1 cases with exact verdict assertions. Removing any corresponding check must make its mutation test exit 1.

- Independent fixture and verified latest use both return []. Repeated identical publication and delayed duplicate delivery preserve that result.
- Publish v2 between v1 verification and edit. Expect stale-edit on that edit even after later repair. Stale use alone yields stale-use.
- A send without verified use, a missing use and an unverified edit each yield incomplete. A conflicting duplicate, reversed sequence or unauthorized publisher yields invalid.
- Malformed data, escaped paths and changed bytes each yield invalid. A supported clean case must still succeed after restoring the original input.
- Remove each required event in isolation, including all evidence for one assigned actor. Check dropped, mismatched, future and cross-consumer references. Check stale use followed by two stale edits and a repair. Verify exact IDs and sequence numbers. A fully verified direct read without delivery is clean.
- Vary contract names, unrelated publications, predecessor, recipients, event kinds, extra fields, sequence types, revision spelling, JSON encoding and duplicate keys. Exercise distinct missing, nonregular and escaping paths. Assert the exact rejection and a clean rerun after restoration.

- Plan-r3 F4–F5 controls. Omit the initial and middle publication separately in a chain of three. Each yields just its missing ID. An absent reference of the wrong kind or consumer, forged sender and cross-recipient receipt each yield invalid.

### Verification selection

Run commands from the project root. Here `P` is the installed plugin's `bin/dvt-python` with DVT_PYTHON set to the Python 3.11 executable, and `S` is that plugin's skills directory. Keep pinned GND on PATH. Each run expects exit 0. Repeat on any change to the listed inputs.

| Obligation | Disposition and command | Input boundary and reason |
|---|---|---|
| §9 R1 and every case above | run the exact pytest command above | Test module, fixture bytes, pytest configuration, interpreter and dependencies. No production caller exists. |
| Component integrity | run `uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict` and `uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base origin/main` | Base, catalog, modules, settings, receipts, decisions and changed paths. Check both coverage and the change. |
| Staged search and index | run `uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged` | Staged tree, parent, pinned GND and checker. Recheck each candidate. |
| Reachability | run `$P $S/commit-checks/scripts/reach_gate.py phase --target origin/main --state .planning/milestones/dependency-update-routing/notes/phase-1/reach-start.json` | Retain the begin state and ref. Recheck target, staged sources, policy and test-only scope. Python safety is disabled at baseline. |
| Generated plugins | run `uv run --no-project --python 3.11 python devtools/build_plugins.py --check` | Skill, agent, generator, release and plugin bytes. The phase changes none. |
| Full suite and historical lanes | cadence, milestone-close CI on main | The test-local helper affects no other module. Reconsider focused consumers if imports or fixtures become shared. Broad historical replay remains off. |

## 9. Out of scope

Live trials, production routing, changes to hand-off formats, model training and workflow gate changes.

## 10. Size

Estimate 0 product lines, 250–400 test lines and 100–180 fixture and reference lines. Measure at record time.

## 11. Approval instrument

Use spec prose for this test-only phase. The oracle and answer key are themselves test assets. The tests must demonstrate a failing negative control before the scorer can be trusted. There is no shipped serialization contract. Confirm D1 and D2 after the plan gate. Follow plan §8 for private capture, review and records. Record the exact spec digest and dated ruling. The R3 spec must stay within plan §10.
