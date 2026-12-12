Both digests match the brief. One caveat on the brief's wording: neither file exists in commit `425b570f8119` (the milestone folder is untracked), so only the digests bind what I read, and they were unchanged at the end of the review.

The repaired plan can reach its plan gate. All ten round-two findings are repaired in these bytes, and I found no blocker to a required criterion or to phase entry and completion. The findings below are hardening or completeness; most belong in the spec, which is completed before its own gate.

## 1. Findings

**F1 (hardening). Two of the five risks plan §6 says to test have no case in §9.**
- Where: plan line 42 against plan line 54; spec lines 70-73.
- What is wrong: §6 lists "stale paths or settings" and "mismatched hook and checker cwd". The §9 scenario ledger has five cases and neither is among them; spec V1 to V4 follow §9.
- Consequence: two instructions ship with no case that can fail them: "check it at upgrade and ask again" (plan line 22) and "fix the session context before retrying" (spec line 55). The stale path is the fault this run actually hit (plan line 58), and the mismatched worktree is PR #106 r1 F3.
- Reproduce: read only, comparing the two lines.

**F2 (hardening). Nothing checks that the proposed hook command survives the plugin build.**
- Where: plan line 22, spec lines 33 and 50; `devtools/build_plugins.py:137` and `:139`.
- What is wrong: the build rewrites `.devtools/bin/dvt-python` and `.claude/skills/coders` in skill text to `${CLAUDE_PLUGIN_ROOT}/...`. A hook-command example in `skills/coders/SKILL.md` written with the usual paths therefore reaches the generated skill carrying that variable.
- Consequence: the generated skill's own header says Codex leaves the variable empty, so the proposed command would not resolve, the hook would not start and the entry check would exit 1. The plan asks for a resolved path, but V1, V5 and V7 do not assert it on the generated text.
- Reproduce: read only. I did not run a client to confirm Claude Code leaves the variable unset for hooks in `.claude/settings.local.json`.

**F3 (hardening). The only independent instrument covers one branch and can see the expected answer.**
- Where: spec line 74 (V5) and lines 70-73; plan line 54.
- What is wrong: V1 to V4 are a ledger written by the agent that writes the skill text. V5 replays only the missing-source case, for "the fixture", which the spec never defines. If the reviewer is given `capture-workflow-cases.md`, it reads the expected question before deriving it.
- Consequence: criteria 2 and 3 can be recorded as met on the author's ledger alone, and criterion 1 on a derivation that could not disagree.
- Reproduce: read only. Splitting each case's inputs from its expected outcome, and handing the reviewer the inputs only, would fix it.

**F4 (hardening). The focused selection omits the tests that read the files this phase changes.**
- Where: spec lines 76-77.
- What is wrong:
  - `tests/test_coders.py:282-283` and `:342-347` require the milestone process-phase skill to contain "the `coders` skill" and not to contain `../coders/SKILL.md`.
  - `tests/test_plugins.py:73-79` sweeps every generated `.md`.
  - V8 runs only `test_usage_capture.py`, and V7 runs the build check.
- Consequence: a relative link from process-phase to the coders skill exits 0 at every phase gate and fails at milestone close, after the phase record.
- Reproduce: `grep -n "coders/SKILL.md" tests/test_coders.py`.

**F5 (hardening). The review rounds cannot report clean, and no round bound is declared.**
- Where: `notes/reviews/plan-r1/`; plan line 50.
- What is wrong:
  - `review_tool.py status notes/reviews` exits 1 with "not run yet" for plan-r1, a brief over superseded bytes. That lasts until the folder is removed or run.
  - The convergence rules ask for a round budget and stagnation criterion in the artifact before a second round (`review-convergence.md:29-33`), and a convergence ledger (`:148-153`). Line 50 defers to the rules without declaring either, and no ledger exists.
- Consequence: the close step that runs `status` records a nonzero exit, and a fourth round has no stop rule set in advance.
- Reproduce: I ran `status`; it exited 1.

**F6 (hardening). The plan does not name the unmerged branch that edits the same sentences.**
- Where: plan line 42; `docs/milestone.html:76` and `:80`.
- What is wrong: `codex/enforce-token-tracking-close` (`c6a7805`) rewrites both lines, and line 80 is the "without asking again" sentence this phase must change. The round-two ledger calls it a coordination risk; the plan's risk section does not carry it.
- Consequence: whichever branch merges second conflicts on the auto-mode wording, and one resolution can drop the setup-consent exception.
- Reproduce: `git diff HEAD...c6a7805 -- docs/milestone.html`.

**F7 (hardening). "Local-only" is undefined for the setup question.**
- Where: spec lines 50 and 70.
- What is wrong: in auto intake, local-only means work continues without the external action (`skills/milestone/process-phase/SKILL.md:98`, `:108-109`). The spec reuses the term without saying it is a decline under B3. This is the open half of round-two F7.
- Consequence: the skill text could offer a choice under which the phase proceeds unmeasured.
- Reproduce: read only.

**F8 (completeness). Spec items left to finish before its gate.**
- Line 18 discharges an obligation in "Surfaces", which is not a section (the same class as round-two F8).
- The verification table has no disposition, input boundary or invalidation columns, and V7 (line 76) names no commands.
- The reuse table (lines 44-45) carries no search receipt ids, which the spec contract requires where `require_search` is enabled.
- The §9 row is not quoted.
- Style: plan line 17 says "Phase 1" inside the general product contract.

## 2. Checked and found true

Round-two findings against the revised bytes:

| r2 | State | Evidence |
|---|---|---|
| F1 | Repaired | Plan line 15 and spec B1 make a fresh entry check the witness. It matches `usage_capture.py:110-120` and `tests/test_usage_capture.py:88-116`. |
| F2 | Repaired | Plan line 17, spec D1 and D4, and line 55 make setup consent an explicit exception to delegation. |
| F3 | Repaired | Plan lines 34, 54 and 58 and spec V6 make arm, entry and completed checks real gates that a fixture cannot clear. |
| F4 | Repaired in part | Every row now names an instrument and criterion 4 has a row. The residue is F3 and F4 above. |
| F5 | Repaired | Plan lines 16 and 22: a controller is offered only if present, and the hook shapes live in the coders skill. The residue is F2. |
| F6 | Repaired | Plan line 22 lists `docs/milestone.html`. The same hook sentence appears on exactly the three listed pages. |
| F7 | Repaired | "Measured completion" is gone; every refusal reads as phase completion. The residue is F7. |
| F8 | Repaired | The spec has a Boundary section at lines 83-85. |
| F9 | Repaired | Plan line 3: the close evaluates the generated candidate. |
| F10 | Repaired | One size figure (line 89), and plan line 11 cites the PR #106 review rounds. |

Other checks:

- V8 as written exits 0: `python3.12 -B -m unittest discover -s tests -p test_usage_capture.py -q` ran 16 tests, OK.
- The plan has all eleven sections, and the spec names all seven standing rules from `CONTRIBUTING.md`.
- Released 0.1.76 says "Configure the submit and stop event source" with no owner question (`process-phase/SKILL.md:34`).
- The script at `plugins-v0.1.67` has no activation or phase check, as plan line 58 says.
- The hook and the checker both key on `git rev-parse --show-toplevel`, so a linked worktree resolves the same way when the session's cwd is inside it.
- `.devtools/python-safety.json` is absent, so that gate does not apply; reachability is enabled and V7 names it.
- `.codex/hooks.json` is not ignored by the repository, so keeping it out of the deliverable rests on staging by explicit path.
- The three PR #106 reviews list live native hooks and an interactive Codex session as unchecked, as plan line 34 says.

## 3. Could not check

- Whether Codex reads a worktree-local `.codex/hooks.json` under `~/.codex/worktrees/`, what its trust step is, and which fields its events carry. No live turn was run and I did not consult client documentation.
- Whether Claude Code fires submit and stop hooks from `.claude/settings.local.json` with the fields the script reads.
- The existing Codex configuration, the private journal and anything under `~/.codex` or `~/.claude`: outside the authorized scope.
- The spec's two component searches, which may write receipts.
- The build, index, commit and reachability gates and the full suite: no product bytes have changed.
- Phase entry itself. It waits on the owner's setup consent and client trust (plan line 58). If either is withheld the phase stays open by design, and no controller ships as an alternative.

VERDICT: APPROVE
