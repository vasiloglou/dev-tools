Both file digests match the brief, and HEAD is `425b570f8119`. The plan asks for a concrete setup proposal and never claims hook trust, but its "already verified" branch is undetectable and its auto-mode boundary is missing, so I am requesting changes.

## 1. Findings

**F1. The "already verified source" branch has no witness, and the spec forbids the script change that would give it one.**
- Where: plan line 15 (§2), plan line 28 (criterion 2), spec line 42 (B1), spec line 61 (case 1), spec line 24 ("No script change is planned").
- What is wrong: neither file says what makes a source "verified for this checkout and harness". `usage_capture.py` has only `arm`, `check` and `hook`. `check` filters runs by the current milestone, phase, activation and session (`skills/coders/scripts/usage_capture.py:110-113`), so an earlier measured turn is invisible to a new phase.
- Consequence: an implementer must either treat a present hook file as verified, which plan §2 forbids, or ask on every phase, which fails criterion 2. Case 1 cannot fail.
- Reproduce: I ran `check_phase` in memory, without writing a journal, against a state holding one completed, observed run from `enforce-phase-token-tracking` phase-1 in this worktree.
  - Control: with the old binding, `--runs` lists the run and `--completed` accepts it.
  - New milestone armed, same session, `--runs`: `[]`.
  - New milestone armed, new session, `--runs`: `[]`.
  - New milestone armed, entry check: refused with "start a fresh driver prompt after arming; verify the submit hook and journal path".
- A workable witness exists with today's commands: arm, start a fresh turn, and treat an entry check that exits 0 as B1. The spec has to say so and accept the prompt boundary it costs.

**F2. Neither file says whether `auto=true` answers the setup question.**
- Where: plan lines 15 and 41, spec line 43 (B2), spec decisions D1 to D3 (lines 53-55).
- What is wrong: the released skill says that after intake the agent resolves "in-scope workflow choices under delegation without further approval prompts, including prompts in linked references" (`skills/milestone/process-phase/SKILL.md:112-113`). The STOP rows and owner asks become "recorded transitions" under auto (`:139-140`). The new question is added to that same skill with no exception and no place in the bundled intake (`:95-98`).
- Consequence: in an auto run, the mode the owner used here, an agent can record a delegated approval and write client hook settings unasked. That is the outcome plan line 41 rules out. The other reading stalls with no stated rule.
- Reproduce: read only. This milestone's own `notes/auto-intake.md` lists reviewer authorization and no capture setup item.
- No decision row covers this, or the config scope (user, project or local settings) that plan line 17 depends on.

**F3. The plan does not say how its own phase will satisfy the capture gate it runs under.**
- Where: plan lines 33 and 53, spec lines 59-65.
- What is wrong: phase 1 runs under released 0.1.76, which refuses to advance without a completed measured turn (`skills/milestone/process-phase/SKILL.md:36`). Plan line 33 says native hook firing under 0.1.76 has not been observed. §9 lists no arm, entry check or `--completed` gate and names no event source for this worktree.
- Consequence: the phase can reach its record step and be refused, with no planned way out. An open PR #106 finding (r1 F3: hook and check can resolve different worktrees) applies directly, since this is a linked worktree.
- Reproduce: read only. I did not open the private journal or user client settings, so I cannot say whether a source is configured on this machine.

**F4. The spec's verification cases name no instrument, and drop two plan obligations.**
- Where: spec lines 57-65 and 9-18; plan lines 30 and 53.
- What is wrong:
  - The spec note contract requires each test to name its file, case and expected exit, with every branch having a case that can fail it. Four of the five rows are prose with no method, harness or retained evidence.
  - Plan §9 requires exercising the question "in a realistic phase setup before claiming behavior". The spec has no row for it and does not say how changed text gets run. `.devtools/project.md` says the released text runs, not the branch, and gives only a Claude route (`claude --plugin-dir plugins/dvtm`).
  - Criterion 4 (same guidance for Codex and Claude) has no obligation row and no case.
- Consequence: the phase can be recorded complete on text inspection alone. No test in `tests/` pins any of this wording (I grepped), so nothing fails if a branch is missing.
- Reproduce: read only, against `skills/milestone/process-phase/references/spec-note-contract.md` section 8.

**F5. The "exact" proposal has no source for its content, and one of its two options is not shipped.**
- Where: plan lines 15, 21 and 57; spec line 43.
- What is wrong:
  - No product file holds a native hook definition for either client. `docs/coders.html:91` says only that native hooks can be wired "if your client provides these event identifiers".
  - The only stream controller is a synthetic witness under `.planning/` in this repository (`docs/coders.html:89`). It is not in `plugins/`, and it launches synthetic prompts rather than driving a real turn.
  - The proposal's script path is not constrained. The Claude plugin cache on this machine is version-named (`~/.claude/plugins/cache/dvt/dvtm/0.1.67`), so a hook path into it goes stale at the bump this phase makes.
- Consequence: outside this repository, the agent composes the hook format from memory and offers a controller the user does not have. That is the "vague question" risk plan line 41 names, and nothing checks the proposal is correct.
- Reproduce: `grep -rl stream-witness plugins skills` returns nothing; the cache listing shows the versioned directory. The rest is read only.

**F6. The page list omits `docs/milestone.html`.**
- Where: plan line 21, spec line 30.
- What is wrong: `docs/milestone.html:312-317` carries the same "Required milestone phase capture" section as the two listed pages. Line 80 says auto runs "proceed without asking again at workflow gates".
- Consequence: after the phase, the site still says auto never asks while the skill asks about hook setup. That breaks the standing rule "The page that describes it is updated too". The unmerged close branch (`c6a7805`) edits lines 76 and 80 of the same page, so a conflict is likely.
- Reproduce: `grep -n "trusted submit and stop hook" docs/*.html` returns all three pages.

**F7. "Measured completion" reads as if an unmeasured completion exists.**
- Where: plan line 15 ("refuse measured phase completion"), spec line 44 ("keep measured completion refused"), against plan line 29 and spec line 63 ("phase completion remains refused").
- What is wrong: the two phrasings disagree. The "local-only/no-setup choice" (plan line 17) also does not say that choosing it blocks the phase record.
- Consequence: an implementer could write text that lets a declined setup close a phase as unmeasured. That weakens what the PR #106 gate refuses (`skills/milestone/process-milestone/SKILL.md:33`).
- Reproduce: read only.

**F8. One obligation is discharged in a section that does not exist.**
- Where: spec line 18.
- What is wrong: the row for PR #106 and record 003 says it is discharged in "Boundaries". The spec has no such section, and the inherited limit in plan line 33 appears nowhere in it.
- Consequence: by the spec contract this is an open item, and the phase record's boundary has nothing to repeat.
- Reproduce: `grep -n Boundar` on the spec matches line 18 only.

**F9. The completion predicate cannot be checked at close.**
- Where: plan line 3, against plan line 49 and spec line 25.
- What is wrong: completion requires the *released* workflow to ask, but the tag is an owner action after merge.
- Consequence: the close review cannot observe the stated predicate.
- Reproduce: read only.

**F10 (style).** The spec gives two size figures: 20 to 45 lines at line 47 and 30 to 45 at line 73. Plan line 11 says record 003 leaves native hook verification open; 003 does not say that. The statement is in the "could not check" sections of the three PR #106 reviews.

## 2. Checked and found true

- Released 0.1.76 says "Configure the submit and stop event source" with no owner question (`skills/milestone/process-phase/SKILL.md:34`).
- `coders` documents stream wiring and says native hooks need a verification turn (`skills/coders/SKILL.md:64`).
- The tree is 0.1.76, tagged `plugins-v0.1.76`. `release_plugins.py status` reports no change since the release.
- All eleven plan sections (0 to 10) are present, and the spec binds all seven standing design rules by name.
- The plan and spec do not claim hook trust. Plan lines 15, 17 and 41 and spec B2 and B4 separate asking, configuring, client trust and an observed turn. Plugin install is not said to write hooks; `plugins/dvtm` holds only `bin` and `skills`.
- The script supports the refusal branches. An unfired submit hook refuses the entry check, and an unmeasured or missing stop refuses `--completed` (`usage_capture.py:117-135`).
- No new runtime component is needed for the question itself. `coders.capture` is the capability the spec reuses.
- The prior milestone's close is not on main. The unmerged close sweep lists live hooks and an end-to-end 0.1.76 phase as accepted residuals, consistent with plan line 33.

## 3. Could not check

- Whether a working event source exists in this worktree. The private journal and user client settings are outside the authorized scope.
- Whether Claude Code or Codex fire submit and stop hooks with the fields the script reads. No live turn was run.
- The spec's two component index searches. The search command may write receipts in a project with `require_search`, and this review is read only.
- How Codex resolves the installed plugin path, which would need files under `~/.codex`.
- The full suite and the build, index and commit gates. No product bytes have changed yet.

VERDICT: CHANGES_REQUESTED
