---
milestone: held-by-checks
station: phase-5
skill: process-phase
scope: phase-5-integration
date: 2026-11-29
gates:
  - command: "bash devtools/ci_local.sh macos-3.14 linux-3.11 linux-3.14 (37da549, before main moved)"
    exit: 0
    output: "macos-3.14: 753 passed, 3 skipped. linux-3.11 and linux-3.14: 752 passed, 4 skipped each."
  - command: "python3 devtools/build_plugins.py --check"
    exit: 0
    output: "(no output)"
  - command: "python3 plugins/dvt-milestone/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: "(no output)"
  - command: "python3 .planning/milestones/held-by-checks/notes/phase-5-corpus/check.py"
    exit: 0
    output: "registered an existing phase branch twice; registration was idempotent and the checkout stayed on main"
  - command: "uv run --no-project --with pytest python .planning/milestones/held-by-checks/notes/phase-5-corpus/branches.py"
    exit: 0
    output: "status --phase 01: 202 local heads at 202 distinct tips, real GND, 1.521 s, exit 0"
  - command: "pytest tests/test_phase_round_checks.py tests/test_coders.py -q"
    exit: 0
    output: "112 passed in 55.23s"
  - command: "pytest -q tests/test_phase_round_checks.py::test_private_scope_measurement_and_supervisor_acceptance_on_the_same_round tests/test_search_requirement.py::test_every_documented_coder_receives_the_checked_bytes tests/test_own_index.py::test_the_index_shows_which_script_runs_which"
    exit: 0
    output: "3 passed in 18.63s"
evidence:
  - path: devtools/PLUGIN_VERSION
    sha256: a93167bc7b1e6cf2ffcbba0f51fea8122c7e61252cefe1f5152bee90beacd8b4
  - path: skills/phase/process-phase/scripts/codex_gate.py
    sha256: b76100bba5d96943fbb8df8f8437914a449bfc0a825c1790c928ccfca516faf9
  - path: skills/phase/process-phase/references/implement.md
    sha256: 5c6bdb2624f45292ad217bfbce2a6f9379129225c0e2d96e19dd137d987335b9
  - path: tests/test_phase_round_checks.py
    sha256: 68218e5bb67879960114f92480327c17be2c62935f15e114104ea38db74292df
  - path: tests/test_search_requirement.py
    sha256: 89a442ea278d9eade714452a4156dd9f27bcfd0a959b852eba691c42beff06d3
  - path: tests/test_own_index.py
    sha256: d1a8b4e86777450cb533946fc768cbed77f0128a1e5abfa2085fe98a3c684e66
---

# Integrating the updated main

All three local CI jobs exited 0 on `37da549`, the phase 5 repair in
[record 007](007-phase-5-ci.md). Before publication, six agent-quality pull
requests merged into main at `15001a0`. Under K11 the driver merged main
into the phase branch and regenerated the combined plugins at 0.1.20.

## Decision and verification

The full supervisor round command checks the working tree, records the
project checker exits and supplies the acceptance verdict. The agent-quality
trial runner uses a JSON command to measure scope. That command returns its
three existing fields and preserves the private patch. A fixture exercises
both commands on the same tree. The component index includes the callers
from both milestones.

The incoming Qwen and Kimi primary commands now receive their brief through
the existing checked-delivery command. The controls use local stand-ins for
the coders and exercise the documented invocations. The branch benchmark
remained below five seconds including GND. The independent review of
`a415286` precedes this integration.

## Refuted premises

A scope measurement alone cannot establish the outcomes of the project's
component and rule checks. Writing supervisor evidence during a private
trial would include that evidence in its measured patch.

## Open questions

Phase 6 owns installation of the checks and the issue sweep. The owner
decides when to merge the phase 5 pull request.
