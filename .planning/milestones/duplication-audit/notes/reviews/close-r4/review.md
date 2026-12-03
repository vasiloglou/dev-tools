I'm done reading. All three version files agree, the build check exited 0, and both refusal paths trace through the product code as the tests expect. The review follows.

# close-r4 review

All 13 SHA-256 values match the brief. HEAD is `e8f536d62eb7`. The only other thing in the working tree is the untracked `close-r4/` folder. No product file changed since the approved repair: `git diff --stat 78792e6 HEAD` over `skills agents devtools plugins examples docs .claude-plugin` is empty.

## 1. Findings

Neither finding is a blocker.

**F1. Completeness: the close record names an older commit as the matrix target** (`close-review.md:13` and `:29`)
- **What is wrong:**
  - Line 13 says "The final closing matrix is running against 94591ff".
  - Line 29 says "the final matrix runs against this commit", meaning `78792e6`.
  - The r4 amendment at `:19` didn't update either line. The two strengthened tests only exist from `d160b38` onward.
- **Consequence:** if the close record cites a matrix run at `78792e6` or `94591ff`, it will claim platform coverage for a `tests/test_tools.py` that isn't the reviewed one. The product bytes are the same, so this affects the evidence binding, not behaviour.
- **Reproduce (read only):** `git diff 78792e6 HEAD -- tests/test_tools.py` is non-empty, while `close-review.md` names no later commit for the matrix.
- **Fix:** have the close record name the commit the driver's matrix actually ran on, which should be `e8f536d` or later.

**F2. Style/completeness: the two-test evidence file doesn't say what it ran** (`evidence/restart-messages.txt:1-2`)
- **What is wrong:** the file holds only `2 passed, 261 deselected in 16.50s`. It has no command, no `-k` selection, no commit and no exit code.
- **Consequence:** close-r3 F2's ledger note says "The focused two-test gate exited 0", but nothing in the file ties that output to these two tests or to `d160b38`. A reader can't re-run it exactly.
- **Fix:** record the command line and HEAD next to the output, as `close-review.md:23` does for earlier selections.

## 2. What I checked and found true

**The patch matches the commit.** `close-test-delta.patch` is byte-for-byte `git diff 1b40284 d160b38 -- tests/test_tools.py`.

**The moved-ref test now reaches its intended guard** (`tests/test_tools.py:4458-4461`):
- The edit changes `completed_phases` and leaves `phase_status: plan_approved` alone, so `wave_context` (`phase_tool.py:2756`) passes.
- Wave 1 has no earlier waves, so `wave_previous` returns `[]`.
- Neither restart guard at `:2856` or `:2859` fires: the retry folder has `admitted.json` and no `accepted.json`, and no `integrations/<head>.json` exists.
- `wave_unchanged(new, head)` sees STATE.md changed beyond `registered_branches:`. `wave_registration_only` returns False, so the refusal is "cannot restart across unreviewed phase changes" (`:2861-2862`).
- That string appears at exactly one place in the source.
- **It would catch a regression:** if the STATE clause wrongly let this change through, the restart would exit 0 and the test would fail. That closes close-r3 F1.

**The direct product commit test also reaches that guard** (`:4462-4466`):
- After `git revert`, STATE.md has no net change, so the only changed file is `src/widget/jobs.py`.
- That file isn't permitted, so the refusal comes from the same guard.

**The interrupted-installation test reaches its intended guard** (`:4352-4354`):
- `wave_apply` publishes `integrations/<tip>.json` (`:2820`) before the compare-and-swap.
- After `accepted.unlink()`, the guard at `:2856` passes and the one at `:2859` fires with "integration is already installed; retry wave-accept with the original candidate".
- That message is unique. If lines `2859-2860` were deleted, the run would fall through to `:2861` with a different message, and the assertion would fail. That closes close-r3 F2.

**The release metadata agrees.** `devtools/PLUGIN_VERSION` and both `plugins/*/.claude-plugin/plugin.json` files say `0.1.29`.
- The version went 0.1.27 → 0.1.28 at `8dd8273` and 0.1.29 at `78792e6`, the last commit that changed skills.
- `d160b38` and `e8f536d` touch only tests and notes, so no bump is owed.
- `python3 devtools/build_plugins.py --check` exited 0.
- The plugin copy of `phase_tool.py` is byte-identical to the source.

**The ledger resolutions are supported:**
- **close-r3 F1/F2:** "fixed at d160b38" is correct, since `d160b38` holds the test changes.
- **close-r3 F3:** the deferral has a matching row at `question-sweep.md:20`, with operator guidance and the plugin maintainer named as owner.
- **close-r3 overall:** the three rows match `close-r3/review.md` F1–F3 by id and substance.
- **close-r2 F6:** the amended note now says correctly that the STATE case first hit the phase-context guard, and that close-r3 F1 replaced it in `d160b38`.
- **phase-2-r1 F9 and phase-3-r1 F8:** both are "deferred, revisit at close", and the close revisits them at `question-sweep.md:15`.
- **Call count:** the count of fourteen independent calls adds up: 3 plan reviews + 6 phase reviews + close r1–r4 + the rehearsal.

## 3. What I could not check

- **The two tests themselves:** I ran no pytest, not even those two, because of plan mode and the brief's instruction not to start another suite. Everything above about which guard fires comes from reading the code. The only run evidence is `restart-messages.txt`, which has the gap described in F2.
- **Mutation checks:** I didn't edit the code to prove the tests fail without their guards. That would have meant editing files.
- **Platform matrix:** the driver's run had no recorded result at this HEAD.

VERDICT: APPROVE
