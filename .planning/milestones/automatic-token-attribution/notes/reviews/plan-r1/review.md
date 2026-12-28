# Review of the automatic-token-attribution plan at `801c7384`

The plan's SHA-256 matches the brief (`c97caaa0…eb80`) and the checkout is at `801c7384abc6`. I read files and ran only `git`, `shasum` and one standalone `python3 -I` snippet that printed the shape of an evidence JSON. I ran no project code or tests.

**Summary.** The three phases can deliver the first result and cover all ten PR #322 findings. No finding shows a phase is infeasible. I request changes because F1 to F4 touch acceptance text or declaration lines that the plan ruling freezes. F5 to F8 are for the specs, and F9 is wording.

## 1. Findings

### Change before the ruling

**F1. Restoration is not ordered against later completion reads.** Plan lines 86, 116, 126.
- `check_phase` refuses unless the worktree binding is still the manual one with its activation (`skills/coders/scripts/usage_capture.py:347-351`). Candidate runs must match every binding field, including activation (`:355-358`).
- `arm` reuses an activation only when the previous binding had the same milestone and phase (`:227-229`).
- Completion is read again after the driver turn by native attest (`skills/phase/process-phase/scripts/phase_verification.py:68`), governed attest (`skills/commit-checks/scripts/governed.py:648`) and the roadmap worker (`skills/milestone/process-roadmap/scripts/worker.py:293`).
- The plan restores automatic mode "at explicit workflow finalization" but does not say which caller that is or what a later read returns.
- Consequence: a `check --completed RUN_ID` after restoration exits 1 with "arm the implementation worktree…". Re-arming the same phase mints a new activation, so that run then fails with "no matching driver run for this activation". The measured run can no longer prove completion.
- Reproduce (by reading): `arm --auto`, manual `arm`, submit, stop, `check --completed` exits 0, restore, repeat `check --completed`, re-arm the phase, repeat again.
- Ask: add this case to the §9 restoration row for the manual, native and governed routes, with the expected result. Name the caller that finalizes.

**F2. One selector carries the first result and five obligations.** Plan lines 10, 55-59, 63-71, 84, 96, 114, 122.
- `dvt-close` binds three requirements for eight obligations. `branch`, `planning`, `model`, `guidance` and `reviews` have no command of their own. The §6 concurrency cases have no phase owner.
- The phase-1 proof only requires `receipt["requirements"]["routing"]` to equal the bound command (`skills/phase/process-phase/scripts/milestone_state.py:245-247`).
- Consequence, one of two:
  - A node asserting only the named example exits 0 and satisfies the receipt, with the other four phase-1 obligations unproved.
  - Or every §4 row sits in that node, and the 60-minute first run cannot exit 0 until the D1, D2, F4, F7 and F8 work is done.
- Ask: keep `test_automatic_turn_routing` to the named example. Add requirement IDs with their own selectors for `branch`, `planning`, `model` and `reviews`. Name a check for `guidance`; `tests/test_plugins.py:451,535` already reads both pages.

**F3. The planning-root policy has no decision owner.** Plan lines 20 and 69.
- The PR-F7 acceptance adds accept and reject policy: default only when absent, reject escapes, symlinks and invalid settings. None of the seven adoption decisions covers it, and §0 does not call it procedural.
- `skills/components/references/rules.md` says a policy in configuration or a helper still counts, and tells the driver to stop on an undeclared policy before completion.
- The adoption scope is bound at the first ruling (`phase_tool.py`, `adoption_policy`: "restore the approved adoption scope and input").
- "The same directory as the phase tool" is also underdetermined. The tool reads `.devtools/phase_tool.settings.json` for a plugin install and a file beside the script for a synced copy, and refuses when they conflict (`phase_tool.py:105-106, 1218-1224`).
- Consequence: phase 1 either stops on an undeclared policy or needs a plan amendment.
- Ask: add a decision ID, or one "Procedural" sentence with the reason. Name the settings source the self-contained hook reads.

**F4. The bound commands are not in the project's gate form.** Plan lines 10, 20, 122.
- The plan binds bare `python -m pytest -q …`. `AGENTS.md`, `.devtools/project.md:284` and the earlier plans I sampled bind `uv run --no-project --python 3.11 --with pytest python -m pytest …`.
- The string is compared exactly (`milestone_state.py:246`).
- Consequence: a driver following `AGENTS.md` records a different string and the receipt refuses with "bind the exact dvt-mvp core requirement and command". The alternative is a hand-built environment outside the documented gate.
- Ask: bind the `uv` form, or state in §9 that an activated environment is required and how the pinned GND reaches `PATH`.

### For the specs

**F5. The version matrix is not enumerated and omits the PR head's own state.** Plan lines 79 and 115.
- §9 cites "the §4 version matrix", but §4 has none.
- `arm --auto` at `3702285b` writes `worktrees[key]` with a null milestone and role `unknown` (`usage_capture.py:212-229`). Phase 1 keeps writing that until phase 2 moves the marker.
- Consequence: a journal armed by a pre-phase-2 build keeps the null entry. On fallback to the 0.3.10 hook it still produces the PR-F2 rows that `report --rollups` refuses, while the compatibility test exits 0.
- Ask: list the cells. Journal state: 0.3.10 manual, null binding, candidate marker. Hook: `245bee81`, candidate. Harness: codex, claude. Say how the null entry is read and that only an explicit `arm` rewrites it.

**F6. Phase 2 changes review capture before phase 3 owns it.** Plan lines 79 and 88.
- `capture_review` raises "review worktree is unarmed" when `worktrees[key]` is absent (`usage_capture.py:412-415, 1577-1584`).
- An unscoped launch swallows that error (`skills/milestone/process-phase/scripts/review_tool.py:1105-1107`).
- Consequence: once the marker leaves `worktrees`, an automatic-only review appears to run with no row. That is neither option phase 3 is meant to choose between. I did not trace the lines after 1107.
- Ask: the phase-2 spec states and tests the review result under the marker.

**F7. Other workflow commands still fall through to the branch.** Plan lines 43 and 65.
- The guard matches only `process-milestone` and `process-phase` (`usage_capture.py:180-182`). The F1 acceptance row lists only those forms.
- Consequence: `/dvtm:start-milestone other` on `topic` is still credited to `reader/phase-1`, the same error as the first result.
- The row also requires at-sign and bare forms with no cited capture. `skills/workflow-routing/scripts/prompt.py:840-847` accepts only `/` and `$`, and checks the prefix against the configured provider.
- The decision table lists "provider" as an input, yet the first result needs `/dvtp:` to resolve in the dvtm package.
- Ask: add cases for `start-milestone`, `process-roadmap-phase` and `review-pr`. Say what "provider" decides. Record the reuse decision for `prompt.py`.

**F8. One report field merges milestones.** Plan lines 5, 41, 100.
- `coverage.assigned_by_phase` is keyed by phase ID alone (`skills/coders/scripts/usage_accounting.py:1508`). `rollups.phases` is keyed by milestone and phase (`:1980`).
- Consequence: `reader/phase-2` and `other/phase-2` in one journal print `{"phase-2": 2}`. The first example uses phase-1 and phase-2, so it cannot show this.
- Ask: name `rollups.phases` as the breakdown under test. Add a same-number case, or list the field as a residual in §7.

### Wording

**F9 (style).**
- Line 66 says "both branches" without naming `heads/topic`, although line 37 says the private review folder is unnecessary.
- Line 67 does not say whether an unparseable approval is relevant or irrelevant.
- Line 68 settles PR-F4, which that review marked for the owner's ruling, but §10 does not list it as a decision.
- Line 5 promises trust in the breakdown, while lines 100 and 128 exclude live qualification.

## 2. Checked and found true

- **Input binding.** The digest in `dvt-prerequisites` equals the tree digest of `notes/inputs` at `62c6a4447db7…`, recomputed by the tool's rule with `git` and `shasum`. The revision is an ancestor of HEAD.
- **Declarations.** By reading the validators:
  - `dvt-mvp` has the required fields and `core` is a prefix of the `dvt-close` phases.
  - The `routing` requirement and command agree across all three lines.
  - The adoption member has the required keys and matches `.devtools/gnd-adoption.json`.
  - `--route-only` exists in the released 0.3.9 tool.
- **First result is red at the baseline.** Both patterns accept only `dvtm:`, so the prompt goes to branch matching and credits `reader/phase-1`.
- **First result is observable.** `rollups.phases` reports `fresh_input`, `cache_read`, `output` and `driver_observations` per milestone and phase. Codex fresh input is inclusive minus cached, so 40 and 10 give 30. Automatic rows are not counted as driver observations.
- **All ten PR findings are mapped,** and each cited location shows the stated defect at HEAD.
- **Phase 2's preferred design is feasible.**
  - The 0.3.10 reader checks only `version`, `worktrees` and `runs`, and rewrites the whole state, so a separate marker survives an old hook.
  - `usage_accounting.py` is byte-identical between `245bee81` and `3702285b`.
- **Cited carryovers exist:** the desktop-usage-capture close sweep and §6 of the enforce-phase-token-tracking plan.
- **No release of the null binding.** Tags stop at `plugins-v0.3.10`.

## 3. Could not check

- Any test, the prerequisites check, the adoption route or whether GND 0.8.0 accepts an extended model. The brief forbids running project code.
- What `prompt` a live Claude Code or Codex submit event carries for a slash, dollar or at-sign invocation. Every payload in the repository's tests is synthetic.
- How Claude Code hook paths behave across a plugin upgrade. The plan's "stale launcher fallback" is the Codex stable pair.
- Whether any real journal already holds a null automatic binding. Journals are private and outside Git.
- The state of PR #322 on GitHub and its required checks.

VERDICT: CHANGES_REQUESTED
