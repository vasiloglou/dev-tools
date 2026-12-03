# Phase 2 independent duplication audit

## Scope and obligations

Plan P2.1–P2.3 require a machine-readable review of the actual plan or integrated wave, independent of its implementation conversation. A source definition can duplicate behavior under a different name. Similar identifiers are insufficient evidence of duplication.

## Interface and acceptance

Prepare an audit against full, reachable Git commits for the base and candidate. Freeze the diff, configured product source roots, component index and inventory in a plan-scoped evidence directory. Compare Python definitions by qualified name and include a module row for each newly added module. Require a file row for each changed non-Python product file. Preserve cited definition lines and counterpart paths. The brief gives the independent reviewer the changed product bytes, index and relevant source only. Keep implementation conversations out of it.

Reuse the shipped independent review helper to launch a fresh process and retain its response and run metadata. Deliver that helper to synced projects as well. The checker, exposed as check --dedup NN-MM, reconstructs the inventory and binds the candidate, base, index, reviewer output and digests. A missing row, stale review or unresolved finding exits 1. A true empty inventory exits 0 without launching a reviewer. A duplicate or parallel path needs a one-line, finding-specific reason in the corresponding SUMMARY, or a changed candidate and an independent rereview. Preserve prior rounds.

Exercise additions in existing modules, module creation, an empty change, stale inputs, differently named implementations, unrelated functions with the same name, a TypeScript parallel path, missing coverage, repair and retained rationale. The phase 3 admission gate consumes this same checker. No external service is required by automated tests.

## Standing design rules

A script change comes with a test in the downstream CLI fixture. Rebuild the plugins under an updated version. The issue's parallel submit routes motivate the wording change. Shared skills remain independent of project vocabulary. Both agents use the same shipped reference and helper. Any site capture must use real command output. Update the phase and component pages to explain the limits of search and the separate independent audit.

## Owner gate

Prepared under the owner's milestone delegation. Phase 2 depends on the phase 1 record. No implementation begins until that dependency is satisfied.

### Reviewer output and repair fixture

Each review row is keyed to a changed path, qualified name and physical line. Return the five verdicts named in the plan. A positive counterpart supplies a path and line that exist in the reviewed tree. Without a counterpart, supply a concrete search. For a changed non-Python file, also return the identified definitions or an explicit no-additions reason. A retained duplicate names its outstanding finding in that plan's SUMMARY and gives the reason on the same line. An unrelated SUMMARY row cannot resolve it.

The downstream fixture starts with a submission function, adds a differently named loop, and checks that the reviewer can report the existing function as its counterpart. A TypeScript route exercises non-Python coverage, and a pure removal exercises the mechanical zero-additions result. Independent review output is deterministic in CI. The live rehearsal remains part of phase 3.

Owner ruling under auto mode on 2026-12-03: approved for implementation after the phase 1 record. The acceptance interface, coverage and review evidence above are the delegated spec gate.
