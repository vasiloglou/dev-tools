I reviewed the milestone plan against the brief's question. The plan file's SHA-256 matches the brief (`e3b0da99…e3eb`) and HEAD is `7a3b194a9386`, so I read the right bytes. I also checked all seven issues on GitHub (all open) and read the code the plan cites. This was read-only: I ran only `grep`, `sed`, `shasum` and `gh issue view`, and edited nothing. I did not open the earlier `review.md`/`FINDINGS.md` in `plan-r1/`, so this review isn't anchored on them.

## 1. Findings

**F1 — The phase 2 criteria are written only for the `dvtp` driver, but the milestone workflow (`dvtm`) has no command those criteria can test (completeness; affects C3).**
- **Where:** `reliable-phase-checks-plan.md:54`, `:67`, `:93`.
- **What's wrong:**
  - P2.1 tests "phase status, first advance and `wave-start`". P2.2 tests "status, advance, complete and `check.py --range`". All of these are `phase_tool.py` commands in the `dvtp` workflow.
  - `skills/milestone/process-phase/` ships only `scripts/review_tool.py`. Its phase entry is written instructions: `SKILL.md:34` says to run `reach_gate.py begin` only "when the cumulative base enables `.devtools/reachability.json`".
  - §5 (line 67) says `dvtm` "needs an observable check" but never names which command it is or what exit code it should give.
- **What someone would see:** phase 2 can meet every §9 row while a `dvtm` phase still starts with no hook, and skips reachability without a word. Those are exactly #88 and #89, on the workflow this repository itself runs under.
- **Reproduce:** `ls skills/milestone/process-phase/scripts` lists only `review_tool.py`. `grep -n "phase_tool\|wave-start\|status" skills/milestone/process-phase/SKILL.md` finds only the procedural line 34.
- **When it matters:** the phase 2 spec and owner gate. Not needed before phase 1. The plan should still amend §4 and §9 so P2.1 and P2.2 name a `dvtm` check with an exit code, for example a doctor or entry command the instructions run and record.

**F2 — The phase 2 refusal policy has no rule for installations that already exist (hardening; affects C3).**
- **Where:** `:54`, `:93`, `:107`.
- **What's wrong:** the proposed default is to refuse hookless entry unless a per-phase opt-out is recorded, and P2.1 also covers `wave-start`. The plan never says:
  - what happens to a phase already past entry when the adopter upgrades the plugin;
  - what happens to projects that never adopted commit checks. In that case `install.py:118` only emits a hook row `if adoption`, so for a project with no unit there is nothing for an effective-hook check to observe.
- **What someone would see:** after upgrading to the phase-2 release, a project with an active phase gets refused at its next `wave-start` until it writes a DEC. A project that never adopted commit checks needs a DEC for every phase.
- **Reproduce:** read-only. Compare `install.py:100–131`, where the doctor rows depend on `unit_location`, with plan line 54.
- **When it matters:** add it to the §10 phase 2 decision before the phase 2 owner gate. The spec can settle the mechanism.

**F3 — §3 says phase 5 can run alongside phase 2, but both change the same command, files and release (hardening; affects C2).**
- **Where:** `:46`, `:48`, `:54`, `:60`, `:98`.
- **What's wrong:**
  - P2.2 changes what `reach_upgrade.py inspect` shows. P5.1 makes `inspect` lead to its suggestions.
  - Both update `reach.md` and the adoption page.
  - Every phase runs `release_plugins.py bump` and regenerates `plugins/` and the component index.
  - §3 says the table lists "which phase outputs each phase actually consumes", yet it doesn't list phase 5's use of phase 2's `inspect` output.
- **What someone would see:** if the two run in parallel, both branches bump the same version, the generated trees and index conflict, and `inspect` JSON can change twice without one agreed shape. §0 requires existing JSON consumers to keep working.
- **When it matters:** before phase 5 starts. Either make phase 5 depend on phase 2 for the `inspect` shape, or fix that shape in the phase 2 spec. Not needed before phase 1.

**F4 — The case #90 actually reported is deferred to "separate reconciliation", which has no home (completeness).**
- **Where:** `:56`, `:82`.
- **What's wrong:** in #90 the owner fast-forwarded the branch with no receipt, and the next `wave-start` now fails with "missing wave accepted evidence". P3.1 adds a supported override for the future only. Reconciling branches that were advanced by hand is out of scope (§7), but it isn't recorded as a residual or carryover with a destination.
- **What someone would see:** #90 can be closed while the reporter's branch still refuses `wave-start`, and nothing tracks the gap.
- **When it matters:** at close, as a residual (or name it in §7 now). It doesn't block any phase.

**F5 — The single GND pin doesn't reach workflow files adopters have already copied (hardening).**
- **Where:** `:18`, `:52`.
- **What's wrong:** the plan checks that the declaration propagates to shipped templates and docs. Adopters have copied `skills/commit-checks/references/components-check.yml` and `examples/*.yml` into their own `.github/workflows/`, where they pin `391db8de…`. Doctor checks `gnd_command` but not those copies.
- **What someone would see:** after the pin moves, an adopter's CI judges with the old GND revision while doctor reports a match locally.
- **When it matters:** the phase 1 spec can settle it, either with a doctor row or with documented guidance.

## 2. What I checked and found true

- **C1 holds.** Each of #87–#93 has exactly one phase and a criterion a fixture can fail: P4.1 pins ranking plus a low-match control, P5.1 reconciles counts against the raw report, P3.1 includes a still-blocking successor wave.
- **Baseline facts are correct:**
  - The reach scripts import `tomllib` at the top of the module (`reach_gate.py:10`, `reach_evidence.py:6`, `reach_upgrade.py:11`, `install.py:12`, `python_reach.py:12`), while `phase_tool`, `check.py`, `components_index` and `coder_pool` import it lazily.
  - `README.md:170–171` advertises 3.9 for some tools.
  - `check.py:156` checks only "GND 0.6.0 or later".
  - `phase_reach_evidence` returns silently (`phase_tool.py:3517–3518`).
  - `wave_previous` replays frozen audits (`:2828–2846`).
  - `reach_upgrade` has decline and reconsider (`:297`). The decline is stored in the committed `.devtools/reach-upgrade.json`, so a decline can be shown in PR and range runs.
- **The GND pin is repeated** in about 15 maintained files (scripts, references, docs, examples, CI, `ci_local.sh`), which matches #93 and P1.2.
- **Wave audits don't call `components_index changed`,** so phase 4 can't invalidate phase 3's frozen audit replay. Running phases 3 and 4 in parallel is sound.
- **Phase 1 needs no decision before it starts.** Dropping 3.9 support and how severe GND drift is are already owner-gate items, and `phase-1-spec.md` makes them concrete as D1–D3, the `dvt-python` launcher, `toolchain.json`, and coverage of trusted-base replay (T4).
- **The CI cadence is consistent:** the phase PR runs one Linux job (`project.md:77`), so the 3.11 smoke via `uv --python 3.11` fits inside it.

## 3. What I could not check

- I ran no tests. The plan describes behaviour that doesn't exist yet.
- I didn't check whether a reader on an older plugin version (for example a hand-off between machines on different releases) would wrongly admit a phase 3 override receipt. That belongs to the phase 3 spec.
- I didn't check how `release_plugins.py bump` handles two branches that both bump the version (relevant to F3).

None of these findings blocks starting phase 1. F1 and F2 need plan amendments before the phase 2 gate, F3 before phase 5 starts, and F4 and F5 are hardening and completeness items.

VERDICT: CHANGES_REQUESTED
