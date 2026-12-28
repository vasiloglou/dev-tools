# Review: automatic-token-attribution phase-1, round r3

All 40 SHA-256 digests match. r2 F2 and F3 are resolved, but r2 F1 is resolved only for its six tested prefixes, and the repair introduced one regression.

This was a static review: I ran only `shasum` and read-only `git diff`/`git tag`, so every reproducer is by reading, for the driver to run on beast-3. Line numbers are in `skills/coders/scripts/usage_capture.py`; the three copies are byte-identical.

## 1. Findings

F1. Blocking (residual of r2 F1) — `workflow_request` (lines 180–205) classifies by the first alphanumeric token only.
- **What is wrong:** any decoration containing a letter or digit other than `N.` or `N)` makes the prompt prose. The test (`tests/test_usage_capture.py:3169`) has `- [ ] ` but not its checked form.
- **Reproduction:** in the `round_two_scope_case` fixture, submit:
  - `- [x] /dvtp:process-phase 2 other`
  - `a) /dvtp:process-phase 2 other`
  - `[1] /dvtp:process-phase 2 other`
- **Expected:** `(None, None)`. **By reading:** `("reader", "phase-1")`.
- **Why:** `_FIRST_WORD` finds `x`, `_LIST_NUMBER` fails, the word `x` is neither qualified nor a shipped name, so the request is `prose`.
- **Impact:** the wrong-unit credit the ledger classed blocking in both earlier rounds.
- **Failed invariant:** an inexact prompt carrying a sigil-prefixed or `dvtm:`/`dvtp:`-qualified shipped command never inherits the branch.
- **General repair:** test every token for those forms, and keep bare names to the first position. The r2 F2 prose inputs stay prose under that rule.

F2. Blocking (regression since `e8b34ba4`) — two malformed forms the previous bytes refused now take branch credit.
- **A shipped name before a colon** (lines 192–199): the name is discarded for whatever follows the colon.
  - `review-pr: 4`
  - `/process-phase:2 other`
  - `process-milestone: other`
- **A namespace without a colon:** `dvtm` and `dvtp` are tested only when qualified.
  - `/dvtm process-phase 2 other`
  - `$dvtp process-milestone other`
- **Expected:** `(None, None)`, which the old `_WORKFLOW_REQUEST` gave. **By reading:** `("reader", "phase-1")`.
- **Impact:** `skills/coders/SKILL.md:74` ("Unsupported workflow requests … earn project only") is untrue for these prompts.

F3. Completeness — prose that opens with a shipped skill name loses branch credit.
- **What is wrong:** lines 201–204 exempt only `coders` and `components`, a branch on two literal names fitted to the r1 F3 fixture.
- **Reproduction:** `phase-tests fail on beast-3, why?` and `review-pr left three findings, fix them`.
- **Expected:** `("reader", "phase-1")`. **By reading:** `(None, None)`.
- **Impact:** under-attribution only. The owner may rule these are "extra instructions" under §6.2; if so, the two-name exemption is the inconsistency.

F4. Style — lines 359, 371, 415 and 453 index `SCOPE_RULES` directly. A model edit that drops one of those requirements, rather than reversing it, raises `KeyError`, which line 465 does not catch. No consequence with the shipped table.

## 2. Checked and found true

- **r2 F1, named inputs:** `\u2060`, `\u200c`, `\u00ad`, `- [ ] `, `• ` and `17. > **` before a command all classify as workflow.
- **r2 F2:** these are prose and reach the branch scan:
  - `@tests/test_usage_capture.py fails, why?`
  - `$HOME/.zshrc is broken`
  - `process-wide lock leaks`
  - `start_run returns None`
  - `review-pr-template needs edits`
  - `https://example.test fails`
  - `Note: fix this`
- **r2 F3:**
  - The model (lines 321–327, 384–397) declares `request`, `phase_record` and `close_record` for `branch_eligible`.
  - `SCOPE_RULES` equals the five operations signal for signal.
  - The pre-filters compare against the table's values, so the reversals at test lines 3059–3068 and 3189–3200 flip admission.
- **Earlier regressions:** every r1 F2 and F3 prompt and the planning list at test line 2935 keep their asserted result.
- **Consumer:** `hook` line 851 is the only caller of `automatic_scope`, and it freezes the result at lines 863–864.
- **Packaging:** `_WORKFLOW_SKILLS` equals the 21 skill directories of both packages. The version is 0.3.12 with no `plugins-v0.3.12` tag, so the repair changed no released bytes.
- **Reach evidence:** the changed rows name `workflow_request` and the terminal condition, and each says its replay checks packaging only.
- **Matchers and inputs tried:**
  - `_FIRST_WORD` and `_LIST_NUMBER`: `1. `, `(1) `, `[1] `, `- [x] `, `a) `.
  - `_WORKFLOW_WORD`: `start_run`, `process-phase's`, `_process-phase_`, `DVTM:`, `12:30`.
  - `_SCOPE_COMMAND`: `/process-milestone extra instructions` is refused.

## 3. Not checked

- **Gates and tooling:** the five gates, `gnd validate`, the mutation runs, `build_plugins.py --check` and parity, because the brief forbids execution.
- **Reach row keys:** not recomputed.
- **Live payloads:** what Claude Code and Codex put in `prompt` for a typed command is unverified.
- **Prose that names a command mid-sentence:** `Run $dvtp:process-phase 2 other` takes branch credit by reading. I did not class it, because the spec does not say whether it is prose; the F1 repair would cover it.

VERDICT: CHANGES_REQUESTED
