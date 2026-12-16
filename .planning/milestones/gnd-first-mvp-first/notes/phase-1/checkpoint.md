# Phase 1 checkpoint · 2026-12-15 · miss

The first implementation turn began at approximately 19:35 Eastern. The [measured controller](controller.md) recorded entry, edit, stop and completed with 21 observations. The supervisor applied the test patch after completion. On beast-3 the product remained at 31f51930. The test file SHA-256 was `1a6db3e5f38462d26616a853cbb6d42c8e80111d0d1b52c381ef328e1e46668c`.

The scanner used the two frozen sample files. The full and no-export variants of `python scan.py sample` exited 0 with `a.txt` and `b.csv` on separate lines. The no-reader variant exited 0 with `reader unavailable` and failed the locked comparison. Expect the installed prerequisite command to reject export with exit 1 and accept the reader alone with exit 0. Filtering must stay blocked on partial results and stale evidence. Complete current proof and independent approval allow it.

At 19:39:20, about five minutes into implementation, the first focused run started. During that run the two dvtm Codex T1 edge cases reproduced the usage error in both workflows in 4.51 seconds. The owner received the early miss report. The full selection finished at 19:42:07, exit 1, with [these 48 case IDs](red.ids).

```text
$ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k gnd_first_core
48 failed, 927 deselected in 166.95s (0:02:46)
```

- 40 planning cases reached the installed CLI. All exited 2 on the unknown prerequisite arguments. The first assertions expected 24 refusals and 16 successes.
- Eight addition cases demonstrated the existing partial-output refusal, followed by a successful complete proof. Changing just the proof file then let four milestone starts and four roadmap wave starts exit 0. Each should have exited 1. Later assertions in failing tests earn no credit.

Hold O2 project adoption, O3 structured records, O4 repair review and O5 library adoption. O6 remains paired throughout. The smallest recovery for O1 is one shared prerequisite decision over bound observations, the two planning adapters and their checks at entry. Repeat the same selection before any expansion. Neither this miss nor the earlier 55 existing tests establishes C1.
