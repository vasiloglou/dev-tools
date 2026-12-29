# Review of PR #322 at `0fbd3697` against `245bee81`

Both named digests match (`diff.patch` `ed709d35…`, `pr-322-r2-target.json` `2c8c6397…`). Everything below is from reading; I ran nothing except the two `shasum` checks, so each result is inferred and needs the driver to reproduce it on beast-3.

## 1. Findings

**F1 (hardening, fitted matcher): a `word::skill` token in ordinary prose is treated as a workflow command.**
- **Where:** `skills/coders/scripts/usage_capture.py:226-230`, and the same lines in both plugin copies.
- **What:** `tail.lstrip(":")` makes any `word:skill` or `word::skill` token reserve the turn, wherever it sits in the prompt. `components` and `coders` are common module names in Rust and C++ paths.
- **Input:** on branch `topic` with one eligible approval for `reader` / `phase-1`, submit `Refactor crate::components to drop the cache`. Also try `Fix the import of ui::components::Button`.
- **Expected:** `("reader", "phase-1")`, since C30 says unmarked mid-sentence mentions stay eligible for branch credit.
- **Inferred:** `(None, None)`, project only. `workflow_request` returns `"components"`.
- **Reproduce:** add those prompts to `round_three_scope_case` beside `Explain review-pr: four findings`. The tests only cover `foreign:{name}` and `dvtp::{name}` as deliberate reservations.

**F2 (hardening, integration): 16 new test cases read a PR-branch commit from Git by SHA.**
- **Where:** `tests/test_usage_capture.py:2963`, `:3095`, helper at `:3008-3014`.
- **What:** `historical_capture_pair` runs `git show 3702285b…:<script>`. That commit is an early head of this PR, not a commit on main.
- **Consequence:** if the PR is squash-merged, or the branch is deleted and pruned, the 4 review cases and 12 hook-compatibility cases (`null` and `raw-null`) fail with `CalledProcessError` on main. Those 12 include the four rollback controls.
- **Gap:** `CONTRIBUTING.md:148-158` lists other revisions that must stay reachable; `3702285b` is not named anywhere outside tests and `.planning`.
- **Reproduce:** `git merge-base --is-ancestor 3702285b 0fbd3697`, then run the two tests in a clone that holds only the intended merge result.
- **Decision for the owner:** merge with a merge commit and record the revision in `CONTRIBUTING.md`, or vendor the two historical scripts as fixtures.

**F3 (completeness): review capture changes for checkouts that never opt in.**
- **Where:** `usage_capture.py:2008-2020`; changed assertion at `tests/test_review_tool.py:4618`.
- **What:** at base, an optional review launched with `--usage-journal` against a journal armed for implementation was measured (`observed`, when a driver journal was present and the reviewer was not `agy`). At head it reports `setup_unavailable` and records no review usage.
- **Why it matters:** C1 frames the PR as opt-in. This path changes for manual-only users, who see review usage disappear from reports with only a `run.json` field to show it.
- **Status:** the change is recorded as intended (`005-phase-3.md:69`) and the skill text says so. It deserves a line in the PR description and release note.
- **Reproduce:** run `test_delegated_launch_review_routes` with `with_driver` true at both revisions and compare `usage_capture`.

**F4 (hardening, known residual, guidance gap): an orphaned open implementation row blocks `restore` indefinitely.**
- **Where:** `usage_capture.py:783-784`, `:821-825`; a turnless end event does not close a numbered run (`:1043-1061`).
- **What:** `restore` refuses while any open implementation row exists for the worktree, from any session or earlier assignment. The message says "wait for every open implementation turn to stop".
- **Status:** already ledgered and deferred as phase-3-r2 F1, and noted at `006-close.md:147`.
- **New part:** none of the shipped guidance (`skills/coders/SKILL.md`, the milestone `process-phase/SKILL.md`, `verify.md`) mentions the case. An agent following "Stop on failed or stale proof" stalls with no named way out.
- **Related:** `arm --auto` releases the same manual assignment with no proof at all (`:587-588`), so the restore guards are advisory rather than enforcing.
- **Reproduce:**
  1. `arm --auto`, then arm manually.
  2. Submit in session B and never stop it.
  3. Run a measured turn in session A.
  4. `restore` exits 1 on every retry.

**F5 (hardening, policy question): branch credit reads working-tree files, not committed history.**
- **Where:** `usage_capture.py:395-445`.
- **What:** the milestone tool validates approvals at a Git revision (`milestone_state.py:1062-1120`) and requires that the registered branch tip has not moved. The hook accepts any on-disk approval whose digests match the current plan and spec.
- **Input:** an untracked `phase-1-approval.json`, plan and spec naming the current branch. This is exactly what the `automatic_unit` fixture writes; it never commits.
- **Inferred:** phase credit. The same holds for an abandoned, unclosed milestone whose branch name is later reused.
- **Expected under C7 ("insufficient trustworthy evidence"):** unclear, so this is for the owner to rule on.

**F6 (style): decisions outside the declared model.**
- `SCOPE_RULES` is labelled "Generated from" the model, but no builder produces it; one test ties the two together, and the model sits in `.devtools/`, outside the product.
- Three decisions are not in the model:
  - the marker-precedes-assignment refusal (`:811-814`);
  - the governed or legacy selection (`:786-799`);
  - the literal `coders` / `components` exception (`:244`).
- No observable failure found.

## 2. Checked and found true (by reading)

- **Paired packages (C1, C34):** source and both plugin copies of `usage_capture.py` are the same blob (`1c3ac06c`). `PLUGIN_VERSION` and both `plugin.json` files say 0.3.14.
- **Routing (C2–C8):** named, pre-spec, completed-target, multi-phase, competing-milestone, detached-HEAD and inexact-request outcomes follow from `automatic_scope`, `branch_scopes` and `unique_scope`.
- **Marker storage and migration (C9–C11):**
  - the marker lives under a separate `automatic` key;
  - a null binding is read in place and migrated on arm;
  - the base writer produces `scope: milestone` with a null milestone, which the reader's `inconsistent scope binding` check rejects;
  - an in-flight run keeps the assignment stored on its row.
- **Restore (C12–C14):** it takes the lock, calls `check_phase`, and writes only on success. A stale run ID does not match the current activation. The governed skip, later-admission, failure and interruption paths behave as described.
- **Review binding (C15–C16):** `review_binding` requires an explicit manual `review` role and matching project. Review rows add no driver observations.
- **Model (C17–C19, C35):** the model has nine operations and their readings equal `SCOPE_RULES`.
- **Test counts (C20–C28):** 4, 4, 26, 8, 1, 28, 52, 4 match the parametrizations.
- **Accounting (C29, C33):** automatic rows carry role `unknown` and basis `worktree`, so `scope_totals` counts no driver observation, and `check_phase` cannot match them.
- **Branch evidence (C31):** the branch comes from `symbolic-ref HEAD`. Unrelated approvals are filtered before their progress is read.
- **Planning root (C32):** root conflicts, absolute paths, parent segments and symlinks all fail to project only.
- **Structured inputs:** the name and phase grammars equal `NAME` and `PHASE` in `milestone_state.py:21-22`. The approval and progress fields match what that tool writes.

**Matchers traced, with inputs:**

| Matcher | Input | Inferred result |
|---|---|---|
| `_SCOPE_COMMAND` | `process-phase 2 other.` | Inexact, project only |
| `_SCOPE_COMMAND` | `process-phase 02 other` | Inexact, project only |
| `_SCOPE_COMMAND` | `process-phase 2 auto=true` | Inexact, project only |
| `_SCOPE_COMMAND` | `process-milestone auto` | Names milestone `auto` |
| `workflow_request` | `crate::components` (mid-sentence) | Workflow (F1) |
| `workflow_request` | `+/dvtm:process-phase 2 other` | Prose |
| `workflow_request` | `"components": [` | Prose |
| `workflow_request` | `components:` at start | Workflow |
| `workflow_request` | `https://x.test/dvtm:review-pr` | Prose |
| `workflow_request` | `user@dvtm:review-pr` | Prose |
| `scope_record` | `003-phase-1-repair.md` | Absent |
| `scope_relative` | `.planning/` | Rejected |

## 3. Could not check

- **Execution:** no tests, hooks or GND validation were run, so every expected-versus-inferred pair above is unconfirmed.
- **Native hook delivery:** I did not verify what `prompt` text Claude Code or Codex actually passes for slash, dollar and at-sign commands, or whether a session end carries a turn ID.
- **Git facts:** whether `3702285b` is an ancestor of the head, and which merge method main uses.
- **Cost per submit:** `rev-list --max-parents=0` walks full history on each prose submit that finds a matching approval; I could not time it on a large repository.
- **Known residual not re-examined:** a manual binding without `project` or with extra keys stops capture silently (phase-2 F1, deferred).
- **Not read:** generated docs beyond the diff hunks, the components index changes, and `reach-evidence.json`.

No blocking defect found by reading. Settle F2 before choosing the merge method.

VERDICT: APPROVE
