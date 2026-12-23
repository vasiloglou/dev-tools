The plan file's SHA-256 matches the brief (`83ad4702…8eb6`) at `64847da17b11`, so I reviewed the named bytes. Everything below was read, not run: no project code, tests or builds were executed.

## Findings

F1: The pinned prerequisite input is the directory Phases 1 and 3 must edit
- **Class:** blocking.
- **Plan lines:** 18, 20, 24, 76–78.
- **Evidence:**
  - The plan pins `skills/coders/scripts` and says "Keep that reference immutable".
  - `prerequisite_input` (`skills/phase/process-phase/scripts/phase_tool.py:2036-2061`) requires that directory to equal the pinned tree, else `changed input directory`.
  - `plan_prerequisites` (`milestone_state.py:806-829`) applies that at the gate commit, the current commit and the live working tree, on every `binding()` call (`milestone_state.py:1069`, `1276`, `1283`; `phase_verification.py:596`).
  - The pin cannot be amended after the first plan ruling: `adoption_policy` refuses with "restore the approved adoption scope and input" (`phase_tool.py:1984-1987`, `milestone_state.py:785-804`).
  - Phase 1's consumer `hook` is at `skills/coders/scripts/usage_capture.py:365`.
  - Phase 3's generated decision table is at `skills/coders/scripts/usage_accounting.py:20`, written by `devtools/build_plugins.py:340-367`.
  - All eight earlier plans with this declaration pin a corpus, example or fixture directory, never the source being changed.
- **Consequence:** the first edit to `usage_capture.py` makes native progress (setup, resume, verify, complete, close) refuse with `BAD_PREREQUISITE … changed input directory: skills/coders/scripts`. There is no amendment path once the plan is ruled.
- **Remedy:** before the plan gate, pin a directory no phase edits, such as a committed synthetic A/B event corpus under the milestone's `notes/`. Cite the released implementation by revision in prose only.

F2: The adoption declaration gives three decisions one consumer that fits only the first
- **Class:** hardening.
- **Plan lines:** 20, 22–28.
- **Evidence:**
  - The declaration binds all three decisions to `"consumer":"usage_capture.hook"` under outcome `delivery`; the table gives the other two different consumers (`build_plugins.py`, `review_tool.py`).
  - `bind_decisions` (`phase_tool.py:2346-2365`) needs a `--rule` for every declared decision in one command. Each rule's consumer must equal the plan's consumer as `FILE.py:FUNCTION` or its full dotted path; `usage_capture.hook` is neither for a file under `skills/coders/scripts/`.
  - `skills/components/references/rules.md:368` requires a consumer that accepts one Boolean; `hook` takes four arguments.
  - `rules.md:392-393` says a route alone cannot satisfy verification.
  - The scope is frozen at the first ruling, as above.
- **Consequence:** the documented evidence-lane command and its `--verify` would refuse with "consumer differs from approved plan" for the Phase 3 and 4 decisions. Phase 1's `--verify` would need rules and consumers that do not exist until Phases 3 and 4. I could not tell whether earlier milestones with short consumer names used `--route-only` instead.
- **Remedy:** state in §0 which verification command must exit 0 per phase. Give each decision's consumer in `FILE.py:FUNCTION` one-Boolean form, or name the application-skill proof route explicitly.

F3: Section 7 excludes "production hook changes" while Phase 1 changes the shipped hook
- **Class:** hardening.
- **Plan lines:** 24, 61, 103.
- **Evidence:** `hook` returns silently for an unarmed checkout (`usage_capture.py:379-380`). Reporting "different checkout" therefore requires changing the handler every installed `UserPromptSubmit` and `Stop` hook runs. Line 103 puts "production hook changes" outside the grant without defining the term.
- **Consequence:** at the Phase 1 spec gate and diff review, the same edit reads as in-grant or out-of-grant depending on the reader.
- **Remedy:** one sentence in §7 saying what is excluded (for example installed hook registrations and settings) and that the shipped `hook` handler is in Phase 1's scope.

F4: Phase 1 acceptance requires a "real submit" and live evidence the grant excludes
- **Class:** hardening.
- **Plan lines:** 63, 103, 111, 119.
- **Evidence:** line 63 asks for "A real B submit and stop" and to "Record synthetic and live evidence separately". Line 119 makes "cover real submit" a required observation of a pytest selector. Line 103 excludes live client qualification and line 111 grants no execution budget.
- **Consequence:** the selector can exit 0 on a fixture event carrying a correlation value no genuine Claude event carries. A reviewer cannot say whether Phase 1 is complete without a live submit.
- **Remedy:** define "real" as an ordinary non-probe synthetic submit/stop pair. Require the probe's carrier to be a field present in a sanitized genuine Claude hook event. State that live evidence is optional and reported as a gap.

F5: The hold recommendations for #288 and #209 rest on records absent from the reviewed history
- **Class:** completeness.
- **Plan lines:** 40–41, 132, 138.
- **Evidence:** `aa1d0bb1` and `d0441bf6` are not ancestors of `64847da1`. No `independent-plan-drafts` or `focused-delivery` folder is tracked. No tracked file is named `verdict.md`, `offline-gnd-193.md` or `timing-retrospective.md`.
- **Consequence:** on beast-3 or in a fresh clone, "seven plan findings remain open", "zero complete pairs" and "round 1 counts against its three-round cap" cannot be verified by the close reviewer or the owner.
- **Remedy:** label these as inherited claims not verifiable from this baseline. Have the `decisions` obligation produce a tracked, sanitized summary with digests of the local sources.

F6: The `decisions` and `privacy` obligations have no named criterion, and the holds have no deferral rows
- **Class:** completeness.
- **Plan lines:** 59, 83, 87, 117–124.
- **Evidence:**
  - `coverage` (`milestone_state.py:1007-1023`) makes every obligation map to a named requirement command, and the close declaration has only four.
  - `decisions` can only map to the panel pytest, which cannot judge it.
  - Row 1 of §9 names no privacy observation (no paths in output, foreign and absent sessions indistinguishable).
  - The three studies have no `dvt-obligation … "defer"` line, which `start-milestone` asks for.
- **Consequence:** two obligations show as covered on a command that does not check them, contrary to line 115. A study selected later has no stable ID to transfer.
- **Remedy:** add the privacy observations to row 1. Either drop `decisions` in favour of the existing close question or give it a checkable artifact. Add three deferral rows.

F7: Phase 4 does not say what happens to the three seats that run on direct API routes today
- **Class:** hardening.
- **Plan lines:** 39, 85, 97.
- **Evidence:**
  - Only four seats have CLI drivers; `glm`, `qwen` and `deepseek` use chat-completion endpoints (`review_tool.py:1745-1751`).
  - Line 85 rejects "raw chat fallback" and says a simulated route never qualifies a live seat.
  - Line 97 authorizes no new provider access or credential.
  - The panel quorum minimum is three (`review_tool.py:3100`).
- **Consequence:** on release, either three of seven seats are held on every panel run, leaving one seat of margin, or the direct routes stay eligible against the stated rejection. This changes what a gate refuses in other projects, and the spec author cannot tell which is intended.
- **Remedy:** one sentence deciding whether an existing direct route stays eligible (labelled as such) until its harness route has live evidence. Add that case to row 4 of §9.

## Left to a phase spec (not defects)

- Where the probe state is stored and how the journal stays byte-equal.
- `hook --trace-root` takes a single path (`usage_capture.py:1434`), so the spec must say what "a root covering both" A and B means.
- `devtools/ci_local.sh parity` hard-codes file digests and the count line, so each phase that adds parity cases must update them.
- The manifest format in Phase 3.

## Checked and found true

- The pinned tree digest `9584b756…96cb` recomputes correctly with `git` and `hashlib`, and the directory is unchanged at HEAD.
- `4784560d` is the 0.3.0 merge and an ancestor of HEAD; the only change since is the plan file.
- The MVP, prerequisite and close `delivery` commands are identical strings; `core` is a prefix of the close phases; the close declaration has the four required keys.
- Seven seats and the Light and Full profiles exist, so 7 × 2 × 2 = 28 holds.
- `--no-reuse-session` exists, and `test_claude_follow_up` covers only `verification` and `spec`, as the plan says.
- `review-pr` already has the four-value reuse rule.
- All nine cited component IDs and all linked files exist.
- Adoption mode is `incremental`, and the two existing decision rules are present.
- The three holds are not prerequisites, are not in the close phase list, and line 87 forbids starting them.

## Could not check

- The contents and state of issues #292, #296, #290, #277, #288, #209, #221, #294, #281, #285 and #283 (no network).
- Whether the proposed tests can meet their expectations, or the 60-minute checkpoint (nothing run).
- The shape of a genuine Claude hook event and Claude's transcript layout.
- Whether a Claude-driven phase in this linked worktree would trip the plan's own "stop on missing capture" rule (line 109) through the #292 failure. Worth one sentence in §8 naming the fallback.
- Whether earlier milestones' short-name adoption declarations ever ran `--rule` or `--verify`.

VERDICT: CHANGES_REQUESTED
