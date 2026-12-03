Both files match the SHA-256 values in the brief, and HEAD is `1e6c39f7a276`. I only read files and code: I edited nothing, ran no fixtures or tests, and did not open `plan-r3/review.md` or `plan-r3/FINDINGS.md`.

## 1. Findings

**F1 (hardening, in the plan): ruling 1 is in §10 but not in the phase-3 deliverables or the rehearsal that tests them.**
- **Where:** plan line 40 (P3.1/P3.2), line 66 (§9 row 3) and line 79 (ruling 1); `skills/phase/process-phase/references/implement.md:21`.
- **What's wrong:**
  - Ruling 1 says every wave goes through a temporary integration branch, including a solo plan the supervisor runs, and that later-wave tasks may not start early.
  - P3 describes the integration branch only "for parallel tracks". Its provisional-commit sentence covers only "commits local to worktrees". For a single-plan wave it says only that "one matching audit suffices".
  - Neither P3.2 nor §5 says that `implement.md:21` ("single tasks of later plans whose inputs already exist") must be changed for adopted phases. That line is still there today.
  - §9 row 3 checks only two parallel plans, plus a single-plan wave needing one review.
- **Consequence:** A phase-3 change could pass every §9 rehearsal while a solo wave still commits tasks straight onto the phase branch before its audit (today's `implement.md` behaviour), and while the early-start permission is still documented. That is the gap behind round-2 findings F3 and F9.
- **Reproduce:** by reading only. Compare plan lines 40 and 66 with line 79, then `sed -n 21p` on `implement.md`.
- **Fix:** One clause in P3 and one in §9 row 3: a solo wave leaves the phase branch unchanged until its audit passes, and an early start on an adopted phase is refused.

**F2 (completeness, in the phase-1 spec; left over from round-2 F1): gap-closure plans in a phase that already adopted the contract.**
- **Where:**
  - Spec line 93 (D5: for a gap-closure plan, "dedup-init NN records a supplemental input tree").
  - Line 95 (D6: "A previously adopted phase retains its original contract").
  - Line 44 (the contract holds only "version 1 and base_commit"; a retry with conflicting data exits 1; `dedup-init` is described only for phases being upgraded).
  - `phase_tool.py:189` (`gaps_found → plan_approved` skips `tests_approved`, so `base_commit` is never refreshed).
- **What's wrong:** For an adopted phase, running `dedup-init` again with a new repair baseline is either a "conflicting retry" (exit 1) or a change to the original contract, which D6 forbids. The contract has no field for a supplemental tree. The D5 deferred form covers only *declared* outputs of earlier-wave plans.
- **Consequence:** A gap plan that reuses a definition the phase implemented but never declared in `adds` fails as "missing file" at the base tree. Its author can only exit 0 by writing `new because`. Two people implementing the spec would ship different exits.
- **Reproduce:** by reading only.
- **Fix:** Say whether a supplemental tree is appended to an adopted contract, under which command, and with what retry rule.

**F3 (hardening, phase-3 detail; incomplete under ruling 2): phases that are mid-implementation at upgrade.**
- **Where:** spec line 44 ("wave-start checks the committed contract before implementation and advance to implemented checks it again"); plan line 73 ("Advance to implemented checks the complete sequence") and line 46 ("one open across an upgrade").
- **What's wrong:** `dedup-init` is defined for phases at `tests_approved` (line 44) and `gaps_found` (D6). It is not defined for a phase already at `plan_approved` with some waves done. Such a phase has no contract and no audits for its earlier waves.
- **Consequence:** After the upgrade, `wave-start NN 2` or `advance --to implemented` on that phase either refuses work that ruling 2 says to grandfather, or passes under a rule nobody has written down.
- **Reproduce:** by reading only.
- **Fix:** This belongs in the phase-3 spec, but plan §5's "one open across an upgrade" should name which state it means.

**F4 (completeness, in the phase-1 spec): the empty-inventory rule says two different things.**
- **Where:** spec line 44 ("refuse an empty inventory", unconditional) and line 97 (D7: on an *adopted* phase an empty inventory is a hard dedup refusal); `phase_tool.py:2210` and `2238-2241`.
- **What's wrong:** Today an empty inventory is reported as `missing artifact: NN-MM-PLAN.md`, which a DEC can waive.
- **Consequence:** Read literally, step 5 makes that refusal hard on legacy phases too, so a documented `--override DEC-NNN` that works today would stop working. D7 limits the hard refusal to adopted phases.
- **Fix:** Make step 5 match D7.

**F5 (completeness, in the phase-1 spec): the D6 upgrade from `gaps_found` has no defined input.**
- **Where:** spec line 95.
- **What's wrong:** "If that revision cannot be recovered, require the owner to identify it" names no argument or file. STATE holds only the current status (`STATE_KEYS`, `phase_tool.py:217`). So the tool can't tell "no new gap plans" from "new gap plans" without first recording the plan set.
- **Consequence:** Case G's `gaps_found` upgrade has no command line the owner could rule on.
- **Fix:** Name the option, for example `dedup-init NN --approved-rev <sha>`.

**F6 (style, no observable consequence; left over from round 2):** The phase-2 reviewer's verdict is `move` (plan line 28), while the Plan verdict is `moves` (spec line 41).

## 2. Checked and found true

- **Ruling 2's deferred reference:** D5 requires an earlier-wave transitive producer and resolves it at the consumer's `wave-start`. That matches "resolve its actual definition before consumer dispatch". `parse_plan` already gives `wave` and `depends_on` (`phase_tool.py:1086-1115`), and the template carries both (`templates/PLAN.md`).
- **Ruling 2's grandfathering:** step 5 keys the legacy exemption to plan path plus original blob digest, and case G checks that both valid and invalid legacy plans keep their result (fixes round-2 F10).
- **Ruling 2's retained evidence:** D6 keeps evidence after squash or gc, with a fixture that has no Git object (round-2 F5).
- **Ruling 3:**
  - D7 makes dedup issues distinct from `missing artifact:`, so the DEC waiver at `phase_tool.py:2238` can't reach them (round-2 F4).
  - Plan §2 lets a duplicate be kept with a SUMMARY rationale.
  - Plan §6 and P2.3 cover the zero-addition case with no provider call.
  - Plan §10 requires reviewer coverage before a non-Python change can count as empty.
- **Ruling 4:** D1, step 1 and case C limit automatic coverage to Python under the configured source roots, and require declarations plus reviewer inventory otherwise (round-2 F8).
- **Round-2 F6:** JSON `null` is now used consistently (spec lines 41, 51, 65).
- **Round-2 F7:** `dedup-init` is named; the spec defines atomic creation, refusal on a conflicting retry, and a committed-contract check at `wave-start`.
- **The code supports the spec's premises:**
  - `TRANSITIONS` is linear through `tests_approved` (`phase_tool.py:183-190`), so recording the base there is well defined.
  - `gate_problems` still doesn't call `check_plan_reuse` (2182-2215), which is the gap P1.2 targets.
  - `check_doc_file` and `check_plan_reuse` have the signatures the spec gives (973, 989), and `phase_plans` exists (1118).
  - `wave-start`, `dedup-init` and `check --dedup` don't exist yet (CLI parser, 3012-3072).
- **References line up:** issue 74 is open with the stated title, and `held-by-checks/010-close.md` exists. The plugin manifests read 0.1.25; the newest tag is `plugins-v0.1.24`, so 0.1.25 is the version in the tree, not yet released.

## 3. Not checked

- No fixtures or test runs: the brief allows reading only, and every finding comes from reading.
- Whether phase plugins or synced installs deliver `review_tool.py` to Claude Code and Codex. The plan already makes that a phase-2 check.
- Whether downstream projects squash-merge phase branches.

**On approval:** none of these findings blocks approving the milestone plan. The four rulings sit in §10 as binding, and every round-2 finding is resolved in substance. F1 is a one-line plan amendment worth making at the plan gate. F2, F4 and F5 should be fixed before the phase-1 owner gate, and F3 belongs in the phase-3 spec.

VERDICT: APPROVE
