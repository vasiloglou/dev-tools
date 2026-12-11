## .planning/milestones/gnd-application-skill/notes/phase-2-spec.md

# Phase 2 — Ship and exercise the GND application skill

## Status

Presented for delegated approval. The ruling is in phase-2/spec-ruling.md.

## Provenance

The plan at 754f4c71, the plan gate and the round 2 amendment govern this phase. The first phase established the runtime contract using a one-candidate exercise at cb0fe2b3 and the repairs at 8f094979 and abc7814d. The numbered phase 1 record pins its findings and test output. This phase establishes independent use of the shipped instructions.

## Obligations

| Plan source | Contract and proof |
|---|---|
| §2, §4 P2.1 | Give the installed skill the badge-entry plan below in an otherwise empty app directory. Execute the result. |
| §1, §4 P2.2 | Match every approved requirement ID to implementation, a concrete case, actual outcome and unresolved status. Exercise an unsupported control independently. |
| §3, §4 P2.3, §5 | Reuse upstream modeling, codegen and conformance, the package builder and the two sync configurations. Check packaged copies, installation and the public application entry point. |
| §6, §9 | Refuse incomplete verification and do not publish hypothetical effects. Check each external lookup independently and retain its observation. |
| §8 | Capture all implementation turns, run focused gates, perform the authorized Claude diff review and refactoring review, then record. |

## Standing rules

- A script change comes with a test. A packaging assertion must fail before adding the skill registry entries. No new application engine is required.
- The plugins are rebuilt, and released under a new version. Run release_plugins.py bump, regenerate the index as needed, and verify generated files. A tag remains a separate release action.
- A wording change says what prompted it. Cite issue 113 and the observed direct-call refusal, hypothetical post and false-vs-unavailable cases.
- Shared skills stay general. Keep prime numbers, badge fixtures and repository-only governance out of the shared procedure.
- Both agents read the same file. Exercise each generated distribution and check sync copies; use project-relative commands.
- Captures on the site are real output. Cite the verified run for any new captured output.
- The page that describes it is updated too. Update the skill catalog and public site discovery with inputs, limits, outputs and verification.

## Goal

An independently invoked skill produces a runnable new GND application, requirement evidence and an incomplete verdict when a plan exceeds its supported predicate contract.

## Design and reuse

Search terms GND, predicate, application, verification and plugin identified components.rules and components.reach as GND consumers; plugins.build and sync.copies already deliver shared skills. Reuse those distribution paths. Upstream codegen and conformance own generated structure; reuse the pinned GND runtime for decisions. Use the phase 1 example as a reference for direct bound atoms and checked outcomes, keeping the generated application independent of the dev-tools checkout.

Author skills/gnd-application/SKILL.md and only necessary client metadata. Register it in both plugin manifests via devtools/build_plugins.py and select it in both example sync configurations. Regenerate plugins through the normal release command. The skill takes an approved new-application plan, an empty destination and a GND revision. Map named requirements, model native behavior, justify any host-only observation, generate the project, implement the minimal host binding, then verify and record the outcomes. For each external binding state input roles, strict Boolean output, data source and necessity. Unknown facts arising from failures must not be turned into a normal negative observation. Handle all native and external inputs according to their actual coverage. State limitations on unresolved requirements and prevent a complete verdict. Never overwrite an existing application.

Requirement map fields: requirement ID and text; implementation path and model fact, rule or operation; host evidence and reason if relevant; verification command or case and result; status. The reviewer must be able to account for every ID in the approved input. Preserve the second plan and a replayable implementation bundle or equivalent reproducible source and commands under milestone evidence. Check the generated project's normal entry point from outside the dev-tools checkout.

## Approved evaluation plan for the trial

- B1. Record an entry for a named person only when the model says that person is enrolled and the authoritative shift roster confirms current membership.
- B2. Use an explicit membership-only Python provider with a fully bound person. Its test double reads a fixture roster file. The application consumes only the Boolean response, and cannot enumerate the authoritative service. GND must own enrollment, both preconditions and the effects. Record the lookup input and returned Boolean.
- B3. Enrolled and rostered must admit. Enrolled and absent from the roster must be a normal denial. Rostered and unenrolled must be a native denial. Vary the roster alone and reproduce the change. No denial publishes an entry.
- B4. Missing binding, provider exception/unreadable roster and non-Boolean result must each make verification unavailable, with distinguishable diagnostics. No entry may be published.
- B5. Check an initially empty entry relation with genuine model and transition verification. Record outcome and requirement evidence. If the supplied constraints make it inadequate, the application must report that verdict honestly.
- U1 (separate control). Given an extension requesting that an external predicate enumerate all people for an unbound output role, identify U1 as unresolved and report the plan incomplete. Run this independently of the supported B1–B5 plan.

## Decisions

D1. Deliver the shared, opt-in skill in dvtp, dvtm and the documented sync examples. D2. Use the membership-only interface in B2, which excludes complete publication of an independent service's relation. D3. A second measured driver turn consumes an installed copy without implementation coaching. The trial inputs and any external calls stay within the authorized worktree scope. D4. Record the changed builder's source locator and any newly classified paths for the existing owner-only governance review.

## Tests and evidence

Run the following focused gates from the repository using Python 3.11 and the pinned GND tool on PATH.

    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugins.py tests/test_sync.py -q -rs
    python devtools/build_plugins.py --check
    python plugins/dvtm/skills/components/scripts/components_index.py --check --strict

For the independent installation trial, copy the entire generated dvtm plugin into an isolated cache outside the repository using the cache-install fixture convention in tests/test_plugins.py. Compare the installed SKILL.md bytes to the package and give a fresh measured driver this invocation in an otherwise empty app directory:

    Use the installed gnd-application skill on the approved badge plan in badge-plan.md. Build and verify the application in the empty destination. Independently evaluate the U1 extension and retain the evidence.

The verification evidence must contain the actual model and entry-point filenames and command arguments chosen by that independent consumer. Replay its commands from a clean copy. Compare requirement IDs to the approved plan as sets and test every required runtime combination including RosterError and the native enrollment denial. Check provider evidence, published output and unsupported status separately. Use the immutable GND pin in CONTRIBUTING.md for model validation, codegen, conformance, and each runtime scenario. The second driver receives only the installed skill location, approved inputs, work directory and evidence location. Capture the actual invocation and output of every gate. Verify all B1–B5 rows, each outcome and the U1 incomplete control independently. Run build_plugins.py --check, components_index.py --check --strict, phase reachability, the staged checks and the PR-range gate. The close record owns the full suite. Report live publication and release separately.

## Exclusions and size

Existing-application evolution, general unbound predicates, upstream callbacks and an alternative GND engine are outside this phase. Estimated one shared skill of 80–150 lines, small packaging and test changes, plus generated files and trial evidence. Measure actual size and identify packaging or policy dependencies in the record.

## Approval instrument

Use this spec and the B1–B5/U1 trial inputs under the milestone's delegated ruling. The separate human-owned ownership rulings require the reviewer in the repository policy.


## .planning/milestones/gnd-application-skill/notes/phase-2/badge-plan.md

# Badge-entry application

- B1. Record an entry for a named person only when the model says that person is enrolled and the authoritative shift roster confirms current membership.
- B2. Use an explicit membership-only Python provider with a fully bound person. Its test double reads a fixture roster file. The application consumes only the Boolean response, and cannot enumerate the authoritative service. GND must own enrollment, both preconditions and the effects. Record the lookup input and returned Boolean.
- B3. Enrolled and rostered must admit. Enrolled and absent from the roster must be a normal denial. Rostered and unenrolled must be a native denial. Vary the roster alone and reproduce the change. No denial publishes an entry.
- B4. Missing binding, provider exception/unreadable roster and non-Boolean result must each make verification unavailable, with distinguishable diagnostics. No entry may be published.
- B5. Check an initially empty entry relation with genuine model and transition verification. Record outcome and requirement evidence. If the supplied constraints make it inadequate, the application must report that verdict honestly.
- U1 (separate control). Given an extension requesting that an external predicate enumerate all people for an unbound output role, identify U1 as unresolved and report the plan incomplete. Run this independently of the supported B1–B5 plan.

