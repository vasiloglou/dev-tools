# Phase 1 · Fix and preserve two public failure paths

**Status — delegated approval (auto=true), 2026-12-06.** See [the corpus and spec ruling](../003-phase-1-spec.md).

## Provenance

Based on C1 and sections 0, 3, 4 and 9 of the [approved milestone baseline](python-safety-contracts-plan-approved-baseline.md), draft SHA-256 `85cd7e9d16919ba826f74f2b74ebbca3e05d521af60dc8447231ef06ccbbba8f`. The observations below were taken on 2026-12-06 using Python 3.13.15 at `314499028d906e3ef41633959ef3b7af95fc7f5d`. The recorded revision identifies the source exercised during the observations. The spec was reviewed as an uncommitted draft and amended after [plan review](reviews/plan-r2/review.md).

## Obligations

| Source | Phase obligation | Discharged by |
|---|---|---|
| Plan C1 and section 9 | Observe the failures and their controls through the two ordinary commands. Show red on the pre-fix source and green on the repair. | Cases S1–S4 and R1–R4 below. |
| Plan section 0 and the owner's fresh-session requirement | A successor can recover the original failure, expected outcome, owner and executable test. | Preserve IDs `sync.receipt-input` and `reach.report-publication` with the regression tests and cite them in the phase record. Phase 3 registers those same IDs. |
| Current receipt readers, exit conventions and installer | Respect historical receipt formats, current success paths and delivered command layouts. | Design and controls S3, S4, R3 and R4. |
| Project contribution and release rules | Pair each script repair with a regression test and update the delivered plugin and relevant page. | Standing rules and verification selection below. |

## Standing design rules

| Rule | Application to this phase |
|---|---|
| Observe the public outcome | Check process exit, stderr and filesystem state. The report command already returns the desired error code in R1, so the directory assertion must detect the defect. |
| Keep decisions and evidence recoverable | The spec binds each ID to a reason and a public test. Record baseline and repaired outcomes with their revisions. |
| Qualify each claim | These observations concern receipt decoding and output publication. A subprocess without a local timeout is a candidate for the later liveness trial. |
| A script change comes with a test | Exercise `sync.py` in `tests/test_sync.py` and `reach_gate.py` in `tests/test_reach_gate.py`. |
| The plugins are rebuilt, and released under a new version | The reach gate ships inside a shared skill. Use `python3 devtools/release_plugins.py bump`, regenerate the component index and check the built copies during execution. |
| A wording change says what prompted it | The truncated receipt and abandoned report file motivate the public error/cleanup descriptions. |
| Shared skills stay general | The shipped reach command cleans up its own output for any project. The sync receipt contract belongs to the sync CLI. |
| Both agents read the same file | Exercise the delivered shared commit-checks entry for both workflow plugins. |
| Captures on the site are real output | If a capture changes, run the repaired command on the corresponding fixture and use its actual output. |
| The page that describes it is updated too | Update the relevant CLI and reachability guidance in [Adopting dev-tools](../../../../docs/adopt.html). |

## Goal

A damaged receipt produces an actionable path-specific diagnostic and exit 2. Failure to write a reachability report preserves the previous destination and removes the invocation's temporary file. The combined focused pytest command exits 0 on the repaired tree.

## Design

| Capability | Search and existing evidence | Decision |
|---|---|---|
| Read a sync receipt and report a CLI input error | Current searches `read_json` and `receipt decode`, checked against all `read_json` callers in `devtools/sync.py`. Earlier index receipt [e293780488434130a2ed449248524870](../../../../.devtools/components/receipts/e293780488434130a2ed449248524870.json) locates the owning component. | Adapt `sync.copies`. Reuse `read_json(path: Path) -> dict`, the existing `SyncError` and `main(argv=None) -> int` error boundary. |
| Publish a JSON report in an installed verifier | Current searches `write_atomic` and `temporary publication`, followed by source inspection of `reach_gate.main`, `reach_adopt.atomic` and `sync.write_atomic`. Earlier index receipt [8c20156202374d5b8c0096f137ff2bbf](../../../../.devtools/components/receipts/8c20156202374d5b8c0096f137ff2bbf.json) locates `commits.check`. | Adapt the existing output block in `commits.check`. Reuse the sibling cleanup pattern while respecting the standalone delivery list, close-before-replace order and existing report permissions. |

**Receipt input.** The observed command was `python devtools/sync.py check --project DIR --receipt-only`. With `{"files":{}}` it exited 0. With the bytes `{"files":` it exited 1 with a `JSONDecodeError` traceback. Both invocations preserved the input. Route receipt reads through a small `read_receipt(project: Path) -> dict` in `devtools/sync.py` that delegates to `read_json` and translates malformed JSON and invalid UTF-8 into the existing CLI error with the path and a useful cause. Preserve the existing treatment of a missing receipt and older valid receipts. Apply the reader in `plan`, `cmd_apply`, `cmd_check`, the survey inventory reader and `unit_marks`. Keep the receipt read outside the best-effort `SyncError` catch in `unit_marks` so malformed receipts get the same exit 2 through survey and compare. The journal and settings continue through their current readers. Use existing exception propagation for programming errors.

**Report publication.** With `--output` naming an existing directory, `reach_gate.py pr` exited 2, retained the directory and left one extra regular file alongside it. Both revision arguments named the same pre-policy commit `e8a08fc66fcb11b91cdd3c46d2256863f9997e4a`, so the real CLI exercised report publication without requiring GND. In a separate injected replacement failure, the previous report bytes survived and one temporary file remained.

Keep `main()`'s public arguments and report encoding. Once the temporary path exists, the invocation owns it through serialization, close and replacement. Remove that path on failure, including a failed write before replacement. Keep mode `0600` on POSIX for both new and replaced reports. In phase mode the existing Git report ref is updated before file publication. Record that interaction as a separate recovery risk for phase 4, which must test an advanced ref with missing report bytes as unverified. Keep the original destination intact on a failed replacement. Cleanup applies only to the temporary name created by this invocation. Inspect the installer's delivery list before sharing a helper across modules. [Report publisher](../../../../skills/commit-checks/scripts/reach_gate.py) · [Existing atomic writer](../../../../skills/commit-checks/scripts/reach_adopt.py) · [Delivery list](../../../../skills/commit-checks/scripts/install.py)

## Decisions

| ID | Proposed ruling | Cost or alternative the owner can choose |
|---|---|---|
| D1 | Give decode failures on receipt reads the existing input-error exit 2 and name the path. | Keeping exit 1 would continue to conflate an unreadable receipt with a completed check that found drift. |
| D2 | Give the publisher responsibility from temporary-file creation through successful replacement. | Preserving failed intermediates for diagnosis would need an explicit opt-in path and retention contract. |
| D3 | Start with these two case IDs. Inspect other schema errors and real subprocess deadlines in later phases. | Adding nested receipt schema validation here would require a historical compatibility corpus and a broader spec. |

All three rulings are proposed.

## Tests and verification selection

| Case | Stimulus and expected public observation |
|---|---|
| S1 | Truncated receipt through `sync check --receipt-only`. Exit 2, stderr includes the receipt path and `invalid JSON in sync receipt`, with no traceback, original bytes intact. |
| S2 | Invalid UTF-8 through the same command. Exit 2, stderr includes the receipt path and `invalid UTF-8 in sync receipt`, with no traceback, original bytes intact. |
| S3 | A valid empty file map exits 0. Use the receipt shape at `e8a08fc` with `source`, `files` and no `shipped` for the legacy fixture. Run `check --source SOURCE --as-is` with matching managed bytes, and assert exit 0, the expected file inventory and the older-receipt reporting path. A missing receipt follows the existing exit 2 path. |
| S4 | A valid receipt describes a managed file whose bytes changed. Exit 1 and identify the drift. Separately use `sync apply --dry-run --as-is --source SOURCE --project DIR` with the existing source/project fixtures and a truncated receipt. Expect exit 2, the receipt diagnostic and unchanged project bytes. Run malformed receipt through `survey` and `compare` with valid source and project fixtures and check the same exit and diagnostic. |
| R1 | Use the real PR command with an existing directory as output. Exit 2, directory and sentinel bytes survive, zero extra files in its parent. |
| R2 | Inject a replacement error with a previous regular report present, and separately a write error before replacement. Each invocation exits 2, preserves the original bytes, and leaves zero temporary files. |
| R3 | Write to a new output path and replace a previous report successfully. Exit 0 on the disabled-policy fixture, emit readable JSON with the expected values, with mode `0600` on POSIX, and leave the destination as the only report file. |
| R4 | Invoke the delivered gate on the directory case and on a valid destination. Expect the R1 and R3 results from installed copies. |

Use the real CLI for the primary reproduction and controls. Inject errors only at the I/O operation where a deterministic OS failure is otherwise difficult to arrange. Use stable pytest node IDs in the corpus answer file. Run S1, S2, R1 and each R2 variant separately against the pre-fix source with those exact node IDs and require exactly one collected and failed case per invocation. S1 must fail the exit assertion with actual exit 1 and the original traceback in its captured output. S2 must fail the exit assertion with actual exit 1 and a UnicodeDecodeError traceback. R1 and both R2 variants must fail the directory inventory assertion with one extra file after exit 2. Assert that each R2 injection ran at its intended I/O boundary on both revisions. The healthy controls must stay green on both trees. Retain commands, exits, original assertion output, interpreter identity, source revision and accepted test digests in `notes/phase-1-baseline.md` for phase 2.

| Selection | Command or evidence during execution | Inputs and invalidation |
|---|---|---|
| Run | `uv run --no-project --python 3.13 --with pytest python -m pytest tests/test_sync.py tests/test_reach_gate.py -q` on the repair, expected exit 0. Run the newly named cases against the pre-fix source first, expected pytest exit 1. | Sync reader, report publisher, helper, tests, fixture setup and interpreter. Review affected readers if any shared behaviour changes. |
| Run | `python3 devtools/build_plugins.py --check`, then `uv run --no-project --python 3.13 --with pytest python -m pytest tests/test_plugins.py tests/test_commit_install.py -q`, expected exit 0. | Generated plugin contents, installer payload, public entry points and supported layouts. |
| Run | Project strict component-index and applicable staged, range and phase reachability checks from [project rules](../../../../.devtools/project.md#gates), expected exit 0 on the completed change. | Source, rebuilt copies, project policy, staged tree and target. |
| Cadence | Configured full CI matrix at milestone close. | The phase claims the two focused behaviours and their delivered consumers. |

## Deferred from this phase

Phase 2 owns candidate detection. Well-formed but invalid receipt shapes and decode failures in journal or settings readers are future input cases. Empty objects and arrays can currently look missing, and `{"files":[]}` can raise an attribute error. Phase 3 owns registration and evidence freshness. The subprocess and heap-retention workload examples belong to phase 5.

## Size

Planning estimate of 15–35 changed source lines and 65–120 test lines across the two commands, excluding generated copies and documentation. Record actual size during execution.

## Approval instrument

The proposed oracle is cases S1–S4 and R1–R4. At phase entry, prepare the small fixture corpus under this milestone's `notes/phase-1-corpus/`, with inputs and invocation instructions in its entry README and expected outcomes in a separate answer file. Before product edits, the owner gate binds those bytes, the regression test files and relevant fixture and collection inputs by SHA-256, with one node ID per variant mapped to its assertions and applicable baseline result. Changing an accepted assertion or input requires an owner amendment and a new baseline check. The current draft supplies the observed baseline and proposed outcomes.
