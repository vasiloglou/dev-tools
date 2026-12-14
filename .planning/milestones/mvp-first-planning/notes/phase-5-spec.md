# Phase 5 · Measure plan growth and learn from the actual work

## 1. Status

Owner-decided (2026-12-14), delegated under auto=true. See [the ruling](phase-5-gate.md). Implementation requires observed driver entry.

## 2. Provenance

[Plan](mvp-first-planning-plan.md) §§0–10, [001](../001-plan.md), #146 proposals 2, 3 and 7. The original examples are owner reports. The tests reconstruct the reported counts. The underlying project was unavailable. [002](../002-phase-1.md) and [003](../003-phase-2.md) record 535 and 517 test lines. [004](../004-phase-3.md) records 723. Plan review F3 requires an example with a positive upper estimate. [005](../005-phase-4.md) records 401 test lines and an open fixture question for close. A reviewer budget, execution cap or time limit is independent of an estimate.

## 3. Obligations

| Source | Discharge |
|---|---|
| O4 C7 · total and per-phase growth including gate rows, obligations, initial and previous baselines, transfers and warnings | §§5–8 A–C |
| O4 C8 · freeze approved estimates, compare actual source, tests, fixtures and generated changes, raise and carry questions | §§5–8 D–E |
| §9 · “`tests/test_tools.py -k planning_growth` must reproduce the reported growth, catch cumulative moves across small drafts and keep harmless expansion advisory. `tests/test_tools.py -k estimate_actual` must raise a question at 9,500 versus 2,700 fixture lines, none at exactly 2×, and report a missing estimate in both workflows.” | §8 A–E |
| O1–O3, O5, §§3,5–8 and D4 · preserve both workflows, approval authority, permission boundaries, R1–R5 and paired installations | §§4, 6–9 |

## 4. Standing rules

| Rule | Application |
|---|---|
| Prove the core first | Start with a real retained draft growing in small increments. Observe the difference from its initial and prior digests before cost reporting. |
| Keep each obligation with its consumer | Compare growth during planning. Compare actual costs only after a measurable change. |
| Preserve the approved contract | An advisory threshold cannot approve new scope, relax an invariant or deny authorized work. |
| Reuse existing evidence | Use retained Git revisions, spec §10 or the approved plan set and existing record or summary. |
| Every feature ships in both plugins | Inspect inventory, both installations, success, refusal and one-sided drift. Keep transitional maps empty. |
| A script change comes with a test | §6 maps readers to §8. Collect and reproduce before editing product code. |
| The plugins are rebuilt, and released under a new version | Bump once with release_plugins.py, regenerate and check. No tag. |
| A wording change says what prompted it | Document the observed gap in §2 and #146 in the commit. |
| Shared skills stay general | These constraints apply to any observable deliverable. The example belongs in tests. |
| Both agents read the same file | Check affected skills in both clients, roots, permissions, aliases and sync independence. |
| Captures on the site are real output | Preserve unaffected captures. Use an installed run for any changed output. |
| The page that describes it is updated too | Update docs/milestone.html and docs/phase.html with the shipped interface. |

## 5. Goal

In either workflow a reader can compare the current plan to both the initial and the preceding retained draft, see a phase accumulating work and understand the measured cost after implementation. The output identifies what was measured, what is unknown and which question needs an answer. It leaves the original evidence unchanged.

## 6. Design

| Capability and searches | Reuse decision |
|---|---|
| planning measurement status roadmap / spec milestone obligation history | Adapt phase.state, 128eec6b5a364210b4018a2aed1aa1e8. Reuse the installed public status reader, Git history and standard planning paths. |
| added line budget numstat / git candidate changes counts | Adapt phase.state, dbf6d33fe095468bb1847fbcc52d3e15. Use the NUL-delimited count pattern from phase.codex_gate and milestone_execution.changed without changing caps. |
| paired plugin parity probes / installed commands status | Adapt plugins.parity, c68e3f963a694c50b99e283fd62e3e7d. Exercise the public installed reader from two isolated products. |

1. **A.** Extend skills/phase/process-phase/scripts/phase_tool.py cmd_status(pl, args) with an explicit read-only planning view. Use `status --planning --phase NN` for the whole roadmap plan set in that phase and `status --planning --milestone NAME --phase phase-N` for the milestone. Make it usable while drafting before an approval receipt exists. Keep status --brief and ordinary status compatible. Document the selection at each retained draft, review, amendment and record or summary. Preserve paths with spaces and avoid assumptions about user home or the planning root.
2. **A–B.** Form digest snapshots from actual bytes retained in Git and current inputs, preserving named digest provenance. Include the milestone plan, individual phase sections and specs, and all plans in the selected roadmap phase. Keep the first and previous distinct versions visible even across small changes or a return to earlier content. State when there is a new item, missing record, empty or unknown baseline. Include counts of words, gates and obligations, including verification rows. Keep whole-plan totals and local counts separate. Publish the counting convention. No self-hashed measurements.
3. **B–C.** Use a stable ID per obligation in the existing planning inputs for comparison. Report additions, removals, explicit deferrals with destinations and earlier producer assignments with first consumers. Do not infer owners from free prose. Count distinct transfers to a phase cumulatively against initial as well as recent history. Warn strictly above 25% growth and at three new transfers. Warn about early producer placement. Mark explicit new scope outside approved authority for an owner decision. A small or benign increase stays advisory. Preserve earlier plan gates and review stops.
4. **D.** Use a dedicated estimate line inside milestone spec §10 and in each approved roadmap plan. Name added-line ranges for source, tests, fixtures and generated files. Freeze the applicable values using actual approval history and digests. Do not replace them with an edited estimate after implementation. Preserve the original and any authorized revision separately. Use the whole approved roadmap set including later plans. Keep missing, zero and unestimated work visible.
5. **D–E.** Measure actual added lines from Git between the identified base and candidate. A caller can supply immutable Git endpoints for the chosen work. Show the resolved range. A comparison must name the applicable approved estimate. Reuse the NUL-safe numstat pattern and explicit, auditable file categories. Count each changed path once. Handle unavailable and non-text changes honestly. Avoid treating renamed files, budgets or deleted lines as added work without disclosing the convention. Ratios need known positive denominators. Emit a named open question when actual additions exceed twice a positive upper bound, never on equality. Surface it in the existing record or summary with the next planning decision or close as consumer. Copy the evidence into the artifact outside its own measured inputs. Use the result to narrow the next addition. No rewriting numbered history.
6. **F.** Update both workflows' planning, review, phase, record and summary guidance, templates and pages. Keep opt-in public measurement compatible with existing command and sync layouts. Inspect plugin inventory, test a one-sided defect and real paired outputs and update the case catalog and runner pins.

Use existing files and folders only. In phase_tool.py keep comparison, parsing, counting and formatting in small focused helpers beside the status reader. Provide `--base` and `--candidate` together for the actuals view, with full commit IDs. The starting revision must pin the applicable approved spec or plan set for a ratio. Use evidence already bound there, including an existing native approval receipt, plan-set manifest and state pointer or an explicit retained prose ruling naming the exact estimate-bearing bytes. The end must descend from the start. Without valid evidence report unknown or unestimated work and explain what is missing. Preserve a way to produce these observations in existing prose workflows. Give the record or summary writer output ready to cite, including the actual range and a digest of the frozen input. Generated estimates should be distinct or shown as missing.

## 7. Decisions

D4 (o). All numeric thresholds are advisory. No authority follows from a percentage or count. An explicit change of scope outside the existing grant needs the owner even below the threshold. Missing evidence cannot establish cost or scope compliance. Explain false positives and actual scope decisions at close. A cost question is distinct from a blocking finding.

## 8. Tests and verification selection

| Case | Input and expected observation |
|---|---|
| A · R1 | planning_growth · reconstruct 6,600 to 12,000 total words and 330 to 1,186 for the first phase. Include a later phase, a spec, verification rows and multiple roadmap plans. Check digests and current, initial and previous counts. |
| B · R2–R3 | planning_growth · small amendments trigger cumulative warnings. Exercise exactly 25%, above it, three distinct transfers to one producer with first consumers, explicit cuts, deferrals, a new or missing baseline, legitimate expansion and out-of-scope work. |
| C · R4 | planning_growth · the status view does not mutate or approve anything. Preserve ordinary approval and dispatch. |
| D · R2–R3 | estimate_actual · actual Git changes, both workflows. 9,500 versus 2,700 fixture lines and 3× raise questions. Exactly 2× and an empty category do not. Keep the frozen estimate after later edits. |
| E · R4 | estimate_actual · no estimates, an omitted category, zero, generated files, tests and source, unusual paths and unavailable counts. Keep work visible without fabricated ratios. |
| F · R5 | one-sided mutation, installed observations, runner pins, older journey controls, generation and package checks. |

Use `uv run --no-project --python 3.11 --with pytest python -m pytest -q` with the following selections. Require exit 1 on the new regression before implementation, then 0 on all selections. Check the diagnostic and unchanged state for each refusal. A parser error alone cannot reproduce the defect. In each new suite include a baseline witness using the existing status or approval path that shows missing information on a successful command.

- Plan §9 · `tests/test_tools.py -k planning_growth`
- Impact · `tests/test_tools.py -k 'status_asks_nothing or every_plan_needs_its_own_summary or nested_phase_status_branch_and_testlocks or progress_native_journey or progress_r1_delegated_history or verified_native_floor or progress_cross_project_and_plan_gate or mvp_first_amendment or mvp_first_increment or mvp_roadmap_listing or mvp_roadmap_replay_gap or plan_triage_roadmap or gate_premise'`
- Installation · `tests/test_plugin_parity.py tests/test_plugins.py tests/test_sync.py tests/test_release_plugins.py tests/test_ci_local.py -k 'parity or paired or milestone_example'`

Run `uv run --no-project --python 3.11 python devtools/build_plugins.py --check`, merge-base exports, `bash devtools/ci_local.sh parity`, strict and changed index, staged, reachability and coder gates. Reuse results on unchanged inputs. Full CI runs when the numbered close reaches main.
- Second plan §9 selection · `tests/test_tools.py -k estimate_actual`, same prefix, expected exit 0.

## 9. Outside phase 5

Preserve plan §7. No retrospective estimates, broad CI, extra publication, prompt transport changes, automatic amendments, additional permission checks or forced replanning on a numeric warning.

## 10. Size

Estimate 290–540 added source lines for the planning and status readers, 20–80 for parity and pins, 210–400 for tests, 15–65 for fixtures and 70–175 for guidance. Separate generated copies. Generate numeric fixtures in temporary projects. Use small real Git histories instead of storing long reports.

## 11. Approval instrument

Use [the corpus](phase-5-corpus/README.md) before the executable harness. Keep [the answers](phase-5-answers.json) separate for blind inspection. Include the component search and decision evidence, tests, shared and generated sources, checks and records in this phase.
