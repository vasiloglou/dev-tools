# Phase 1 verification in progress

On 2026-12-16 the controller qualified and completed three implementation turns for issue #178. Private completion checks returned 8, 14 and 12 observations respectively with no trace issues. The earlier desktop prompts did not establish entry. The controller used the authorized private CLI 0.177.4 and gpt-6.2-astra with its read-only shell. The supervisor applied the measured edits and regenerated exports, digest pins and indexes.

## Independent review

The tested revision is feb17202fdfc47fbe55655337b8065f868af6a97. The base is 2b4089132ce69151f7920324f85850d52d02e521. Kimi exited 1 before returning an answer on the 27-file phase packet. No finding or verdict can be inferred. The supplementary Kimi k3.1-pro review used the spec subject with both the spec and the complete Git patch. It exited 0 with APPROVE and no findings. Its status exited 0 before archival. The review covered the attached hunks and spec. The reviewer did not execute tests.

Both directories retain their original public files. The briefs identify the original locations under notes/reviews. To replay the supplementary status, restore these two directories there in a disposable copy at the tested revision. The SHA-256 of phase-1-r1/diff.patch is ccf3527b6fb960fefc08f361e3a715b15ac1e76e6755126a3e364c5a8b43625f. The SHA-256 of spec-diff-r1/review.md is de5ef94b545ddc1f4f7a0f34105dda9c4259d8d7fd78358b1f9a2e403e7dbbeb.

## Native gate pending

The installed dvtm 0.2.45 phase_verification.py review and review_round functions select Claude for Codex and require the matching command, model, effort, answer and a phase brief. The owner selected Kimi after Claude reached its limit. The supplementary review supplies no native attestation. Keep the native round path free for a supported review. One review call remains under the current Kimi grant. A change of reviewer or additional calls requires owner authority. No phase record, close, push, publication or issue update.

## Refactoring review

None needed. Both live status and retained plan replay call check_ledger and plan_rows. The existing declarations reader can track one sequence per answer and preserve the explicit-label path without a second provider-specific parser. The release parity probe reuses the existing complete and partial ledgers.

## Verification on beast-3

The first selected test command exited 1 with seven failures on the unchanged parser. Thirteen cases exited 0 after implementation. After the ambiguity and native coverage additions, the final runs used Python 3.11 with pytest-xdist on beast-3. The first green result occurred within 30 minutes of measured entry.

- REQ-178 exited 0. 19 passed in 48.39s.
- REQ-179 exited 0. 97 passed in 107.63s (0:01:47).
- REQ-180 exited 0. plugin parity: 8 solo, 12 dual, 197 paths, 56 executable pairs, 0 skipped, sha256=2e74f02382b4ce807dc69409ae5fd1a831f682bd65e0bfc8d55045acbd468a9d
- BUILD and the export comparison against origin/main exited 0. The strict component index and commit range through feb17202 exited 0. Release status exited 1 indicating 0.2.52 awaits publication.
- The local hook initially refused stale component descriptions. After updating review.rounds, plugins.parity, plugins.release and subsystem.release it exited 0. Both phase reach checks reported zero missing obligations. The coder attribution check exited 0.
- FOCUSED exited 0. 608 passed, 1 skipped in 866.73s (0:14:26). This selection covers tests/test_review_tool.py, tests/test_plugin_parity.py and tests/test_release_plugins.py. Full CI remains reserved for milestone close.
