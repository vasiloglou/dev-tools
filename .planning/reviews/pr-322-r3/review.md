# Review of PR #322 round 3 at `36bf3113` against `245bee81`

All five named digests match. The base equals the main tip in `pr-322-r3-target.json`, so main has not moved. I ran nothing except the `shasum` checks, so every result below is inferred from reading and needs the driver to reproduce it on beast-3.

The round 2 blocker D1 is repaired for the case it named, and I found no new blocking defect. One claim is false at this head (C33), and four repairs leave a residual with a concrete input.

## 1. Findings

**F1 (completeness): the claims no longer describe the head.**
- **Where:** `devtools/PLUGIN_VERSION:1` and both `plugins/*/.claude-plugin/plugin.json:3`.
- **What:** C33 says both packages are 0.3.14 candidates; the head says 0.3.15.
- **Also:** C34 links the round 2 model and says nine operations. The installed `SCOPE_RULES` now has 17, from `model.orm.yaml` (9) and `context.orm.yaml` (8).
- **Also:** none of C1 to C35 covers the four behaviours added since round 2: project isolation, the committed-snapshot rule, `check --abandon-open`, and module references.
- **Consequence:** a reader of the PR gets the wrong version and no notice of a new journal-mutating command.
- **Reproduce:** read the two files; compare with the PR body.

**F2 (hardening, fitted matcher): the module-reference repair misses two legal code references.**
- **Where:** `skills/coders/scripts/usage_capture.py:305-312` and `:326-333`, and the same lines in both plugin copies.
- **Setup:** branch `topic` with one committed eligible approval for `reader` / `phase-1`.

| Input | Expected | Inferred | Why |
|---|---|---|---|
| `Why does $crate::components::Button fail in the macro?` | `("reader", "phase-1")` | `(None, None)` | `$` makes `marker` "explicit", so `module_reference` does not apply |
| `components::Button is broken` | `("reader", "phase-1")` | `(None, None)` | a leading skill name with a colon fails `ordinary_noun` |

- **Basis for expected:** the shipped text says "Code references such as `ui::components::Button` remain ordinary prose."
- **Reproduce:** add both prompts beside the two existing ones in `test_automatic_branch_snapshot` (`tests/test_usage_capture.py:3851`). The tests cover only the two round 2 examples.

**F3 (hardening): a lost turn from an earlier activation cannot be found through the documented path.**
- **Where:** `usage_capture.py:844` and `:849-852` (`check --runs`), against `:946-948` (`restore`).
- **What:** `restore` refuses on any open implementation row for the worktree and project. `check --runs` lists only rows matching the current binding, including its activation. `--abandon-open` needs the run ID.
- **Reproduce:**
  1. `arm --auto`, then `arm --milestone reader --phase phase-1`.
  2. Submit in session `lost` and never stop it.
  3. `arm --milestone reader --phase phase-2`, then run a measured turn in session A.
  4. `restore` for phase-2 exits 1 and names `--abandon-open`.
  5. `check --phase phase-1 --session lost --runs` exits 1 with "arm the implementation worktree".
  6. `check --phase phase-2 --session lost --runs` prints `[]`.
- **Expected:** some command lists the orphan's ID.
- **Inferred:** the ID is only readable from the private journal. With the ID, `--abandon-open` with phase-1 arguments succeeds and `restore` then exits 0.
- **Same effect:** a role change on the same phase, because it renews the activation.

**F4 (hardening, for the owner to rule): an uncommitted edit or deletion can narrow credit.**
- **Where:** `usage_capture.py:512` (the scan walks working-tree files) and `:546-553` (a snapshot mismatch skips the approval).
- **Reproduce:** commit eligible approvals for `reader` `phase-1` and `phase-2` on `topic`. Prose earns `("reader", None)` per C6. Append a space to `phase-2-approval.json`, or delete it, without committing.
- **Inferred:** `("reader", "phase-1")`.
- **Expected:** unclear. The text says edited approvals cannot establish credit, and that a local deletion cannot reopen a committed pause or completion. Here a local change to one approval establishes phase credit for another.
- **Also:** the same input turns C7's competing milestones from project only into a credited phase.
- **Context:** round 2 already dropped a competitor whose spec digest was stale, so this may be the intended reading.

**F5 (completeness, GND-first): `context.orm.yaml` is never validated as a GND model.**
- **Where:** `tests/test_usage_capture.py:3482-3483` runs `gnd validate` on `model.orm.yaml` only. `devtools/build_plugins.py` (`attribution_output`, near `:448`) parses both files as JSON and does not validate either.
- **Consequence:** eight installed decisions rest on a file that no gate checks against GND: `project_binding`, `branch_snapshot`, `module_reference`, `ordinary_noun`, `governed_final`, `legacy_final`, `prior_opt_in`, `abandon_turn`.
- **Reproduce:** `gnd validate .devtools/automatic-usage/context.orm.yaml` on beast-3. If it exits 0, add it to the test; if not, the round 2 F6 repair is incomplete.

**F6 (hardening, limit of the D1 repair): project identity is a path digest.**
- **Where:** `usage_capture.py:680-684`; `usage_accounting.py:59-61`.
- **Reproduce:** `arm --auto` in a main checkout at path P. Delete P, `git init` an unrelated project at P, and submit a turn.
- **Inferred:** the turn is recorded without a new opt-in, and the old project's rows appear in the new project's report.
- **Status:** the shipped sentence limits the promise to a changed Git common directory, so this is declared. The linked-worktree case from D1 is covered.

**F7 (style):**
- The `checkout` signal in `project_binding` is "resolved" at every call site, so it guards nothing (`:682`).
- `check --abandon-open` writes the journal under a subcommand that is otherwise read-only.
- The generated block's comment no longer names its source files.

## 2. Checked and found true (by reading)

**Round 2 findings:**

| Id | Status at this head |
|---|---|
| D1 | Repaired. `capture_binding` compares the live project with the stored one, under the lock (`:1191`). Stops match rows by project (`:1196-1198`). `restore` filters drivers by project. `test_automatic_reused_worktree` covers 2 packages × 2 harnesses with a reversal. |
| F1 | Repaired for bare `a::b` references; see F2 for the gaps. |
| F2 | Repaired. No test reads `3702285b`; `write_null_binding` builds the entry. The remaining `git show` reads `245bee81`, which is on main, and `gates.yml` fetches full history. |
| F3 | Repaired as guidance: skill text, docs, `--usage-journal` help and a `status` hint. |
| F4 | Repaired for the same activation; see F3 for the gap. An abandoned turn after the proof still blocks `restore` in both legacy and governed modes, so abandon cannot certify completion. |
| F5 | Repaired. Approval, plan, spec and progress must equal the committed blobs, and committed terminal records block. This fits the workflow, which commits the receipt and each checkpoint before work starts (`process-phase/SKILL.md:80-81`, `:184-185`). |
| F6 | Repaired in part. The builder now projects both models into the hook and `--check` detects drift; see F5. |

**Other checks:**
- **Equivalence of moved decisions:** `ordinary_noun`, `prior_opt_in`, `governed_final` and `legacy_final` return the same outcomes as the round 2 Python, apart from one refusal message.
- **Model and table:** the 17 operations in `SCOPE_RULES` equal the two model files, signal by signal.
- **Old readers:** `abandon_open` records `unmatched_lifecycle`, which the base reader already accepts.
- **Reader isolation:** `merge_capture` selects rows by project, so a reused path does not credit the other project's rows.
- **No other callers:** `branch_scopes` and `progress_evidence` changed signature and have one caller each.
- **Unchanged since round 2:** `capture_review` and the routing in C2 to C8.

**Matchers traced, with inputs:**

| Matcher | Input | Inferred result |
|---|---|---|
| `workflow_request` | `Refactor crate::components to drop the cache` | Prose |
| `workflow_request` | `Fix the import of ui::components::Button` | Prose |
| `workflow_request` | `crate::ui::components::Button` | Prose |
| `workflow_request` | `App::Components` | Prose |
| `workflow_request` | `Fix components::Button` (mid-sentence) | Prose |
| `workflow_request` | `components::Button is broken` (leading) | Workflow (F2) |
| `workflow_request` | `$crate::components::Button` | Workflow (F2) |
| `workflow_request` | `crate::review-pr` | Workflow (not an identifier) |
| `workflow_request` | `dvtm::components` | Workflow (deliberate) |
| `workflow_request` | `{"components": [` | Prose |
| `scope_tree` | untracked `notes/` | Empty, so no credit |
| `scope_tree` | committed symlink approval | Different, so no credit |
| `blob_state` | SHA-256 object format | Handled by digest length |
| `attribution_output` | duplicate signal, extra atom key, empty guard | Refused |

## 3. Could not check

- **Execution:** no tests, hooks, builder or `gnd` ran. Every expected-versus-inferred pair is unconfirmed.
- **Fixture fidelity:** whether `write_null_binding` writes the same keys as the `3702285b` writer. That needs `git show` of that commit, which the brief forbids here.
- **`git ls-tree` from a subdirectory:** I relied on its documented behaviour of listing the current directory's entries. `test_automatic_branch_snapshot` should confirm it.
- **Line-ending conversion:** the hook hashes working-tree bytes, while the milestone tool tolerates CRLF expansion. A checkout with `eol=crlf` would never earn branch credit. Not run.
- **Hook cost:** each event now adds up to three `project_identity` calls, plus two `ls-tree` calls per matching milestone. Not timed.
- **PR body and test counts:** I could not read the live PR description, only the brief's copy, and did not recount C20 to C27 after the ten new cases.
- **Not read:** component index changes, `reach-evidence.json`, and the `.planning` records in the diff.

Correct the description (F1) before merge, and have the driver run F2 to F5.

VERDICT: APPROVE
