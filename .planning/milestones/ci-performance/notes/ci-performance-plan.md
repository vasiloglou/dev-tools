# dev-tools · ci-performance

**Draft 2 · 2026-12-15 · Codex · auto=false.** Owner-selected Gemini via `agy` requested changes to draft 1 (SHA-256 `e52f2f06f5d0f3691aaece94a81ebc89feb58d56182f5501b15f2868c5cabd58`). This amendment awaits review and an owner ruling.

**Goal** — Reduce peak macOS test time and median offline parity time by at least 10% each. Require identical coverage, observations and refusals.

## 0. Binding design rules

Change scheduling only. Preserve tests, assertions, fixture boundaries and independent expectations. Follow [project gates](../../../../.devtools/project.md) and [contribution rules](../../../../CONTRIBUTING.md). Run all local CI and tests over SSH on `beast-3` (macOS arm64) with a prepared environment and pinned GND.

## 1. Scope, sources and authority

The owner requires all coverage retained. [Main CI](https://github.com/vasiloglou/dev-tools/actions/runs/49589686359) at `9e35428f` took 182 minutes including queues. macOS jobs took 56–126 minutes. Rebaseline at `31a88c74` or its integrated successor. The 74-minute local test selection measures a broader workload than standalone parity.

## 2. Contract proposal and product behavior

**CI.** Balance four pytest groups per platform from that platform’s measured costs. Preserve the `test_tools.py` split, whole remaining modules and collection order within groups.

**Parity.** Share the existing four workers between independent route cells and two provider jobs. Keep probes sequential within each provider, `pre_commit` last. Retain private projects, installations, homes, caches and subprocess environments. Count timeouts from task start. Clean up children and workspaces on failure. Validate and report in canonical order regardless of completion order.

## 3. Dependencies and artifact homes

Reuse `plugins.parity`, `plugins.build` and `plugins.release`. Scheduling stays local to dev-tools. No GND change or release dependency.

## 4. Phases, deliverables, named criteria and inherited residuals

### Phase 1 — Distribute independent work

Within two implementation hours, replay a real imbalance with more modules than workers and one unseen module. Extend the matrix tests to require exact partition, lower peak on common costs and zero gain against the same schedule. Before workflow edits, check the full distribution and demonstrate isolated overlap with both providers and representative routes.

| ID | Source and deliverable | Gate |
|---|---|---|
| D1 | `.github/workflows/gates.yml` and `tests/test_ci_local.py` · balance the matrix | Per-platform coverage and timing |
| D2 | `devtools/plugin_parity.py` · overlap isolated tasks | Observation comparison, mutations and paired runs |
| D3 | `CONTRIBUTING.md` Reviewing new expectations · protect both callers | Workflow, export, local and release checks |

dvt-obligation {"id":"D1","producer":"phase-1","consumer":"phase-1"}
dvt-obligation {"id":"D2","producer":"phase-1","consumer":"phase-1"}
dvt-obligation {"id":"D3","producer":"phase-1","consumer":"phase-1"}

## 5. Documentation and compatibility

Phase 1 documents reproduction in `CONTRIBUTING.md`. Review the whole workflow before refreshing `WORKFLOW_SHA256`, then review the runner before updating its digest in `ci_local.sh` and `release_plugins.py`. Preserve catalog pins, unconditional PR parity, trusted base comparison, grants and local all-tests mode.

## 6. Risks and controls

**D1.** On Linux 3.11 and 3.14 and macOS 3.14, match combined node IDs and multiplicities to ungrouped collection. Compare actual outcomes by node and phase against the same suite under the original grouping, including skips, errors, xfails and xpasses. Reject omissions, duplicates and outcome changes even at equal counts. Keep nested pytest settings clean per `structured-prove-parsing/006-close.md`.

**D2.** Match both providers and each solo and dual route to the baseline and `tests/fixtures/plugin-parity/cells.json` with zero skips. Review input digests separately because runner and workflow bytes change. Require refusal for defects in either provider alone or both together, and for dropped or substituted results. Force out-of-order completion and timeout to test diagnostics and cleanup.

## 7. Out of scope

No extra runners, cached verdicts, trigger changes, shared skill edits or releases.

## 8. Execution, approval and review

Evidence lane. Commit with authority before independent plan review via `review_tool.py` and owner ruling. Gate the v2 spec, driver, checks and cadence. Arm private usage capture, verify it live and confirm completion before recording. Test first, review independently, review refactoring and record. Close separately with evidence, question sweep, independent review and owner ruling.

## 9. Verification and affected consumers

**D2 first.** Time `bash devtools/ci_local.sh parity` on idle `beast-3` with identical packages and cache conditions. Alternate execution order over three baseline/candidate pairs. Require candidate median wall time ≤90% of baseline median.

**D1 separately.** Compare original and proposed groups with parity implementation, suite, tools and capacity fixed. If necessary, gather baseline timings under the original grouping after D2. Freeze assignments from complete platform timings. Score both on one independent trace per platform with matching test IDs, including collection and repeated fixture costs. Require lower macOS peak and no increase in Linux peaks or total compute. Confirm maximum elapsed macOS pytest time ≤90% of baseline on comparable main matrices. Report queues separately.

**Local close.** Require D1 replay, D2 measurements and focused §6 comparisons alongside the commands below. Run the full local suite once, including release, caller and mutation tests. Retain build, export, strict index and commit checks. Record hosted-only comparisons as pending.

dvt-mvp {"version":1,"outcome":"Balance four CI groups at equal coverage","core":["phase-1"],"requirement":"D1","command":"uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_ci_local.py -q -k matrix","expected":"Lower peak on common costs and exact ungrouped membership with gaps, overlaps and false gains rejected","checkpoint":"First two implementation hours on beast-3"}
dvt-plan-review {"driver":"codex"}
dvt-close {"phases":["phase-1"],"questions":["What proves partition and outcome equality on each platform?","Which comparisons, mutations and paired timings prove D2?","Which caller checks passed and which hosted results remain pending?"],"requirements":{"D1":"uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_ci_local.py -q -k matrix","D2":"bash devtools/ci_local.sh parity","D3":"uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base \"$(git merge-base origin/main HEAD)\""},"slow":{"command":"uv run --no-project --python 3.11 --with pytest python -m pytest tests -q"}}

## 10. Owner decisions and open questions

Targets are proposed. Keep baseline assignments if traces or gains are missing. Confirm §6 across all three platforms on the qualifying main push before claiming success. Propose rollback for regressions and return missed targets to the owner.
