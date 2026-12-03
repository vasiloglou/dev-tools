# Review pr-75-r4: PR #75 at `05c647d`

The checkout is at `05c647d39d53d61eaf9a84efbed3bc6d0a767d75`. All six SHA-256 values in the brief matched, so I read the bytes it names. I made no edits to the repository; my only write was a short note in the session plan file. I reviewed `git diff 7f0477c HEAD`.

F1 and F2 are resolved. F3 is resolved for the inputs it named, but one gap is left (F1 below): a legal Python file of a common generated shape still blocks inventory. It fails closed, so I class it as hardening, not a blocker.

## 1. Findings

**F1 (hardening, part of the F3 class): a deep but parseable Python file still prevents inventory.**
- **Where:** `skills/phase/process-phase/scripts/phase_tool.py:2362-2369` (`audit_definitions`, its recursive `walk`) and the new fallback at `:2455-2462`.
- **What is wrong:** the fallback catches only `SyntaxError` and `ValueError`. `ast.parse` accepts a long left-nested expression, such as a generated chain of 1,200 string concatenations, but the Python-level recursion in `walk` then raises `RecursionError`. Neither `except` clause catches it, and neither does `cmd_dedup_audit`'s `except (OSError, ValueError, KeyError, TypeError, SyntaxError)` at `:2525`.
- **What you would see:** `dedup-audit` for that scope has no inventory or file-level review. It falls through to `main`'s catch-all at `:4181`, which returns an internal-error result instead of a `<file>` review obligation. `check --dedup` and `wave_producers` (`:2874`) fail the same way. It fails closed, so nothing gets through unreviewed.
- **How to reproduce:** I ran the function directly, not end to end:
  ```
  src = ("def f():\n    return " + " + ".join(["'a'"]*1200) + "\n").encode()
  ast.parse(src)              # parses
  audit_definitions(src)      # RecursionError: maximum recursion depth exceeded
  ```
  With 500 terms it returns `{'f': [1]}`; with 1,200 and 3,000 it raises `RecursionError`. Python is 3.14.4.
- **Expected:** a `<file>` unit, as the repair already gives a template that raises `SyntaxError`.
- **Possible fixes:** catch `RecursionError` (and `MemoryError`) beside `SyntaxError` and `ValueError`, or walk the tree with `ast.walk` or an explicit stack. Either is a small change.

**Style, no failing input found:** the new branch in `git()` at `:286` tests the literal flags `"-z"` and `"-rz"`.
- Every current `-z` call in the file uses one of those two spellings, so nothing breaks today.
- A future `--null`, or a combined flag like `-lz`, would silently go back to text mode. Text mode translates `\r` to `\n`, which is the F2 bug.
- A `null=True` parameter, or switching to the existing `git_bytes`, would state the intent.

## 2. What I checked and found true

**F1 (external product fixture).**
- `audit_product` (`:2387`) is now the one predicate behind both the packet (`:2428`) and the supervisor boundary (`:2781`).
- A declared fixture under `oracles/` counts as product, so `wave_supervisor_paths` skips it with `continue`. `wave_unchanged` then refuses the move on the phase branch.
- Route 1 is the direct re-lock on the phase branch. `wave-start --restart` exits 1.
- Route 2 runs through the integration branch. `wave-accept` exits 1 until a review is recorded, then 0. After that, the re-lock and `wave-start 01 2` succeed.
- The parametrised test covers both routes.
- Fixtures under `tests/` still count as supervisor-owned. If a fixture sits under a configured source root, the root check wins, so it counts as product in both places.
- The new acceptance-directory exclusion only changes anything when `acceptance_dir` is configured outside `tests/`. When it does, the audit and the boundary now agree.
- `catalog` was `SETTINGS["components_catalog"]` before and after the change, so its exclusion is unchanged. Operator precedence in `A or B or (C and D)` is correct.

**F2 (Git paths).**
- `-z` output is now read as bytes and decoded with `os.fsdecode`, so `\r` survives.
- `dedup_path` now accepts `a\b`, `a\nb` and `a\rb`. It still rejects `a/../b`, `a\0b`, `/abs` and `a//b`.
- Every caller of `dedup_path` (`:1120`, `:1212`, `:1241`, `:2442`, `:2538`, `:2867`) reads Git objects through `ls-tree :(literal)…` or `cat-file`. None opens `pl.root/path` on disk, so a backslash cannot traverse directories on POSIX.
- `dedup_entry` uses only the fields before the tab, so Git's quoting of names in non-`-z` `ls-tree` output does not matter.

**F3 (parser fallback).**
- A template that raises `SyntaxError` gets `<module>` and `<file>` units.
- Non-UTF-8 bytes and a NUL byte both raise `SyntaxError`, which is caught.
- A Latin-1 coding cookie parses.
- If only the old file fails to parse, the code over-reports, which is the safe direction.

**Shadowing (the style row):** the renamed offsets `previous_start` and `new_start` no longer shadow `left` and `right`.

**Plugin copy:** `plugins/dvt-phase/.../phase_tool.py` is byte-identical to the skill source.

**C1 (independent reviewer):**
- `check --dedup` (`:2590`) requires `run.json`'s reviewer to be `claude` when the driver is `codex`, and the reverse. `dedup-audit` (`:2521`) builds the matching reviewer command.
- So C1 holds as a check on the recorded metadata.
- It does not prove where the review came from:
  - `--driver` is self-declared.
  - `run.json` can be written by hand; the test helper `record_clean_fixture_review` does exactly that.
- This was true before this delta and lies beyond F1 to F3, so it is not a blocker for this round.

## 3. What I could not check

- I did not reproduce F1 end to end in a temporary repository, or non-UTF-8 filenames through the whole `dedup-audit` path, because I kept to read-only, in-memory probes. The F1 repro above runs the function directly.
- I did not run the test suite or `build_plugins.py --check`, since the driver is already running them.
- The new test covers neither "before parses, after doesn't" nor "before doesn't, after parses". I checked that logic by reading only.

## Matchers tried

| Matcher | Inputs | Result |
|---|---|---|
| `git()` flag test | every `-z` call site in the file | all match |
| `dedup_path` | the 8 strings listed under F2 | as described |
| `audit_definitions` with the fallback | 500, 1,200 and 3,000-term chains; `\xff`; NUL; Latin-1 cookie | the 1,200 and 3,000-term chains break it (F1) |
| `audit_product` | `oracles/`, `tests/`, a source root, `acceptance_dir`, the catalog directory, `.github` | consistent between the audit and the boundary (read only) |

VERDICT: APPROVE
