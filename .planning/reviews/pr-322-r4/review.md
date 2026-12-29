# Review of PR #322 round 4 at `ff72d067` against `245bee81`

All five named digests match, and the base equals the main tip in `pr-322-r4-target.json`. I ran nothing except `shasum`, so every result below is inferred from reading and needs the driver to reproduce it on beast-3.

**Merge recommendation:** fix F1, then merge. The nine repairs hold for the inputs round 3 named. F1 is a regression introduced by the F6/D3 repair on the adoption path C1 describes. If the driver cannot reproduce F1, nothing else here blocks.

## 1. Findings

**F1 (blocking if reproduced; regression from the F6/D3 repair): a stop is lost when the checkout gains its family identifier mid-turn.**
- **Where:** `skills/coders/scripts/usage_capture.py:1303-1305`, against `arm` at `:786-809`; same lines in both plugin copies.
- **What:** the hook matches open rows with a strict `row.get("family") == current.get("family")`. Every other reader tolerates a row without a family (`:943`, `:1018`, `:1052`). A row opened under a family-less binding can no longer be closed once the binding carries a family.
- **Reproduce:**
  1. Fresh repository with no `dvt-usage-family`. Run `arm --milestone fixture --phase phase-9 --role implementation`.
  2. Hook `UserPromptSubmit`, session S, turn T.
  3. Run `arm --auto` with the same journal.
  4. Hook `Stop` for S and T with a valid trace.
- **Expected:** run T is completed and observed as `fixture/phase-9/implementation`. Round 3 did this, and `skills/coders/SKILL.md:72` says arming "leaves open turns and history alone".
- **Inferred:** run T stays `open` and unmeasured, and `orphan_events` gains one `unmatched_lifecycle`. The next submit does not supersede it.
- **Consequence:** the turn's capture is omitted. After a later manual arm and measured turn, `restore --completed` exits 1 on the stale open driver. The operator must then find it with `check --runs` using the stale assignment and session.
- **Reach:** C1 says dev-tools holds a stale manual assignment, so an assistant running `arm --auto` inside a hooked turn hits this.
- **Same cause, two variants:**
  - `write_null_binding`, submit, `arm --auto`, stop: the automatic run stays open and the turn is omitted.
  - A linked worktree arms auto first. In the main worktree, with an older manual binding: submit, re-arm the same assignment, then run the entry `check`. It reports "No matching open run", because `:954-957` compares every binding key including the new `family`.
- **Smallest repair:** use the tolerant comparison at `:1304` and `:957`, and add this case. No test arms between submit and stop without a family file already present.

**F2 (hardening; a second, undeclared decision owner): a local edit to a file of a non-competitor creates a tie.**
- **Where:** `usage_capture.py:596-635`; the competitor test is `:634`.
- **What:** `disputed_scopes` counts any committed approval with a matching branch and project. It does not apply `branch_eligible` to the committed content. No model operation guards it and no test reverses it.
- **Reproduce:** on `topic`, commit an eligible `reader/phase-1`. Commit `other/phase-2` with `decision` set to `owner rejected`, or with a committed pause. Prose gives `("reader", "phase-1")`. Append a newline to `other-plan.md` without committing.
- **Expected:** `("reader", "phase-1")`, because the committed approval never competed.
- **Inferred:** `(None, None)`.
- **Consequence:** credit drops to project level until the edit is committed. It never moves to the wrong work.

**F3 (hardening; regression from the D2 repair): an exact request on an unborn branch loses its credit.**
- **Where:** `usage_capture.py:658`.
- **Reproduce:** `git init`, write `reader/notes/reader-plan.md`, run `arm --auto`, submit `/dvtm:process-milestone reader`.
- **Expected:** `("reader", None)` per C11, as in round 3.
- **Inferred:** `(None, None)`, because `git ls-tree HEAD` fails and the error is caught at `:711`.

**F4 (completeness, GND-first): two round 4 decisions live only in Python.**
- The competitor rule in F2, and the line-ending equivalence in `checkout_bytes` (`:504-514`), have no declared operation.
- The `$crate` exemption is a literal at `:318`. `Why is $Config::components::path empty?` gives project only. The comment declares that other sigils reserve the turn, so I label this style.

**F5 (style):** `arm --auto` creates `dvt-usage-family` at `:787`, before the refusal at `:799-800`.

## 2. Checked and found true (by reading)

| Repair | Status at this head |
|---|---|
| F1 / D4 | Version is 0.3.16 in `PLUGIN_VERSION` and both manifests. Each model declares nine operations, and the 18 in `SCOPE_RULES` match C33 to C38. The counts in C45 to C49 sum to 288. |
| F2 | `$crate::components::Button` and a leading `components::Button` are prose. `dvtp::components`, `/foreign::coders` and `$crate::review-pr` remain workflow. |
| F3 | `check --runs` with the original assignment lists the older open turn through `recover_open`. `check` has no writing option. `restore --abandon-open` and `--completed` are mutually exclusive. |
| F4 / D1 | Editing or deleting an approval, plan, spec or progress file, or deleting the whole competitor folder, keeps the tie. Disputed rows are added only when a clean candidate exists, so they cannot supply credit. |
| D2 | A committed phase or close record blocks the exact request after local deletion, guarded by `committed_completion` with a reversal test. |
| F6 / D3 | A new repository at the same path has no family, so the marker does not bind and tagged rows are excluded from its report. Run IDs include the family. Linked worktrees share the family but are keyed per worktree. |
| D5 | Only a CRLF form whose LF form hashes to the committed blob is accepted, and only if Git reports `i/lf w/crlf` with `eol=crlf` or a clean diff. An added space still fails. |
| F5 | The model test validates both files. |
| F7 | The comment names both sources, and the builder replaces the whole block, so `--check` is stable. `repository_family` replaced `checkout`. No stale `check --abandon-open` text remains in `skills/`, `plugins/` or `docs/`. |

**Other checks:**
- Readers of bindings and runs (`launch_origin`, delegated scope, consent, `peers`) select named keys, so the new `family` key does not break them.
- `capture_review` now uses `capture_binding`; a missing or mismatched binding still gives `setup_unavailable`.
- Routing claims C10 to C23 are unchanged since round 3; I reused that evidence.

**Matchers traced, with inputs:**

| Matcher | Input | Inferred result |
|---|---|---|
| `workflow_request` | `components::Button::new()` (leading) | Prose |
| `workflow_request` | `::components::Button` | Prose |
| `workflow_request` | `use components::{Button}` (mid-sentence) | Prose |
| `workflow_request` | `$components::Button` | Workflow (declared) |
| `disputed_scopes` filename pattern | deleted `other/` folder | Matched |
| `disputed_scopes` filename pattern | staged new approval | Not a competitor |
| `checkout_bytes` over `ls-files --eol` | `core.autocrlf=true` with no attribute | Falls to the diff check |
| `checkout_bytes` over `ls-files --eol` | mixed endings | Raw bytes, so different |
| Terminal record pattern | `001-phase-10.md` against `phase-1` | No match |

## 3. Could not check

- **Execution:** no tests, hooks, builder or `gnd` ran.
- **Git behaviour assumed:**
  - `git -C <subdir> ls-tree HEAD` lists that folder's entries.
  - `git diff <rev>` omits skip-worktree and assume-unchanged paths. If so, a sparse checkout that excludes a competitor folder gives the other phase sole credit.
- **CRLF digests:** whether the phase tool records plan, spec and approval digests over LF bytes on a CRLF checkout. If it hashes working bytes, D5 gives project only there.
- **Old pair:** the 0.3.10 hook and reader against bindings and runs that carry `family`. The base scripts are not in the checkout, and the compatibility test does not cover that pairing.
- **Not read:** the live PR description, the "14 regression cases" count, `reach-evidence.json`, component index changes and the `.planning` records.

VERDICT: CHANGES_REQUESTED
