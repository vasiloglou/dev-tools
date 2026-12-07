# Phase 3 · Register and replay Python safety contracts

**Status — delegated approval (auto=true), 2026-12-07.** See the [spec ruling](../008-phase-3-spec.md).

## Provenance and obligations

Milestone C3, §§0, 2, 3, 5, 6 and 9, and the Phase 1 contract IDs.

| Obligation | Testable discharge |
|---|---|
| A one-line helper change selects a contract | Compare immutable named Git endpoints and match both sides of edits, moves and deletions against declared watched paths |
| Preserve accepted expectations | Execute the base-pinned pytest node, fixtures and collection inputs against candidate product bytes; distinguish attempted weakening from unverified execution |
| Protect the baseline and report uncertainty | Base policy supplies accepted rule choices. A candidate-only approval can never enable weakened expectations. Missing or stale required evidence is explicit |
| Stay usable outside a milestone | Run the standalone command with two Git revisions and the project test Python from a disposable project |
| Preserve an intentionally amended contract | A protected base record approves exactly one transition for one contract and pins the old and proposed effective inputs |

## Standing design rules

**Observe the public outcome.** Tests call the public CLI and assert case outcomes and actual exit. **Keep decisions and evidence recoverable.** A result binds revision, command, policies, test runtime and actual files. **Qualify each claim.** Advisory findings and missing verification remain visible. Follow the seven project rules: focused regressions accompany any script change; rebuild and bump changed skills; trace each wording change to a changed behaviour; keep project roots and policies out of shared code; exercise both generated plugin copies; take any command capture from a run; update the documentation page with the new CLI and manifest.

## Goal

When a relevant helper changes, the public runner selects and runs the correct accepted case. Required regressions and unapproved changes exit 1. Required cases that cannot be verified exit 2. Report deliberate first adoption as a trial. A valid run with no selected cases exits 0 and reports a zero count.

## Design to settle at the phase gate

- Reuse the commit-checks Git blob and path primitives and the existing reachability snapshot delivery boundaries. Reuse `Snapshot` from reach_evidence.py and the immutable commit and merge-base primitives from reach_gate.py. Add `python_contracts.py` to `commits.check`, with standalone delivery. Recorded reuse searches: `468a57733d5e42a999f10f18ab314678` and `1fe53240afd3440eb378d316a43a2d99`.
- The proposed version 1 manifest at `.devtools/python-safety.json` names each stable case ID, owner, human purpose, stable pytest node, watched files or directories, trusted test and fixture inputs, optional dependency pins, and advisory or required policy. Keep named collection inputs under the same base-pinned contract as the case.
- The trusted runner independently checks that all input paths are repository-relative regular data, uses one Git object view per source snapshot, and runs an explicit pytest node with an isolated home and no project environment variables. The executing code is still subject to the consuming project's test sandbox.
- A candidate-only config or fixture edit that can weaken a required selected case exits 1 if the trusted replay runs. Copy accepted collection settings, conftest and fixtures to the candidate test snapshot before running. Compare base and head inputs and report the differences separately from the replay result.
- An approved target-branch fixture change invalidates old evidence and requires a new successful run. A missing interpreter, missing case, skipping, unavailable paths, exceeded harness deadline or an incomplete run cannot satisfy a required obligation.
- Results include the base and head revisions, policy identity, effective fixture and collection digests, runtime identity, duration and typed case dispositions. Treat user-provided prior results as recovery hints in this phase. Phase 4 owns durable checkpoint selection and trusted inheritance.

## Decisions

Proposed public command: `python_contracts.py compare --repo PROJECT --target TARGET --head HEAD --python TEST_PYTHON [--prior REPORT] [--inspect]`. Resolve a unique merge base. `--inspect` calculates selection and reports stale or unverified evidence without running product code. Candidate-only reports do not satisfy selected obligations.

Manifest v1 uses `version`, `contracts` and optional `amendments`. Each contract uses `id`, `owner`, `promise`, `nodeid`, `watch`, `inputs` and `required`. A base-approved amendment names `id`, `prior` and `replacement` effective-input digests. Verify the exact transition before using replacement expectations. A candidate-only amendment grant confers no authority. For first adoption, verify the candidate policy in trial mode and retain findings without treating the candidate as the protected base.

Materialize runtime products from the candidate Git view and accepted test inputs from the trusted input revision in a disposable project directory. Select `pytest.ini`, `pyproject.toml`, `setup.cfg`, `tox.ini`, `.pytest.ini`, and ancestor conftest files from the accepted Git tree when present. Candidate-only additions at those locations count as changes. Use an explicit test node and prevent ambient pytest config or plugin loading from changing collection. The runner treats a test assertion as a violation, and a process timeout or a missing, skipped, errored or uncollected case as unverified. An expected product timeout is asserted by the registered case. Use the stable Phase 1 IDs in the corpus. Use the existing snapshot as a reader as long as it can retain regular-file modes and present separate product and test roots safely.

## Tests and verification selection

Cover a changed leaf, watched helper, unrelated edit, fixture edit, protected-base fixture adoption, rename and deletion, attempts to skip through pytest configuration, missing interpreter, uncollected case, stale receipt, valid receipt, evidence-only change, an actual failed assertion and an approved fully pinned transition. Exercise first adoption, disabled repo, and the project’s installed test interpreter. Pin positive and negative expected exits in a corpus and name affected consumers. Package and check both generated copies.

## Deferred from this phase

Phase 4 owns workflow integration, branch hand-off, historical checkpoint trust, protected target configuration and agreement across the public workflow boundaries.

## Size and approval instrument

Estimate 200–350 source lines plus focused tests. Choose the final snapshot and pytest reuse before locking the implementable design. Use a corpus-first delegated approval with fixed node IDs and expected exits.
