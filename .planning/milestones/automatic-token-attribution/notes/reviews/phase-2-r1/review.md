# Review: automatic-token-attribution phase 2, round 1

Static read only: nothing was executed, and I did not compute the SHA-256 values, so I cannot confirm I read the bytes the brief names. I did not open the `review.md` or `FINDINGS.md` already in the round folder.

## Findings

F1. (hardening; blocking if any release wrote this form) `skills/coders/scripts/usage_capture.py:506-509` — `binding_kind` accepts a manual binding only with exactly the keys `project`, `milestone`, `phase`, `role` (plus optional `activation`) and a 64-hex `project`.
- **What changed:** the baseline hook accepted any truthy entry (`diff.patch:1055-1057`) and read `.get("project")` (`diff.patch:1086`). Now `capture_binding` returns `None` for any other shape, and the hook, `issue_probe` and `start_run` treat the worktree as unarmed (lines 939-941, 862, 765).
- **Impact:** a manually armed worktree whose binding lacks `project`, or carries an extra key, silently stops recording after the upgrade. No run and no orphan event are written, `probe` answers "arm this worktree before probing it", and an optional review reports `setup_unavailable`. This contradicts "Manual assignments survive" in plan §4.
- **Evidence the form is supported:** the reader still admits runs with no project (`usage_accounting.py:639-640`). The 0.3.10 `arm` does write `project`, which is why the matrix does not see this.
- **Reproduction (driver):** write a private journal `{"version":1,"runs":[],"worktrees":{KEY:{"milestone":"fixture","phase":"phase-1","role":"implementation","activation":"2026-12-01T00:00:00+00:00"}}}` and send one `UserPromptSubmit` through the candidate hook. Expected, as at `8270ae67`: one open run. Predicted: journal unchanged.
- **Not verified:** whether any released `arm` wrote a binding without `project`; that needs `git log`.

F2. (completeness) `tests/test_usage_capture.py:2783-2801, 2890-2891` — no test fails without the changed `start_run` guard (`usage_capture.py:763-766`).
- **Why:** `compatibility_review` arms with the candidate, so the key is absent from `worktrees`, and the baseline `if not config: return None` gives the same `setup_unavailable`.
- **Impact:** the case the guard exists for is unproven: an unscoped review on an unmigrated `3702285b` null binding. On the baseline lines that state starts a review run from the null binding and labels its rows `explicit_binding` with no milestone, which plan §4 forbids ("Never emit invented explicit bindings").
- **Narrow coverage:** the review check runs only for candidate, marker, codex, and line 2788 arms with the source `CAPTURE` script, not the installed copy (spec §4).
- **Reproduction (driver):** in a disposable copy restore the three baseline lines and run the compatibility selector; predicted exit 0. Then add the case: `3702285b` `arm --auto`, then an optional `--usage-journal` review. Expect `setup_unavailable` and journal bytes unchanged.

F3. (style, no wrong outcome found) `usage_capture.py:527-533, 545, 569` — the three `automatic_binding` facts have one source.
- `journal_state` is `"supported"` exactly when `binding_kind` is not `None`, and `opt_in` is `binding is not None` (or the `automatic` flag in `arm`). Whenever `binding_kind` is `"automatic"` the other two follow.
- Deleting either condition from `SCOPE_RULES` changes no outcome for any input. A non-dict `automatic` map reads as `opt_in="no"`, never as an unsupported journal.
- The `opt_in` reversal at `tests/test_usage_capture.py:3211-3218` shows the table is consulted, not that three facts are observed.
- Manual precedence (lines 540-541, 765) is decided in code outside the model, though spec §4 names it as the opposite example.

## Checked and found true

- **0.3.10 skips the marker.** Its hook returns when the key is absent from `worktrees` (`.planning/reviews/pr-322-r1/diff.patch:926`). Candidate `arm --auto` stores under `automatic` and pops the manual key (lines 571-577). The skip is before the transaction, so nothing is rewritten.
- **Manual activity and valid observations survive.** `usage_accounting.py` is untouched by this diff and by the phase 1 diffs, and `read_capture_state` ignores unknown top-level keys. An old manual `arm` over a marker leaves both, and manual wins (lines 538-541).
- **Legacy null.** It is read as automatic in place; hooks never move it. Only `arm` migrates it, and activation is preserved. `check_phase`, `_other_worktree_open`, `delegated_scope` and `launch_parent` still require `role == "implementation"`, so neither the null form nor the marker satisfies them.
- **Hook under lock.** The binding is re-resolved inside the transaction and scope is recomputed only when it changed. Stop and orphan handling use the locked binding; frozen run labels are not rewritten.
- **Review setup.** With the marker only, optional unscoped review falls through to an unmeasured run with `setup_unavailable` (`review_tool.py:1105-1115`). A launch-scoped review stops, and the failed transaction writes nothing.
- **GND wiring.** The model operation and `SCOPE_RULES["automatic_binding"]` agree by reading; both table-equality tests include the new rule. All three script copies carry the same hunks.
- **Matrix.** 2 plugins × 2 harnesses × (2 clients × 3 states + 1 control) = 28 cases. The control returns early in its own journal and asserts import exit 0, then replay exit 1.
- **Docs.** Each new sentence in the three skills and two pages matches a code path above.
- **Matchers tried, by reading:** the `binding_kind` key-set against a binding without `project` (F1) and with an extra key; `SHA.fullmatch` against `project_identity` (64 hex, fine); `delegated_time` against `now()` (timezone-aware, fine); `SLUG` and `PHASE`, which are `arm`'s own validators.

## Could not check

- **File hashes and every exit code:** static review only.
- **Git objects `245bee81` and `3702285b`:** not readable without git. The 0.3.10 lines come from the PR 322 diff, and I did not see its `arm` body directly.
- **`gnd validate` and generated-table equality** under the pinned GND, plus the parity digests, component index and reach replay.
- **Actual client hook delivery:** not assumed.

VERDICT: CHANGES_REQUESTED
