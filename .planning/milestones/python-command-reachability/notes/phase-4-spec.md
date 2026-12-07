# Phase 4 · Explain limits and join the two reports

**Delegated approval (auto=true), December 7, 2026.** Refer to the reviewed plan §4 P4, §9 and the [verification selections](plan-gate-checks.md). Reuse the shared console scenario, Phase 2 revision-bound static identity and Phase 3 witness.

## Criteria and boundaries

| Requirement | Acceptance |
|---|---|
| Context ceiling | Keep the 1,000-context cap. On refusal, include configured `ceiling`, admitted distinct `contexts`, counts ordered descending with ties by owner, and the owner and source span of the next attempted expansion when available. Verify selected versus unrestricted fan-out. |
| Inference limit | Keep the 10,000-row relation bound. Report the limited relation name and configured bound, and include only an engine-provided count or one observable from returned rows. Exercise an actual relation-limit result separately from context allocation and GND infrastructure failure. |
| Compatible gates | Legacy typed codes `context_limit` and `output_limit`, version and `failure_scope` retain their meanings. Pin how the existing verifier routes each to bounded evidence before changing diagnostics. |
| Merged report | Combine distinct runtime and static results by revision, ordered source directories and digest, console, ordered argv, and target identity. For a valid pair distinguish an entered/unresolved result and an unseen/possible result. An incomplete static lane remains exit 2 with valid runtime rows. Reject an incompatible revision, argv, or target. |

## Interface

Retain the legacy static exit and failure fields and add structured `limit` data to the `--explain-limits` opt-in diagnostics and revision-bound scenario failures. A newly added `--join-console --observed FILE --analyzed FILE` mode consumes the two JSON reports without running either lane again. It returns source and runtime verdicts per target with their provenance and exposes the static limit if one exists. The join cannot derive any affirmative source witness from an observed entry. Use exit 2 for an incomplete lane or mismatched identity, exit 1 when the runtime lane reports a completed application outcome mismatch, and exit 0 when both input reports completed and the outcome matched. Infrastructure failure retains its own reason and code. Keep runtime-only operation independent of GND.

## Standing design rules

- **A script change comes with a test.** Exercise typed limits, engine refusal, joins and compatibility at the public paths and the bounded verifier route.
- **The plugins are rebuilt, and released under a new version.** Build both plugin variants and check the component index.
- **A wording change says what prompted it.** Document the real limit and evidence boundaries exposed by selected and unrestricted runs.
- **Shared skills stay general.** The behavior depends only on engine results and report identities.
- **Both agents read the same file.** Run the joined example and selected diagnostics through packaged and supported synced installations.
- **Captures on the site are real output.** Generate the combined report rows and typed refusal from the fixture.
- **The page that describes it is updated too.** Update the shipped reach reference and adoption guide.

Use a corpus-first approval with named predecessor and runtime/analysis controls. Limit tests use the production ceiling and pinned engine. The final gates are the exact selected compatibility suite, generated build and index checks, staged and committed-range checks, reachability gate, and independent diff review. The milestone close owns the full suite and close review.

## Delegated ruling

The corpus-first gate adopts the named limit fields and full-scenario join contract. Supplies for the join must identify a complete or bounded forward scenario without a single-target filter. The scenario digest binds the input document alongside the resolved invocation fields. A compatible incomplete static report retains the measured runtime rows and still exits 2.

The implementability sweep verified that the extractor tracks admitted binding keys, the engine returns the limited relation’s identifier, and the regular-file views share the source digest. GND's configured output bound is shared across requested relations. The limit row does not expose the limited relation’s size, so the diagnostic reports only row counts of completed relations plus any count actually returned. Both production budgets remain unchanged. The selected route demonstrates that pruning is sufficient for the fixture, so target-directed analysis remains a separate investigation.

Use existing components under reuse decision `c7992c6dfe364e5b958e8ad2ca873048`, receipts `daeb841fa9a74d1ab4b87a8390af2167` and `941235ab850a4650810efb7e119929de`. Review authorization is inherited from the milestone intake. The predecessor selector exited 1 with three missing-interface assertions and two successful legacy verifier routing controls. The real GND control independently returned an output-limit on reachable_gap.

## Implementation findings

The context and relation ceilings remained 1,000 and 10,000. Legacies that mutate the inference budget now target the named constant and retain the same expected refusals. The joined fixture produces an observed but unresolved render call and an unseen but possible scan call. The checked-in report identities include the canonical scenario digest and unfiltered forward scope.

The first independent review reproduced absent and non-boolean outcome verdicts and a typed failure with lost scope fields. Three controls failed before repair and the valid match and mismatch controls passed. The join now requires an affirmative or negative boolean from a complete runtime report. It retains the static failure version and scope. The guide runs a displayed JSON projection to produce the compact joined rows.

The repair review reproduced three more failures in two findings. A missing engine executable now has the query-scoped infrastructure code. An unbound lane emits its original diagnostics and any usable separate evidence. The join still refuses the pairing. These repairs preserve the agreed exit band and the lane evidence boundary.
