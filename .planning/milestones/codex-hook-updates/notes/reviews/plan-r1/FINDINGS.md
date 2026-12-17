# Findings ledger for plan-r1

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes | Seat | Action | Obligation | Target | Why now | Prior repair |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| F1 | Specify the two byte sources and revision | yes | hardening | deferred | — | Section 2 names the commit and installed bytes without identifying the metadata used to select the installation. | agy | defer | O2 | phase-1 spec, source resolution | Needed at implementation | none |
| F2 | Bound the snapshot dependency set | yes | hardening | deferred | — | usage_capture imports usage_accounting and both otherwise import the standard library. Section 2 omits those exact names. | agy | defer | O2 | phase-1 spec, runtime pair | Needed at implementation | none |
| F3 | Define private notice and exit behavior | yes | hardening | deferred | — | Section 2 leaves the pending channel and exit unspecified. | agy | defer | O2 | phase-1 spec, failure cases | Needed at implementation | none |
| F4 | Clarify inspection and launcher replacement | yes | hardening | deferred | — | Section 2 requires inspection but omits the distinction between owner confirmation and filesystem ownership. | agy | defer | O3 | phase-1 spec, scope and lifecycle | Needed at implementation | none |
| F5 | Separate packaging proof from runtime fixtures | yes | completeness | deferred | — | The brief claims the fixture proves all five goals. Section 9 already requires repository gates. | agy | defer | O5 | phase-1 spec, verification ledger | Needed at implementation | none |
