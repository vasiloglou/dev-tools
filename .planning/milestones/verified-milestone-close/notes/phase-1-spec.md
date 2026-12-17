# Phase 1 — Report a verified milestone close on resume

## 1. Status

On December 17, 2026 the owner approved the simplified architecture for [#176](https://github.com/vasiloglou/dev-tools/issues/176). This amendment supersedes the duplicate verifier design at 4d771bb1. The original plan ruling, phase ruling, test observations and reviews retain their original scope and digests. See [the owner instruction](auto-intake.md).

## 2. Provenance

The [amended plan](verified-milestone-close-plan.md) governs this revision. The prior gate and corpus describe the earlier implementation. The amendment keeps the five-commit example and replaces tests of duplicate verifier internals with tests of the verifier boundary.

## 3. Obligations

| Source | Obligation | Discharge |
|---|---|---|
| #176 reproduction, plan §§1–4, O1 | Prove resume on each revision and both planning roots in both clients | §5, §6 output, T1 |
| #176 evidence, §§2, 4, 6, O2 | Distinguish historical closure from incomplete, changed, reopened and superseded evidence | §6, T2–T4 |
| #176 authority, §§0, 4, 6, O3 | Preserve revision binding, privacy, read-only behavior and resource ceilings | §6 and T4–T5 |
| §§3–5, O4 and CONTRIBUTING plugin rules | Shared implementation, isolated delivery, upgrades, compatibility, pin review and documentation | §6 surfaces, T6–T7 |
| §§7–10 and record 001 | Bound execution, provenance, close question and review scope | §7 decisions, §8 evidence, §9 exclusions |
| [Earlier routing sweep](../../automatic-workflow-routing/notes/close-sweep.md) | Live Claude guard and installed rehearsal coverage remain with the maintainer. The trailing-heading follow-up remains separate. | T5–T6 establish offline behavior only. Repeat this boundary in the record. |

dvt-obligation {"id":"O1","producer":"phase-1","consumer":"phase-1"}

dvt-obligation {"id":"O2","producer":"phase-1","consumer":"phase-1"}

dvt-obligation {"id":"O3","producer":"phase-1","consumer":"phase-1"}

dvt-obligation {"id":"O4","producer":"phase-1","consumer":"phase-1"}

## 4. Standing rules

| Rule | Binding |
|---|---|
| Observation only | Only the submit handler consumes completion. Compare actual guard responses in T5. |
| Evidence before inference | T2–T4 require a valid introduction and continuous evidence. Uncertainty withholds the object. |
| One portable reader | Keep the installed prompt.py self-contained. Exercise plugin and sync in T6. |
| A script change comes with a test | T1–T5 cover the reader and T6 mutates the installed behavior and checks the parity runner. T7 checks the size limit and rebuild. |
| The plugins are rebuilt, and released under a new version | T7 prepares a local bump and rebuild. Tagging remains separate. |
| A wording change says what prompted it | Cite #176’s indistinguishable unknown results in the change rationale. |
| Shared skills stay general | Derive the planning root and workflow from the existing receipt. No dev-tools-specific milestone names or owner policy in the reader. |
| Both agents read the same file | T1 and T6 compare both actual commands and deployed bytes. |
| Captures on the site are real output | Use narration unless a retained run supplies exact output. Check any capture in T7. |
| The page that describes it is updated too | T7 covers adoption guidance and the milestone page. |
| Every feature ships in both plugins | Test success and refusal for each isolated provider and each client. Preserve both transitional maps and review the inventory. |

## 5. Goal

Report the original close after corrections and maintenance in both clients. Omit uncertain completion. Never revive phase authority.

## 6. Design

### Native close

Keep a single authority. The installed milestone close command first runs the existing verifier. After success it atomically stores a private, versioned receipt outside the repository. Bind it to the resolved worktree, planning root, original close revision, record, digest, evidence paths and accepted residual count. Derive the count from the verified question sweep. The receipt grants no authority. A cache failure must never convert a refused close into a verified one or break an otherwise valid close.

On an existing checkout, after cloning, or after losing the receipt, use the installed milestone refresh-close action with the milestone and terminal phase. Locate the unique close introduction and run the same verifier through the historical Checkout there. Do not reset the checkout or treat later corrections as a new close. Until verification succeeds omit native completion. Never execute project code or refresh during prompt submission.

### Resume and continuity

Keep phase and guard logic independent. On unknown milestone phase, inspect bounded first-parent history from pinned HEAD. Stop at the newest milestone event. Allow unrelated maintenance and consecutive, single-file, append-only close-records corrections with a successful command and the original record path and SHA-256. Omit completion on unsupported history, ambiguities, altered or reverted evidence, dirty relevant files, reopening, a successor or changed HEAD. Validate the receipt and evidence against the immutable close. Recheck the workspace before reporting. No free-form text enters the output. Keep the existing 1.75 s timer and 2 KiB output ceiling.

### Legacy compatibility

Only support the documented owner-approved record format for the issue example. Require a scoped close commit, matching trailer and header, a successful command, and a separate owner ruling on the exact cited canonical plan and its digest. Reject native markers and conflicting evidence. Never reinterpret failed native proof as a legacy approval. Keep the record reference with unknown residual count. Earlier AB2 text has no authority.

### Receipt contract

Use ~/.local/state/dev-tools/close-v1/<key>.json. The key is SHA-256 of the filesystem bytes of the resolved worktree root, a NUL, planning path, a NUL and the full ASCII close commit. Use a private directory, atomic publication and a regular owner-only file. The JSON object contains revision, record (repository-relative), sha256, evidence (repository-relative paths from verified close citations), and count (integer residuals). Reject unsafe paths. The hook derives output paths and never emits the receipt contents. Use the original evidence versions at the pinned commit. Keep native verification out of the hook.

## 7. Decisions for the owner gate

D1 keep the issue sequence and existing unknown phase semantics. D2 only the verifier issues native receipts. D3 refresh is an explicit historical read with no workflow transition. D4 legacy residuals retain a reference and unknown count. The owner approved this architecture.

## 8. Tests and verification selection

dvt-verification {"driver":"codex","slow":{"command":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k verified_native_close","trigger":"At milestone close on beast-3 with focused tests only","reason":"Focused routing tests and installed parity cover phase work. The installed providers exercise native verification and historical refresh."}}

Run only focused tests on beast-3. T1 covers the existing verified_close_resume example. T2 checks legacy ruling, missing proof and corrections. T3 exercises both installed providers with verified_native_close, cache loss and refresh. T4 covers changed evidence, successor, reopening and workspace dirt. T5 compares guard behavior. T6 checks delivery with verified_close selectors. T7 checks generated readers and production line count. Record commands, exits and limitations. No reviewer invocation.

## 9. Out of scope

No full suite, execution admission changes, release, or new native interpretation of historical decisions.

## 10. Size

dvt-estimate {"source":[250,499],"tests":[350,800],"fixtures":[0,100],"generated":[500,1500]}

Measure production additions as in plan §9. The upper bound is mandatory.

## 11. Approval instrument

The [owner amendment](auto-intake.md) authorizes implementation and local commits. Earlier rulings continue to describe their original revisions only.
