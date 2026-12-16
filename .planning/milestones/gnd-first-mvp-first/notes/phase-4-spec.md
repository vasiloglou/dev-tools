# Phase 4 — Challenge proposed repairs with changed inputs and models

## 1. Status

Delegated (auto=true). The [ruling](phase-4-gate.md) binds this spec and the [frozen observations](phase-4/corpus.md). Measured entry is required.

## 2. Provenance

Keep the [plan](gnd-first-mvp-first-plan.md), [ruling](../002-plan.md), [intake](auto-intake.md), private measured controller, installed dvtm 0.2.45 and [compact review authorization](phase-1/review-authority.md). One high-effort Gemini diff review. Check receipt, reproduce findings, record dispositions and review refactoring. No optional spec round. No publication. [Entry](phase-4/entry.md) at 589421de follows [the record reader](../005-phase-3.md). The original plan and the phases 1–3 records are unchanged.

## 3. Obligations

O4 and C4 require six rules in both spec and implementation guidance, a standing diff challenge, reuse and exception evidence, two seeded failures, a general repair and the existing ledger with unchanged stops. O6 requires both installations, both workflow routes, synced use, caller tests, guidance and pins. Verify T1–T5.

## 4. Standing rules

GND-first gives the guarded requirement to GND. The host collects typed inputs, file identity and public observations. The owner judges provenance, completeness and unsupported behavior. MVP-first starts with one input and a model that changes the public result. Hold on a missing discriminator. Structured inputs use strict JSON and the existing ledger. General repairs vary input and model independently. Reuse first follows §6. Executable evidence includes stale evidence, missing GND, a rejected exception and two real failures.

A script change comes with a test for the rule command, brief and paired probes. The plugins are rebuilt, and released under a new version locally. A wording change says what prompted it, here an example-specific repair and a second decision owner. Shared skills stay general. Both agents read the same file with existing permissions. Captures on the site are real output only. The page that describes it is updated too, including components, milestone and phase guidance. Preserve the inventory and both empty transitional maps.

## 5. Goal

A reviewer can name the failed invariant, reproduce a proposed repair on the original input, then show which changed input or changed model refutes it. An owner can distinguish an unverified claim, an unsupported predicate and a repair with executable evidence.

## 6. Design

- skills/components/scripts/rules_check.py · ce46508894534b9aacf98fb526f59563, 7eb897582f8c4cf1864d2fcecd49ee1a, 4872b07493a149c1917de0d414652937 · Reuse guarded judgments, binding counts and structured findings with scoped evidence for repair challenges.
- skills/milestone/process-phase/scripts/review_tool.py · 038ff510cf0e45428bbfd62476d1d0eb · Extend the existing diff-only standing check and keep ledger classification and stop rules.
- devtools/plugin_parity.py · 01ca0ce90b1b477c93fe6cb7bf8f39b1, 7eb897582f8c4cf1864d2fcecd49ee1a · Extend installed rule and brief probes with independent observations for scoped repair evidence.

dvt-premises {"claims":{"existing":{"kind":"measured","statement":"Ten existing review brief, ledger and stop tests exit 0 at entry.","observation":"baseline","input":{"revision":"2fa966b06641b368b2f7ff8b51f61c2dfaa270cc"},"command":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_review_tool.py -k 'test_a_diff_brief_tells or test_a_brief_with_no_diff or test_the_ledger_needs or test_f3_a_changed_file_stops or test_r2_f5_a_ledger or test_r3_f5_a_saved_review or test_packet_reviewer_refuses_when_json_question_differs'","expected":"..........                                                               [100%]\n10 passed, 217 deselected in 14.19s\n"}},"depends":["existing"]}
dvt-observations {"baseline":{"claim":"existing","statement":"Ten existing review brief, ledger and stop tests exit 0 at entry.","input":{"revision":"2fa966b06641b368b2f7ff8b51f61c2dfaa270cc"},"command":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_review_tool.py -k 'test_a_diff_brief_tells or test_a_brief_with_no_diff or test_the_ledger_needs or test_f3_a_changed_file_stops or test_r2_f5_a_ledger or test_r3_f5_a_saved_review or test_packet_reviewer_refuses_when_json_question_differs'","actual":"..........                                                               [100%]\n10 passed, 217 deselected in 14.19s\n","authorized":true,"artifact":{"path":".planning/milestones/gnd-first-mvp-first/notes/phase-4/baseline.txt","sha256":"ab27b4831d171b32375293880ac1451c6b38ad883eb815fc4df33c90ecd1e3d0"}}}

1. Extend the existing phase and PR diff standing check in the canonical review_tool.py. Ask for the six plan rules, the failed invariant, the existing component and decision owner, a legal changed input and, for a modeled decision, a changed model. Require observed and expected public outcomes, not assent. Keep initial opinions independent. Leave the existing question, reviewer, ledger, reproduction and stop rules intact. A plan, spec or close brief does not gain a diff subject.
2. For selected modeled changes expose rules_check.py --root PROJECT check --repair-evidence FILE --format json. Supply a strict version 1 JSON population. Use a nonempty list of unique decisions. Each decision carries an ID, invariant, named owner, reuse choice with evidence, and a reference to recorded observations. Use project-relative regular files bound by SHA-256, including the public replay evidence. No execution of recorded commands. Bind the outcomes to the same decision. Refuse stale, missing, ambiguous or incomplete inputs. Keep the evidence format small. Use the same shape in docs, tests and probes.
3. For each decision require original, changed-input and changed-model observations with input and model identities and expected and observed public results. Only one axis varies on each change. Require a discriminatory changed result for each seeded challenge. An optional external predicate must identify an unsupported capability, input and result contract, unavailable case, owner, scoped approval and regression evidence. Require matching IDs and evidence. An unruled exception or an unresolved result holds. File integrity checks do not attest truth. The owner selects the obligations and confirms the actual scope, artifact provenance, evidence independence and any external boundary.
4. Use the existing pinned GND guarded judgment, bindings, findings and diagnostics. Embed a small distinct guarded rule model in the existing rules module when practical. Give GND the expected and observed facts. Require coverage for each decision and challenge. A missing, partial, vacuous or uncertain required judgment cannot succeed. Report the rule and failing binding with the repair. Preserve existing command outcomes. Return 0 for complete agreement and 1 for a held repair, with 2 reserved for usage errors. Never imply success on missing GND.
5. Apply the six rules at the ordinary spec, implementation, review and verification points of both workflows. Identify new and changed decisions against the approved baseline. Select only material changes. Bind reuse choice, model owner, planned variation, reader audit and exception at the spec gate. Include observed results in review evidence. Hold the affected change on missing proof, a second owner or a reproduced failure. No automatic decisions on unrelated older work. Extend installed rule and review probes, retain old expectations, update paired guidance and release pins. No new independent review ceremony.

## 7. Decisions

- D1 · delegated. Use the repair check for a selected modeled change. Keep unselected workflows compatible. A missing selection in scope is for the owner to challenge. A passing file cannot excuse missing scope.
- D2 · delegated. Require varied results on the seeded challenges and the public result of an actual changed GND model. A replay manifest is data. The supervisor or reviewer observes the behavior independently.
- D3 · delegated. Use the existing ledger format for seeded evidence, clearly labeled as test cases. Keep real reviewer findings separate. Hold on a required skip, unexplained control or unresolved blocker.

## 8. Tests and verification selection

T1 phase and PR briefs and their non-diff neighbors. T2 stale or absent evidence and valid or unsupported external predicate. T3 literal-only and duplicate-decision failures, changed GND verdict, unavailable model and general repair. T4 ledger and stop controls. T5 independent paired probes, both harness paths, synced use and caller checks. Apply new tests first. Require all final selections to exit 0 without a skipped required case on beast-3.

uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_review_tool.py tests/test_plugin_parity.py -k gnd_first_repair

uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_review_tool.py -k 'test_a_diff_brief_tells or test_a_brief_with_no_diff or test_the_ledger_needs or test_f3_a_changed_file_stops or test_r2_f5_a_ledger or test_r3_f5_a_saved_review or test_packet_reviewer_refuses_when_json_question_differs'

uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugins.py tests/test_tools.py tests/test_plugin_parity.py -k 'test_rules_check_in_a_plugin or test_phase_directory_alone_ships_the_review_helper or test_parity_prerequisite_refusal_in_one_installation or test_gnd_first_reader_installed or test_paired_invocation or test_gnd_first_core and T1_edges'

bash devtools/ci_local.sh parity

Require build and merge-base comparison, strict and changed index, rule examples, release status, staged checks, reachability and branch checks. Record observed commands and exits.

dvt-verification {"driver":"codex","slow":{"command":"uv run --no-project --python 3.11 --with pytest python -m pytest tests -q","trigger":"Once at milestone close on beast-3","reason":"Keep the first result and each addition focused"}}

## 9. Out of scope

No automatic semantic approval, live review calls in tests, execution of untrusted evidence, repository-wide enforcement or change to phase 5 policy.

## 10. Size

dvt-estimate {"source":[500,5100],"tests":[140,650],"fixtures":[4,200],"generated":[360,2800]}

## 11. Approval instrument

Use the [corpus](phase-4/corpus.md) and this spec. Keep private data outside Git. Scope or judgment changes require an amendment.
