# Phase 3 · Classify findings before changing a plan

## 1. Status

Owner-decided (2026-12-14), delegated under auto=true. See [the ruling](phase-3-gate.md). Implementation requires observed driver entry.

## 2. Provenance

[Plan](mvp-first-planning-plan.md) §§0–10 at 43dcc37d, #146 proposals 1 and 5, [001](../001-plan.md), [002](../002-phase-1.md) and [003](../003-phase-2.md). The plan review covered the earlier bytes in 001. F1 and F2 require an upgrade boundary and distinct accounting and convergence controls. No opinion covers this spec. The existing phase verification reader matches ledger IDs to replies but the plan binding at this base checks only the ruling and core declaration. The 15, 13, 14 example is owner-reported.

## 3. Obligations

| Source | Discharge |
|---|---|
| §§1–4 O2 C4 · pin, classify and account for changes | §§5–8 A–B |
| §§1–4 O2 C5 · dispatch, history, authorization and stops | §§6–8 C–D |
| §9 · “`tests/test_review_tool.py tests/test_tools.py -k plan_triage` must refuse missing evidence, unclassified findings and unauthorized rounds and continuation after a measured stop, while accepting an optional-review roadmap and a properly repaired plan.” | §8 A–E |
| §5, O5, plan-r1 F1 · both approval paths, aliases, installation, historical replay, all pins | §§4, 6, 8 B, E |
| §§6–8, §10 D3 and plan-r1 F2 · bounded authority, R1–R5, accounting only for 15 + 13 + 14 | §§7–9 |
| 002 Q1 and 003 · preserve both journeys and narrow fixtures. 003 Q2 stays with close. | §§4, 8, 10 |

## 4. Standing rules

| Rule | Application |
|---|---|
| Prove the core first | At first focused run contrast one missing row with a complete ledger. Keep the listing and filter in both plugins. |
| Keep each obligation with its consumer | Retain the draft at review, classify while it is current, resolve at approval and read history before dispatch. |
| Preserve the approved contract | No scope expansion by finding. Fail on open blockers even after a stop. |
| Reuse existing evidence | Use brief, run, reply, ledger, Git revisions, panel evidence and the existing owner ruling. |
| Every feature ships in both plugins | Inspect inventory, both installations, success, refusal and one-sided drift. Keep transitional maps empty. |
| A script change comes with a test | §6 maps readers to §8. Collect and reproduce before editing product code. |
| The plugins are rebuilt, and released under a new version | Bump once with release_plugins.py, regenerate and check. No tag. |
| A wording change says what prompted it | Document the observed gap in §2 and #146 in the commit. |
| Shared skills stay general | These constraints apply to any observable deliverable. The example belongs in tests. |
| Both agents read the same file | Check affected skills in both clients, roots, permissions, aliases and sync independence. |
| Captures on the site are real output | Preserve unaffected captures. Use an installed run for any changed output. |
| The page that describes it is updated too | Both docs/milestone.html and docs/phase.html. |

## 5. Goal

Before editing a reviewed plan, classify each finding against the pinned draft. Refuse an uncovered or open blocker and an unauthorized extra round with nonzero exit and no launch or approval. A single independently reviewed milestone with a documented repair and a roadmap without review must both reach approval with exit 0. Retain the original demonstration.

## 6. Design

| Capability and searches | Reuse decision |
|---|---|
| review ledger findings verdict / panel dispatch convergence budget | Adapt review.rounds, 0acf5aeced8041f4861ac53ba8f0481c. Use ledger_rows, check_ledger, existing review and panel evidence. |
| milestone binding approval legacy / roadmap plan approval dedup | Adapt phase.state, 5f10cd5ff9e94a4f933740619d7f6914. Follow phase_verification.py findings and review_round evidence rules. |
| installed parity probe review / review tool paired plugin | Adapt plugins.parity, e9e795903331482894e7b87d936fe4d1. git grep found Probes.review_tool and milestone_setup. |

The normative home is skills/milestone/process-phase/references/review-convergence.md. Update the shared review and record references, start-milestone, roadmap planning, panel instructions, appropriate templates and both workflow pages. Keep project permissions and routing distinct from product policy.

1. **A.** In skills/milestone/process-phase/scripts/review_tool.py and its existing phase alias, extend only plan ledgers. Each seat's original finding keeps its ID, even if grouped. Combine the existing Id, Finding, Reproduced, Class, Disposition, Repaired at and Notes with action (`add`, `simplify`, `cut`, `defer`, `reject`), authorized obligation for additions, target for deferral, reason for immediate completeness and prior repair citation or explicit absence. Preserve a reason for rejection and reproduction evidence for believed findings. A deferred blocker stays unresolved. Compare exact IDs with the retained independent answer and terminal verdict. Allow a real no-findings result. Keep other subject ledgers unaffected.
2. **B.** Use the existing plan-rK round under notes/reviews or the roadmap phase’s evidence directory. Bind the actual file digest or ordered whole plan set in the brief. Classify while the draft is current, retain the classified state against those bytes before repair, then close dispositions with repair evidence. Use Git and existing ledger artifacts to distinguish the reviewed and ruled revisions. Require the owner’s explicit account of the difference identifying both digests for changed bytes. Never imply an opinion over the repair. Preserve actual reviewer identity, completion, brief and answer hashes. For required panels retain the Full gate and all seat identities. Do not accept a declared count in lieu of evidence.
3. **C.** Check the same bounded history in cmd_run(args, settings), the actual watcher and Full panel path before launch, and at approval. Default one independent milestone plan round. Zero roadmap rounds unless selected. One Full panel consumes one round. A further round requires explicit owner selection, budget and stop criterion before dispatch, even in delegated mode. Keep prior rounds in order under the same plan identity across amendment and resume. Refuse a reset, gap, unaccounted review, spent grant or missing required evidence. Preserve unrelated review subjects. A limit permits resolution through evidence and an owner ruling. It never closes a blocker.
4. **D.** Compute completeness strictly above half. Count a self-inflicted finding only with a citation to the previous repair. Stop strictly above half. Use three successive observations for two flat-or-rising transitions with falling severity for the same seat. Compare the highest class per seat (blocking above hardening above completeness). Require enough data to compute each measure. Missing required history cannot justify another round. Keep overlapping seat IDs distinct. The historical counts alone establish 42 reports, no causal or severity inference.
5. **B–E.** In skills/phase/process-phase/scripts/milestone_state.py Milestone.binding(self, rev, *, replay=False) verify new plan review at the ruling revision and amendments. Apply the same §5 owner-pinned eligibility to unchanged pre-upgrade plan and ruling pairs, including existing MVP declarations. In phase_tool.py gate_problems(pl, nn, target, accepted=None, waivable=None) apply the same rules to any review selected for current-format roadmap approval including gaps. Preserve the zero-review path. Locate the existing installed review helper in the canonical and alias layouts. Keep synced operation independent.
6. **E.** Update devtools/plugin_parity.py Probes.review_tool(self, path) and affected approval fixtures. Check paired success and refusal, cells.json, pins in ci_local.sh and release_plugins.py, and plugin_inventory.json. The option to use an external reviewer does not imply launch authority. All product controls use offline fixtures, never a live launch.

## 7. Decisions

D3 (o) applies only to plan review. Preserve review history under amendment. A selected roadmap review needs evidence just like an independent milestone round. The existing owner gate can accept the exact repair delta under the original authority. A new obligation outside that grant still needs the owner. Distinguish an action from its final disposition. Report a stop separately from approval. Use existing artifact names and readers. Document concrete field spelling with executable examples.

## 8. Tests and verification selection

| Case | Named control and expected result |
|---|---|
| A · R1, R2 | plan_triage ledger · unclassified, invented, duplicate or missing IDs, non-reproduced fix, unsupported addition, unreasoned immediate completeness, unnamed deferral and unresolved blocker refuse. A complete classification is accepted. |
| B · R2, R3 | plan_triage binding · refuse missing, stale, incomplete or altered evidence and edits before classification. Accept a properly classified repair with an explicit ruling delta. Check native resume, pin and amendment. |
| C · R3 | plan_triage dispatch · spy on the launch boundary. Reject a repeat without every owner input, including delegated, omitted round, exhausted or reset history. A legitimate selected round is possible. No launch after a stop. |
| D · R4 | plan_triage accounting · 15, 13, 14 with no stop inferred from counts. Separate strict-majority, exact-half, cited-repair, insufficient-history, same-seat severity trend and Full panel cases. |
| E · R5 | plan_triage installations · roadmap approval with no review, mandatory review on milestones, both products and mutation of one installed probe. |

Use `uv run --no-project --python 3.11 --with pytest python -m pytest -q` with the following selections. Require exit 1 on the new regression before implementation, then 0 on all selections. Check the diagnostic and unchanged state for each refusal. A parser error alone cannot reproduce the defect.

- Plan §9 · `tests/test_review_tool.py tests/test_tools.py -k plan_triage`
- Impact · `tests/test_tools.py -k 'progress_native_journey or progress_cross_project_and_plan_gate or verified_native_floor or mvp_first_milestone or mvp_first_increment or mvp_first_amendment or mvp_first_compatibility or mvp_roadmap_listing or mvp_roadmap_coverage or mvp_roadmap_replay_gap or mvp_roadmap_compatibility'`
- Installation · `tests/test_plugin_parity.py tests/test_plugins.py tests/test_sync.py tests/test_release_plugins.py tests/test_ci_local.py -k 'parity or paired or milestone_example'`

Run `uv run --no-project --python 3.11 python devtools/build_plugins.py --check`, merge-base exports, `bash devtools/ci_local.sh parity`, strict and changed index, staged, reachability and coder gates. Reuse results on unchanged inputs. Full CI runs when the numbered close reaches main.
- Existing review callers · `tests/test_review_tool.py -k 'run_starts_codex or under_codex or run_refuses_bytes or ledger_needs or a_repair_is_unreviewed or f3_the_watcher or panel_preflight or panel_freezes or review_panel_synthesis or changed_fails_status or a_diff_brief'` with the same pytest prefix. Require exit 0. These select offline fixture reviewers only.

## 9. Outside phase 3

Keep plan §7. No permission or provider changes, live qualification, evidence of unrelated phases, new review instrument, broad suite, weak fallback or automatic launch. Gate-critical premises and cost readers belong to phases 4–5.

## 10. Size

Estimate added lines of 260–500 for review_tool.py, 60–155 for plan gate callers, 20–75 for parity and pins, 240–430 for tests, 20–70 for fixtures and 70–145 for guidance. Generated output separate. Reuse compact ledgers across the stop cases and the installed scanner fixture only for real approval paths.

## 11. Approval instrument

Use [the corpus](phase-3-corpus/README.md) before the executable harness. Keep [the answers](phase-3-answers.json) separate for blind inspection. Include the component search and decision evidence, tests, shared and generated sources, checks and records in this phase.
