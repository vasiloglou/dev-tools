**Review of phase 3 (`33ee4de0..97cc056c`): approve, with four non-blocking findings**

Static read only: I executed nothing and computed no hashes, so every reproduction below is for the driver on beast-3. Line numbers are in `skills/coders/scripts/usage_capture.py`.

## Findings

F1. Hardening: an orphaned open implementation row blocks `restore` for good (lines 783–784, 821, 824–825).
- **What is wrong:** `open_drivers` counts every open implementation row on the worktree, from any session, assignment or activation. Only an end event or a new submit from the same harness and session closes a row (lines 1027–1033), and `skills/coders/SKILL.md:62` says a row can stay open after a client exits.
- **Consequence:** every retry exits 1 with "wait for every open implementation turn to stop before restoring", and there is no turn to wait for. The checkout stays in implementation mode.
- **Scope mismatch:** `check_phase` (716–719) and `_other_worktree_open` (611–613) only reason about the current activation.
- **Status:** this is r1's "related limit". The code matches spec §6 as written, and fd11009a neither narrows it nor documents a way out.
- **Reproduction:** in `test_automatic_reporting_restoration[legacy]`, before `arm --auto`, arm another milestone and send `UserPromptSubmit` from a `dead-session` with no stop. Run the rest unchanged; the final `restore` exits 1 where the scenario expects 0.

F2. Hardening: in governed work, `restore` refuses a proof the governed final check still accepts (lines 803–806).
- **What is wrong:** a later unadmitted prompt that ends failed, interrupted or superseded becomes `latest`. A later completed one is skipped.
- **Owner's rule:** `check_phase(final="governed")` (749–750) and `skills/commit-checks/SKILL.md:659-662` only let an entered run replace the admission, so attest still succeeds on the same run.
- **Consequence:** one Esc or `StopFailure` in the administrative turn after acceptance makes `restore` exit 1 for good. The guide says "Stop", so later ordinary turns keep landing as implementation rows of the finished phase.
- **Status:** the guide documents the refusal and `later-failure` / `later-interrupt` assert it, so this is a design question for the owner. The choice is to skip such rows as completed ones are skipped, or to document the exit.
- **Reproduction:** run `later-interrupt`, then one ordinary turn. Its row has role `implementation` for `reader` / `phase-1`.

F3. Completeness: the legacy half of the r1 F1 repair is prose that no test pins (`tests/test_plugins.py:2246-2248`).
- **What is wrong:** the "Finalize from a terminal outside hooked prompts…" paragraph is the whole repair for legacy work and the review-journal rule. The guidance test asserts only phrases from the paragraph before it.
- **Consequence:** dropping that paragraph from any of the 15 guide files fails no check.
- **Reproduction:** delete the paragraph from `plugins/dvtm/skills/coders/SKILL.md` in a disposable copy; `test_automatic_attribution_guidance` should still exit 0.

F4. Style: the unborn-branch fallback has no test and needs a newer Git than the project states (lines 788–798).
- **What is wrong:** it calls `git show-ref --exists`, which I recall arriving in Git 2.43; `skills/coders/SKILL.md:25` states 2.36.
- **Consequence:** on an older Git with an unborn branch, `restore` exits 1 with a raw `Command '[…]' returned non-zero exit status 129` that names the worktree path. It fails closed.
- **Reproduction:** none run. Acceptance needs a record commit, so guided use cannot reach this branch.

## Checked and found true

- **r1 F1, governed:** fixed in code. Later completed, unadmitted, same-binding rows are skipped; an open row, a later admission and a replaced run refuse. The real governed fixture covers a same-session administrative turn (open refuses, stopped releases).
- **r1 F1, legacy:** the code is unchanged, so any later hooked prompt still refuses for good. It is closed by the guide alone, which matches the brief's ordering rule; see F3.
- **r1 F2:** `renew_activation` is in the model and in `SCOPE_RULES`, and `arm` consumes it through `scope_verdicts` (571–577). The marker is now validated by `binding_kind` and project. The `role-switch` scenario reverses `role_change` in the installed copy and restores it.
- **r1 F3:** the mode comes from `ls-tree HEAD` on the policy path, the same rule as `phase_verification.py:82`. A governed run without entry refuses in both the synthetic and the real fixture. `phase_tool.py:9144` also treats a policy only on the target as governed, but `governed.py:671-675` refuses entry until the branch is reconciled, so I found no consequence under the guided order.
- **r1 F4:** unchanged, and no concrete defect found. Two more guards overlap in the same way: the "marker does not precede" refusal (811–814) is unreachable through the CLI, and the binding-mismatch arm of the governed `latest` is shadowed by `check_phase`.
- **Replacing assignments:** an intervening `arm`, a plain `arm --auto`, and re-arming the same assignment after either all change the activation, so `check_phase` refuses the old run.
- **Review binding:** `capture_review` needs a manual binding with role `review` and a matching project. A missing journal is refused before any directory or lock is created, and `review_tool.py:1105-1117` still runs the plain reviewer.
- **Restore mechanics:** `check` stays read-only, and `restore` holds the private lock, removes only `worktrees[key]` and refuses a second call. The three `SCOPE_RULES` entries match the model condition for condition, with no signal names shared with other operations.
- **Standing check:** the product change adds no regex, split or second parser.
  - Policy lookup: the non-empty `ls-tree` test is the idiom the existing owners use. Traced with a missing path (legacy) and a directory or unsupported policy at that path (governed, refuses).
  - `reverse_scope_reading`: each of its three patterns occurs exactly once in the source, because the call sites use keyword form.
  - `guide.index`: test-only.

## Could not check

- SHA-256 of the listed files, every test exit, GND 0.8.0 validation, the plugin build and parity, and the reach and component-index regeneration: nothing was executed.
- F1 to F4 and the Git 2.43 claim rest on reading and recall only.
- Live hook delivery: no claim.
- Other tests in the suite that may depend on the old optional-review or activation behaviour: I searched `--usage-journal` callers and found none left unadjusted, but only the focused tests are known to have run.

VERDICT: APPROVE
