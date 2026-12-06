# Phase 2 — collect and verify evidence

## Obligations and design

| Criterion | Implementation and evidence |
|---|---|
| E1, plan R1/R2 | Independently enumerate comparison subjects with commits.check. Resolve root identity from AST/file on the cumulative base before whole-snapshot analysis. Bind each row to selected source blobs, root, model, worker, base policy and trigger. Preserve actual endpoint revisions separately. |
| E2, R3 and D4 | Use components.reach reverse against a read-only source snapshot. Replay finite GND certificates for the exact requested reachable or retained target, preserving source locations. Return typed errors. Unsupported subjects and known snapshot limitations require controlled behavioral replay and an explicit disposition. Unknown causes refuse. |
| E3, R3 and §9 | Independently execute the named root with JSON inputs and expected public result under a trusted runner. Observe root entry, changed lines, old spans and the migrated/retired outcome. Record a controlled non-hit as pertaining only to that input. Re-execute on every gate. Check literal/metadata growth explicitly. |
| E4, R3/root changes | Follow exact renames; require explicit migration or retirement and base/head observations otherwise. Report newly introduced head limitations. Retain unaffected roots and subject-specific growth checks. Inspect calls introduced by growth; bind each dependency investigation to the changed caller site. |
| E5, §3 | Positive GND rules join independently enumerated obligations, static investigations, verified observations and dispositions. Require complete extensions and independent replay of each satisfaction, with bounded target batches. Failed proof/replay or incomplete inputs refuse. Candidate labels have no role. |
| Review carryovers | Phase 1 reports classifier ambiguity explicitly. Preserve refusal where subjects cannot be enumerated. Resolve base roots independently of index ambiguities. Match receipts by analyzed blobs; regenerate obligations and rerun behavior at each gate. |

Reuse search 8c20156202374d5b8c0096f137ff2bbf found components.reach, components.index and commits.check. Extend the existing worker for replay and failure typing. Keep the verifier and the small runtime probe with the commit-checks distribution. Use trusted project policy and isolated Git views. The phase 3 callers will supply immutable revisions. The classifier remains authoritative for subject extraction.

The version 1 evidence document carries distinct obligation keys, source-bound dispositions and per-side scenarios. Scenarios specify JSON arguments and expected return values, or script argv and an expected exit/output; no shell snippets. Git revisions, source roots and trace targets are supplied by the verifier. The project explicitly enables runtime execution through base policy. Static evidence and satisfaction proofs are deterministically reconstructed. Trusted test jobs run controlled project programs under their normal project test isolation.

## Verification and standing rules

Direct tests cover reachable, missed and bounded targets, changed source, wrong root, changed growth branch, missing replay, positive/negative controls, migration and retirement. Exercise both program and policy proof replay with the pinned GND. Reproduce existing worker tests and published evaluations, check plugin generation and strict index. Cross-project and normal workflow enforcement are phase 3 gates. Full CI belongs to close.

A script change comes with a test. The plugins are rebuilt under the next patch version. The wording documents the released worker's loss of proof certificates. The shared skills use project-owned roots and test inputs. Both agents receive the same files. Site examples use actual commands; the adoption page describes the new behavior. Estimate 350–650 substantive implementation lines plus tests, excluding model JSON. Explain variance at record time.

## Ruling

Delegated approval (auto=true), 2026-12-05, under the owner's milestone invocation and finish-through-merge goal. The approved milestone R3 table governs behavioral acceptance. A single independent Claude reviewer examines the phase diff. Review budget two rounds unless a reproduced blocker remains. A valid kernel proof over a regenerated population, plus controlled behavior, discharges an evidence obligation; an owner makes any eventual deletion decision.
