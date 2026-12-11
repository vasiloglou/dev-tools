---
milestone: gnd-application-skill
station: "phase-1"
skill: "n/a -- repository development, not a run of a project workflow skill"
scope: phase-1
date: 2026-12-11
gates:
  - command: "uv run --no-project --python 3.11 --with pytest --with 'get-nick-done[synth] @ git+https://github.com/vasiloglou/gnd-public@391db8dea8f0fd488d1e07fce7fae34d3579bb52' python -m pytest tests/test_gnd_application.py -q -rs --junitxml=$TMP/p1-focused.xml"
    exit: 0
    output: "35 passed in 5.42s"
  - command: "phase-1-spec-amendment.md item 4 XML check $TMP/p1-focused.xml"
    exit: 0
    output: ""
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_gnd_application.py -q -rs --junitxml=$TMP/p1-ci.xml"
    exit: 0
    output: "35 passed in 5.72s"
  - command: "phase-1-spec-amendment.md item 4 XML check $TMP/p1-ci.xml"
    exit: 0
    output: ""
  - command: "usage_capture.py check --repo . --milestone gnd-application-skill --phase phase-1 --harness codex --session <new-phase-session> [--completed <run>] for each of three turns"
    exit: 0
    output: "Completed checks exited 0 with 21, 24 and 23 observations."
  - command: "reach_gate.py phase --target origin/main --state .planning/milestones/gnd-application-skill/notes/phase-1/reach-start.json --output .planning/milestones/gnd-application-skill/notes/phase-1/reach-report.json --summary"
    exit: 0
    output: "enforced cumulative: 0 obligations, 0 missing\nenforced local: 0 obligations, 0 missing"
  - command: "python plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: ""
  - command: "gnd review panel request.json --out panel-run --reviewer-timeout 600 --overall-timeout 900 --max-output-bytes 1048576"
    exit: 0
    output: "quorum-established (5 of 6)"
  - command: "gnd review finalize panel-run synthesis.json --out PANEL-REVIEW.md"
    exit: 0
    output: "1 agreed concern, 5 divergent concerns, 1 prioritized fix"
slow_cadence:
  command: "uv run --no-project --with pytest python -m pytest tests -q"
  trigger: "Milestone close and close-record CI on main"
  reason: "The example and its focused adapter tests cover phase 1. The broad suite runs once at milestone close."
evidence:
  - path: examples/gnd-application/README.md
    sha256: 12b322e51337d13bddd3aa9f92e430a6d0a694613818987d3bb1ad80f7fea189
  - path: examples/gnd-application/model.orm.yaml
    sha256: e01df701c35ebe022974389ad1e78ddf75ef5da1c9bf9d1c0a0156bdb03dddb3
  - path: examples/gnd-application/select_number.py
    sha256: 4bcc27e87b8f1697814e979dbcf78b0adfc1ab8efa331bf393fe0f6990e75508
  - path: tests/test_gnd_application.py
    sha256: dde4990b9262e0be7d74f4888ddfc6f3c7835b27530e8a210ce0a8d83e0a1248
  - path: .planning/milestones/gnd-application-skill/notes/phase-1-spec-amendment.md
    sha256: 8b2b52c0d2e4cbf409c691d01e1242a7ce45a422ab637b6616e3196233fb429b
  - path: .planning/milestones/gnd-application-skill/notes/phase-1-spec.md
    sha256: bc53568388a38ec187889542418ff3ae6ab123bd5814cac40381f9cf33b62191
  - path: .planning/milestones/gnd-application-skill/notes/phase-1/reach-report.json
    sha256: 3ac4733fd4604619e3d8714d372f04e48b2ffd5c784b379c640e145792e0598c
  - path: .planning/milestones/gnd-application-skill/notes/phase-1/reach-start.json
    sha256: 0a6d1a07368160f482c932567d5109078e643939e1c4a62e88ee95d6caa0406e
  - path: .planning/milestones/gnd-application-skill/notes/phase-1/readiness.json
    sha256: 551f959a985ef43cdb4afd5d393cb80d3d2a19d48f904f8425ea7300f6e4124f
  - path: .planning/milestones/gnd-application-skill/notes/phase-1/spec-ruling.md
    sha256: d63c19ef57b4b36741f5ee3b301f4f205773cd84c6e635be6dd674148d47ac77
  - path: .planning/milestones/gnd-application-skill/notes/phase-1/verification.md
    sha256: df3dc516a8cf8b35780cb8827616488beea4a8c8bc23d78ae97e6b7b02f7d439
  - path: .planning/milestones/gnd-application-skill/notes/reviews/phase-1-r1/BRIEF.md
    sha256: 5460900273c05f6c273a52d12f4b0a47ef941edcd9d23d68c2da72b1208f7f72
  - path: .planning/milestones/gnd-application-skill/notes/reviews/phase-1-r1/FINDINGS.md
    sha256: 9fd2184b6e4b0e4178bba1cea534ba6fd6ba4f825a6523a1c854ee2c35e4d525
  - path: .planning/milestones/gnd-application-skill/notes/reviews/phase-1-r1/brief.json
    sha256: e820e763b677c93a1fa1b1eb0171c8ad944f30e8954aae651d5a293e43945146
  - path: .planning/milestones/gnd-application-skill/notes/reviews/phase-1-r1/diff.patch
    sha256: 746fdb47f3458d34d179adcbc74b935fb76304a60cc0bb98e4b5de4c2eaaa907
  - path: .planning/milestones/gnd-application-skill/notes/reviews/phase-1-r1/review.md
    sha256: e62ccfd3bb8a2a407efac84fb119c9f44b3d7f52ed61a8a6da349706fdea2439
  - path: .planning/milestones/gnd-application-skill/notes/reviews/phase-1-r1/run.json
    sha256: 7622a4ba97efd8f401cb8006e20a27d12715e2e83898f68a09fd112ace46720b
  - path: .planning/milestones/gnd-application-skill/notes/reviews/phase-1-r2/BRIEF.md
    sha256: 335aba643e4b46be0d7204ab72bcf6beb876093bbebcab25febf56ac3740a44b
  - path: .planning/milestones/gnd-application-skill/notes/reviews/phase-1-r2/FINDINGS.md
    sha256: 1b7582d07f6e8e5468d5578ca6d90b0436747e45a75594ff64712b331e0c82f8
  - path: .planning/milestones/gnd-application-skill/notes/reviews/phase-1-r2/brief.json
    sha256: 56b1d4eec8234f6c74c4f79e28a452102382521859866f66fa748bc533a19113
  - path: .planning/milestones/gnd-application-skill/notes/reviews/phase-1-r2/diff.patch
    sha256: 3f81ddd7289606c43c1623ab84b52f33ec4235511a12f450137cdc59df11782b
  - path: .planning/milestones/gnd-application-skill/notes/reviews/phase-1-r2/review.md
    sha256: 1b754443decf75d55ed3a63e56c335b03bdabb4c2879f412f87c9c276b8cf2ce
  - path: .planning/milestones/gnd-application-skill/notes/reviews/phase-1-r2/run.json
    sha256: 1e4be03d97c52fa9dc8f5521ceedf80f1e9456d05c962ef3c93f5a4c44327664
  - path: .planning/milestones/gnd-application-skill/notes/reviews/phase-1-gnd-panel/FINDINGS.md
    sha256: 8c751383632ff7d37144cce696f90ed387f60444ae8db39417f514a09ab03140
  - path: .planning/milestones/gnd-application-skill/notes/reviews/phase-1-gnd-panel/PANEL-REVIEW.md
    sha256: aa9f1e7f596640764e2d34f386c1621902ae8662a8b7bb6bf81188efb36c5418
  - path: .planning/milestones/gnd-application-skill/notes/reviews/phase-1-gnd-panel/README.md
    sha256: 2c85480f09ce4b2046bb6036ce151b78e5a881c678523bee42e5fa5e9a3ba911
  - path: .planning/milestones/gnd-application-skill/notes/reviews/phase-1-gnd-panel/delta.md
    sha256: 1831e02b486da39a4176f88e3fd39cfda8a8eac52f0c7fe259df61bffead2eea
  - path: .planning/milestones/gnd-application-skill/notes/reviews/phase-1-gnd-panel/mutation.txt
    sha256: f85c16c1b4fd269ae2f30c41b8d05d4657a2b2df07a71941b7d6f7494d3291dd
  - path: .planning/milestones/gnd-application-skill/notes/reviews/phase-1-gnd-panel/request.json
    sha256: 1704a60116037b19a0d4003292f7454e8d118f9e06c9ae8739463ac527037221
  - path: .planning/milestones/gnd-application-skill/notes/reviews/phase-1-gnd-panel/results.md
    sha256: dfc04172cf76a56272aef8acaacabd14188a8784e8b4fcf022f79580761183bc
  - path: .planning/milestones/gnd-application-skill/notes/reviews/phase-1-gnd-panel/run.json
    sha256: a6314c44149b8f34004d6203830929eccda9c7123a90e5d1e4261fcff6e36877
  - path: .planning/milestones/gnd-application-skill/notes/reviews/phase-1-gnd-panel/spec.md
    sha256: 0852ba8381256b6cb504ce94504e652021ea934ff5b88311e30cd6554f7d26bd
  - path: .planning/milestones/gnd-application-skill/notes/reviews/phase-1-gnd-panel/synthesis.json
    sha256: 5d58a3e0909f3fe63ceb07d06acc93fa766c2869d88fb15c273a6358dd74f1ed
---

# Named Boolean predicate in a new GND application

The model names the external fact in the select operation. The application invokes the registered provider with a bound integer and retains the Boolean observation. GND evaluates the precondition and computes the effect. The public command publishes one integer only after an accepted, ready transition selects that integer. The prime probe establishes that this binding works in a new application.

## Phase gates and observations

The model, command and README shipped at cb0fe2b3. The first repair is 8f094979 and the GND panel repair is abc7814d. The worktree-scoped Codex driver checked its own session at entry and the controller checked the completed run after each turn. Only those three new implementation transcripts were supplied to capture. Commands and output above redact private identifiers and abbreviate the temporary test-report directory as $TMP. The CI-style run used a pytest-only interpreter and a pinned gnd tool on PATH. In both environments the JUnit gate required actual executed cases with zero failures, errors or skips.

17 printed 17 and exited 0. 15 exited 1 at prime_only with empty selection output even though the raw report had a hypothetical selected row. The direct external fact had undeclared coverage. Missing, raising, exiting and wrong-type providers made the command exit 2. Broken bindings never reached the checker. A real native uniqueness constraint on an initially empty selected relation produced inadequate, handled as unavailable verification.

## Test case inventory

- test_selection[17-True]
- test_selection[15-False]
- test_binding_failure[missing-missing provider]
- test_binding_failure[raising-provider raised]
- test_binding_failure[invalid-must return bool]
- test_renamed_model_fact
- test_ill_formed_model
- test_unavailable_dependency
- test_invalid_input[non-integer]
- test_invalid_input[no-args]
- test_invalid_input[two-args]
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
- test_checker_diagnostic[return]
- test_checker_diagnostic[exit]
- test_output_guard[violated-zero-violated]
- test_output_guard[accepted-one-accepted]
- test_output_guard[unready-accepted]
- test_output_guard[truthy-ready-accepted]
- test_output_guard[bool-row-selected]
- test_reject_unpinned_distribution[https://github.com/vasiloglou/gnd-public-0000000000000000000000000000000000000000]
- test_reject_unpinned_distribution[https://example.org/other-391db8dea8f0fd488d1e07fce7fae34d3579bb52]

## Independent review

The first reviewer requested changes. It independently exercised both interpreter layouts on macOS, reproduced the three command exit classes, killed eight defective variants and checked the partial-relation and hypothetical-post assertions. It did not run the full suite, see a separately installed uv tool, check Windows or observe token capture. Six findings have dispositions in the round 1 findings ledger. The first repair red run had twelve failures, one of which was a wrong test expectation about GND's own validation. For the previously correct output guards, four mutation cases demonstrated the value of the new tests.

## Refactoring review

None needed in existing GND or plugin components. The only application here has a single operation and a single binding. The adapter keeps retrieval of the Boolean distinct from interpretation of the transition report. A second application with different native facts and its own local binding belongs in the installed-skill trial.

## Size and boundary

The new example comprises 28 model lines, 128 command lines and 30 README lines. The 364-line test file includes two dependency layouts, fault injections and mutations of the input model. This exceeds the original 75-line test estimate because the reviewed contract requires subprocess isolation, checker failure controls and a verified dependency revision. The phase establishes a bound Boolean application dispatch at GND 391db8de. It establishes neither an engine callback nor a need for Python to compute primality. Raw reports can contain a hypothetical post for a violation. The first reviewer was one Claude seat. An owner-authorized GND panel subsequently reviewed the repaired commit. Publication, unbound relations and the effectiveness of the installed skill are outside this phase.

## Refuted premises and open questions

Provider process exits did masquerade as success or ordinary rejection in cb0fe2b3. The regression now distinguishes both. Merely importing GND also allowed a different revision to qualify for the verification gate. The two source-provenance cases reproduce that failure. Neither repair changes the approved plan. The remaining milestone question is whether a clean consumer can use the shared instructions to produce and verify the badge application; phase 2 owns its trial.

## GND panel and disposition

The owner authorized the GND panel on repair 8f094979 with a minimum of three valid responses and resolution of all blocking findings. Five of six returned valid responses. The shared concern reproduced when a rejected provider wrote 99 directly to stdout. The repair at abc7814d directs descriptor-level diagnostics to stderr during synchronous CLI verification, then restores stdout for the verified selection. The test exercises an inheriting child process. An injected checker exit also maps to unavailable verification. This is a single-process CLI boundary, not an isolation mechanism for hostile code. The panel did not read the later repair. Its regression controls ran in both environments. See reviews/phase-1-gnd-panel/FINDINGS.md in the notes directory for all seven concerns and the repeated mutation. Delegated phase ruling: P1.1–3 are met. Phase 2 owns B1–B5 and U1.
