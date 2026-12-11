## .planning/milestones/gnd-application-skill/notes/phase-1/verification.md

SHA-256 df3dc516a8cf8b35780cb8827616488beea4a8c8bc23d78ae97e6b7b02f7d439

# Phase 1 verification checkpoint

The repair commit is 8f094979. The phase record awaits independent review of the repaired bytes. The first review is phase-1-r1. Phase-1-r2 returned only an account limit.

## Verification

The focused command in phase-1-spec.md and the pytest-only layout with the pinned GND tool on PATH both ran with a disposable JUnit report. Both pytest invocations and both zero-skip XML checks exited 0.
- focused: 31 passed in 9.77s
- ci: 31 passed in 6.74s

The two implementation turns ran under the authorized worktree-scoped driver. The entry and post-stop checks exited 0 for both turns, with 21 and 24 observations respectively. The reachability gate exited 0 with zero cumulative and local obligations. The strict component index exited 0.

## Reproductions

Released capture check exited 0 before edits.
Red on the original application and fixture: 12 failed, 19 passed. One failure was a test expectation corrected against the real validator (bare $ below).
F1: Provider SystemExit(0), (1), and ("lookup unavailable") escaped. All now return 2 with a binding diagnostic before transition. KeyboardInterrupt propagated before and after.
F2: The quoted "number" literal invoked the provider; integer 17 produced a GND-labelled AttributeError. Both now fail binding before provider or transition. Bare $ is rejected earlier by GND model validation and retains that diagnostic.
F3: Renaming the operation parameter to n raised KeyError; it now selects 17. Renaming selected to chosen produced a population error; the app now diagnoses the unsupported selection effect.
F4: Provider print("99") appeared on stdout on acceptance and rejection; both cases now send it to stderr and only acceptance prints 17.
F5: All five new output-gate cases were green on the original code. Removing the three reviewed guards in a disposable copy made four cases red: violated/0 returned 1, false and integer readiness published 1, and a Boolean row published True. The accepted/1 guard still held.
F6: Two isolated importable distributions with a mismatched commit or repository were accepted by the old fixture. Both now fail its probe with the pinned install instruction.
Green: pinned Python with pytest and GND, 31 passed; pytest-only Python with pinned gnd on PATH, 31 passed. Both pytest gates and both JUnit zero-skip gates exited 0. The spec's uv combined-environment command also exited 0 using a disposable offline cache, with 31 passed and its XML gate exiting 0.

## Case inventory

- test_selection[17-True]
- test_selection[15-False]
- test_binding_failure[missing-missing provider]
- test_binding_failure[raising-provider raised]
- test_binding_failure[invalid-must return bool]
- test_renamed_model_fact
- test_ill_formed_model
- test_unavailable_dependency
- test_invalid_input
- test_vacuous_native_uniqueness
- test_checker_error[unchecked]
- test_checker_error[internal-error]
- test_missing_selection
- test_provider_exit[0]
- test_provider_exit[1]
- test_provider_exit[lookup unavailable]
- test_provider_interrupt
- test_unsupported_term["number"]
- test_unsupported_term[17]
- test_unsupported_term["$"]
- test_operation_parameter
- test_unsupported_effect
- test_provider_diagnostic[True]
- test_provider_diagnostic[False]
- test_output_guard[violated-zero-violated]
- test_output_guard[accepted-one-accepted]
- test_output_guard[unready-accepted]
- test_output_guard[truthy-ready-accepted]
- test_output_guard[bool-row-selected]
- test_reject_unpinned_distribution[https://github.com/vasiloglou/gnd-public-0000000000000000000000000000000000000000]
- test_reject_unpinned_distribution[https://example.org/other-391db8dea8f0fd488d1e07fce7fae34d3579bb52]

## Pinned product and test evidence

- examples/gnd-application/model.orm.yaml — e01df701c35ebe022974389ad1e78ddf75ef5da1c9bf9d1c0a0156bdb03dddb3
- examples/gnd-application/select_number.py — 209c176fcc3fe10a7920d4fdde5ce5623d6262699e240138838948888371dd8a
- examples/gnd-application/README.md — 12b322e51337d13bddd3aa9f92e430a6d0a694613818987d3bb1ad80f7fea189
- tests/test_gnd_application.py — f5c663d009fe374579d215414c3ac02244c4e478ef58c3e5a1fd3ddb13b95018


## .planning/milestones/gnd-application-skill/notes/reviews/phase-1-r1/FINDINGS.md

SHA-256 9fd2184b6e4b0e4178bba1cea534ba6fd6ba4f825a6523a1c854ee2c35e4d525

# Findings ledger: phase-1-r1

One row per finding the review returned, under the reviewer's own id. Fill every cell:

- Reproduced: yes or no. A finding is believed only once it is reproduced against the bytes.
- Class: blocking, hardening or completeness, assigned here, not by the reviewer
  (review-convergence.md).
- Disposition: fixed, deferred, rejected or open.
- Repaired at: for a fixed finding, the commit or tag that holds the repaired bytes. Those
  bytes are unreviewed until a later round reads them; `review_tool.py status` says which.
- Notes: the regression test for a fixed finding, the target for a deferred one, the reason
  for a rejected one.

If the review returned no findings, replace the table with the line: No findings.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | Provider SystemExit escapes | yes | blocking | fixed | 8f09497 | test_provider_exit for both numeric exits and a text diagnostic. KeyboardInterrupt still propagates. |
| F2 | Constant terms treated as bound inputs | yes | hardening | fixed | 8f09497 | test_unsupported_term with a string and integer. The pinned GND validator itself rejects a bare dollar sign. |
| F3 | Fixture names obscure unsupported shapes | yes | hardening | fixed | 8f09497 | test_operation_parameter and test_unsupported_effect reproduce the renamed inputs and check the outcome. |
| F4 | Provider output leaks onto selection stdout | yes | blocking | fixed | 8f09497 | test_provider_diagnostic exercises positive and negative answers from a provider that prints 99. |
| F5 | Output guards have no regression cases | yes | hardening | fixed | 8f09497 | test_output_guard. Four cases failed after removing the three guards in a disposable copy. The original behavior was correct. |
| F6 | Importable GND from a different source is selected | yes | hardening | fixed | 8f09497 | test_reject_unpinned_distribution supplies wrong-revision and wrong-repository metadata. |

One reviewer, six findings, two blocking. This was the initial phase diff review. The pre-repair regression run had 12 failures, including an expectation corrected for the real validator's handling of a bare dollar sign. After repair both interpreter layouts ran 31 cases with zero skips. A second round will read the repaired bytes.
