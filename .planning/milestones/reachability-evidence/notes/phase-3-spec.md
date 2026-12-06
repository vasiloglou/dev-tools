# Phase 3 — enforce reachability evidence

| Criterion | Implementation and verification |
|---|---|
| P1 cumulative parity | Resolve the unique current target/head merge base, read policy from that revision, and use the same phase 2 verifier in phase close and standalone PR checks. Run enabled decisions with base-revision code. Recompute trigger anchors and replay behavior on every run. Verify missing, stale and valid evidence and an evidence-only commit in an independent repository. |
| P2 phase history | At phase start record target, SHA, upstream base and phase-start SHA. At close include local deletions against the reconciled start tree and retain the comparison. Refuse missing/conflicting anchors. Phase-local evidence can fail independently of cumulative PR obligations. |
| P3 workflow delivery | Wire the phase state transition before completion, supply executable begin/phase commands to the milestone phase skill, and enforce the cumulative comparison on the normal PR range without removing per-commit checks. Keep source-only and generated copies synchronized. |
| P4 adoption and trust | Absence of policy on both sides preserves existing callers. New policy on head runs as an advisory adoption trial; enforcement starts with a merged policy. Refuse malformed enabled policy, missing engine, unavailable endpoints, missing receipts and head-only policy relaxations. Pin verifier components to base bytes in normal enabled gates. |
| P5 verification | Use focused subprocess fixtures plus the installed plugin, phase and PR gates. Replay the published five witnesses, measure trigger counts and elapsed times, and run the project suite at close. |

Receipt f5d1a45c9bc04e3b8b69167c245f2c25 found commits.check and phase.state. Reuse their normal entry points and phase 1 comparison, phase 2 verification and evidence formats. Add one coordinator to the delivered commit-checks unit. First adoption uses .devtools/reachability.json and a configurable evidence path. The dev-tools example uses the build script root and the canonical devtools/ and skills/ source directories. Dead-code findings remain advisory.

A script change comes with a test; both plugin builds share the updated instructions and are rebuilt under the next patch. The public adoption and phase pages explain the evidence requirement that was missing in the pilot. All shared defaults are repository-neutral. The site documents runnable commands. Full historical CI is reserved for close.

Delegated approval (auto=true), 2026-12-05, under the owner's reachability-evidence invocation. Estimate 180–350 coordinator and integration lines plus tests. Claude via the repository review helper reviews the diff. Budget two rounds, with further repairs for verified blockers. Staged uncommitted phase source must be captured explicitly or refused so a clean HEAD cannot stand in for the proposed phase change.
