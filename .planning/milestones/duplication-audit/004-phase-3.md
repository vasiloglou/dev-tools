# Phase 3 — Admit and integrate audited waves

The owner delegated the phase spec gate. The supervisor admits each adopted wave against committed approvals, provisions a separate integration branch, checks each plan and any combined wave audit, then conditionally fast-forwards the phase branch. A single Git reference transaction verifies the candidate branch and the expected old phase commit. The implementation gate revalidates the complete accepted sequence. Mixed upgrades retain the original scope of legacy plans.

## Gates and review

- The initial solo fixture failed because wave-start was absent. Focused tests exercise solo and parallel work, both moved refs, early dispatch, a missing producer, mixed gap re-entry, restart, CAS recovery, and delivery in both modes. The branch ownership rule examples exited 0. The affected phase branch selection exited 0 with 21 tests. The generated plugins and strict index checks exited 0.
- One fresh downstream Claude Code review identified duplicate behavior in two differently named queue functions. The unresolved audit and wave acceptance both exited 1. The phase branch stayed at dc4c7e35a9842f3a702d2f72091626a4a5bfe7ca. The fixture recorded a keyed SUMMARY rationale, both gates exited 0, and the phase moved to e553d7ceaa55e31a46558f54e400826739474633. The final synced checker replayed that review and exited 0. The preserved evidence is in notes/rehearsal/.
- Round 1 requested changes. Round 2 approved and found two additional hardening cases. Both were repaired locally with regression coverage. The approved review hashes pin the earlier tree. After that review, the command also gained an explicit unaccepted-wave restart and recovery of a detached checkout after CAS. Focused tests cover those final changes. No subsequent external phase round was run for them.
- The refactoring review found several small helpers within the large phase script. The final change reuses the existing frontmatter splitter and generated-index path definitions. A broader module split remains optional future maintenance.

## Refuted premises and open questions

An unchanged legacy wave can legitimately update shared generated files after an adopted gap plan. Branch registrations can also be committed between waves. Both are checked separately from unreviewed product changes. A repository owner identifies the historical approval revision during an upgrade. The tool cannot prove past human approval solely from a Git commit. The close must distinguish local results from hosted CI.
