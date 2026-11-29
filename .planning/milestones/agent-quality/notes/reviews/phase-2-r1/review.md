I reviewed phase-2-r1 by reading only. Plan mode was on, so I ran nothing, and none of the findings below has been reproduced yet. All 23 SHA-256 values in the brief match the files on disk.

## 1. Findings

**F1 (completeness), `skills/coders/scripts/coders_tool.py:459` and `:462`.**
- **What is wrong:** the `findings` total adds up the distinct finding ids of each commit separately. It never counts distinct ids across the whole report. The spec asks for "distinct … finding-reference totals" and, in P2.2, to "count distinct finding ids separately".
- **What you would see:** if one finding is fixed in two commits, each with `Repairs: phase-2-r1/F1`, the report shows `findings: 2` instead of 1. Each row's `findings` value is inflated the same way.
- **To reproduce:** make two counted commits with that same trailer, then run `report --json`.
- **Caveat:** the spec can also be read as counting references rather than distinct ids. That reading needs your ruling.

**F2 (spec deviation), `coders_tool.py:455–457`.**
- **What is wrong:** the report checks `Repairs` values only for a commit that is a repair and changes at least one counted regular file. The spec says the report "rejects malformed finding references with exit 2". `check` (`:211–217`) treats a commit as counted when it touches any counted path, whatever the file mode.
- **What you would see:** `check` and `report` disagree on the same commit:
  - A commit that changes only a counted symlink or submodule and carries `Repairs: wrong`: `check --all` exits 1, but `report` exits 0.
  - A commit that changes only `.planning/` and carries `Repairs: wrong`: `report` also exits 0. Whether that is wrong depends on whether the spec's rejection clause covers every commit or only counted ones.
- **To reproduce:** commit a symlink with `Coded-By: codex/m` and `Repairs: wrong`, then run both commands.

**F3 (hardening), `coders_tool.py:412`.**
- **What is wrong:** the fix-subject pattern ends in `:\s`, which accepts any whitespace after the colon. The spec says "colon and space".
- **What you would see:** subjects such as `fix:\tparser`, or `fix:` followed by a non-breaking space, are counted as repairs.
- **Needs a ruling:** `Fix: x` is not counted, although Conventional Commits treats commit types as case-insensitive.

**Style (no breaking input found):** the date test `\d{4}-\d{2}-\d{2}` at `:329` means a branch or tag literally named like a date (for example `2026-11-29`) can't be used as a commit bound.

**Open question for you:** a commit with no coder trailer that rewrites lines from another such commit counts as a self rewrite, because both are named `unknown`. That follows the spec's rule of comparing full names, but it treats unrelated people as one coder.

## 2. What I checked and found true (by reading)

- **C1:**
  - Every removed line is charged exactly once. The removed ranges come from zero-context hunks, the blame of the parent covers every line, and the sorted walk at `:436–454` charges each overlap once.
  - A repair charges the original writer's `repaired_lines` and the actor's `lines_repaired_by`. Any other removal goes to self or other rewrites.
  - The repair share's denominator is the sum of the three, and a zero denominator gives null.
  - A repair that only adds lines charges no one.
- **C2:**
  - A pure rename adds no churn.
  - A rename across the exclusion boundary enters or leaves the counted lines as the spec says.
  - The old and new size tables are keyed by path name, and those names cannot collide under Git's rename detection.
  - A commit bound uses `base..head`, and a date bound keeps commits stamped at or after midnight UTC.
  - A clean merge is skipped. A merge with a resolution uses its first parent and the merge commit as actor, once per resolved path.
  - Joint and inferred identities are compared by their full sorted names.
- **C3:**
  - Switching `check` from Git's `Coded-By`-only trailer output to all trailers leaves `Coded-By` parsing unchanged.
  - The refactor of the standing-line counter (`who_rows`) is behaviour-preserving.
  - The new `stamp --repairs` option leaves existing invocations working.
- **Matchers tried, by reading:**
  - **Hunk header:** counts left out, and function text after the header.
  - **Blame header:** 40- and 64-character commit ids.
  - **Finding id:** `a--b/F1` and a trailing newline, both refused.
  - **Fix subject and date:** see F3 and Style.
- **Workflow sites:** the milestone review step and the phase implement step carry the same `stamp --repairs` sentence, and both plugin copies of the script are identical to the source.

## 3. What I could not check

- No reproductions, tests, `build_plugins.py --check` or report runs: plan mode allows reading only.
- Whether the capture in `docs/coders.html` is real output.

The plan file holds the next steps: reproduce F1 to F3 in scratch repositories under `/private/tmp`, then run the attribution tests and the build check.

VERDICT: CHANGES_REQUESTED

The verdict depends on F1 or F2 reproducing under your reading of the spec. If neither does, it becomes APPROVE.
