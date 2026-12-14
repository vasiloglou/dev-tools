# Phase 4 · Check the premises a decision uses

## 1. Status

Owner-decided (2026-12-14), delegated under auto=true. See [the ruling](phase-4-gate.md). Implementation requires observed driver entry.

## 2. Provenance

[Plan](mvp-first-planning-plan.md) §§0–10, #146 proposal 6 and [001](../001-plan.md). Reuse the existing spec, CONTEXT and prove evidence. A Go method table can tell a reviewer how a result was obtained. It does not establish that the result supports a particular decision. [003 Q2](../003-phase-2.md) and the [phase 3 probe](phase-3/findings.md) identify a specific failed premise in an existing gate.

## 3. Obligations

| Source | Discharge |
|---|---|
| O3 C6, plan §§1–4, D4 · measure a premise only if a decision needs it | §§5–8 A–C |
| §9 · “`tests/test_tools.py -k gate_premise` must reject unmeasured dependencies and accept a matching probe or an independent design.” | §8 A–D |
| O1 C3, §3 and 003 Q2 · keep the first proof during a gap | §6 D |
| O5, §§5–8 · parity, both clients, permission boundary, R1–R5 and old approvals | §§4, 6–9 |

## 4. Standing rules

| Rule | Application |
|---|---|
| Prove the core first | Compare the same decision with and without the underlying measurement. Withhold additions until the outcomes differ. |
| Keep each obligation with its consumer | The spec and roadmap test lock consume current facts. A future outcome waits for the implementation test. |
| Preserve the approved contract | No waiver for a missing dependency. Keep legacy evidence and both scanner journeys intact. |
| Reuse existing evidence | Reference an existing observation by its actual asset or revision. Keep proof and oracle cases in their original homes. |
| Every feature ships in both plugins | Inspect inventory, both installations, success, refusal and one-sided drift. Keep transitional maps empty. |
| A script change comes with a test | §6 maps readers to §8. Collect and reproduce before editing product code. |
| The plugins are rebuilt, and released under a new version | Bump once with release_plugins.py, regenerate and check. No tag. |
| A wording change says what prompted it | Document the observed gap in §2 and #146 in the commit. |
| Shared skills stay general | These constraints apply to any observable deliverable. The example belongs in tests. |
| Both agents read the same file | Check affected skills in both clients, roots, permissions, aliases and sync independence. |
| Captures on the site are real output | Preserve unaffected captures. Use an installed run for any changed output. |
| The page that describes it is updated too | Show both paths on docs/milestone.html and docs/phase.html. |

## 5. Goal

If the listing relies on the current scanner handling hidden files, require a measurement of that behavior. When it implements filtering independently, a prediction about the existing scanner can remain an assumption. Refuse an unavailable or mismatched dependency with a nonzero exit and no gate write. Admit both justified designs. Never execute a command found in a note.

## 6. Design

| Capability and searches | Reuse decision |
|---|---|
| approval verification spec binding / milestone dependency evidence | Adapt phase.state, e273547e36a440fcb67def2c0f71ed0e. Use Milestone.approval_at and the existing spec reader. |
| roadmap test lock proof / prototype wave gap adoption | Adapt phase.state, 510b281169d6487ea78c56ed3685eaca. Use cmd_testlock, check_prove, check_testlock and gap_prototype. |
| plugin parity probes / milestone setup roadmap installation | Adapt plugins.parity, 2315503638c345ebbe1feff21a89ba54. Reuse the offline project and real installed commands. |

1. **A.** Use one shared declaration in milestone spec and roadmap CONTEXT for identified claims of existing behavior and the subset each decision relies on. Label assumptions explicitly. Bind each depended-on claim to the exact measured statement, command, expected and observed result, authorization and a concrete Git revision or hashed input. Require a verifiable existing observation, valid in that scope. Check proof on committed bytes for historical replay. Reject ambiguous identifiers, mismatches, stale observations and missing authority. Keep unsupported predictions outside dependencies. A design change removing a dependency must remove the reason it mattered. No automatic inference from prose or automatic probe launch.
2. **B.** Enforce this at the first milestone spec approval reader and replay, including direct and delegated entry. Extend skills/phase/process-phase/scripts/milestone_state.py Milestone.approval_at(self, rev). Retain the approved binding and legacy rules. A change of the bytes used as evidence must be visible. Keep preexisting specs and genuinely empty dependency sets usable.
3. **C.** In phase_tool.py check the claim against prove or oracle evidence before cmd_testlock(pl, args) writes or relocks. Bind its measurement to the lock. Check again in check_testlock(pl, nn), the proof reader and tests_approved, including overrides. Changing or dropping a relied-on claim or its evidence after lock cannot silently unlock work. An unrelated change to prose does not invalidate evidence. Preserve existing prove and trial judgments. Share the reader in the installed, alias and synced layouts.
4. **D.** The original phase 2 spec §6 requires rechecking first proof at gap re-entry. At 6d2c53ea both plugins accepted a modified prototype at gap approval after removing just admitted.json. The second wave refused and a fresh first wave started. In gap_prototype(pl, nn, plans, evidence), inspect retained observations when determining whether the first plan is still unadmitted. Reject a changed prototype with surviving acceptance or integration evidence even when admission is absent. Preserve genuine unadmitted amendments and intact retry paths.
5. **E.** Update spec-note-contract, verification-selection, Discuss, Specify, affected prove and test guidelines, templates, both site pages, the installed probe and cells. Exercise permitted and refused paths in both products and clients. Check the inventory and both runner pins.

Use a single optional `dvt-premises` JSON object with `claims` keyed by stable ID, a `depends` list of those IDs for the gate, and a separate `dvt-observations` JSON map keyed by observation ID in the spec or prove.md. Claims carry a statement and kind (assumption or measured). The measured kind names an observation, input, command and expected result. Match the observation to the claim, exact input (Git commit or repository asset with SHA-256), command, actual result and authorization. Give the retained evidence a case or artifact locator. Require a real matching revision in project history or current regular-file bytes within the project. Never run untrusted text. Allow observations to reuse an existing proof or oracle. Explain the exact spelling and normalization in the reference and tests. Absence of a dependency declaration is compatible with an independent decision. An assumption alone must never be accepted as a dependency.

## 7. Decisions

D4 (o). The owner determines which statements the decision actually needs and what is authorized. The gate verifies declared links and observed values. It cannot certify the truth of an arbitrary statement. A pending dependency holds its consumer only. Use an existing observation for an unchanged input. Retain evidence of failed probes, and explain the smallest recovery or independence argument. No new project setting or instrument.

## 8. Tests and verification selection

| Case | Control and observation |
|---|---|
| A · R1, R2 | gate_premise · a matching result and an unrelated assumption succeed. Depending on an assumption, missing authority, wrong claim, absent artifact, mismatched result and stale evidence refuse. Commands embedded in notes cannot run. |
| B · R3 | gate_premise · spec approval, replay and delegated paths accept valid evidence and block stale evidence. Preserve an existing spec. |
| C · R3, R4 | gate_premise · test lock and relock fail before writing. Matching oracle or proof is reusable. Dropping the claim or changing the observation after lock blocks approval. An independent design can proceed. |
| D · R3 | gate_premise and mvp_roadmap · 003 Q2, vary acceptance and integration independently, keep the ordinary gap and never-admitted control. |
| E · R5 | paired probes and one-sided loss of a refusal in the installed reader. Both products preserve earlier approvals, scanner and filter. |

Use `uv run --no-project --python 3.11 --with pytest python -m pytest -q` with the following selections. Require exit 1 on the new regression before implementation, then 0 on all selections. Check the diagnostic and unchanged state for each refusal. A parser error alone cannot reproduce the defect.

- Plan §9 · `tests/test_tools.py -k gate_premise`
- Impact · `tests/test_tools.py -k 'progress_native_journey or progress_cross_project_and_plan_gate or verified_native_floor or mvp_first_milestone or mvp_first_increment or mvp_first_amendment or mvp_first_compatibility or mvp_roadmap_listing or mvp_roadmap_coverage or mvp_roadmap_replay_gap or mvp_roadmap_compatibility or plan_triage or approved_phase_gap_wave_after_verification or unadmitted_plan_can_be_amended or nested_phase_status_branch_and_testlocks'`
- Installation · `tests/test_plugin_parity.py tests/test_plugins.py tests/test_sync.py tests/test_release_plugins.py tests/test_ci_local.py -k 'parity or paired or milestone_example'`

Run `uv run --no-project --python 3.11 python devtools/build_plugins.py --check`, merge-base exports, `bash devtools/ci_local.sh parity`, strict and changed index, staged, reachability and coder gates. Reuse results on unchanged inputs. Full CI runs when the numbered close reaches main.

Additional proof and trial controls · `tests/test_phase_trials.py tests/test_phase_trial_rules.py tests/test_phase_branches.py -k 'prove or missing_native_trial_metadata'` with the same pytest prefix, expected exit 0.

## 9. Outside phase 4

Keep plan §7. No execution of repository commands from a declaration, new evidence system, provider changes, automatic prose classification, growth policy or cost reporting.

## 10. Size

Estimate 165–340 added source lines including shared matching and consumers, 20–70 for parity and pins, 150–340 for tests, 10–70 for fixtures and 60–140 for guidance. Count generated copies separately. Reuse the phase 2 scan, existing proof table and native approval fixtures. Avoid expanding small matching tests into full workflow runs.

## 11. Approval instrument

Use [the corpus](phase-4-corpus/README.md) before the executable harness. Keep [the answers](phase-4-answers.json) separate for blind inspection. Include the component search and decision evidence, tests, shared and generated sources, checks and records in this phase.
