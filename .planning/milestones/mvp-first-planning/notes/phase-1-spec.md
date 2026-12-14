# Phase 1 · Prove one useful result before expanding

## 1. Status

The owner approved the revised plan in 001-plan.md. Phase 1 received delegated approval (auto=true) on 2026-12-13. See phase-1-gate.md for the exact inputs. Implementation awaits measured entry.

## 2. Provenance

[Milestone plan](mvp-first-planning-plan.md) §§0–10, [#146](https://github.com/vasiloglou/dev-tools/issues/146) proposal 4 and the owner's December 13 request to emphasize a fast MVP followed by additions. Based on `f1b498de` and the 0.2.14 disposable-project observations in plan §1. No review opinion covers this spec. The released planning skill requires this draft. The proposed change to drafting order applies to future runs. The plan review placed roadmap delivery in phase 2 (F4). This draft covers the milestone path in both installations.

## 3. Obligations

| Source | Required result | Discharge |
|---|---|---|
| §§0–4 O1, C1–C2 | First demonstration, recovery and one addition across both plugins | §§5–8 A–D |
| §9 phase 1 | “`tests/test_tools.py -k mvp_first` must show a failed milestone demonstration blocking expansion, a successful demonstration admitting one addition, unchanged legacy replay and refusal of a fresh omission in both plugins.” | §8 A–D |
| §§1, 5 O5 and parity close | Shared implementation, historical replay, paired observations, guidance and pins | §§4, 6, 8 D–E |
| §6 R1–R5 | Counterexample for each failure | §8 A–E |
| §§7–8 and §10 D1–D2 | Scope, delegated gates, evidence and decisions | §§7–11 |

## 4. Standing rules

| Binding rule | Application |
|---|---|
| Prove the core first | §5 shows the complete example. Case A breaks the output. |
| Keep each obligation with its consumer | Only the scanner, filter and approval fixtures belong here. Subsequent phases own their own controls. |
| Preserve the approved contract | B retains the original invocation and limits follow-on work. D covers legacy and delegated boundaries. |
| Reuse existing evidence | Verify the named requirement in the original phase record. No new test runner. |
| Every feature ships in both plugins | The same source, paired success and refusal, no transitional map. Case E. |
| A script change comes with a test | §6 readers and §8 cases A–E. Show red before implementation. |
| The plugins are rebuilt, and released under a new version | Run the project bump, review regenerated files and check parity. No tag. |
| A wording change says what prompted it | Cite #146 and the two baseline observations in the change description. |
| Shared skills stay general | The scanner is test data. Product guidance accepts any observable deliverable. |
| Both agents read the same file | Test Claude Code and Codex paths, canonical entries, routing guards and aliases. |
| Captures on the site are real output | Retain unaffected captures. Replace any changed example output from an actual installed run. |
| The page that describes it is updated too | Edit `docs/milestone.html` with the milestone behavior. Phase 2 owns `docs/phase.html`. |

## 5. Goal

In a disposable project, freeze a folder containing `a.txt` and `b.csv`. The first command `python scan.py sample` must exit 0 and print both names in that order, one per line. Returning just one name with exit 0 must fail the locked example. Only after the first proof may the next approved addition implement `python scan.py sample --suffix .txt`. It must exit 0 with only `a.txt`. The original invocation must still work. No export facility, filter fixture framework or later-phase planning machinery is needed to list the files. This milestone's first-result checkpoint is the first focused run after the minimal change to admission. Compare against the pre-change refusal cases before extending the work.

## 6. Design

### Reuse decisions

Search receipts are under `.devtools/components/receipts/`. The project index covers 38 of 38 modules with no external entries. The index review flagged one older description in unrelated `cleanup.scan`. A search of HEAD, origin/main and the parity branch found the thin first plan in the roadmap guidance. No existing shared core-path declaration surfaced.

| Capability and queries | Receipt IDs | Decision |
|---|---|---|
| Milestone order · `milestone plan approval dependencies`, `verify milestone obligations coverage` | `774fd4b578314939aa4aa517168eb47b`, `c765a5f3043249d9942a6080c8e5e383` | Adapt `phase.state` in `milestone_state.py`. Decision `b3aea122bf954303ab3aa3b688908ed7`. |
| Installation behavior · `paired plugin parity`, `installation behavior refusal` | `6f407a1dcbf449719dcfeb96589912a4`, `a40f0465d0fa4fa8a79ed7ed22fe6d44` | Adapt `plugins.parity` in `devtools/plugin_parity.py`. Decision `8505569b790e40d79b4dffd1255c6e3b`. |

### Minimum contract

The planning skill owns the strategy. Show the first example, time budget, mandatory constraints and deferred items before detailing the first unit. Explain each extra core prerequisite. Reuse evidence from the real example. When no result is available by the checkpoint, stop adding work and report the shortest recovery. Do not invent elapsed time. One proof can be sufficient for the entire approved scope.

**Milestones.** In the proposed new format put one JSON declaration on a physical line in the plan, alongside the existing close selection when native progress is used. Illustrative input for the scanner follows.

```text
dvt-mvp {"version":1,"outcome":"List all files","core":["phase-1"],"requirement":"LIST","command":"python -m pytest -q tests/test_scan.py::test_lists_files","expected":"a.txt and b.csv in order","checkpoint":"first focused run"}
```

Use `Milestone.binding(self, rev)` to check the declaration against the approved plan and the existing `dvt-close` phase order for native runs. In `Milestone.coverage(self, rev, receipt, spec)` check the final core phase's named requirement and exact focused command. Require the core IDs to form a nonempty unique prefix of the required sequence. Each successive core unit must depend on the previous one. The first and all later additions require verified completion of the terminal core unit, directly or transitively. A single core unit may finish the milestone. Read historical inputs at their original revisions. Continue using `Milestone.completion` and the existing successful requirement evidence. A free-standing status sentence cannot release the next phase.

Apply the same sequencing in `start-milestone`, `process-milestone` and direct milestone phase guidance, including on resume. In a sync-only milestone the driver checks the recorded command, result and owner ruling. Keep native progress optional and report this difference in enforcement. A stated expected output is an owner-readable criterion. Its executable test judges the output.

**Compatibility (r1 F1).** For live native admission require a single well-formed `dvt-mvp` declaration unless the owner has pinned an older approval. Proposed upgrade input in the existing planning root's `PROJECT.md` is one line `dvt-legacy-base {"commit":"<full pre-upgrade Git ID>"}`. This is an explicit owner decision for the project. Use the committed original pin, require ancestry and compare both the canonical plan and latest approving record with their exact blobs at that base. Only an unchanged pre-existing unmarked pair can use the earlier rules. A new, amended or stripped declaration cannot fall back. Distinguish legacy status in the report. Preserve replay of already completed phases at their original revisions and do not rewrite prior approvals. Exercise both pending and active upgrades before adoption.

**Delivery.** Update milestone start, coordinator, direct phase and the record reference. Extend `Probes.milestone_state(self, path)` and review the catalog, inventory and pins in plan §5. Preserve the roadmap probes. No new export is planned.

## 7. Decisions

| ID | Ruling and cost | State |
|---|---|---|
| D1 | Default to the first observable outcome for new plans. Detailed milestone specs follow settled scope. This moves work from initial planning to the first approved phase. | delegated approval (auto=true), 2026-12-13 |
| D2 | Use existing milestone completion for the proof. A project retaining unmarked approvals supplies a one-time historical base, which avoids guessing age from a missing field. | delegated approval (auto=true), 2026-12-13 |
| D3 | Approve the small corpus in §8 before implementation. A prose-only ruling would leave compatibility and refusal semantics less precise. | delegated approval (auto=true), 2026-12-13 |

## 8. Tests and verification selection

Proposed cases in `tests/test_tools.py`, parameterized over both installations and clients. Exercise the actual tool in disposable projects. Positive commands exit 0. Negative workflow commands must exit 1 with the named reason, without advancing state or changing branches. A test that only detects an unknown argument is insufficient.

| Case | Test and observation |
|---|---|
| A · C1, C2, R1 | `test_mvp_first_milestone` accepts the one-phase path and a necessary two-phase prefix. Refuse missing, empty, repeated, later-only or optional IDs, mismatched commands and incomplete dependencies. A zero-exit scanner missing one file makes its focused test exit 1 and blocks the addition. Repair it, observe exit 0 and admit the filter. |
| B · C2, R2 | `test_mvp_first_increment` keeps the original listing and filter checks green, preserves unselected export as deferred and refuses to treat the core result as completion with a required addition outstanding. |
| C · C1, R3 | `test_mvp_first_resume` refuses a direct later-phase start on missing core completion, changed evidence or a stale spec. Exercise resumption after valid proof with a transitive dependency and no extra planning round. |
| D · C1–C2, R3–R4 | `test_mvp_first_compatibility` replays previous completions, accepts pinned unmoved older rulings and refuses a fresh omission, nonancestor, altered pin or downgrade. Check manual and delegated scope, sync-only instructions and budget recovery by reading the delivered protocols separately. |
| E · O5, R5 | In `tests/test_plugin_parity.py` mutate one installation to accept a missing proof. The parity check must exit 1. Restore it and require the isolated success and refusal cases in both. |

Use the phase 1 command in plan §9 first. Its pytest exit must be 1 on the reproduced defect, then 0 after implementation. Run `uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k 'progress_native_journey or verified_native or progress_cross_project_and_plan_gate'` for affected historical callers. Run the same pytest prefix with `tests/test_plugin_parity.py tests/test_plugins.py tests/test_sync.py tests/test_release_plugins.py tests/test_ci_local.py -k 'parity or paired or milestone_example'` for packaging and sync. Require exit 0.

Follow project gates for the version bump, regenerated plugins, index write and strict check, merge-base parity, local parity and applicable reachability and commit checks. Record actual outputs. Defer the full matrix to milestone close. No live model qualification or paid trial is selected. Reuse existing results while their inputs remain current.

## 9. Outside phase 1

Roadmap delivery, review enforcement, premise validation and measurement reports belong to later phases. Keep plan §7 exclusions. No automatic adoption, review launch, new capture setup, external action or release.

## 10. Size

Estimated added lines after narrowing scope are 100–165 for milestone checks, 15–35 for parity probes, 125–205 for tests, 25–55 for fixtures and 40–75 for guidance. Count generated output separately. Reconsider the design at the first focused run if the example needs more infrastructure.

## 11. Approval instrument

Use the [corpus](phase-1-corpus/README.md) and its sample files. Keep the [answer key](phase-1-answers.json) separate for blind review. The executable harness follows approval. No optional spec review. Include the phase notes, component receipts and decisions, and the shared and generated surfaces in §§4–8 in phase scope. The approved plan and its independent review remain separate evidence.
