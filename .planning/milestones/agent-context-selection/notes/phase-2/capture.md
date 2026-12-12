# Phase 2 capture · 2026-12-11

The measured Codex implementation used existing access, App Server 0.174.0 and gpt-6.2-sol. The live check before edits and the controller's completed-turn check both exited 0. Capture reported 58 observations, no trace issues and no unknown rows. It counted 126,825 fresh input, 6,527,744 cache read, zero cache write and 38,061 output including 18,085 reasoning output. The journal, session, prompts and identifiers stay private.

This measures implementation only. It supplies no recovery timing or adoption evidence. The supplied pytest interpreter path was absent. The implementation used cached Python 3.11 with pytest 9.2.0 and pinned GND 0.7.1.

## Review repairs

A separately armed Codex App Server turn on gpt-6.2-sol covered the three reproduced findings in phase-2-r1. The live and completed checks each exited 0. The completed check observed 38 rows, no trace issues and no unknown token rows. Totals were 75,846 fresh input, 2,561,792 cache read, zero cache write and 11,211 output including 4,329 reasoning output. The targeted red selection exited 1 with 21 failures and 12 successes. The repaired selection with related controls exited 0 with 40 successes. The coordinator replayed the spec's focused command independently.
