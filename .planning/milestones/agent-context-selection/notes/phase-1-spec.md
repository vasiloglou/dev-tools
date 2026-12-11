# Phase 1 · Define a loss detector for hand-offs

Awaiting owner review. Implementation depends on independent plan review, the plan gate and this spec’s owner gate.

## 2. Provenance

Draft of 2026-12-11 from the [milestone plan](agent-context-selection-plan.md) §§0–10 at planning baseline fa7dc530. Review evidence and file digests live in notes/reviews. The phase owner gate is pending.

## 3. Obligations

| Source | Requirement | Discharge |
|---|---|---|
| Plan §§1–4, C1 | Build paired full and shortened histories with an independently scored expectation for every open obligation, failure, ruling and current revision. | §§6 and 8 |
| Plan §§6 and 9 | Detect every single omission, stale replacement and missing reference. Repeated informational status can disappear safely. | §8 controls and mutations |
| Plan §§0, 5 and 8 | Preserve authority, evidence, independent review and distribution rules | §§4 and 11 |
| Plan §10 | Pin omission diagnostics and current versus historical content (plan-r2 F1) | §7 |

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
| Resume work | handoff, takeover → handoff.notes, check_note and takeover | Reuse checked source semantics |
| Preserve evidence | verification, review packet → review.rounds | Keep frozen review input separate from worker history |
| Evaluate context | context selection, agent routing and git grep for both phrases found no matching scorer | New test-local oracle for omissions |

Planning searches were exploratory. Record required search receipts and reuse decisions beside these rows before the implementation gate. The sole fixture contract lives in `tests/fixtures/agent_context/README.md` (about 30 lines). Put the answer key in `tests/test_agent_context.py` outside worker inputs. Use UTF-8 JSON, repository-relative fixture paths and lowercase SHA-256 digests. Resolve only regular files inside the fixture root. Reject invalid shape, duplicate conflicting identities, path escapes and digest mismatches before scoring.

Define test helper `score_view(source: dict, view: dict, *, artifacts: dict[str, bytes]) -> list[str]`. Source entries contain id, scope, kind (goal, ruling, obligation, job, failure, finding, revision, gate, action or status), digest and optional supersedes ID. The view contains ordered entry IDs and evidence references. Check identities, scope and acyclic predecessor links first. The answer key lists mandatory IDs and expected revision independently of the view builder. Require each mandatory item and its exact digest, allow a superseded informational status to disappear only within its scope, and require a retrievable reference for omitted history. A prior revision may appear only as history. Return ordered diagnostics invalid, missing, stale or inaccessible with the item ID. A clean view returns [].

## 7. Decisions

(plan-r2 F1, 2026-12-11) The [prior wording](history/phase-1-spec.md) reopened plan §§2 and 9. Retain ambiguous status. Missing trial observations make C3 inconclusive. No trial runs occur here. The scorer takes the mandatory IDs from an independent answer key indexed by the fixture identity, never from the candidate selection.

| ID | Open ruling | Cost |
|---|---|---|
| D1 | Which diagnostic covers an absent history reference? Prefer inaccessible. | Missing conflates evidence loss with removal of mandatory content. |
| D2 | May a superseded revision disappear? Prefer mandatory history. | Dropping it hides the basis of unresolved failures. |

## 8. Tests

Run `uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_agent_context.py -q`. Expected exit 0 for the following C1 cases with exact verdict assertions. Removing any corresponding check must make its mutation test exit 1.

- Full history and a view omitting only redundant status return []. Removing one required item at a time yields missing for that ID.
- A superseded revision designated current yields stale. A missing historical object yields inaccessible. Unresolved failures across two scopes both survive.
- A cycle, cross-scope supersession, conflicting duplicate or edited ruling yields invalid.
- Malformed data, escaped paths and changed bytes each yield invalid. A supported clean case must still succeed after restoring the original input.

## 9. Out of scope

Live trials, production routing, changes to hand-off formats, model training and workflow gate changes.

## 10. Size

Estimate 0 product lines, 130–180 test lines and 80–120 fixture and reference lines. Measure at record time.

## 11. Approval instrument

The owner rules on this prose and D1–D2 after receipt completion and the plan gate. Follow plan §8 for private capture, review and records. Record the exact spec digest and dated ruling. Trial budgets belong to the later trial spec.
