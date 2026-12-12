# Phase 3 write guard verification

The controller verified the open phase-03 Codex driver run before writing
its active marker. The driver matched that marker to the journal before
product edits and rechecked the active capture with the installed command.
The controller owns completed-turn verification.
The original 27-case corpus, its SHA-256 and failing run are retained as
`offline-red-*`. Each case failed at setup because the guard option was
absent. The green corpus uses the delivered guard CLI envelope and an
explicit roadmap fixture branch. Its original expected outcomes are intact.
The later cases cover upgrades, plan drift, the Claude Edit envelope and
callback input errors.

## Native results

The final Codex host batch in `native-codex-final/` verified all 13 cases on
Codex CLI 0.174.0 with plugin delivery. The numbered native events retain the
hook starts, final outcomes and matching request identity. The fixture records
the initial, expected and actual target bytes as hex and SHA-256. The definition
digest and recorded trust states distinguish the changed definition from the
original.

- Known pending approval and a changed committed spec blocked the native
  implementation patch. The requested target remained absent.
- The same implementation patch wrote the expected bytes with committed
  approval. The pending planning case wrote its approval file. The unknown
  phase case left the decision to native permissions and the write succeeded.
- A disabled or untrusted guard left the native write available. A changed
  Codex command stayed inactive with trust status `modified`. Re-trusting
  the changed definition restored denial on the pending fixture.
- With `onFailure: "block"`, a command error, a timeout and malformed JSON
  each blocked the native tool and left the target absent. The error control
  with the field removed reported a failed hook and wrote the expected bytes.

The earlier host runs and sandbox attempts are retained separately. The initial
Codex host prompt produced a trailing period in the proposed bytes and did not
satisfy the original fixture expectation. The final batch places the requested
line after the instructions. The expected target bytes did not change.

Claude Code 2.1.337 with sync delivery reached the weekly provider limit on
the host before a native write request. In the sandbox the prompt callback
started and completed before authentication failed. These observations
establish prompt callback transport and the provider boundary. Claude
`PreToolUse` activation, actual write decisions and native failure behavior
remain unverified. The offline corpus exercises the Claude callback envelope.
Claude documents `onFailure: "block"` for supported command hooks starting with
2.1.295. Codex's release notes describe the same setting for synchronous
`PreToolUse` command hooks. [Claude hook reference](https://code.claude.com/docs/en/hooks#block-the-action-when-a-hook-fails), [Codex changelog](https://learn.chatgpt.com/docs/changelog)

## Host replay

Use the local installed CLIs with active accounts on the host. On this machine,
the Claude provider reported a weekly reset of December 12 at 10 a.m. Eastern.
The runner uses disposable Git repositories and leaves the adopter checkout
alone. Codex uses an isolated configuration and the host's current local
authentication. Claude loads the fixture's project settings and allows only
its native Write tool. An unsuccessful replay exits 1 and retains the native
evidence it observed. Use repeated `--case` flags to select a subset.

```sh
export PATH=/private/tmp/dvt-phase1-fourth.7f4cWv/venv/bin:/private/tmp/gndtool.e18E/bin:/opt/homebrew/bin:/usr/bin:/bin
export DVT_PYTHON=/opt/homebrew/bin/python3.12
python devtools/build_plugins.py --check
evidence=.planning/milestones/automatic-workflow-routing/evidence/phase-3
tests/workflow_routing/run_write_guard.py --harness codex --delivery plugin --output "$evidence/replay-codex"
tests/workflow_routing/run_write_guard.py --harness claude --delivery sync --output "$evidence/replay-claude"
```

## Independent repository evidence

`commit-range.log` records actual paired Git commits for both delivery modes
with the local hook disabled. Each pair has identical implementation bytes.
The existing `check.py --range BASE..TIP` exits 1 when the required component
search decision is missing and exits 0 with the valid decision citing the
ancestral search. This verifies independent commit evidence enforcement.

```sh
python -m pytest tests/test_commit_checks.py -k gate_c_commit -q -s --tb=short
python -m pytest tests/test_workflow_routing_guard.py tests/test_workflow_routing_hooks.py tests/test_workflow_routing_setup.py tests/test_sync.py tests/test_plugins.py tests/test_commit_checks.py -q -s --tb=short
python devtools/build_plugins.py --check
python devtools/release_plugins.py status
python plugins/dvtm/skills/components/scripts/components_index.py --check --strict
python plugins/dvtm/skills/components/scripts/components_index.py changed --base f961db0c --strict
python skills/commit-checks/scripts/check.py --staged
python skills/commit-checks/scripts/reach_gate.py phase --target origin/main --state .planning/milestones/automatic-workflow-routing/evidence/phase-3/reach-start.json --summary
```

The staged and reachability checks use an alternate index and object directory
with the real object store as a read-only alternate. The first reachability
attempt with `--output` could not publish a ref in the shared Git directory.
The summary path avoids that write and evaluates the same phase anchor. The
new receipt rows bind the comparison to the existing build root. The focused
and native checks exercise the guard entry separately.

The focused suite exited 0 with 392 tests. The three later Claude Edit controls
exited 0 in a separate run. The build, strict index, staged and reachability
checks exited 0. Reachability covered one cumulative and eight phase-local
obligations. The version bump produced 0.1.91. The version status command
exited 1 with its standard release-ready result.
