# Review of PR #322 at `3702285b`

Both file digests match the brief and the checkout is at the pinned head. I read the source and ran no tests or project code. The only thing I executed was the two prompt patterns and the dict-view subset expression, copied into standalone Python on beast-3. I did not open the existing `review.md` or `FINDINGS.md` in the round folder.

## 1. Findings

**F1 (blocking). The `dvtp:` prefix is not an invocation, so the dvtp package misattributes.** `skills/coders/scripts/usage_capture.py:177-182`
- Both patterns accept only `(?:dvtm:)?`, yet the change ships in dvtp too, and `plugins/dvtp/skills/coders/SKILL.md:76` promises "including the plugin prefix".
- Run on beast-3: `/dvtp:process-milestone reader` and `$dvtp:process-milestone-phase 2 reader` match neither the exact pattern nor the guard. The `/dvtm:` control matches both.
- Consequence (by reading): the prompt is treated as ordinary and goes to branch matching. With one open approval for `reader/phase-1` on the branch, `/dvtp:process-milestone-phase 2 other` is credited to `reader/phase-1`, and `/dvtp:process-milestone reader` gets phase credit where milestone credit is expected.
- Reproduce: in `test_automatic_commands_are_per_turn_and_never_driver_evidence`, add `("/dvtp:process-milestone reader", "reader", None)`; expect a failure with `(None, None)`. For the misattribution, approve `phase-1` as in the first new test, then submit the prompt `/dvtp:process-milestone-phase 2 other`; expect `("reader", "phase-1")`.
- The tests only use `/dvtm:`.

**F2 (blocking). `arm --auto` with an older hook still installed writes rows the report refuses.** `usage_capture.py:212-229`, base `annotate`
- The automatic binding sits in `worktrees[key]` with `milestone: None`, so a 0.3.10 hook treats the checkout as armed. Its `annotate` writes `scope: "milestone"` with `milestone: None`.
- `validate_observations` (`usage_accounting.py:1646-1649`) then raises "inconsistent scope binding".
- Consequence: import or report fails for every window containing those rows until the journal is repaired by hand.
- The skew is a documented state: the stable pair keeps the previous pair running after an interrupted update (`skills/coders/SKILL.md:321`). The only guard is the sentence "Verify the active hook release supports this mode" (`SKILL.md:72`), with no command.
- Reproduce:
  1. `git show 245bee81:skills/coders/scripts/usage_capture.py > $T/old/usage_capture.py`, and copy `usage_accounting.py` beside it.
  2. Run `arm --auto` with the head script.
  3. Send a submit and a stop with a valid Codex trace through the old script's `hook`.
  4. Run head `usage_accounting.py import`, then `report --rollups`.
- Storing the automatic binding where an old hook sees "unarmed" would remove the hazard.

**F3 (blocking for C5). Restoring automatic mode after a manual assignment is not enforced.** `usage_capture.py:223-229`, `skills/coders/SKILL.md:76`
- A manual `arm` overwrites the binding, and nothing records that automatic was the selected mode.
- `skills/milestone/process-phase/SKILL.md:465-481`, the skill that actually arms, is unchanged and says only "Arm again on each phase or worktree switch".
- Consequence: after the final `check --completed`, every later ordinary turn is credited to the finished phase as `implementation` with `explicit_binding`, and counts in `driver_observations`.
- Reproduce: `arm --auto`; `arm --milestone reader --phase phase-2`; submit, stop, `check --completed`; then submit any ordinary prompt. Expect the run to carry `reader`, `phase-2`, `implementation`.
- The last assertion of the third new test already shows the manual binding persists.

**F4 (completeness, needs the owner's ruling). A named, open milestone still falls to the project total.** `usage_capture.py:180-182, 199-205`
- `process-phase 3 reader` with a plan but no `phase-3-spec.md` yields `(None, None)`. This is the harvest and spec turn of every phase. C2 says project only "when no milestone can be selected safely", and here one can.
- `/dvtm:process-phase 2 reader\n\nkeep the diff small` hits the guard and returns project, even with a unique open approval on the branch.
- The first case is pinned by the test tuple `("process-phase phase-9 reader", None, None)`, so it is deliberate; it contradicts the claim's wording, not the test.

**F5 (completeness). The site pages are not updated.** `docs/coders.html:130`, `docs/token-accounting.html:192`
- Both describe arming and neither mentions the automatic mode. The standing rule "The page that describes it is updated too" is not discharged.

**F6 (hardening). Reviewer capture in an automatic checkout is mislabelled.** `usage_capture.py:1580`, `428-432`
- `start_run(..., "review")` copies the automatic binding, and `annotate` emits `scope: "project"` with `scope_basis: "explicit_binding"`.
- Consequence: review usage is always unassigned, even with one open phase, and the row claims a binding that does not exist. It still counts in `observed_helpers`.

**F7 (completeness, low). The planning folder is hardcoded.** `usage_capture.py:163, 187`
- The code uses `.planning`, while `phase_tool.py:114, 1211` reads `planning_dir` from settings.
- A project with another planning folder gets `(None, None)` for `process-milestone reader`. It fails safe.

**F8 (style). The model declares only the uniqueness rule.**
- Undeclared policies in code: an exact invocation overrides branch and approval evidence, an approved but unstarted phase counts as open, and a named phase needs a spec.
- The model-control test calls `unique_scope` directly. The probe precedent (`tests/test_usage_capture.py:2606-2619`) drives the CLI.
- Two milestones on one branch is tested only in `unique_scope`, not through the hook.

## 2. Checked and found true

- **C1, freeze through stop.** The scope is written on the run at submit (`606-607`), and stop reads the run, not the binding. A re-arm in either direction leaves open runs alone.
- **C2, uniqueness.** `unique_scope` returns the milestone only for several phases and nothing for several milestones. Closed milestones, completed phases, paused or stale progress, and changed plan or spec all drop out.
- **C3.** The manual CLI behaves as before (`--role` still defaults to `implementation`), and the unarmed early return is kept. `check_phase`, `driver_coverage`, `scope_totals` and `launch_origin` all require `implementation`, so automatic runs cannot supply driver evidence.
- **C4, packaging.** Both plugin copies of `usage_capture.py` are byte-identical to the source, both `plugin.json` files say 0.3.11, and `SCOPE_RULES` equals the model's preconditions.
- **Matcher against the real writer.**

  | Matcher | Compared with | Result |
  |---|---|---|
  | Record glob `NNN-phase-N.md` | `milestone_state.latest` | Same rule |
  | Close glob `NNN-close.md` | `milestone_state` close check | Same rule |
  | Decision strings | `DECISIONS` | Equal |
  | Progress actions | `ACTIONS` | Consistent, including amendment pending |
  | `SLUG`, `PHASE` | `LABEL`, `PHASE` in `usage_accounting.py` | Identical |
  | `removesuffix("-approval.json")` with `phase-1-old-approval.json` | `PHASE.fullmatch` | Rejected, by reading |
  | `expected.items() <= approval.items()` with a list and a dict value | Real receipts carry `paths` and `dependencies` | `True`, run on beast-3 |

- **Other prompt inputs run on beast-3.** All behave as documented except the `dvtp:` cases in F1: `process-phase 2 reader.`, `process-phase reader 2`, `Process-milestone reader`, `/dvtm:start-milestone reader` and `process-roadmap-phase 2`.
- **Privacy and error handling.** No prompt text reaches the journal. Symlinks, oversized files and bad JSON fail closed to project.

## 3. Could not check

- The three new tests, `build_plugins.py --check`, the reach gate and the `adoption --verify` replay: nothing was run.
- Whether GND 0.8.0 accepts the model. Its shape follows the reliable-delivery phase 1 model.
- What `prompt` a live Claude Code or Codex submit hook carries for a slash or `$` skill invocation. Every test payload is synthetic.
- CRLF checkouts: the hook hashes working-tree bytes, while receipts bind committed blobs.
- The state of the required macOS PR checks.
- One limit of branch matching in this repository: only 12 approval files are tracked across 59 milestones. Here it will rarely fire, so ordinary prompts will mostly stay unassigned.

VERDICT: CHANGES_REQUESTED
