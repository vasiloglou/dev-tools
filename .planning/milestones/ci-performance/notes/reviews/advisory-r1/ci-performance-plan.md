# dev-tools · ci-performance

**Draft 1 · 2026-12-15 · Codex · auto=false.** Independent review has not run. No reviewer invocation was authorized for this milestone. Plan ruling pending.

**Goal** — Cut peak macOS test time and offline parity time by 10% each. Close on identical coverage and refusal behavior, §9 measurements and an owner ruling.

## 0. Binding design rules

Change scheduling only. Keep every test, assertion and independent expected observation. Follow [project gates and standing rules](../../../../.devtools/project.md) and [contribution rules](../../../../CONTRIBUTING.md). Run local CI and tests over SSH on `beast-3` with a prepared environment and pinned GND.

## 1. Scope, sources and authority

[Main CI](https://github.com/vasiloglou/dev-tools/actions/runs/49589686359) at `9e35428f` took 182 minutes including queueing. macOS jobs ran for 56–126 minutes. A local parity test selection took 74 minutes. Measure standalone parity separately. Rebaseline on `31a88c74` or its integrated successor. The owner requires all coverage preserved.

## 2. Contract proposal and product behavior

Balance the four pytest jobs per platform using measured costs. Keep fixtures together and preserve the `test_tools.py` split. Overlap independent route checks with both installed providers within the existing four-worker cap. Keep provider probes ordered with `pre_commit` last.

## 3. Dependencies and artifact homes

Reuse indexed components `plugins.parity`, `plugins.build` and `plugins.release`. Scheduling stays local to dev-tools. No GND change or release dependency.

## 4. Phases, deliverables, named criteria and inherited residuals

### Phase 1 — Distribute independent work

In the first two implementation hours, extend the matrix tests below. Replay a parity module, both tools groups and a new module. Prove lower peak time at exact coverage before changing CI.

| ID | Observed source and obligation | Gate |
|---|---|---|
| D1 | `.github/workflows/gates.yml` matrix and `tests/test_ci_local.py` selectors · balance all three platforms | Partition proof and timing replay |
| D2 | `devtools/plugin_parity.py` check, worker and route_cell · overlap isolated jobs | Same evidence and mutation refusals |
| D3 | `CONTRIBUTING.md` Reviewing new expectations · preserve both callers and reviewed pins | PR, release and local checks |

dvt-obligation {"id":"D1","producer":"phase-1","consumer":"phase-1"}
dvt-obligation {"id":"D2","producer":"phase-1","consumer":"phase-1"}
dvt-obligation {"id":"D3","producer":"phase-1","consumer":"phase-1"}

## 5. Documentation and compatibility

Phase 1 documents reproduction in `CONTRIBUTING.md`. Review the entire workflow before refreshing `WORKFLOW_SHA256`, then review the runner and update its digest in `ci_local.sh` and `release_plugins.py`. Preserve catalog pins, unconditional PR parity, trusted base comparison, grants and local all-tests mode.

## 6. Risks and controls

Match each platform’s combined node IDs and multiplicities to its ungrouped collection. Reject omissions, duplicates, new skips, changed expected failures and regressions. Keep nested pytest settings clean per `structured-prove-parsing/006-close.md`. Preserve isolated projects and installations, timeouts, diagnostic order and cleanup. Seed matching defects in both providers and require refusal.

## 7. Out of scope

No skipped probes, cached verdicts, new runners, shared skill edits, release or change in CI triggers.

## 8. Execution, approval and review

Evidence lane. Commit with authority before one independent Claude Code review via `review_tool.py`. Classify findings and obtain the plan ruling. Gate the v2 spec, driver, checks and cadence. Arm private usage capture, verify it live and require completion before recording. Test first, review independently, review refactoring and record. Close separately with evidence, question sweep, independent review and owner ruling. Commits and publication require owner authority.

## 9. Verification and affected consumers

Freeze groups from complete module timings before replaying both schedules on a second trace with identical tests and capacity. Require **10% lower peak macOS test time** and **10% lower median offline parity time** across three paired runs on the same host. Report Linux timings, total compute and queueing separately. Verify hosted results on the normal main matrix.

Compare baseline and candidate observations for identical inputs against `tests/fixtures/plugin-parity/cells.json`. Today that means 196 paths, 56 executable pairs, 8 solo and 12 dual routes, zero skipped. Run parity, release and CI-local tests, build and export checks, component updates, strict index and commit gates. Keep Linux 3.11 and 3.14 and macOS 3.14. Flag missing evidence.

dvt-mvp {"version":1,"outcome":"Balance four CI groups with equal coverage","core":["phase-1"],"requirement":"D1","command":"uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_ci_local.py -q -k matrix","expected":"Lower peak on the sample, every selected node exactly once and rejection of gaps or overlaps","checkpoint":"First two implementation hours on beast-3"}
dvt-plan-review {"driver":"codex"}
dvt-close {"phases":["phase-1"],"questions":["Which gains and equivalence checks were demonstrated on each platform and for both providers?"],"requirements":{"D1":"uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_ci_local.py -q -k matrix","D2":"bash devtools/ci_local.sh parity"},"slow":{"command":"uv run --no-project --python 3.11 --with pytest python -m pytest tests -q","trigger":"Once at milestone close on beast-3","reason":"Full local suite complements the hosted main matrix"}}

## 10. Owner decisions and open questions

Both targets are proposed. Keep the current schedule pending a ruling where equivalence or gains remain unproven.
