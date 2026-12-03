# Milestone close review

Evaluate the three-phase implementation of issue 74 on local commit 8dd82730354c217c62425505c7a480e3e6a55aea against the owner-approved plan and amendment. The branch has a planning commit and one implementation commit for each phase. No merge, issue closure, plugin tag, publication or installation of the unreleased version took place.

## Verification and scope

The live synthetic reviewer found that schedule duplicated enqueue. Both the audit and the phase-branch fast-forward were refused until a matching SUMMARY disposition was present. The combined wave fixture separately exercises a duplicate introduced across parallel tracks. Focused tests cover immutable plan evidence, adoption, task declarations, archived plans, stale review inputs, unsupported languages, changed Git refs, detached retry and legacy gap work. The final synced script replayed the live audit; the generated plugin and synced script also agree on a fixture with identical settings.

The three numbered phase records give their rehearsals, original external reviews and unreviewed post-approval hardening. The accompanying evidence directory holds exact focused pytest output. Commit-range and generated-plugin checks exited 0. The first local macOS matrix exposed an outdated conversion test. Verification commit 94591ff31b9aa65fd432750cf9341dabdb8c2cf4 updates that test to require the new hard refusal. All 53 conversion tests exited 0. Product code is unchanged from 8dd8273. The final closing matrix is running against 94591ff. Its results must be recorded before the final close ruling. Hosted GitHub CI is a separate post-merge event.

## Close decisions and boundaries

The question sweep resolves the plan's adoption, early-dispatch and solo-integration questions. The checker verifies the completeness and consistency of evidence. It trusts the configured independent reviewer and the owner-supplied prior approval revision. A malicious repository owner could rewrite local evidence. UTF-8 is required for non-Python text candidates at Plan. Outstanding refactoring of the large phase script has no demonstrated effect on the accepted workflows. The milestone does not add a repository-wide clone detector or repair the issue reporter's project.

The phase records are immutable and were committed with narrative rather than machine-readable gate headers. The additive record 005-verification.md now binds them and the exact focused verification transcripts by digest. The owner delegated the close ruling under auto mode. No publication is authorized by that delegation.

## Review count and final changes

Three milestone-plan reviews and six implementation reviews ran, two per phase. The solo synthetic plan and wave shared one live duplication review. Parallel-wave cases used deterministic review fixtures, with two plan packets and one combined packet per two-plan wave. One independent close review had completed when this amendment was written. The follow-up close review is a separate round. Close round 2 requested a repair. Close round 3 approved the product repair. A fourth close round checks the two strengthened tests and remaining metadata. Including the rehearsal this makes fourteen independent calls.

The prior phase reviews do not cover automatically changed source bytes. The follow-up close brief includes the exact final code, generated copies and changed tests, plus the small source deltas from their last review. Assess those changes independently. The close record will state what this follow-up actually covered.

The exact first phase red selection was `pytest -q tests/test_tools.py -k adopted_plan_checks`. The twelve-case structural selection was `pytest -q tests/test_tools.py -k 'legacy_unicode or pinned_excerpt or out_of_order_phase_pins or committed_removal_cannot or function_rows_and_generated_plugin or direct_plan_gate or gap_plan_uses or adopted_plan_checks or deferred_producer_requires or normal_adoption_pins or empty_gap_inventory'` before the second Unicode normalization parameter was added. The two short descriptions in 005-verification.md refer to these commands. The original numbered record remains unchanged.

## Close repair

Close round 2 identified a restart that could obscure installed or unaudited changes on the first wave. Both regressions reproduced. The full Linux suite also caught an unwanted unit report from the phase sync example. Commit 78792e6 repairs both. The focused selection exited 0 with seven tests, and the final matrix runs against this commit. Review the close repair patch and both delivery copies. The close record will give the observed final results.
