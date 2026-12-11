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
