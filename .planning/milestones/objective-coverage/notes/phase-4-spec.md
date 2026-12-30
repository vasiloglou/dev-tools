# Phase 4 — Replay completed phases and shorten the gates

## 2. Provenance

007-plan.md adds this phase after close-attempt-1 requested changes. The owner chose Fix both on 2026-12-30.

## 3. Obligations

| Source | Obligation | Delegated decision |
|---|---|---|
| Plan §4 phase 4, close-attempt-1 F2, plan §2 | history-replay | Replay a completed version 1 phase without a report on its original protocol. |
| Plan §4 phase 4, owner request | parallel-gates | Run the independent cases of the three close commands in parallel and keep every case. |

## 4. Standing rules

- A script change comes with a test. Cases 1 to 5 below.
- The plugins are rebuilt, and released under a new version. Keep the unpublished 0.3.27 and regenerate both packages. Publication remains separate.
- A wording change says what prompted it. The plan guide already states the replay rule. No wording change is planned.
- Shared skills stay general. The rule names proof versions only.
- Both agents read the same file. Exercise both packages.
- Captures on the site are real output. No new capture.
- The page that describes it is updated too. The described behavior is unchanged, so no page changes.

## 5. Goal

A phase finished under releases 0.3.21 to 0.3.26 stays finished after the upgrade. The close commands take minutes.

## 6. Design

dvt-obligation {"id":"history-replay","producer":"phase-4","consumer":"phase-4"}
dvt-obligation {"id":"parallel-gates","producer":"phase-4","consumer":"phase-4"}
dvt-proof {"version":1,"rows":[]}

Reuse StageSnapshot.results in phase_tool.py, the one place both workflows judge the report. On replay only, when every assigned proof is version 1 and no report exists at the evidence revision, return the assigned outcomes with a mark that no report was judged. Live checks keep refusing version 1 before they reach this branch, so no current work can use it. A version 2 proof without a report and any committed report keep their present judgement.

Procedural scope. This selects a protocol by version and makes no new decision, so no GND rule is added.

Add one helper in tests/test_objective_coverage.py that runs named cases in separate processes, a bounded number at a time, and reports every failing case by name. Each case already owns its project folder and shares no state. The three close tests submit the same cases and keep their final inventory assertions. The automatic close exercise runs beside them.

## 7. Decisions

Processes are used instead of threads because one case loads a module with runpy. The cap is the smaller of eight and the processor count.

## 8. Tests and verification selection

1. A completed milestone phase with a version 1 proof and no report replays as complete in dvtm and dvtp.
2. The same phase with a version 2 proof and no report is refused.
3. An active version 1 approval is still refused with the request to renew it.
4. A version 1 phase whose committed report is invalid is still refused.
5. The runner returns only after every case ran, names each failing case and fails when one case fails.

```bash
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_objective_repairs.py::test_completed_version_one_replay
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_objective_coverage.py::test_case_runner
```

dvt-verification {"driver":"codex","slow":{"command":"uv run --no-project --python 3.11 python devtools/build_plugins.py --check","trigger":"After regeneration and at close on beast-3","reason":"Verify generated plugin contents against shared source"}}

The three close commands run once at close, as the owner asked. Run test_objective_repairs.py in parts for impact.

## 9. Out of scope

New outcomes, a migration command, other slow suites and publication.

## 10. Size

dvt-estimate {"source":[5,60],"tests":[60,260],"fixtures":[0,20],"generated":[10,200]}

## 11. Approval instrument

The five cases above. Independent Claude Code review of the diff.
