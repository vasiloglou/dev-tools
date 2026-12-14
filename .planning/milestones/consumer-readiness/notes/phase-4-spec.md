# Phase 4 · Enforce evidence on every governed path

Owner-decided by delegation under auto=true on 2026-12-14.

## 2. Provenance

Plan at bb213bef, §1 baseline at f1b498de, #142 assessment and 004-phase-3.md at b4525c70. Read phase-4-capture-regressions.md with evidence/capture-entry-baseline.json. A missed Stop and next submit let a later prompt borrow the earlier open run. Admission under grace and readiness exited 0. Use the released 0.2.14 procedure on this checkout.

## 3. Obligations

| Binding source | Obligation | Verification |
|---|---|---|
| O3, O5, P4A and disabled-hook investigation | Resolve applicable choices, hook readiness or scoped exception, ownership and mandatory live capture before implementation and after hand-off | T1–T3 |
| O6, P4B, Q3 | Validate public proof for the approved scope, actual revision and phase base | T4–T5 |
| §2, P4C, migration limits, R3–4 | One predicate for native and procedural completion, staged bytes and every introduced commit. Protect the prior policy and companions | T4–T7 |
| §5, O10 | Paired distribution, upgrade guidance and delivered PR checks | T8 |
| §9 G4 | Reproduce the baseline record bypass, then require refusal through both Git views and the native verifier. A valid record succeeds without private files in a fresh replay. An unarmed mandatory driver cannot begin implementation. | T1–T8 |

## 4. Standing rules

Separate policy from observation by distinguishing protected history, private entry and public replay. Preserve existing authority through parent and target policy with scoped exceptions. Keep private evidence local with allowlisted fields and seeded disclosure checks. Reuse the existing verifier across views and test disagreements. Ship both plugins together including synced callers.

A script change comes with a test for every new path. The plugins are rebuilt, and released under a new version through local bump without publication. A wording change says what prompted it through the stale turn and handwritten record. Shared skills stay general across project layouts. Both agents read the same file through both deliveries. Captures on the site are real output or omitted. The page that describes it is updated too in milestone, phase, components, coders and token-accounting guidance.

## 5. Goal

Prevent a missed lifecycle boundary or skipped record writer from silently completing governed work. Preserve historical readers and the ability to plan before capture.

## 6. Design

| Searches | Decision |
|---|---|
| usage_capture / driver turn | Adapt coders.capture and its CLI for independent identity and completion |
| phase_verify / record verification | Extend phase.state and roadmap callers with shared public validation |
| commit_checks / range policy | Adapt commits.check to judge staged and historical views with protected parents |
| feature_choices / feature choices | Reuse Phase 3 resolution, existing ownership and readiness readers |

Refresh searches before new definitions. Accept a current turn supplied independently by the trusted launcher for the identified harness, session, activation, repository and phase. Determine supported sources per client. Refuse missing evidence with a recovery action. Never infer it from journal order, elapsed time or a prior successful check. Require measured completion for the actual run. Keep historical listing available.

Provide explicit opt-in for isolated adopters. Trial adoption on its own change. Enforce subsequent applicable starts, resumed implementation and completion in both workflows. Require resolved decisions and current local prerequisites. Make live verification callable by the actual phase protocols. Revalidate after takeover. Preserve legacy procedures before adoption.

Define a versioned companion format with validated bindings to record, scope, approval, effective decisions, evidence of checks, phase-base component comparison, reviewed Git revision and mandatory usage summary. Reject missing or stale proof, mismatched scope and malformed public data. Check counted commit attribution where messages exist. Share validation across native milestone, roadmap and synced procedural producers and Git readers. Require working PR coverage before claiming repository-wide enforcement. Use protected runner inputs. Never execute proposed code to establish authority. Document that replay checks consistency and cannot prove an observation happened.

## 7. Decisions

Q3 extends both Git views. The protected target and applicable prior policy survive removal or weakening. Refuse unsupported relaxations pending independent migration authority. Preserve a branch with an invalid intermediate commit and propose a new one from the last valid parent. Never rewrite. No real adopter changes.

## 8. Tests and verification selection

| Test | Expected contract |
|---|---|
| T1 | FRESH1–5 from phase-4-capture-regressions.md via real CLI, including repeated A, absent B, rearm and missing independent evidence. Restore old predicate as negative control. |
| T2 | FRESH6–8 including distinct C, late A, wrong scopes, completion refusal and measured success. No private identifiers in public proof. |
| T3 | Planning remains possible. Unarmed implementation, unresolved choice, unauthorized exception, missing ownership disposition and stale takeover fail. Valid fresh entry succeeds. |
| T4 | Reproduce legacy handwritten bypass. Governed native, staged and range paths reject absent proof even with hook bypass. Include both workflows and synced procedural projects. |
| T5 | A valid fresh clone replays without private files. Mutate each binding including revision, phase base and usage. Check attribution when available. |
| T6 | Reject deletion, policy weakening, missing companions and a bad intermediate commit repaired later. Judge staged bytes independently of worktree. |
| T7 | Preserve pre-adoption records. Trial first adoption, enforce subsequent work. Exercise delivered PR range and protected authority. |
| T8 | Both installed plugins, both clients and sync. Refusal mutation, exact inventory, parity callers and empty transitional maps. |

V1–V2 cover T1–T7. V3–V6 cover T8. V7–V11 check components, staged and committed bytes and attribution. Extend focused tests for changed callers. Repeat strict changed and reach against phase start, retain cumulative reach. Hosted suite remains at close on main.

```bash
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_governed_completion.py -q
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_usage_capture.py tests/test_commit_checks.py tests/test_feature_choices.py -q
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py tests/test_plugins.py tests/test_release_plugins.py tests/test_ci_local.py -k 'govern or capture or completion or choice or feature_inventory or audit or scripts_are_copied or paired_catalog or parity_behavior or parity_wiring or parity_job or parity_release_refusal' -q
uv run --no-project --python 3.11 python devtools/build_plugins.py --check
uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base "$(git merge-base origin/main HEAD)"
bash devtools/ci_local.sh parity
uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict
uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base origin/main --strict
uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged
uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --range origin/main..HEAD
uv run --no-project --python 3.11 python plugins/dvtm/skills/coders/scripts/coders_tool.py check --base origin/main
```

## 9. Out of scope

No project activation here, real hook changes, private consumer reads, paid trials or release publication. Phase 5 qualifies live client startup.

## 10. Size

Estimate 1000–1800 implementation lines, 700–1400 test lines and 200–400 guidance and packaging lines excluding generated files. Record differences.

## 11. Approval instrument

Delegated approval binds T1–T8 before implementation. Commit failing controls first. Continue the supervised driver with independently observed turns. Review through Gemini 4 Neon high within the two-call gate and 16-call aggregate limits.
