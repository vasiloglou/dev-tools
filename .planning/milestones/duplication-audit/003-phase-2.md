# Phase 2 — Independent duplication audit

The owner delegated this spec gate. The phase implementation adds dedup-audit and check --dedup, a restricted reviewer subject and delivery of the shared helper to a synced phase project. It covers Python definitions, including nested and private definitions, and sends changed non-Python product files to the reviewer. A review names the packet identity. Each unresolved duplicate or parallel path needs a keyed disposition in the relevant plan SUMMARY or a new review after repair.

## Gates and review

The initial downstream command test failed because the audit command was absent. The targeted review-helper and downstream selection exited 0 (43 tests). The plugin and downstream impact selection exited 0 (29 tests). Focused tests cover no-model changes, differently named duplicates, retained findings, non-Python additions outside the package root, same names in separate classes, repair rounds, stale code and index, modified review output, and evidence-only commits. The generated-plugin and strict component index gates exited 0. The staged checks exited 0.

Both rounds used Claude Code in an isolated checkout. Round 1 requested changes, including a dedicated audit brief and durable acceptance after an evidence-only commit. Round 2 returned APPROVE. The original briefs, responses and ledgers are under notes/reviews/. The final hardening changes following approval were checked locally. Where changed same-name Python definitions cannot be matched uniquely, the reviewer inspects all remaining candidate locations.

## Refuted premises and open questions

A generic spec-review brief is unsuitable for machine-readable duplication results. Evidence-only commits can move a branch tip without changing any reviewed input. Scope-specific review instructions and binding the actual product inputs address both. Multiple refs or audit directories are not a security boundary against a malicious repository owner. Phase 3 must check the exact admitted base and candidate before advancing the phase branch. The one live downstream rehearsal belongs to phase 3.
