# Phase 1 — Function-level reuse evidence

The approved phase 1 spec and its owner gate are in notes/. The released milestone plugin drove this phase. Auto mode delegates subsequent local gates. The code adds task-specific capability declarations, checks candidate definitions at the pinned Git revision and records acceptance receipts. It preserves prior approvals at gap re-entry and allows an independently registered base for each changed gap plan.

## Gates and review

- The downstream CLI test first failed because dedup-init was absent. The new tests cover cases A–N, including the generated plugin, completed-phase export, concurrent conflicting registrations and out-of-order planning.
- The 12-case structural suite exited 0. The focused Unicode, encoding and missing-search tests were rerun after round 2. The broader affected run had 268 successes, three skips and one sandbox rejection of a local Git hard link. The affected upgrade test exited 0 on its authorized rerun. The plugin suite exited 0 with 26 tests.
- The generated-plugins check, strict component index check and staged checks exited 0 on the phase change.
- Claude Code reviewed the isolated phase diff twice, including a refactoring review. Round 1 requested changes. Round 2 approved. Both original reviews, immutable briefs and findings ledgers are in notes/reviews/. The SHA-256 values in round 2 bind the pre-hardening tree. Round 2's additional hardening changes were tested locally.
- Refactoring removed duplicate plan validation from advance and extracted index settings discovery. Immutable publication intentionally refuses replacement.

## Refuted premises and open questions

A tracked-file lookup alone cannot tell whether a missing contract was deleted in a previous commit. The public checker now consults Git history. A checkout without the old source commit can check a completed phase using its retained evidence. Non-Python candidate text currently requires UTF-8. The phase 2 audit must cover non-Python changed files. Full milestone-close CI remains outstanding.
