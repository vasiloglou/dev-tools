---
milestone: held-by-checks
station: phase-5
skill: process-phase
scope: phase-5
date: 2026-11-29
gates:
  - command: "python3 .planning/milestones/held-by-checks/notes/phase-5-corpus/check.py (at 4ccb224)"
    exit: 1
    output: "unrecognized arguments: --register topic/round --phase 05"
  - command: "python3 .planning/milestones/held-by-checks/notes/phase-5-corpus/check.py"
    exit: 0
    output: "registered an existing phase branch twice; registration was idempotent and the checkout stayed on main"
  - command: "uv run --no-project --with pytest python .planning/milestones/held-by-checks/notes/phase-5-corpus/branches.py"
    exit: 0
    output: "status --phase 01: 202 local heads at 202 distinct tips, real GND, 2.038 s, exit 0"
  - command: "python3 devtools/build_plugins.py --check"
    exit: 0
    output: "(no output)"
  - command: "python3 plugins/dvt-milestone/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: "(no output)"
  - command: "python3 plugins/dvt-milestone/skills/components/scripts/components_index.py changed --base origin/main --strict (after repairs)"
    exit: 0
    output: "changed against origin/main (4ccb224): 47 file(s) differ; 0 to fix, 0 warning(s), 0 to reread"
  - command: "python3 plugins/dvt-phase/skills/components/scripts/rules_check.py test --handoff --require"
    exit: 0
    output: "6 examples judged"
  - command: "python3 plugins/dvt-phase/skills/components/scripts/rules_check.py test --search --require"
    exit: 0
    output: "18 examples judged"
  - command: "python3 plugins/dvt-phase/skills/components/scripts/rules_check.py test --trials --require"
    exit: 0
    output: "42 examples judged"
  - command: "python3 plugins/dvt-phase/skills/components/scripts/rules_check.py test --branches --require"
    exit: 0
    output: "2 examples judged"
  - command: "uv run --no-project --with pytest python -m pytest tests/test_tools.py -q -rs"
    exit: 0
    output: "236 passed, 3 skipped in 183.93s (0:03:03)"
  - command: "uv run --no-project --with pytest python -m pytest tests/test_phase_branches.py -q (after repairs)"
    exit: 0
    output: "17 passed in 14.64s"
  - command: "uv run --no-project --with pytest python -m pytest tests -q -rs (during changes to the generated index)"
    exit: 1
    output: "3 failed, 745 passed, 3 skipped in 434.82s (0:07:14). All three failures checked index currency."
  - command: "uv run --no-project --with pytest python -m pytest tests -q -rs (settled source)"
    exit: 0
    output: "753 passed, 3 skipped in 758.69s (0:12:38)"
  - command: "python3 skills/milestone/process-phase/scripts/review_tool.py status .planning/milestones/held-by-checks/notes/reviews/phase-5-r1"
    exit: 1
    output: "phase review by claude (opus), done, 6 finding(s) in the ledger; repaired files changed after the independent review"
  - command: "python3 devtools/release_plugins.py status"
    exit: 1
    output: "0.1.14 is ready: after the merge, run `release_plugins.py tag` on main"
evidence:
  - path: .planning/milestones/held-by-checks/notes/phase-5-spec.md
    sha256: 9175fb3ae860dbad4df3a28698dc6fe5cf37aec5be14f4d7326273a9d21be5fa
  - path: .planning/milestones/held-by-checks/notes/phase-5-spec-gate.md
    sha256: 56fa989bf3e965b9fafcbc88f689209820185fde341195386b964c69e84b1c66
  - path: .planning/milestones/held-by-checks/notes/phase-5-corpus/check.py
    sha256: ee98848b1fb611776e4ffd1157bf7dffd0fedc4b8d033d0cabeeafba1c80b4f5
  - path: .planning/milestones/held-by-checks/notes/phase-5-corpus/branches.py
    sha256: ff820d2de961a2cf9dd2e74150465195a6c51a3e06ff6045eadc6fd3e956e336
  - path: .planning/milestones/held-by-checks/notes/phase-5-corpus/branch-session.txt
    sha256: 4eb1bdfed8cb961f3c05cfd51c49ee5953c8276af46b4b624ce020fbce21d311
  - path: .planning/milestones/held-by-checks/notes/reviews/phase-5-r1/BRIEF.md
    sha256: 5d38631696047f279888d761129118af5567fa8bae326175151e43cd5acec187
  - path: .planning/milestones/held-by-checks/notes/reviews/phase-5-r1/brief.json
    sha256: c60fdd15020eaf84dbcd8df8c6fbc2cac5b0b256cc0905b393b2b2359c3826a5
  - path: .planning/milestones/held-by-checks/notes/reviews/phase-5-r1/diff.patch
    sha256: 240ec1289e862f5ff0dfe270722aad60b10eac8a17331b2a34b4d739ffc833a9
  - path: .planning/milestones/held-by-checks/notes/reviews/phase-5-r1/review.md
    sha256: 61e9de20bcde898d1e042e17c44388ee6f999fce5c7ff32ec46ec487c945f6d9
  - path: .planning/milestones/held-by-checks/notes/reviews/phase-5-r1/run.json
    sha256: 0db88a4428ae6a796483801a8e9fed5446a2e1b1586ed5e60dc0af4d6f0a2538
  - path: .planning/milestones/held-by-checks/notes/reviews/phase-5-r1/FINDINGS.md
    sha256: c4166a823c1e0c5565a6483eedc887884ba14500aa4ba84aae5c8bc7d07b81ea
  - path: skills/components/scripts/rules_check.py
    sha256: 816c7a2401765a847e7958de548d5f576c10dd9fce027681f565137fd187b2b6
  - path: skills/components/references/phase-branch-rules.json
    sha256: 865f3fcc94c6dc29457c0d40e8d37550eb302bc695bcc15fe758e6d49274c6f9
  - path: skills/phase/process-phase/scripts/phase_tool.py
    sha256: b216cfb208c7857caf76cf8176ebe24da83f4997b958ec81be49a52276bb3b62
  - path: skills/phase/process-phase/scripts/codex_gate.py
    sha256: 8605f3f3b2e9de0831128cba656d2c4088a1170662926d8e8e40b70d6d4b91ec
  - path: tests/test_tools.py
    sha256: 9755e0fad0196487657288b44586a77bd60ef2fc7ca43e28660c1b56a459e0d7
  - path: tests/test_phase_branch_rules.py
    sha256: 866bd79cf50b0adf41c04f37feb4684752e34cc46f0227e854bcdc6d8e693092
  - path: tests/test_phase_branches.py
    sha256: 767ad403d84ef936798c7b21c7e497c235084814509d07f1d47810e8a0307db6
  - path: tests/test_phase_round_checks.py
    sha256: b27dcc828541a6d138b93b538fd12badf9d9a4d8237e6d9c5892facea257726a
  - path: docs/phase.html
    sha256: e9db18bfd130d80f8a0793df444ffc28414209ea682e2083cbf159f49bc1f2f8
  - path: devtools/PLUGIN_VERSION
    sha256: 9940d4b5219de8404015bc18af844c88d7e9e9105682a5d47b1d369d027dbd25
---

# Claim

On the merged phase 4 tool the branch-registration acceptance check exited
1. The implemented command registered an existing local branch, repeated the
registration idempotently and preserved the checked-out branch. In a separate
fixture, a commit to a file named by a phase plan blocked advance until its
branch was registered. The phase page shows the two transitions and the
intervening registration.

## Decision and delivery

GitHub reported success on Ubuntu 3.11, Ubuntu 3.14 and macOS 3.14 at
`1c882f2` on PR 65. Its ruleset required an approving review and its regular
merge was blocked. The owner authorized a one-time bypass at that exact head.
GitHub recorded merge `4ccb2249c4d7a23cb90bf0f698c5e8b1a2faf386`. The phase
5 branch started at that commit. Commit `0eb0a3a` contains the failing
acceptance control and the delegated spec gate under `auto=true`. The owner
authorized phase 5 local commits, parallel Codex agents and one read-only
Claude Code review through the existing subscription.

The opt-in branch check reports Git history touching the phase directory or
declared plan paths. A branch qualifies through a registration for that phase
or the phase's trial register. GND judges those relations using the same
configured launcher as the trial checks. The pinned public release was still
v0.6.0 at `4fa91552f34fb5ba1305bd9c3642bc27b76fe86a` at the spec gate.
The same-phase exclusion, trial branch alternative, explicit negative example
and unavailable-judge case all have executable controls.

The round gate retains its allowlist and line budget. Where a component
catalog or project rules apply, it checks the working tree, reports command
outcomes and appends one line to the active phase evidence log. A local synced
project rejected a new untracked module lacking a component and accepted the
repaired catalog. Both runs preserved the Git index. Both plugin distributions
are built at 0.1.14.

## Gate output (verbatim)

    registered an existing phase branch twice; registration was idempotent and the checkout stayed on main
    status --phase 01: 202 local heads at 202 distinct tips, real GND, 2.038 s, exit 0
    753 passed, 3 skipped in 758.69s (0:12:38)

The timed fixture created a separate commit at each of 200 extra local
heads, in addition to the base and the branch holding phase work. The run
includes the Git observations and GND's judgment. The site transcript
uses the actual public plugin output. A separate off-mode check exercised
status, advance and complete against the pre-milestone release with an
unregistered side branch. Their output, exits and resulting state matched.

## Independent review

Claude Code read commit `a415286` in an isolated checkout. The driver verified
all 41 file digests in the review brief. Claude returned six findings and
requested changes. Commit `658a483` supplies the missing benchmark, checks
both transitions with an unavailable judge, corrects the orientation guide
and adds the full status capture. The [findings ledger](notes/reviews/phase-5-r1/FINDINGS.md)
records those four fixes and the controls behind two rejected changes.
The driver also reproduced the pathspec environment case raised at the end
of the review. All five new controls failed before the repair and exited 0
afterward. The independent review covered the implementation commit. The
driver verified the repairs with public commands and the test suite.

## Refactoring review

The branch and trial rules share the configured judge launcher and the
guarded example evaluator. An error identifies the rule family that needed
the judge. The branch register reuses the state writer’s lock. The coder
gate reuses the project’s checkers and bases its outcome on their exit codes.
The reviewed optional skip annotation explains the outcome in the evidence
log. The driver found no further refactoring needed in this phase.

## Boundary

The phase can observe only local heads and the plan declarations available
in its checkout. A branch on another machine is outside that population.
Git reachability determines which commits belong to the branch. Squash merges
and cherry-picks can leave an original commit on a local branch even when
the base has identical file contents. Registration in another phase covers
only that phase.
The 202-tip performance figure is a measurement on this machine. A round
log records the checks launched from that command. It cannot establish
that the supervisor read the diff or ran the command each time a coder
returned work. Phase 6 owns the shared hook and pull-request integration.

## Open questions

The next phase owns installation and closure of issues 54 and 55. The owner
authorized publication once the findings were resolved, the record committed
and all three local CI jobs exited 0. The owner decides when the phase pull
request merges and when to tag a plugin release.

## Refuted premises

A history scan restricted to ordinary commits missed a merge resolution that
introduced its own change to a phase file. Treating every result supplied by
a legacy primary branch as belonging to the active phase could reassign it
on activation. Separate controls now cover a base-only merge, work introduced
during a merge, explicit activation and inference of the next phase. Looking
up a branch judge through the trial helper also exposed a misleading error
code when GND was unavailable.
