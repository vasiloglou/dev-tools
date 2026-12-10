# Wave adoption

Owner-directed scope, 2026-12-10. Milestone admission exited 0 for request
`2058c1084e95dab87bc37dae1ba087969b996e5b454384e6edb31c358caeabc7`.
The owner first approved the evidence lane and DEC-backed command, then directed
removal of ontology signature verification and publication of the fix. The
bootstrap repair and implementation candidate preceded this admission record.
The owner authorized the scope in chat. Independent review of this plan is pending.

## 0. Binding design rules
Apply the standing rules in `.devtools/project.md`. Retain evidence that
distinguishes owner adoption from wave audits.

## 1. Scope, sources and authority
Issue [#120](https://github.com/vasiloglou/dev-tools/issues/120), the owner
ruling on committed ontology ownership, and the phase 13.5 reproduction.

## 2. Contract and product behavior
The ontology gate uses repository-authorized reviewers and committed rulings.
The phase gate can consume an immutable adoption receipt for an exact committed
DEC, branch tip and approved plan set.

## 3. Dependencies and artifact homes
The repository ontology policy and rulings live under `.devtools/`.
`phase.state` and `components.ontology` own the implementations and their
existing callers. The adoption receipt lives beside wave evidence.

## 4. Phase 1 and criteria
Reproduce 13.5 with fourteen approved plans in seven waves, one admission and
zero acceptances. Verify missing approval, a struck-through approval, additional
branch changes and a changed receipt each refuse. A scoped DEC must allow the
phase to reach implemented, verified and complete through the ordinary gates.
Verify repository admission with committed unsigned rulings, exact source
coverage, rejection of invalid rulings, and an exact zero-source census.

## 5. Documentation and compatibility
Update the phase implementation reference and the phase, adoption and ontology
pages. Rebuild both plugins. Legacy ownership rulings remain usable. Legacy
zero-source policies must state their reviewed path list.

## 6. Risks and controls
Stale DEC reuse, extra changes on the reviewed branch, edited receipts, and
stale ontology ownership each need a refusal control. Existing wave admission
and ordinary verification retain their independent checks.

## 7. Out of scope
Changing a consumer project's real phase state. Recreating historical wave
audits. Retiring the ontology census or independent reviewer requirement.

## 8. Execution and review protocol
Retain the original reproduction, admission outcome, release gates, independent
review and any findings. Separate the author's test results from the review.

## 9. Verification
The 13.5 fixture and nearby wave coverage run in `tests/test_tools.py`.
Ontology admission, package delivery and ownership maintenance run in
`tests/test_ontology_admission.py`, `tests/test_plugins.py` and
`tests/test_ontology_snapshot.py`. Run builder, component and commit-range gates.

## 10. Owner decisions and open questions
The owner approved the scope, independent human reviewer and one-year term.
The latest ruling removes all ontology signature verification. No request was
made to change phase 13.5 in the consumer repository.
