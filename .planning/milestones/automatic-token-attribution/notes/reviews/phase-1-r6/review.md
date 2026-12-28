I did not verify the SHA-256 digests: the brief limits this round to Read, Grep and Glob, so `shasum` was not run. Everything below is by reading the working tree, for the driver to reproduce on beast-3. Line numbers are in `skills/coders/scripts/usage_capture.py` unless a file is named.

## 1. Findings

No findings. The colon repair at d50c4e9a holds for the three r5 prompts and the prior controls, and I found no concrete defect against the approved spec as amended.

Two uncodified lexical ambiguities, style only, no change asked:

- **`~/review-pr~:4` and `~/process-phase~:2 other` read as prose** and earn `("reader", "phase-1")` in the `round_four_scope_case` fixture.
  - Line 203 accepts a same-token closing tilde only when nothing but `_.?:` follows it.
  - This matches the multi-token rule at line 206, where `~/{name} 2 reader~.txt` and `~test` are asserted prose (`tests/test_usage_capture.py:3269`).
  - The string is also a legal path-and-line reference to a backup file. No test or guidance sentence covers it, and the r4-F1 matrix leaves out the single `~` mark with the `/` sigil.
- **`/_components`, `$_components` and `@_coders` now read as workflow** and earn project only.
  - The new `head.lstrip("_~")` at line 220 strips an unpaired leading underscore after a sigil.
  - The paired form `/_review-pr_:4` is asserted workflow at test line 3221; the unpaired form is not codified.
  - `app/_components`, `./_components` and `@/_components` stay prose.

## 2. Checked and found true

- **The r5 prompts:** `Do not run _/review-pr_: it is slow`, `~~/phase-tests~~: skip` and `_review-pr_: 4` each make `workflow_request` return the skill name, so `automatic_scope` returns `(None, None)`.
- **What the repair changed:** comparing the r5 and r6 patches, four lines differ.
  - `_HOME_CLOSE` now also accepts a colon (line 189).
  - The same-token tilde check strips `_.?:` (line 203).
  - The head is stripped of marks after the colon partition (line 220).
  - The qualified name is cut at the next colon and stripped (line 221).
- **Both installed copies:** lines 176–221 are identical, at the same line numbers, in `plugins/dvtm` and `plugins/dvtp`.
- **New test cases** (`tests/test_usage_capture.py:3218–3223`): all fourteen `r4-F1` prompts hold, including `Open ~/review-pr:` reaching the branch.
- **The colon matrix** (test lines 3237–3248): every combination of sigil, namespace, mark, suffix and both head forms returns the name. Each `src/{mark}{name}_helper{close}{suffix}` control returns `None`.
- **Prior controls:** these hold against the current recognizer.
  - The second r4-F1 loop, r4-F2 and r4-F3, including the six negative home tails.
  - The r3 lists and matrix (test lines 3291–3335).
  - The r2-F1 and r2-F2 lists, and the original F2, F3 and F4 lists.
- **Skill list:** `_WORKFLOW_SKILLS` names exactly the 21 skill directories in each plugin.
- **Model:** `SCOPE_RULES` equals the five operations in `.devtools/automatic-usage/model.orm.yaml`, signal for signal. A missing `request`, `phase_record` or `close_record` rule gives project credit with no `KeyError` (lines 392–393, 405, 449–450, 488).
- **Amended spec §8:** the routing test asserts 5 known output for Codex, and zero known with one unknown row for Claude (test line 2741), as `phase-1-first-replay.md` and D5 require.
- **Spec §6:** these read as the spec states.
  - Exact command grammar, plan, spec and record checks (lines 446–468).
  - Settings agreement and path safety (lines 280–340).
  - Branch eligibility (lines 388–438).
- **Consumer:** `hook` calls `automatic_scope` once, outside the journal lock, and writes the result only to a run whose role is `unknown`.
- **Guidance and release:**
  - The marked-command sentence appears once in each of the three `SKILL.md` copies and both pages.
  - `test_automatic_attribution_guidance` pins the boundary sentences.
  - The version is 0.3.12 in `devtools/PLUGIN_VERSION` and both `plugin.json` files.
  - The parity fixture's two `SKILL.md` digests equal the brief's.
- **Matchers and inputs tried:**
  - Lines 209 and 220–221 edge stripping: `_/review-pr_.?:`, `_/review-pr?_:`, `~_/review-pr_:~`, `_dvtm_:review-pr`, `/_dvtm_:review-pr`, `**_/review-pr_:**` (all workflow); `__init__.py` (prose).
  - Line 221 colon cut: `dvtm:review-pr:4` and `dvtp::_review-pr_?:4` (workflow); `tests/test_plugins.py::test_components` and `skills/coders/SKILL.md:74` (prose).
  - Line 203 and `_HOME_CLOSE`: `~/review-pr~:`, `~/review-pr 4~: then` and `~/dvtm:review-pr~:` (workflow); `Look in ~/review-pr: it has the notes` and `scp host:~/review-pr` (prose); the two style inputs above.
  - `_REQUEST_TOKEN` whole-token rule: `_/review-pr_--it failed` and `\_/review-pr\_` are prose, as the tests declare for `/{name}-template` and `/{name}/guide`.

## 3. Not checked

- **Digests:** none of the SHA-256 values, including byte identity of the three script copies.
- **Gates and tooling:** the five gates, `gnd validate`, the mutation runs, `build_plugins.py --check` and parity, because the brief forbids execution.
- **The patch:** I read the working-tree files and only the recognizer and test hunks of `diff.patch`. The reach evidence, component index rows and retained review records other than r4 and r5 were not read.
- **Branch test bodies:** `test_automatic_attribution_branch` and the `F1`, `F5` and `F7` cases were read in part, not traced assertion by assertion.
- **Live payloads:** what Claude Code and Codex put in `prompt` for a typed command is outside this review.

VERDICT: APPROVE
