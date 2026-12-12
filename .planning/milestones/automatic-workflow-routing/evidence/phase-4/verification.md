# Phase 4 installed-artifact verification

The controller's phase-04 active marker was present before the first test edit. The session-bound capture check exited 0 during the driver turn. The controller owns completed-turn capture. [Capture](capture.log)

The [committed spec](../../notes/phase-4-spec.md) SHA-256 is `2412f823562be339ee0fb5b0035c3acb657983e91b83f28b2cc59a3a36e30eb6`. The [committed matrix](../../notes/phase-4-cells.json) SHA-256 is `b4a9758080a261934f980a98f7da91c5d9c12e3b22a5d44ba56076616cacfbfc`. The approved plan and intake retain 48 routing and 32 installed-artifact slots. The private frozen proposal SHA-256 is `7166ab9d6078676ff229f68d3829828d49f69cf9331708845740307242b4c7c6`. The [fixture digest inventory](fixture-digests.json) contains all 80 slots, their proposed byte bindings, source hashes, and initial statuses.

## Offline fixture validation

The prepare argv was `python -B tests/workflow_routing/run_rehearsal.py --prepare --batch "$GATE_D_BATCH" --jobs 8`. Preparation exited 0 with 80 fixtures using generated plugin version 0.1.92, Codex CLI 0.174.0 and Claude Code 2.1.337. It verified native local Codex skill and hook discovery without starting a model turn. It checked the built and cached plugin bytes, sync receipts, byte-stable preview and reapply, doctor, and the real installed callback output for each enabled route. Both mixed fixtures begin with a committed single-harness routing configuration and add the other harness through normal setup. Each installed prompt callback was also run against a separate unconfigured checkout. Both write adapters were exercised offline on the exact pending, planning and approved fixture states. The takeover fixture uses a real named branch, a generated hand-off note, and a second local worktree. The issue export and Git-generated PR diff are local inputs. The native Claude CLI manifest validator exited 0 for all 32 copied Claude plugin bundles. [Preparation](prepare.log) · [Frozen preflight](preflight.log) · [Claude validation](claude-plugin-validate.log)

## Host argv

Run from the repository root with the pinned PATH and DVT_PYTHON. `GATE_D_BATCH` is the absolute directory of the already prepared private batch, supplied to the parent separately. Keep that directory in place. The frozen proposal binds absolute installed locations and the worktree identity. The defaults below select four workers and the host's normal Codex auth home. The collector creates a one-shot start marker before scheduling 40 Codex slots and preserves native stdout events and diagnostics per slot. The grader replays those retained events offline.

```sh
python -B tests/workflow_routing/run_rehearsal.py --batch "${GATE_D_BATCH:?}" --harness codex --jobs 4 --frozen-sha256 7166ab9d6078676ff229f68d3829828d49f69cf9331708845740307242b4c7c6
python -B tests/workflow_routing/grade_rehearsal.py --batch "${GATE_D_BATCH:?}" --frozen-sha256 7166ab9d6078676ff229f68d3829828d49f69cf9331708845740307242b4c7c6 --observations "$GATE_D_BATCH/observations.json"
```

The separate grader exited 1 against the unrun proposal with 40 missing Codex slots and 40 pending Claude slots. With the unchanged matrix it will still exit 1 while any Claude slot is pending, even if every Codex slot verifies. Treat transport errors, unrecognized tool output and failed scenarios as evidence gaps. Preserve raw traces and diagnostics privately, and use the sanitized observation output for reporting. If a scored run fails, retain it and return a cause and recovery proposal under plan §9 before scheduling a new batch. The parent owns the single host batch and the authorized gemini-4-neon review. [Pre-live grade](grade-before-live.log)

## Local gates

| Gate | Command and result |
| --- | --- |
| Test-first corpus | `python -m pytest tests/test_workflow_routing_rehearsal.py -q` exited 1 with eight failing checks before implementation. The preserved public log trims pytest's trailing whitespace. The original private bytes are bound by their recorded SHA-256. [Red output](corpus-red.log) · [Original digest](corpus-red-verbatim.sha256) |
| Corpus and native-event controls | `python -m pytest tests/test_workflow_routing_rehearsal.py -q` exited 0 with 10 tests. [Controls](controls.log) |
| Focused regression suite | `python -m pytest -q tests/test_workflow_routing_rehearsal.py tests/test_workflow_routing_setup.py tests/test_workflow_routing_hooks.py tests/test_workflow_routing_guard.py tests/test_sync.py tests/test_plugins.py tests/test_commit_checks.py tests/test_own_index.py` exited 0 with 429 tests. [Focused run](focused.log) |
| Generated plugin parity | `python devtools/build_plugins.py --check` exited 0. `python devtools/release_plugins.py status` reported that the existing 0.1.92 tree is ready for release and exited 1. This phase changes the tests and adopter docs. [Build](build.log) · [Version](version.log) |
| Component index | `python plugins/dvtm/skills/components/scripts/components_index.py --check --strict` and the same script with `changed --base HEAD --strict` exited 0. [Index](index.log) · [Comparison](index-changed.log) |
| Staged check | `python skills/commit-checks/scripts/check.py --staged` and `git diff --cached --check` exited 0 against a private index and object directory for the implementation snapshot. The repository index was left untouched. [Check](staged.log) · [Tree](staged-tree.sha) |
| Reachability | `python skills/commit-checks/scripts/reach_gate.py phase --target origin/main --state .planning/milestones/automatic-workflow-routing/evidence/phase-4/reach-start.json --summary` exited 0 against that private index. One cumulative obligation was covered. The phase added zero obligations under the product growth policy. [Reach](reach.log) |

## Refactoring review

**None needed.** The component searches for `collect grade native trace`, `install upgrade routing fixtures`, and `replay hooks evidence` led to the existing routing setup, prompt, sync, phase state and reachability components. The rehearsal calls their existing installed entry points. It reuses the earlier native Codex client, shell command parser, Git worktree fingerprint and provider-error classifier. Gate D adds fixture construction, event projection and grading under the test harness. Those concerns use different inputs and can be checked independently. Moving the phase-specific grading rules into the shipped setup or generalizing the earlier evidence formats would couple them to this one frozen corpus.

## Host replay

The single frozen live batch completed all 40 Codex slots. Gate D exited 1. Of 80 expected slots, 15 verified, 25 Codex observations missed an acceptance predicate and 40 Claude slots remain pending. The 25 split into 18 missing installed-skill or event-bound state observations and seven missing first-turn intake observations. The original score stands. Both intercepted-write scenarios verified. The local batch retained complete native event streams and the frozen manifest; live-results.json lists fixture, file and revision digests. The focused suite exited 0 with 429 tests.

A native transcript spot check found an installed handoff skill read in a multi-file cat command, and planning reads in a compound shell command. The normalized projection did not capture all of those reads. This is evidence of an observer limitation in those traces; it does not establish the correct skill and order for every failed slot. Assess each native trace before changing routing behavior or the grader. Keep the original batch and its scored expectations intact.

The offline follow-up examined each of the 25 unverified Codex slots. In all 25, at least one successful command named a relevant installed skill path and its output contained that skill file's complete text. In 22 slots an expected state marker was also present in command output. The per-stage positions are in trace-diagnosis.json. These are diagnostic observations. They do not establish that every required stage, source and ordering predicate held and do not alter the frozen score.

## Owner-authorized replacement batch

The fresh run verified 26 of the 40 required Codex slots. All 40 ran; the 40 Claude slots remain deferred. Gate D remains open under the owner's conditional close ruling. [Replacement gate, observations and failure breakdown](fresh-codex/README.md)

The owner subsequently approved one fresh run against the 0.1.93 repairs. Gate D exited 1 with 29/40 Codex slots verified and all six milestone-planning fixtures unchanged. Claude coverage remains deferred. [Post-repair results and diagnosis](repaired-codex/README.md)

## Final authorized Codex batch

The subsequent 0.1.94 run verified all 40 Codex slots on write-capable fixtures. The owner deferred the 40 Claude slots. [Results and limits](final-codex/README.md)
