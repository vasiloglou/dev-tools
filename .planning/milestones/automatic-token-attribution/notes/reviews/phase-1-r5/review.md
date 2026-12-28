I did not verify the SHA-256 digests: the brief's question limits this round to Read, Grep and Glob, so `shasum` was not run. Everything below is by reading the working tree, for the driver to reproduce on beast-3. Line numbers are in `skills/coders/scripts/usage_capture.py` unless a file is named.

The four r4 repairs hold for every input they named and for the installed skill matrix. One narrow hole remains in the F1 repair: a colon directly after a closing `_` or `~` still hides the command.

## 1. Findings

F1. Over-credit, same consequence as r4 F1: a closing emphasis marker followed by a colon hides a marked command (lines 209, 219–222).
- **What is wrong:** line 209 strips `._~?` only from the right edge of the token. A colon is a token character (line 179), so in `_/review-pr_:` the closer is no longer at the edge. The partition at line 219 then yields head `review-pr_`, which is not a shipped name.
- **Reproduction:** in the `round_four_scope_case` fixture (`tests/test_usage_capture.py:3213`), submit:
  - `Do not run _/review-pr_: it is slow`
  - `~~/phase-tests~~: skip`
  - `_review-pr_: 4`
- **Expected:** `(None, None)`, with `workflow_request` returning the skill name. **By reading:** `("reader", "phase-1")`, with `workflow_request` returning `None`.
- **Controls that do classify as workflow:** `review-pr: 4`, `_/review-pr:_`, `**/review-pr**: 4` and `_/review-pr_ 4`. Each form works alone; only the composition fails.
- **Impact:** the guidance sentence "A marked workflow command anywhere in an inexact prompt earns project only" (`skills/coders/SKILL.md:74`, both packaged skills, both pages) is untrue for these prompts. The likelihood is low: it needs emphasis hugging the command and a colon straight after.
- **Fitted to fixtures:** the r4-F1 matrix (`tests/test_usage_capture.py:3232–3237`) follows the closer only with `)`, `?`, `*` or end of string, never a colon. No test anywhere has a wrapper followed by a colon.
- **General repair:** strip `_` and `~` runs from both edges of the head and of the qualified tail after the partition at line 219. Add the mark-then-colon forms to the r4-F1 matrix.

Style, no change asked: the home-path lookahead (lines 185–189, 203–207) accepts only command-shaped arguments, which gives two boundary cases.
- `~/review-pr fix the wording~` reads as prose and earns reader credit.
- `diff ~/review-pr backup~` reads as a command and earns project only. The test at line 3221 holds only because two words sit between the path and the tilde.
- Both follow from the real ambiguity of `~/name` and sit inside the documented lexical boundary.

## 2. Checked and found true

- **r4 F1:** `_Run /review-pr_`, `~~Do not run /phase-tests~~`, `___/review-pr___` and `___process-phase 2 other___` all classify as workflow. So does every form in the skill matrix for marks `_`, `___`, `~~~~~` and `_~~` with each sigil.
- **r4 F2:** `Fix the dvtm review-pr skill wording` reaches the branch. `- [x] dvtm review-pr`, `Discuss /dvtm process-phase` and `Discuss $dvtp process-milestone` are workflow. The namespace carry is set only on the leading token and reset on every later one (lines 223–230).
- **r4 F3:** `diff ~/review-pr ~/backup` and `Open ~/review-pr then save a backup~` reach the branch. `~/review-pr~` and `~/dvtm:process-phase 2 other~` are workflow. The six negative tails at test lines 3252–3253 are prose.
- **r4 F4:** `test_automatic_attribution_guidance` (`tests/test_plugins.py:2212`) now pins the boundary sentences. All twelve strings are present in both packaged skills and both pages.
- **No regression in earlier rounds:** every r2 and r3 prompt list and matrix (test lines 3167–3318) holds against the current recognizer.
- **Skill list:** `_WORKFLOW_SKILLS` names exactly the 21 skill directories shipped in each plugin, and the matrix iterates those directories, so drift fails a test.
- **GND controls:**
  - `SCOPE_RULES` equals the model's five operations signal for signal.
  - The model is the sole decision owner for the changed outcomes.
  - A deleted `request`, `phase_record` or `close_record` guard gives project credit, with no `KeyError` (lines 391–393, 404, 448–450, 487).
- **Amended spec §8:** the routing test asserts 5 known output for Codex, and zero known with one unknown row for Claude (test line 2740).
- **Consumer:** `hook` calls `automatic_scope` once, outside the journal lock, and writes the result only to a run whose role is `unknown`.
- **Exports:** the recognizer's lines appear identically, at the same line numbers, in both plugin copies. The parity fixture's two `SKILL.md` digests equal the ones the brief lists.
- **Matchers and inputs tried:**
  - Edge stripping: the F1 inputs, `_Run /review-pr._`, `_**process-phase 2 other**_`, `__init__.py`, `/_review-pr_` (prose, sigil inside the wrapper).
  - `_HOME_ARGS` and `_HOME_CLOSE`: the two style inputs, `~/review-pr 4~ please` (workflow), `~/review-pr 4~:` (prose), `cd ~/review-pr && ls` (prose).
  - Namespace carry: `dvtm the review-pr` (prose), `_dvtm review-pr_` (workflow), `**dvtm** review-pr 4` (prose).
  - `_LIST_PREFIX` and `_DECORATION`: `-- process-phase 2 other` and `ii. process-phase 2 other` (both prose, not classed).
  - `_REQUEST_TOKEN`: `run:/review-pr` and `/review-pr--it failed` (both prose under the whole-token rule the tests declare).

## 3. Not checked

- **Digests:** none of the SHA-256 values, including byte identity of the three script copies.
- **Gates and tooling:** the five gates, `gnd validate`, the mutation runs, `build_plugins.py --check` and parity, because the brief forbids execution.
- **The patch:** I read the working-tree files and only the docs, version, parity-fixture and `test_plugins.py` hunks of `diff.patch`. The reach evidence, component index rows and retained review records were not read.
- **Live payloads:** what Claude Code and Codex put in `prompt` for a typed command is outside this review.

VERDICT: CHANGES_REQUESTED
