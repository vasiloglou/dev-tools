All 269 SHA-256 values in the brief match, and `diff.patch` omits only the four earlier patches, as the brief says. I found no blocker in the round 4 repairs; two non-blocking findings follow. Nothing under review was executed on any host, so every statement here is from reading and hand traces.

## Findings

F1: Hardening, by reading. The observed command can write its own witness calls, and the guides do not name this route. `skills/phase/process-phase/scripts/objective_witness.py:140-144` and `:158-161`; `phase_tool.py:2353-2365`; limits text at `references/plan.md:626-638`.
- **What is wrong:** `run_command` puts the hook directory first on `PYTHONPATH` and afterwards reads every `*.calls` file in it. `witness_calls` checks only field types, the approved path and entry, ordering and uniqueness.
- **Breaking input:** the test file takes `os.environ["PYTHONPATH"].split(os.pathsep)[0]` and writes `x.calls` there with two JSON lines naming the approved path and entry, with intersecting `start` and `finish`.
- **Predicted result:** `observe` prints those lines as calls, and a simulated live-overlap or live-effect item is backed with no call to the entry.
- **Expected:** refusal, or a stated limit.
- **Why it differs from the stated limits:** an independent reviewer who repeats `observe` reproduces the forged calls, unlike a hand-edited witness. It is deliberate forgery of the same kind as the forged code identity, caught only by reading the command.
- **Direction:** name it beside the code-identity limit, since the process must be able to write its own log.

F2: Completeness, by reading. No focused check runs the `sys.monitoring` recording path end to end. `objective_witness.py:18-46` against `:48-60`; `tests/test_objective_witness.py:20` and `:193-213`; `.github/workflows/gates.yml:169`.
- **What is wrong:** the recorder tests start the child with `sys.executable`, and the focused command pins Python 3.11, which has no `sys.monitoring`. Threads, the child process, coroutines and `test_only_outermost_entry_counts` therefore exercise only the profile path.
- **What covers the other path:** one mock test of the `DISABLE` returns. Only the manual full matrix runs 3.14 (`gates.yml:193`); the automatic PR check runs 3.11.
- **Consequence:** the round 4 change to `start` is unproven on the path every project on Python 3.12 or newer will use. I found no record of such a run in the milestone folder.
- **Reproduce:** run `tests/test_objective_witness.py` once on `beast-3` with `--python 3.14`. My reading predicts exit 0.

## What I checked and found true

- **Accidental routes.** I found no way for honest serial or simulated work to reach `execution` or `positive-overlap` outside the stated limits.
- **Ancestor test, both paths (`objective_witness.py:87-98`).**
  - Recursion, mutual recursion through a helper and re-entry through a callback are suppressed; the `f_back` chain survives C calls.
  - A generator started inside an outer call stays suppressed when resumed after the outer returns. A directly awaited coroutine is suppressed.
  - Threads have their own stacks. A fork clears `active`, and an inherited frame's return writes nothing on either path.
  - Exceptions, cancelled coroutines and closed generators are never written as completed calls.
  - Monitoring callbacks cannot fire events for themselves, so `target`, `start` and `finish` do not recurse.
- **`assign` terminates and is complete.**
  - Each restriction strictly shrinks the choices of the first unmet group, and a restricted group stays met, so depth is bounded by the number of groups.
  - A feasible assignment survives the restriction at its latest start, or at its consumer's start for a dependency.
  - A reported overlap or order is always recomputed on the distinct calls picked.
- **Shared timing test.** `timing_met` is the only owner for witnessed rows. `assign` returns producer then consumer after the reversal, and `witnessed_observations` relies on that order. A live-effect row has exactly one item, so it never blocks the search.
- **`gaps_found` case.** `test_gap_draft_without_plan_set` covers both histories and asserts that plan review is still required. Legacy exemption still needs a committed approval, and `check_legacy_stage` still refuses a context with objectives.
- **Guides.** The new limits appear in both guides, both pages, the template and all generated copies. The template's pointer resolves to an existing heading.
- **Copies and pins.** The five copies of the witness module share one hash, as do those of `phase_tool.py`, and the `phase_tool.sha256` pin equals it.
- **Matchers tried, by hand:**
  - `assign`, dependency: calls 0→10, 1→2, 3→4 give producer 1→2, consumer 3→4.
  - `assign`, two dependency rows over calls 1→2, 3→4, 5→6, 7→8 with one producer window 5–8: both rows ordered after restricting at 7.
  - `assign`, two overlap rows with whole-run windows over 0→10, 1→9, 20→25, 26→30: exactly one row gets overlap, never both.
  - `matching`: a displaced call with index 0 is handled.
  - `start`: the cases listed above.
- **Not raised, the spec allows it.** Two generator or coroutine calls interleaved on one thread count as overlapping from first entry to final completion. `test_suspension_and_unwind` asserts this. The guides do not say it.
- **Style, no finding.**
  - "If the entry starts a worker that calls it again, both calls count" is false for an eager asyncio task, which starts on the creator's stack and is suppressed. That fails closed.
  - When one outcome in a group sharing a command, path and entry lacks a call, every outcome in the group is reported as missing execution.

## What I could not check, and why

- **Any execution.** The brief forbids it on every host, so both findings and the proofs above are predictions.
- **Search cost.** The search is exponential in the number of outcomes sharing one command, path and entry. I could not time an input.
- **This phase's own evidence.** `phase-3-spec.md` still declares `dvt-proof` version 1 with no entries, so the live evidence check will refuse it until the proof is renewed. A renewed row will also need an entry that runs from the committed source path; I did not check whether `test_scope_at_close` does that or runs only installed copies.
- **Generated output and hosted checks.** I compared hashes but did not run `build_plugins.py --check`, the parity runner or the focused selector, and observed no PR checks.
- **Parts read lightly.** Outside the round 4 repair I relied on the earlier rounds for the scope-ruling logic, workflow, release export, reach scripts and the `.planning/reviews/pr-*` archive.

VERDICT: APPROVE
