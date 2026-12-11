# Phase 1 · Build a replay oracle for revision delivery

Awaiting owner review. Implementation depends on independent plan review, the plan gate and this spec’s owner gate.

## 2. Provenance

Draft of 2026-12-11 from the [milestone plan](dependency-update-routing-plan.md) §§0–10 at planning baseline fa7dc530. Review evidence and file digests live in notes/reviews. The phase owner gate is pending.

## 3. Obligations

| Source | Requirement | Discharge |
|---|---|---|
| Plan §§1–4, R1 | Replay independent work and a producer changing a shared JSON field while another worker edits its reader. Identify the first edit using superseded bytes. Distinguish sent, received, verified and used. | §§6 and 8 |
| Plan §§6 and 9 | The scorer detects every seeded stale edit and missing observation. An independent edit and a verified current edit yield zero stale edits. | §8 controls and mutations |
| Plan §§0, 5 and 8 | Preserve authority, evidence, independent review and distribution rules | §§4 and 11 |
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
| Derive potential consumers | dependency, importers → components.index, facts | Reuse directed caller and callee semantics in fixture data |
| Check revisions | verification, review packet → review.rounds | Adapt digest checks to synthetic data without involving reviewers |
| Evaluate routes | agent routing, context selection and git grep for both phrases found no matching scorer | New test-local oracle for ordered events |

Planning searches were exploratory. Record required search receipts and reuse decisions beside these rows before the implementation gate. The sole fixture contract lives in `tests/fixtures/dependency_routing/README.md` (about 30 lines). Put the answer key in `tests/test_dependency_routing.py` outside worker inputs. Use UTF-8 JSON, repository-relative fixture paths and lowercase SHA-256 digests. Resolve only regular files inside the fixture root. Reject invalid shape, duplicate conflicting identities, path escapes and digest mismatches before scoring.

Define test helper `score_trace(events: list[dict], *, artifacts: dict[str, bytes]) -> list[str]`. Each event contains seq (strictly increasing integer), id, kind (publish, send, receive, verify, use or edit), contract, actor and revision (digest). Delivery events also name recipient and publication ID. The fixture declares the producer and consumer assignment and the initial publication. Process in sequence. Only an authorized publish changes the current digest. Repeated identical publications are idempotent by ID ignoring seq. A late delivery cannot change current state. A verify compares retrieved bytes with the named revision. A use or edit must identify its own verified input. Report stale uses and edits separately against the current publication at that sequence. Missing required use or verification is incomplete. Return ordered diagnostics invalid, incomplete, stale-use or stale-edit with event ID and sequence where known. A clean trace returns [].

## 7. Decisions

| ID | Open ruling | Cost |
|---|---|---|
| D1 | Count stale edits at edit time or only at integration? Prefer edit time. | Integration alone hides repaired stale work. |
| D2 | Treat incomplete observations as inconclusive or repeat the pair? Prefer inconclusive. | Repeating costs another pair and can bias the comparison. |

## 8. Tests

Run `uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_dependency_routing.py -q`. Expected exit 0 for the following R1 cases with exact verdict assertions. Removing any corresponding check must make its mutation test exit 1.

- Independent fixture and verified latest use both return []. Repeated identical publication and delayed duplicate delivery preserve that result.
- Publish v2 between v1 verification and edit. Expect stale-edit on that edit even after later repair. Stale use alone yields stale-use.
- A send without verified use, a missing use and an unverified edit each yield incomplete. A conflicting duplicate, reversed sequence or unauthorized publisher yields invalid.
- Malformed data, escaped paths and changed bytes each yield invalid. A supported clean case must still succeed after restoring the original input.

## 9. Out of scope

Live trials, production routing, changes to hand-off formats, model training and workflow gate changes.

## 10. Size

Estimate 0 product lines, 130–180 test lines and 80–120 fixture and reference lines. Measure at record time.

## 11. Approval instrument

The owner rules on this prose and D1–D2 after receipt completion and the plan gate. Follow plan §8 for private capture, review and records. Record the exact spec digest and dated ruling. Trial budgets belong to the later trial spec.
