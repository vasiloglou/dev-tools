All SHA-256 values in the brief match, so this review reads the bytes it names. I request changes for one reason: the roadmap workflow replays a version 1 phase without a report and its output does not name the unjudged outcomes. The statement about start and attest is true in the code, and judged and legacy completions keep their result.

I ran no test, because the session is read only. I read the code, read the retained logs on `beast-3`, and ran two in-memory probes on the clean `79cfe8b6` checkout there (`/private/tmp/obj323-green`, same script hashes).

## Findings

**F1: The roadmap replay reaches the new branch and its output omits the unjudged outcomes.**
`skills/phase/process-phase/scripts/phase_verification.py:823`, `:834`; `phase_tool.py:10352-10363`; `milestone_state.py:653-656`; `tests/test_objective_repairs.py:165-172`.
- **What is wrong.** `roadmap_replay` calls `check.inspect(...)`, which fills `check.unjudged_outcomes`, then returns the bare receipt. It never calls `command_output`. `cmd_evidence_check` puts that receipt under `verification` and returns only `phase`, `cited`, `unsupported` and `verification`.
- **Consequence.** For a roadmap phase completed under 0.3.21 to 0.3.26 with version 1 proofs and a verification selection, `evidence-check --phase NN` returns the same shape as a judged phase. The roadmap workflow has no close that collects the list later, so no output ever names these outcomes. The base refused this input with "missing committed … objective-results.json".
- **Why it matters here.** The ledger rejects round 1 F1 because "the output now names the unjudged outcomes". That holds for the milestone workflow only.
- **The test does not look.** The `roadmap` case asserts `not done["unsupported"]` and the attestation bytes. Only the milestone case asserts `unjudged_outcomes`.
- **Reproduce.** Read only, not run. In `test_completed_version_one_replay[dvtm-roadmap]`, add `assert done["unjudged_outcomes"] == ["comparisons", "proposals"]` after line 166; it will raise `KeyError`.
- **Class.** This blocks the claim as the brief states it. A ruling that limits the claim to the milestone workflow would also settle it.

**F2: Completeness. No test shows close output naming an unjudged outcome.**
`phase_verification.py:663`, `:672`, `:694`, `:718`, `:756`; `tests/test_objective_coverage.py:1062`, `:1327`.
- **What is wrong.** The only close assertions are that judged phases lack the key. No case runs `attest-close` or `close` on a milestone that holds a version 1 phase replayed without a report.
- **Consequence.** None observed. By reading, `close_check` collects the list from every phase and both close commands print it. Deleting line 694 would pass every test.
- **Reproduce.** `grep -n unjudged tests/*.py` gives three lines; one is positive, and it is the milestone `complete` case.

**F3: Completeness. No skill text names `unjudged_outcomes` or tells the driver to report it.**
`skills/phase/process-phase/references/plan.md:417-419`; `skills/milestone/process-phase/SKILL.md:206-207`; `skills/milestone/process-milestone/SKILL.md:280`; `notes/reviews/phase-4-r1/FINDINGS.md:18`.
- **What is wrong.** The ledger says "the maintainer is told at close". The key appears only in a JSON envelope, and the only prose that names it is the component note in `.devtools/components/COMPONENTS.md`.
- **Consequence.** With `auto=true`, a driver following the close step has no instruction to pass the list to the owner.
- **Reproduce.** `grep -rn unjudged skills docs --include='*.md'` returns nothing.

## What I checked and found true

- **The statement holds in both workflows.**
  - Milestone `start`: `state()` refuses version 1 when no start checkpoint exists or an amendment is pending (`milestone_state.py:1511-1516`).
  - Milestone `attest`: it always inspects the live head, so `stage_results` reads the proofs with `current=True` and refuses before anything is published (`milestone_state.py:1524-1535`).
  - Roadmap: plan approval, `check --objective-evidence`, `complete` and live verification all use a live snapshot and refuse.
  - The only non-live callers are milestone replay at the parent of the record commit and roadmap replay at the parent of the landing.
- **Every release required a verification selection at start.** Tags 0.3.21 and 0.3.24 and `origin/main` (0.3.26) all hold that rule, so no `milestone-phase/3` completion skips the replay.
- **Milestone output cannot omit an outcome.** The branch returns every assigned outcome or none. `observe` merges the completion details for every action on a recorded phase.
- **Attestation bytes are unchanged.** `inspect` builds the same receipt and replay still requires `raw == encode(expected)`. `governed.py:429` and `roadmap.py:1222` read the committed bytes with an exact field set, so the mark had to stay out of them.
- **Judged and legacy results are unchanged.** A committed report skips the branch. Format 2 phases have no stage check, and the roadmap legacy exemption returns no mark.
- **Matcher probe (`proofs.keys() == set(assigned)` and no `entry`).** Run on this milestone's phase 3 at evidence revision `cde7c3cb09`:

  | Input | Result |
  |---|---|
  | Version 1, six proofs, no report, replay | six outcomes, `report_judged: False` |
  | Same proofs with `current=True` | refused, renew message |
  | Version 2 with `entry`, no report | refused, missing report |
  | Version 1, one proof removed | refused, missing report |
  | Version 1 proofs against a phase with no outcomes | refused, proof IDs must match |
  | Version 1, live snapshot | refused, missing report |
  | Version 1 with a committed invalid report | refused in the judged path |
  | One row with `entry`, the rest without | refused, missing report |
  | Version 1 row with `entry`; version 2 row without | refused by the reader |
  | Version `1.0`, `true`, `"1"`; duplicate `version`; `entry` null | refused by the reader |

- **Real released writer.** `released_completion` runs `25e15a31` (0.3.26) through start, attest and complete in the milestone workflow and through approval and complete in the roadmap workflow, on both plugins. That release has no report check and does write roadmap objective bindings, so both cases reach the branch.
- **Pins and copies.** I recomputed `AUTO_CLOSE_SHA256` and `AUTO_CLOSE_DEPS_SHA256` at `79cfe8b6`; both match. The five copies of each script are identical and both `phase_tool.sha256` files hold the digest.
- **Logs on `beast-3`.**
  - `obj323-green-1.log`: 10 passed in 53.59s, the replay test.
  - `obj323-green-2.log`: 1 passed in 2.40s, `test_case_runner`.
  - `obj323-red-1.log`: both `completed` cases fail with `KeyError: 'unjudged_outcomes'` at `b5170c65`.
  - `obj323-smoke2.log`: 4 cases passed in 72 s. It is dated 11:27, before commit `6b998b17`, so I cannot tie it to a revision.
- **Parallel gates.** `tests/test_objective_coverage.py` changed since round 1 only by one extracted helper and two assertions. My reading of `run_cases` and the three case lists agrees with round 1.

## What I could not check, and why

- **Any test run, including the three close tests.** Read only. The two new "not in" assertions for judged phases sit inside those long tests and have run only in the smoke script.
- **F1 by execution.** It needs a roadmap fixture, which writes files.
- **The candidate's `complete` and close on this repository's phase 3.** The full replay writes a temporary packet and runs GND. I ran only the branch itself. I found no retained log for the ledger's note that the candidate reports phase 3 complete.
- **Candidate `start` and `attest` on a version 1 phase.** No test drives either command. Sibling commands exercise the same two functions.
- **Releases 0.3.22, 0.3.23 and 0.3.25.** Their tags are not in this clone.
- **`modules/skills.md`, `verification.json` and `build_plugins.py --check`.** I did not regenerate or run them.

VERDICT: CHANGES_REQUESTED
