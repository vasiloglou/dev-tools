# Leave manual work cleanly

## 1. Status
owner-decided (2026-12-28)

## 2. Basis
Plan 841d3294 §§0–10, 001-plan.md and phase 2 completion 004-phase-2.md at 9ffb10e8, following 002-phase-1.md. The draft alone received the independent plan review. The phase 2 ledger retained three nonblocking findings. No independent opinion on this spec.

## 3. Obligations
|Source|Requirement|Discharge|
|---|---|---|
|§4 F3, §9|restoration|Guarded finalization after last consumer and accepted outcome|
|§4 F6, §9 and phase 2 F2|reviews|Explicit review authority, marker and real old null controls|
|§§0,2,3,5,6|both|Installed reversal, identity, privacy, retained proof and guidance|
|§§7–10, 002 and 004|both|Retain replay limits, independent restoration facts and carry remaining questions to close|

## 4. Standing rules
- A script change comes with a test. Exercise real CLI entry points in §8.
- The plugins are rebuilt, and released under a new version. Bump, regenerate and verify both packages. Release remains separate.
- A wording change says what prompted it. F3 left the next ordinary turn in implementation. F6 mislabeled review usage.
- Shared skills stay general. No project-specific permission in the product.
- Both agents read the same file. Check both providers and harnesses. Keep inventory and transitional maps current.
- Captures on the site are real output. Add prose only.
- The page that describes it is updated too. Update both accounting pages and affected phase guidance.

Extend .devtools/automatic-usage/model.orm.yaml before consumer edits. Project restore_reporting from prior opt-in, current assignment and activation, latest verified driver outcome and open drivers. Project review_binding from review intent and explicit review assignment. Consume through the installed SCOPE_RULES operation set. Independent controls must change one condition at a time. In an automatic worktree with the same measured assignment and no open driver, restoration releases the override. Leave it in place if the user never opted in. Explicit review arming supports measured review. Automatic, implementation-only and unknown state confer no such scope. Reverse each operation in a disposable copy and restore it. Verify installed table equality and GND 0.8.0 generation.

## 5. Goal
After successful manual work the next ordinary turn resumes automatic reporting with zero extra driver observations. Both reviewer clients preserve their answer even without optional measurement.

## 6. Design
|Capability|Index queries|Decision|
|---|---|---|
|Journal|restore manual activation completion / driver session check|Adapt coders.capture. Reuse private_lock, check_phase and coders.usage.|
|Proof|phase entry attestation / roadmap worker proof|Read commits.check and milestone.preview. git grep found adopt_implementation and attestation. Preserve their ownership.|
|Review|launch independent reviewer / review subprocess journal|Reuse review.rounds and launch consent. Guard the optional capture_review path.|
|Distribution|installed plugin parity / build plugins|Reuse plugins.build, plugins.parity and the installed compatibility fixture.|

Add usage_capture.py restore with the same repo, journal, milestone, phase, harness, session and completed ID as the final check. Keep check read-only. Use the private lock. Revalidate the completed observed implementation run against project, worktree, session, current activation and latest applicable driver. No open implementation on that worktree, including another session. Match the saved opt-in for this project. Remove only the matching manual override. No stale run can release a different activation. No changes to runs or evidence. Do not infer user opt-in from a manual journal. Missing, invalid, replaced, superseded, interrupted or unobserved proof cannot switch modes. Retrying must be safe.

The manual guide owns ordering. Only after successful final checks and accepted completion, including native or governed attestation and record acceptance and any roadmap proof consumption, invoke restore for a prior automatic setup. The journal command enforces binding and usage, not the external owner gate. Leave supervisor state alone. No changes to worker, controller, native attestations or supervised journal readers.

For optional --usage-journal require the documented separate arm --role review with an explicit milestone for that worktree and project. A phase label is required for phase credit. No fallback to an implementation assignment. Maintain the separate authenticated launch route. Update synthetic fixtures that previously relied on an implementation role, retaining coverage of both acceptance and refusal.

## 7. Decisions
|ID|Question and cost|Ruling|
|---|---|---|
|D1|Guard a distinct final operation. Plain arm --auto could replace an intervening assignment. A check with side effects would invalidate repeatable proof reads. | delegated (auto=true) approved 2026-12-28 |
|D2|Require the documented review role for optional journal capture. A plain driver journal loses implicit review measurement and keeps the result with visible setup_unavailable. | delegated (auto=true) approved 2026-12-28 |
|D3|Keep acceptance ordering in manual instructions. The private journal cannot authenticate an external record. Never switch controller journals. | delegated (auto=true) approved 2026-12-28 |

## 8. Tests
Exercise both plugins on beast-3 in disposable worktrees. Repeat completed reads twice before restoration. Verify automatic to manual to automatic with replayed counts, next role unknown, stale check refusal even after re-arm, intervening and competing assignments, pending drivers, failed or interrupted turns, retries and manual-only prior mode. Check native, governed and worker ordering in installed guidance, unchanged public attestations and repeated public completion where supported. Use synthetic reviewer clients in both installed packages for both harnesses. Check answer, coverage, exact bindings, marker, 3702285b null, unarmed, implementation-only and explicit role. Require no fabricated unknown review row and preserve required refusals. Retain phase 2 F2 as an executable regression. Require installed reversal and restoration of both rules. Retest compatibility, phase 1 controls, activation and existing scoped launches.

```sh
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_capture.py::test_automatic_reporting_restoration
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_capture.py::test_automatic_attribution_reviews
```

dvt-verification {"driver":"codex","slow":{"command":"bash devtools/ci_local.sh parity","trigger":"after installed behavior changes and at close on beast-3","reason":"Focused offline parity for the two installed packages"}}

Require exit 0 with nonempty assertions, generated checks, export comparison, strict index and workflow, installed parity, staged and range replay, local and cumulative reach, independent diff review and refactoring review.

## 9. Out of scope
No setting, launcher, live journal, worker, external publication or delivery changes. The earlier unsupported edited binding forms remain outside the version matrix.

## 10. Size
dvt-estimate {"source":[180,800],"tests":[140,500],"fixtures":[2,60],"generated":[180,900]}

## 11. Approval instrument
Gate on the prose and independent expectations above. No comparison trials configured.
