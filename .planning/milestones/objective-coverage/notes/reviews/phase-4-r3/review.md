All SHA-256 values in the brief match. I approve: the roadmap evidence check and both close outputs now name the unjudged outcomes, and the one remaining gap I found does not block.

I ran no test. On the clean `5ed49dec` checkout on `beast-3` (`/private/tmp/obj323-green`) I ran two in-memory replays, the dispatcher's read-only reader, the plugin build check and the index check; the worktree stayed clean.

## Findings

**F1: Hardening, does not block. A dependent phase accepts a prerequisite with unjudged outcomes and its output does not name them.**
`skills/phase/process-phase/scripts/milestone_state.py:1370`, `:1378`, `:1681-1693`; `phase_verification.py:672`.
- **What is wrong.** `approval_at` replays each prerequisite with `prior.completion()` and keeps the proof in `self.prerequisites`. `observe` merges `proof.details` only for the requested phase when it is recorded. For an open dependent phase it prints status and bindings and nothing from its prerequisites.
- **Consequence.** `status`, `start`, `attest` and `complete` on a later phase treat a version 1 prerequisite as verified in the same shape as a judged one. Each outcome is still named by the prerequisite's own `complete` and by `attest-close` and `close`, so none goes unnamed across the milestone.
- **Reproduce.** I ran `Milestone(..., "phase-4").state(HEAD)` in memory at `5ed49dec`. It returned `active`, and `prerequisites["phase-3"].details["unjudged_outcomes"]` held the six outcomes. That the phase 4 command output has no key for them is from reading `observe`, not from running it.
- **Suggested class.** Defer it with round 2 F3 to the follow-up to dev-tools#323.

## What I checked and found true

- **The roadmap change.** `roadmap_replay` returns `command_output(verification=result)` and `cmd_evidence_check` merges it, so `verification` holds the same receipt as before and the list sits beside it. Live roadmap `complete` still returns the bare receipt under `verification`.
- **Its callers.**
  - `roadmap_verification` has two callers: `evidence-check` (replay) and `complete` (live).
  - `completion()` has four: `observe`, `close_check`, the prerequisite walk (F1) and the multi-milestone dispatcher (`process-roadmap/scripts/roadmap.py:351`).
  - `render_md` prints every key, so the default Markdown output shows the list too.
- **The dispatcher does not reach the branch.** I ran its `_native_snapshot` on this milestone's phase 3 with the candidate scripts. Its read-only hook refused at the plan binding with `BAD_PREREQUISITE … native-read`. By reading, every `milestone-phase/3` approval needs the same temporary-file judgement, so none is accepted there.
- **This repository's phase 3.** A full in-memory `completion()` at `5ed49dec` gave:

  | Phase | Format | Result |
  |---|---|---|
  | phase-1 | milestone-phase/2 | complete, no list |
  | phase-2 | milestone-phase/2 | complete, no list |
  | phase-3 | milestone-phase/3 | complete, `unjudged_outcomes`: auto-close, continuity, coverage-replay, evidence-replay, installed-scope, standing-check |

  This confirms the round 1 F2 ledger note, for which round 2 found no retained log.
- **The brief's two failure claims.**
  - `obj323-red-1.log`: both `roadmap` cases fail with `KeyError: 'unjudged_outcomes'` at `tests/test_objective_repairs.py:173`. The `obj323-red` checkout lacks only the roadmap change.
  - `obj323-mut-1.log`: both `completed` cases fail with the same error at `tests/test_objective_coverage.py:1335`. The `obj323-mut` checkout removes `check.unjudged_outcomes = unjudged` from the four plugin copies.
- **Green logs at the head.** `obj323-gr.log` has 10 passed in 72.52s and `obj323-gu.log` has 1 passed in 2.30s. Both were written about a minute after the checkout moved to `5ed49dec`.
- **Attestation bytes.** The close test asserts the key is absent from the committed attestation and that `closed["verification"]` equals it.
- **Corrected ledgers.**
  - Round 1 F1 and F4 are deferred with a target.
  - Round 2 F1 and F2 are fixed at `99dcb790`, which holds the code and tests they cite.
  - Round 2 F3 is deferred, and the skill guides are outside the approved paths.
  - Every product file in the diff is inside the approved paths.
- **Pins and generated files.**
  - `AUTO_CLOSE_SHA256` and `AUTO_CLOSE_DEPS_SHA256` recompute to the committed values (16 dependencies).
  - The five copies of each script are identical and both `phase_tool.sha256` files hold the digest.
  - `build_plugins.py --check` exited 0.
  - `components_index.py --check --no-cache` exited 0.
- **Standing check.** The change since round 2 adds no pattern, split or literal branch, and `phase_tool.py` changed only in `cmd_evidence_check`.
  - Matcher tried: the replay condition (`proofs.keys() == set(assigned)` and no `entry`), on this repository's phase 3 through the full replay above.
  - By reading only: a judged report and the roadmap legacy exemption return no `report_judged` key. An empty, linked or directory report path is refused or judged, never skipped.
- **GND-first and reuse.** The decision owner is still `StageSnapshot.results`. `command_output` is the one place the list is added, and no second judge or new rule appears.

## What I could not check, and why

- **Any test run, including the three long close tests.** The session is read only. The new assertion at `tests/test_objective_coverage.py:955` sits inside `test_spec_coverage` and no retained log shows it run. `obj323-smoke3.log` predates commit `99dcb790` by 45 seconds, so I cannot tie it to a revision.
- **F1 through the real command.** `milestone status` needs an installed plugin and routing.
- **The owner's approval of round 3 and of the accepted limit.** Both appear only in the brief. `phase-4-ruling.md` still says the review budget is two rounds.
- **`evidence/phase-4/verification.json`.** It names head `79cfe8b6` and round 2. The product changed at `99dcb790`, so it must be recorded again before `attest`; by reading, `inspect` refuses it as stale until then.
- **A roadmap phase with no verification selection.** `evidence-check` does not replay its objective evidence. The diff does not touch that path, so I did not pursue it.

VERDICT: APPROVE
