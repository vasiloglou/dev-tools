---
milestone: held-by-checks
station: phase-4
skill: process-phase
scope: phase-4
date: 2026-11-29
gates:
  - command: "python3 .planning/milestones/held-by-checks/notes/phase-4-corpus/check.py (merged phase 3 tool)"
    exit: 1
    output: "phase_tool.usage for trial"
  - command: "python3 .planning/milestones/held-by-checks/notes/phase-4-corpus/check.py"
    exit: 0
    output: "registered one local trial under its declared home; branch list and checkout preserved"
  - command: "uv run --no-project --with pytest python -m pytest tests -q -rs"
    exit: 0
    output: "724 passed, 3 skipped in 616.20s (0:10:16)"
  - command: "uv run --no-project --with pytest python -m pytest tests/test_tools.py -q -rs (implementation)"
    exit: 0
    output: "234 passed, 3 skipped in 427.69s (0:07:07)"
  - command: "uv run --no-project --with pytest python -m pytest tests/test_phase_rehearsal.py tests/test_phase_trials.py tests/test_phase_trial_rules.py -q -rs"
    exit: 0
    output: "38 passed in 150.42s (0:02:30)"
  - command: "python3 devtools/build_plugins.py --check"
    exit: 0
    output: "(no output)"
  - command: "python3 plugins/dvt-milestone/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: "(no output)"
  - command: "python3 plugins/dvt-milestone/skills/components/scripts/components_index.py changed --base a2d6389 --strict"
    exit: 0
    output: "changed against a2d6389 (a2d6389): 50 file(s) differ; 0 to fix, 0 warning(s), 0 to reread"
  - command: "python3 plugins/dvt-phase/skills/components/scripts/rules_check.py test --trials --require"
    exit: 0
    output: "42 examples judged"
  - command: "python3 plugins/dvt-phase/skills/components/scripts/rules_check.py test --search --require"
    exit: 0
    output: "18 examples judged"
  - command: "python3 plugins/dvt-phase/skills/components/scripts/rules_check.py test --handoff --require"
    exit: 0
    output: "6 examples judged"
  - command: "uv run --no-project --with pytest python -m pytest tests -q -rs (intermediate checkout)"
    exit: 1
    output: "6 failed, 697 passed, 3 skipped in 806.72s (0:13:26); source, rules and generated copies were changing during this run"
  - command: "uv run --no-project --with pytest python -m pytest tests -q -rs (during review repairs)"
    exit: 1
    output: "5 failed, 710 passed, 3 skipped in 811.80s (0:13:31); the in-progress source did not yet match the generated index and plugins"
  - command: "uv run --no-project --with pytest python -m pytest tests/test_own_index.py -q -k index_shows_which_script (before the F8 index correction)"
    exit: 1
    output: "1 failed, 9 deselected in 1.43s; seven script calls were observed, the old control expected six"
  - command: "uv run --no-project --with pytest python -m pytest tests/test_tools.py::test_pre_trial_sync_upgrades_and_runs_a_plain_trial_without_gnd tests/test_own_index.py::test_the_index_shows_which_script_runs_which -q"
    exit: 0
    output: "2 passed in 9.37s"
  - command: "python3 capture-rehearsals.py . (fresh synced local fixture)"
    exit: 0
    output: "start and resume each exited 1, 0 and 1; dispatch.log contained start and resume"
  - command: "python3 update-capture.py (HTML text compared with captured CLI stdout)"
    exit: 0
    output: "The visible terminal block matches the complete synced CLI transcript."
  - command: "python3 skills/milestone/process-phase/scripts/review_tool.py status .planning/milestones/held-by-checks/notes/reviews/phase-4-r1"
    exit: 1
    output: "done, 12 finding(s) in the ledger; repairs changed reviewed files"
  - command: "python3 devtools/release_plugins.py status"
    exit: 1
    output: "0.1.13 is ready: after the merge, run `release_plugins.py tag` on main"
evidence:
  - path: .planning/milestones/held-by-checks/notes/phase-4-spec.md
    sha256: d49eb9e92a0b067e4faa1510e7a4ddba6b3c085c72ce9062877b94a62d703e45
  - path: .planning/milestones/held-by-checks/notes/phase-4-spec-gate.md
    sha256: a50ca96f5c4f38a7bce4b982d3222433635da3bacc5122b12d4e47a8912f0470
  - path: .planning/milestones/held-by-checks/notes/phase-4-corpus/check.py
    sha256: 2bdda6a80a4bdc15ae887dbec77713a03c52df4e16ff13fcf42b978da160fc7c
  - path: .planning/milestones/held-by-checks/notes/reviews/phase-4-r1/BRIEF.md
    sha256: 8e210ffd4cde1da437b1a4ae73d3983e7068a94d3e459e4f44aa555e470a8430
  - path: .planning/milestones/held-by-checks/notes/reviews/phase-4-r1/brief.json
    sha256: 2231277176b25d677e61665730dbdca8299f9eaedefe01d396a1f03b4de7f89d
  - path: .planning/milestones/held-by-checks/notes/reviews/phase-4-r1/diff.patch
    sha256: 51184c8bf4f2b4913c850a84e6d4182fa620cc85993ea18661171a3990681fce
  - path: .planning/milestones/held-by-checks/notes/reviews/phase-4-r1/review.md
    sha256: 089b876d01440bdc7e2299b73b6226520b110b25c1338828fd5e6f2c557b139c
  - path: .planning/milestones/held-by-checks/notes/reviews/phase-4-r1/run.json
    sha256: b3a3713113414ea66252d34027fdf581b6e471dfb81c7aa718077956a10db0ee
  - path: .planning/milestones/held-by-checks/notes/reviews/phase-4-r1/FINDINGS.md
    sha256: 5535ade039b74d070aae21b0015f4f877797540b652a8896e85777fb214c2510
  - path: skills/components/scripts/rules_check.py
    sha256: 9d2c52d3fb006a0a4b5a454d0ab2cc831a17aa8098b547f60ae21f234438aa4c
  - path: skills/components/references/phase-trial-rules.json
    sha256: c8cd9ad2b8150aa7e43ffd78a444983bc5d51d62eb757c46c74b63f2ef183b50
  - path: skills/phase/process-phase/scripts/phase_tool.py
    sha256: d5fb335d5de460da21632364371c91e2d26393eff1763bb0f4f04ba1a403df3f
  - path: skills/phase/process-phase/references/trials.md
    sha256: d625e6c485675f4b442f0345c098833dab53553cffa2efb9b1457a16a3eccbae
  - path: tests/test_tools.py
    sha256: f4eb7ccdd838b648931712bc4818184ba9c5ef904c9807db732680fa699a43d4
  - path: docs/phase.html
    sha256: 649bd2e241d79fd5c0ec482e5616e266437167967a8377fa784b410013d9c961
  - path: devtools/PLUGIN_VERSION
    sha256: 976e7492a0ab4e0e742f1c8af5c345fde0d450bfb22c01b0e40c4cf80a42cd10
  - path: tests/test_phase_trial_rules.py
    sha256: c333086eebb45f8b572e2149c2b690c570fb6e0768c2f3d78055cf55be4d88ba
  - path: tests/test_phase_trials.py
    sha256: 5515bb4c620fb51471302abee6753e9d09d291d27e6adaa614f88665f22e8ef8
  - path: tests/test_phase_rehearsal.py
    sha256: 248b5f318dbf9267b025a78a1a80606ee595a7a70d2429c9db08a9e7c0be2af6
---

# Claim

A phase can register a trial, close it against evidence and cite it in its
prove record. For a declared paid entry point, a launcher can check its
request before dispatch. In a synced fixture, start and resume each refused
the request before rehearsal, dispatched after rehearsal and refused again
when the launcher changed. The dispatch log contained exactly two lines.

## Decision and delivery

The three GitHub gates for PR 61 succeeded at `d708e9e`. The owner authorized
a one-time admin merge at that head. GitHub recorded the merge at
`a2d638908b7522dab36f9e145522e056a2c6b1ff`. Phase 4 began on that commit
with `auto=true`. The first public trial-registration check exited 1 there.
Local commit `970177f` holds the failing check, spec, and delegated owner gate.
The owner separately authorized local commits, parallel Codex implementation
and one read-only Claude Code review using the existing subscription.

The registration stores the id, asset and rerun command. Native experiments
use GND v0.6.0 at `4fa91552f34fb5ba1305bd9c3642bc27b76fe86a`. GND owns
location, cost, spend decision and disposition. A successful native close
binds the conclusions by SHA-256. An incomplete or unreadable conclusion
produces the native command's diagnostic and leaves the registration open.
GND issue 357 delivered the metadata requested by GR-D13 before the spec gate,
settling Q6. A project without GND can register a zero-cost trial in a marked
plain folder. A fixture synced from release 0.1.9 kept its settings and used
that fallback after upgrading. Both plugins are built at version 0.1.13.

The new prove form names the trial that supports each method. The historic
11-column form remains readable where the context has no trial home. In
projects with a paid entry point, a zero-cost rehearsal records its request,
declared code, assets, and modes. The GND rules test whether one receipt
covers the launch. A separate explicit probe observes a refusal from each
configured fixture mode. The Verify transition reads that probe evidence.

## Gate output (verbatim)

    registered one local trial under its declared home; branch list and checkout preserved
    724 passed, 3 skipped in 616.20s (0:10:16)

The start and resume checks in the public phase page ran in a fresh local
repository using the synced phase tool, real Git and the pinned GND.
No paid launcher ran. The probe tests include a launcher that checks only
on start, a launcher that exits early for a different reason, and a launcher
that checks and propagates the refusal in every mode.

## Independent review

Claude Code (Opus) reviewed the captured patch at `f141774` with read-only
file tools and returned CHANGES_REQUESTED with twelve findings. It identified
changes to the live working directory and used the saved patch for its
findings. The driver verified all 46 hashes named by the brief. The driver
and the authorized Codex agents reproduced the findings. One repair is in
`2f2cbe7` and the remaining code and documentation changes are in `c61ae5f`.
The [findings ledger](notes/reviews/phase-4-r1/FINDINGS.md) gives each
disposition, control and repair commit. The reviewer did not run the tests.
The repaired bytes have driver verification but have had no second independent
review.

One repair uses the configured GND launcher for both trials and rules. Tests
ran an opaque wrapper and read quoted flow-style YAML. A separate offline
uvx run exercised the exact pinned package without a standalone GND executable
on PATH. Since the v0.6.0 JSON listing omits per-question outcomes, the phase
tool reads them using the conclusions reader in the pinned installation.

The original terminal capture omitted some receipt fields. A fresh synced
run captured the complete human-readable output, which matched the visible
terminal block on the phase page.

## Refactoring review

None needed beyond the changes recorded in this phase. Trial commands share
one registration reader, native metadata reader and writer lock. A launch and
its facts view share a gathering path. The CLI modes and the Verify transition
share the probe evidence reader. GND uses one receipt identity across all the
launch conditions. These are the same routines exercised by the public CLI
tests and the synced-launcher run.

## Boundary

A project chooses the rehearsal's assets, code paths and no-cost commands.
The explicit probe observes a call and a returned status. A fixture
that goes on to dispatch and ultimately returns the refusal code also
satisfies that observation. A never-registered trial that leaves no files
or branch and is never cited is invisible. Without GND, plain-folder records
provide reduced evidence about outcomes. Three filename cases are skipped
on the local macOS filesystem, where their byte sequences cannot be created.

## Open questions

Phase 5 owns the phase-branch check. Phase 6 owns hook installation and
closure of issue 55. The phase 4 fixtures exercised only local commands.
The adopter determines whether its real launchers propagate the refusal
before dispatch and whether its rehearsal covers representative assets.

## Refuted premises

A single mutable receipt per request lost evidence when a later run rehearsed
a different mode. In separate controls, a current receipt for one mode and an
older receipt for the requested mode could satisfy individual tests without
supporting the launch together. The public tests and rule examples now cover
both concurrent records and a split across two receipts. A separate trial
reader control showed that losing an open native SPEC could hide its cost.
The reader now reports the missing observation. Commit `2f2cbe7` contains
both repairs and their controls.
