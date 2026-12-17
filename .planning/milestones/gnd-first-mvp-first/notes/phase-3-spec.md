# Phase 3 — Read record sections once

## 1. Status

Delegated (auto=true). The [gate](phase-3-gate.md) binds this spec, the [corpus](phase-3/corpus.md) and the historical manifest. Require measured entry before implementation.

## 2. Provenance

Keep the [plan](gnd-first-mvp-first-plan.md), [ruling](../002-plan.md), [intake](auto-intake.md), private measured controller, installed dvtm 0.2.45 and [compact review authorization](phase-1/review-authority.md). One high-effort Gemini diff review. Check receipt, reproduce findings, record dispositions and review refactoring. No optional spec round. No publication. The [previous record](../004-phase-2.md) closed C2. At daca1969 the [entry](phase-3/entry.md) bound existing behavior and selected component searches.

## 3. Obligations

- O3 and C3 require one shared section reader, exact historical comparison and ambiguity refusal. T1 and T2.
- O3 also requires a guard on changed structured readers, independent mutations, flat identifier compatibility and Prove's stronger restriction. T3 and T4.
- O6 requires delivery to both packages, workflows and clients, copied use, guidance, independent observations, current release pins and no transitional entries. T5. Plan §§5–9 apply.

## 4. Standing rules

GND-first leaves the reviewed grammar and Python syntax observations with the host. No second policy owner. A static check can identify a second read or a selected regex call. It cannot decide semantic equivalence or owner intent. Keep that judgment with the owner. MVP-first starts with a fenced example and a duplicate. Hold the addition if the grammar changes a historical outcome. Structured inputs use one physical-line grammar and Python AST. General repairs vary text, names, aliases and order. Reuse first follows §6. Executable evidence includes mutations and allowed neighbors.

A script change comes with a test for every changed reader, audit and probe. The plugins are rebuilt, and released under a new version locally with bump and build verification. A wording change says what prompted it, here the risk of treating an output heading as a second ruling. Shared skills stay general. Both agents read the same file with existing invocation safeguards. Captures on the site are real output only. The page that describes it is updated too, including milestone.html and phase.html. Check both plugin inventories and preserve both empty maps.

## 5. Goal

Read a numbered record containing a fenced second heading. Refuse the same heading when exposed. During verification a maintainer can name a changed Python reader and its consumer and see the reason for refusing a second parse or a regex substitution.

## 6. Design

- skills/phase/process-phase/scripts/milestone_state.py · 6e130cc5f1974605bcc83602f936f504, 7268653f8e084e2ab34701b39f3d1ddf · Replace the body scan in the existing shared record reader and retain its callers and refusal surface.
- skills/phase/process-phase/scripts/phase_tool.py · 7c91cc2993464143aa494ca14d7c28d4, a92a4a5270c94817a94f7cd5295283b3, fe33f499c2214570a1c2f69074adb7f6, 3d96abff09cc449d804575ba8ada4667, a01e2fba63cd48aeb70b573e54744d76 · Adapt the phase CLI and Prove audit pattern for selected Python readers. Inspect local calls without loading or executing consumer code.
- devtools/plugin_parity.py · 4dfaf291b1be4d15bdf031c23e59e906 · Exercise the shared record reader and named audit in the existing installed phase probes.

dvt-premises {"claims":{"existing":{"kind":"measured","statement":"Sixteen existing record and Prove cases exit 0 at entry.","observation":"baseline","input":{"revision":"6746c0078f629eb2e7f822b30be4c0ec389e72bb"},"command":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py tests/test_phase_trials.py -k 'test_progress_record_integrity or test_progress_record_sections or test_progress_r1_record_format or test_verified_native_record_blocks or test_prove_parser_contract'","expected":"................                                                         [100%]\n16 passed, 1427 deselected in 62.91s (0:01:02)\n"}},"depends":["existing"]}
dvt-observations {"baseline":{"claim":"existing","statement":"Sixteen existing record and Prove cases exit 0 at entry.","input":{"revision":"6746c0078f629eb2e7f822b30be4c0ec389e72bb"},"command":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py tests/test_phase_trials.py -k 'test_progress_record_integrity or test_progress_record_sections or test_progress_r1_record_format or test_verified_native_record_blocks or test_prove_parser_contract'","actual":"................                                                         [100%]\n16 passed, 1427 deselected in 62.91s (0:01:02)\n","authorized":true,"artifact":{"path":".planning/milestones/gnd-first-mvp-first/notes/phase-3/baseline.txt","sha256":"4fc7036d98e4151d0da3274ea12b2b6bfbc404a458ae4a0e407ea39a479cbd3a"}}}

1. Replace the multiline matcher inside milestone_state.check_sections with one deterministic physical-line traversal. Keep its shared return values, error surface, trimming, required heading order for failures and plan exemption. Preserve current header decoding, CRLF and BOM handling at the record boundary. A column-zero hash ends section content. Match the exact canonical title or a space suffix. Fence openers have zero to three leading spaces and at least three backticks or tildes. Close only with the same character at least that wide, optional indentation up to three spaces and trailing spaces. Preserve the existing treatment of nonblank captured lines, including their indentation. Unclosed fence, missing or repeated title and empty required content refuse. Open questions can be empty. Keep the reader free of regex. Use the same function for verification and question sweep.
2. Provide a read-only phase_tool.py reader-audit --source REL.py --reader NAME --consumer NAME with the normal JSON envelope. Scope the audit to a named changed Python reader and consumer in one project-relative regular file. Require explicit unambiguous names. Parse as Python with ast, never import or run the target. Return the source identity, inspected names and either a positive result or a specific location and reason. Check a nonempty population. Missing, ambiguous, unsafe, malformed or unsupported inputs must not produce a clean result.
3. Bound the supported audit to named module functions and direct same-module helper calls. Check the reader and reachable local helpers for regex substitutions, including module aliases, imported call aliases and compiled multiline patterns. Require the consumer to call the reader once directly. Refuse a missing or repeated call or another direct parse of its body argument, including a regex substitute or splitlines. Do not mistake header handling or unrelated code for a second parse. Keep complete flat token checks outside structured parsing legal. Check this repository's check_sections and record_fields as the first application. Limit assertions about dynamic calls, cross-module flow, unreachable branches or independent semantic duplication. Owner review covers the gaps. Keep Prove's existing independent audit intact.
4. Use the same installed script in both workflows. Extend the independent milestone_state or phase probe and its catalog with positive and negative controls. Document changed-reader selection and the inspection limits in standing rules, record format, implementation and verification references and site guidance. No command invocation change for unrelated work. Reuse the existing phase.state modules. Keep the approval and question-sweep protocol unchanged.

## 7. Decisions

- D1 · delegated. Preserve the specific supported grammar and historical digests. This is not a general Markdown parser.
- D2 · delegated. Use Python for syntax and call evidence. A reviewer identifies the relevant changed reader and consumer from the diff. Empty or unsupported inspections require attention.
- D3 · delegated. Any unexpected historical difference or a required skip holds completion. Use one compact review and disclose the reach of the static evidence.

## 8. Tests and verification selection

T1 positive, ambiguous and malformed bodies. T2 all 244 baseline records, both installed readers and direct comparison to the immutable manifest. T3 real source and renamed mutations using the public audit with no evaluation. T4 existing record and Prove cases. T5 installed parity, copied and harness paths and current consumers. Exercise tests before the implementations. Require zero unexplained differences, no missing required controls and exit 0 on beast-3 for each final command.

uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py tests/test_phase_trials.py tests/test_plugin_parity.py -k gnd_first_reader

uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py tests/test_phase_trials.py -k 'test_progress_record_integrity or test_progress_record_sections or test_progress_r1_record_format or test_verified_native_record_blocks or test_prove_parser_contract'

uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugins.py tests/test_tools.py -k 'test_paired_invocation or test_paired_workflow_guard or test_planning_growth_r1_regression_sections or test_gnd_first_selection_review_settings_loop or test_gnd_first_core_T4_milestone'

bash devtools/ci_local.sh parity

Run the build and merge-base comparison, strict and changed index, rule examples, release status, staged checks, reachability and branch comparison. Retain commands, exits, observations and limitations.

dvt-verification {"driver":"codex","slow":{"command":"uv run --no-project --python 3.11 --with pytest python -m pytest tests -q","trigger":"Once at milestone close on beast-3","reason":"Keep the first result and each addition focused"}}

## 9. Out of scope

Historical rewrites, broad repository migration, a global regex ban, complete Python call-graph proof and changes to Prove. O4 and O5 remain separate.

## 10. Size

dvt-estimate {"source":[350,4200],"tests":[90,520],"fixtures":[3,180],"generated":[300,2400]}

## 11. Approval instrument

Use this spec and the committed baseline. A new grammar, weaker contract or broader scope requires an explicit amendment.
