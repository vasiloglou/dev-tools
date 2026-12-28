All 33 SHA-256 digests match. Phase 1 still has one blocker: the r1 F2 repair covers the characters in its regression test but not the class.

This was a static review. I ran nothing but `shasum`, so every reproducer below is by reading and is for the driver to run on beast-3. I did not read the `review.md` or `FINDINGS.md` already in the r2 folder. Line numbers are in `skills/coders/scripts/usage_capture.py`; the three copies are byte-identical.

## 1. Findings

F1. Blocking (residual of r1 F2) — the prefix guard at line 170 lists the characters from the F2 regression, so a command behind any other prefix still takes branch credit.
- **Reproduction:** in the `review_scope_case` F2 fixture (branch `topic` approves reader/phase-1), submit:
  - `"\u2060/dvtp:process-phase 2 missing"` (word joiner; likewise `\u200c`, `\u200e`, `\u00ad`)
  - `"- [ ] /dvtm:process-phase 1 missing"`
  - `"• /dvtm:process-phase 1 missing"`
- **Expected:** `(None, None)`. **By reading:** `("reader", "phase-1")`.
- **Why:** `strip()` keeps the character and `_SCOPE_COMMAND.fullmatch` fails. `_WORKFLOW_REQUEST.match` then fails at position 0, because `\s` excludes format characters and the class lacks `]` and `•`. Line 397 falls through to the branch.
- **Impact:** the wrong-unit credit the ledger classed blocking, and the invisible forms cannot be seen by the person who pasted them.
- **General repair:** skip every leading character that is not a letter, digit or sigil.

F2. Completeness (residual of r1 F3) — the guard still swallows ordinary prose (lines 171–174).
- **What is wrong:** `[@$]` alone guards any prompt that opens with a Claude Code file mention or a shell variable. `(?:process|start|route|review|handle)[-_]` is a word prefix, not the ten shipped names.
- **Reproduction:** same fixture, expected `("reader", "phase-1")`, by reading `(None, None)`:
  - `"@tests/test_usage_capture.py fails, why?"`
  - `"$HOME/.zshrc is broken"`
  - `"process-wide lock leaks, fix it"`
  - `"start_run returns None, why?"`
- **Impact:** under-attribution. The sentence "Ordinary prompts use current approvals on the checked-out branch" on both pages and in both skills is untrue for these prompts.

F3. Completeness (residual of r1 F5) — terminal state on the branch path is still decided outside the model.
- **What is wrong:** lines 337 and 412 drop a completed phase and a closed milestone with `continue`. `tests/test_usage_capture.py:3108` asserts `branch_eligible` has no `phase_record`, `close_record` or `branch` signal. Spec §4 defines `branch_eligible` over "terminal state" and names the model sole decision owner.
- **Reproduction:** prose with `001-phase-1.md` present gives `(None, None)` under every edit of `SCOPE_RULES`.
- **Impact:** a change to either line exits 0 on every model gate. This needs the signals or an owner amendment to §4; the ledger note is not one.

## 2. Checked and found true

- **r1 F1:** `exact_scope_path` (300–313) rejects case aliases for the milestone, `notes`, plan and spec on both filesystem kinds; `READER` gives none.
- **r1 F4:** `_SCOPE_NUMBER` and `_SCOPE_NAME` equal `milestone_state.py:21–22`. `01`, `0`, `12345`, `reader.v2` and a 65-character name are refused, and approval filenames go through the same grammar (334).
- **r1 F5, spec part:** `attribute_phase` carries `spec: present`, and the reversal at test lines 3053–3059 grants and then removes a pre-spec phase.
- **r1 F6:** an absent synced companion adds `.planning` (254–255), matching `phase_tool.py:105–114` and `1217–1221`.
- **r1 F7:** `scope_project` equals `milestone_state.py:322–325` (single root, not shallow). A foreign project is skipped before progress is read, a missing one refuses, and progress must carry the full unit.
- **Model:** `SCOPE_RULES` equals the five model operations, signal for signal.
- **Real consumers:**
  - This checkout's approval and progress file carry `project`, `planning_dir`, the `amend` action and matching digests (plan `841d3294…`, spec `fd71a5d9…`, approval `24c7eb06…`).
  - Argument order matches `process-milestone MILESTONE [auto…]` and `process-milestone-phase PHASE MILESTONE`.
  - Progress actions equal `ACTIONS`.
  - All 21 shipped skill names are guarded.
- **D5:** the routing test asserts one unknown output row for Claude and 5 known for Codex.
- **Packaging:** fixture digests equal both packaged `SKILL.md` files, and the version is 0.3.12.
- **Matchers and inputs tried:**
  - `_WORKFLOW_REQUEST`: the inputs above, plus all r1 F2 and F3 prompts, which behave as the ledger says.
  - `_SCOPE_COMMAND`: `process-phase 2 auto`, `2A`, `Phase-2`.
  - `scope_relative`: `./plans` and `plans/` are refused, as native `literal_path` does. `plans[a]` is refused where native accepts it (style).
  - `scope_record`: `001-phase-1.md`.

## 3. Not checked

- **Gates and tooling:** the five gates, `gnd validate`, the rule reversals, `build_plugins.py --check` and parity, because the brief forbids execution.
- **Reach evidence:** row keys were not recomputed. The 19 dispositions were read only, and each says its replay checks packaging.
- **Live payloads:** what Claude Code and Codex actually put in `prompt` is unverified.
- **Reversal coverage:** only `attribute_phase.spec` is reversed toward admission. The other signals are live by reading, not by mutation.

VERDICT: CHANGES_REQUESTED
