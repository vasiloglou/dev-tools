# Review: automatic-token-attribution phase-1, round r4

I did not verify the SHA-256 digests: the brief's question limits this round to Read, Grep and Glob, so `shasum` was not run. I read the working-tree files, not `diff.patch`. Every result below is by reading, for the driver to reproduce on beast-3. Line numbers are in `skills/coders/scripts/usage_capture.py`.

The phase 1 contract is not yet satisfied: r3 F1 through F4 are repaired for every input they named, but the emphasis handling added for r3 F1 still lets a marked command take branch credit.

## 1. Findings

F1. Over-credit, the same class as r3 F1: a closing `_` or `~` glued to a marked command hides it (lines 193–196, 202).
- **What is wrong:** the wrapper is stripped only from the token that carries the opener, and only one or two characters of it. A closer on a later token stays in the name, and whole-token matching then fails.
- **Reproduction:** in the `round_three_scope_case` fixture, submit:
  - `_Run /review-pr_`
  - `~~Do not run /phase-tests~~`
  - `___/review-pr___`
  - `___process-phase 2 other___`
- **Expected:** `(None, None)`, and `workflow_request` returning the skill name. **By reading:** `("reader", "phase-1")`, with `workflow_request` returning `None`.
- **Why:** for `_Run /review-pr_` the second token is `/review-pr_`. It has no opener, so `head` is `review-pr_`, which is not a shipped name.
- **Impact:** `skills/coders/SKILL.md:74` ("A marked workflow command anywhere in an inexact prompt earns project only") is untrue for these prompts.
- **Fitted to fixtures:** the tests at `tests/test_usage_capture.py:3245–3252` put the opener on the command and the closer on a later argument, never the reverse.
- **General repair:** strip `_` and `~` runs from both edges of every token, paired or not. `{name}_helper` stays prose because its underscore is internal.

F2. Completeness, under-attribution — a bare `dvtm` or `dvtp` followed by a skill name reserves the turn anywhere in a sentence (lines 208–218).
- **Reproduction:** `Fix the dvtm review-pr skill wording`.
- **Expected:** `("reader", "phase-1")`, per the r3 F3 ledger note that prose discussing an unmarked command stays a branch candidate. **By reading:** `(None, None)`.
- **Why it is unforced:** both r3 F2 inputs carry a sigil and already return at lines 211–212. No test exercises `follows_namespace` without a sigil.
- **Impact:** ordinary prompts about the plugins lose branch credit, most often in this repository. The owner may rule that this is the "namespace form"; if so, it needs a test and a sentence in the guidance.

F3. Hardening, under-attribution — a second `~` in the prompt turns a home path into a command (lines 189, 194).
- **Reproduction:** `diff ~/review-pr ~/backup`.
- **Expected:** `("reader", "phase-1")`; test line 3269 asserts `~/review-pr` alone is prose. **By reading:** `(None, None)`.
- **Why:** the later tilde counts as a closing wrapper, the first token becomes `/review-pr`, and the sigil rule matches.

F4. Style — `test_automatic_attribution_guidance` (`tests/test_plugins.py:2212`) does not pin the new boundary sentences. They are present in both packaged skills and both pages today, so there is no consequence now.

## 2. Checked and found true

- **r3 F1:** `- [x] `, `a) ` and `[1] ` before `/dvtp:process-phase 2 other` all classify as workflow, as does `Please run ` before it.
- **r3 F2:** these five are workflow:
  - `review-pr: 4`
  - `/process-phase:2 other`
  - `process-milestone: other`
  - `/dvtm process-phase 2 other`
  - `$dvtp process-milestone other`
- **r3 F3:** the leading bare boundary is documented at `skills/coders/SKILL.md:74`, and the same sentences appear once in both packaged skills and both pages. `phase-tests fail on beast-3, why?` is reserved, and `Explain why phase-tests fail…` reaches the branch.
- **r3 F4:** no direct `SCOPE_RULES[...]` index remains. Deleting `request`, `phase_record` or `close_record` from `branch_eligible` gives project credit at lines 375–377, 388 and 432–434, with no `KeyError`.
- **Tests by reading:** every assertion in `round_three_scope_case` (lines 3209–3270), and the r1 and r2 prompt lists, hold against the current recognizer.
- **GND controls:**
  - `SCOPE_RULES` equals the five model operations signal for signal.
  - The `request` reversal at test lines 3065–3074 flips admission both ways.
  - The model is the sole decision owner for the changed outcomes.
- **Claude output:** the routing test (line 2740) asserts zero known and one unknown output row for Claude, and 5 known for Codex, as the amended spec §8 requires.
- **Consumer:** `hook` calls `automatic_scope` once, outside the journal lock, and writes the result only to a run whose role is `unknown`.
- **Exports:** the recognizer's ten pattern lines appear identically in both plugin copies of the script.
- **Matchers and inputs tried:**
  - `_LIST_PREFIX` and `_DECORATION`: `(17) `, `• **`, `\ufeff`, a fullwidth slash, `**1.** `.
  - `_REQUEST_TOKEN`: `/process-phase.2`, `/dvtp/process-phase`, `\$dvtp:process-phase`, `command=/dvtp:process-phase`. All are prose by reading. I did not class them, because test lines 3263–3265 declare whole-token matching deliberate.
  - Wrapper handling: the F1 and F3 inputs, plus `_**process-phase 2 other**_` (workflow) and `__init__.py` (prose).
  - `_SCOPE_COMMAND`: `alien:process-phase 2 other` is refused by the model's namespace signal.

## 3. Not checked

- **Digests:** none of the 45 SHA-256 values, including byte identity of the three script copies.
- **Gates and tooling:** the five gates, `gnd validate`, the mutation runs, `build_plugins.py --check` and parity, because the brief forbids execution.
- **The patch itself:** `diff.patch`, the reach evidence and the component index rows were not read.
- **Live payloads:** what Claude Code and Codex put in `prompt` for a typed command is outside this review.

VERDICT: CHANGES_REQUESTED
