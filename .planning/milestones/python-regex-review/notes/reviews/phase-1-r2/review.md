
## Summary of r1 Findings (F1–F6) and Author Claims

Verification of the six `phase-1-r1` findings against current bytes at `cf9f0285b3e03bb8b9f1c11078d5b13d9b504ce8`:

- **r1-F1 (try/except/finally):** Repaired for `try`/`except` and `try`/`finally` exception edges via `self.interrupted` and the two-pass `finalbody` check in `skills/commit-checks/scripts/regex_review.py:332-337, 509-534`. However, two closely related control-flow bugs remain in `visit_Try`/`visit_TryStar` and its interaction with `loop()` (reported below as **F1** and **F2**).
- **r1-F2 (loop `else:` and back-edges):** Repaired for `for`/`async for`/`while` `else:` optionality, `break`/`continue`, and multi-iteration back-edges in `skills/commit-checks/scripts/regex_review.py:468-507`, except when `break`/`continue` exits through a `try ... finally` block (reported below as **F1**).
- **r1-F3 (`import re.<submodule>`):** Repaired in `skills/commit-checks/scripts/regex_review.py:339-342` (`module = item.name if item.asname else item.name.partition(".")[0]`) and tested by `test_regex_review_dotted_import`.
- **r1-F4 (`inventory_events` on unrelated historical merge):** Repaired via `merge_bases()` using `optional=True` in `skills/commit-checks/scripts/regex_review.py:678-698` and tested by `test_regex_review_unrelated_merge`.
- **r1-F5 (missing-companion fallback on unrelated legacy `--range`):** Repaired via `optional=True` in `skills/commit-checks/scripts/check.py:56-62, 738` and tested by `test_regex_review_unrelated_fallback`. The claim that independent reachability still requires a common ancestor matches `test_regex_review_unrelated_fallback` (regex prints `regex review unselected` / `regex review exited 0`, then downstream reachability exits `2`).
- **r1-F6 (symlinked `$RUNNER_TEMP` breaking workflow pin check):** Repaired by canonicalizing `RUNNER_TEMP=$(cd -- "$RUNNER_TEMP" && pwd -P) || exit 2` before worktree creation in `examples/components-check.yml` and `skills/commit-checks/references/components-check.yml` (and both plugin exports), with updated pins matching current `check.py` (`636aca5e...`) and `regex_review.py` (`3ab5a5c7...`), and tested by `test_regex_review_trusted_workflow` (`linked_temp`, `linked_reader`, `linked_scripts`).

---

## Findings

### F1. `break` and `continue` inside `try ... finally` omit `finally` imports and silently miss legal `re` calls
- **Location:** `skills/commit-checks/scripts/regex_review.py:477-533` (`Reader.visit_Break`, `Reader.visit_Continue`, `Reader.loop`, `Reader.visit_Try`)
- **What is wrong:** `visit_Break` (line 478) and `visit_Continue` (line 481) snapshot `self.bindings.copy()` immediately when visited inside `node.body`, `node.orelse`, or `node.handlers` of a `try` statement. When `visit_Try` later visits `node.finalbody` (lines 522–533), it updates only `self.bindings` and never applies `finalbody` to the `self.breaks` or `self.continues` snapshots recorded inside that `try`. In Python, `break` and `continue` leaving a `try` block execute `finally:` before transferring control (skipping any remaining loop-body statements after `try ... finally`). If `finally:` imports `re` (or a `re` operation/flag) and a statement after `try ... finally` in the loop body shadows it (e.g. `re = None`), the loop-body exit state is `{None}`, the recorded `break`/`continue` state is still `{None}` from before `finally:`, `header == entry` stops the second pass, and the `finally` import is completely lost.
- **Observable consequence:** New, unapproved `re` calls that execute at runtime after a `break` or on a subsequent iteration after a `continue` through `try ... finally` are omitted from `resolve_calls()`, causing `check.py --staged` and `check.py --range` to exit `0` instead of `1`.
- **Counterexamples (by static trace; tools unavailable):**
  - `break` through `try ... finally`:
    ```python
    def parse(s):
        for _ in s:
            try:
                break
            finally:
                import re
            re = None
        return re.compile(r"\bexample\b")
    ```
    *Runtime (`parse([1])`):* `break` executes `finally: import re`, exits the loop skipping `re = None`, and returns `re.compile(r"\bexample\b")`.
    *Actual:* `visit_Break` records `{"re": {None}}`; `finally` sets `self.bindings["re"] = {"re"}`; `re = None` resets `self.bindings["re"] = {None}`; `header == entry` ends `loop()` with `re` bound to `{None}`; `resolve_calls()` returns `[]` (exit `0`).
    *Expected:* `src/parser.py:8:12 parse compile occurrence 1 of 1 uncertain` (exit `1`).
  - `continue` through `try ... finally`:
    ```python
    def parse(s):
        ready = False
        for _ in s:
            if ready:
                return re.compile(r"\bexample\b")
            try:
                ready = True
                continue
            finally:
                import re
            re = None
    ```
    *Runtime (`parse([1, 2])`):* iteration 1 hits `continue`, runs `finally: import re`, skips `re = None`; iteration 2 enters `if ready:` and returns `re.compile(r"\bexample\b")`.
    *Actual:* `visit_Continue` records `{"re": {None}, ...}`; `re = None` resets `self.bindings["re"] = {None}`; `header == entry` skips iteration 2 of `loop()`; `resolve_calls()` returns `[]` (exit `0`).
    *Expected:* `src/parser.py:5:20 parse compile occurrence 1 of 1 uncertain` (exit `1`).

### F2. `try ... except*` (`ast.TryStar`) resets bindings between handlers and silently misses legal Python 3.11 `re` calls
- **Location:** `skills/commit-checks/scripts/regex_review.py:509-535` (`Reader.visit_Try`, `visit_TryStar = visit_Try`)
- **What is wrong:** Line 535 aliases `visit_TryStar = visit_Try`. `visit_Try` captures `handler_entry = interrupted.copy()` once before the `for handler in node.handlers:` loop (line 513) and resets `self.restore(handler_entry)` before every handler (line 517), assuming handlers are mutually exclusive. In Python 3.11 (PEP 654), multiple `except*` handlers in one `try ... except*` statement can execute sequentially for different subgroups of an `ExceptionGroup`, so a binding established in an earlier `except*` handler remains visible in later `except*` handlers. Resetting to `handler_entry` discards any `import re` (or `from re import ...`) executed in an earlier `except*` clause.
- **Observable consequence:** A new, unapproved `re` call in a second (or later) `except*` handler using an import from an earlier `except*` handler is omitted from `resolve_calls()`, causing `check.py --staged` and `check.py --range` to exit `0` instead of `1`.
- **Counterexample (legal Python 3.11; by static trace, tools unavailable):**
  ```python
  def parse(s):
      res = None
      try:
          raise ExceptionGroup("eg", [ValueError(), TypeError()])
      except* ValueError:
          import re
      except* TypeError:
          res = re.compile(r"\bexample\b")
      return res
  ```
  *Runtime (`parse(None)`):* `except* ValueError` runs `import re`, then `except* TypeError` runs `res = re.compile(r"\bexample\b")`, and `parse(None)` returns the compiled pattern cleanly.
  *Actual:* `Locals` predeclares `re = {None}`. Handler 1 binds `re` to `{"re"}`, then line 517 executes `self.restore(handler_entry)` resetting `re` to `{None}` before visiting Handler 2. `resolve_calls()` returns `[]` (exit `0`).
  *Expected:* `src/parser.py:8:15 parse compile occurrence 1 of 1 uncertain` (exit `1`). (For `TryStar`, each handler should run as an optional sequential branch joining into the state passed to subsequent `except*` handlers.)

### Style / non-breaking observations
- **Style:** `skills/commit-checks/scripts/regex_review.py` uses `str(prefix)` (lines 63, 81, 612, 619, 702, 725) and `skills/commit-checks/scripts/check.py` uses `str(prefix / ...)` (line 740), whereas `regex_review.py:121` uses `(prefix / POLICY).as_posix()`. Equivalent on POSIX; would diverge on Windows.
- **Style:** `skills/commit-checks/scripts/check.py:800` gates `MERGE_HEAD` handling on `heads.exists()`, which returns `False` for a dangling symlink.
- **Style (test/parity helpers):** `devtools/plugin_parity.py:1178-1179` parses rendered output strings (`legacy.splitlines()[1]`, `unavailable.split(": ", 2)[-1].split(" from ")[0]`), and `tests/test_commit_checks.py` (`test_regex_review_trusted_workflow`) extracts the workflow script by fixed YAML string splits rather than a YAML parser. Neither affects production runtime.

---

## What I Checked and Found True

- **r1-F3, r1-F4, r1-F5, r1-F6 repairs:**
  - `regex_review.py:339-342` binds `re` to `"re"` for `import re` and `import re.<submod>` without `as`, and binds to `None` for `import re.<submod> as re` or other modules.
  - `regex_review.py:678-698` uses `merge_bases()` with `optional=True` so historical merges inside unrelated histories yield `bases = []` and `previous = None` without raising.
  - `check.py:56-62, 738` passes `optional=True` to `git merge-base --all` inside `regex_selected()`, allowing unselected legacy projects without `regex_review.py` to exit `0` for regex review on unrelated `--range` endpoints while still failing with exit `2` if policy is present at either endpoint.
  - `examples/components-check.yml` and `skills/commit-checks/references/components-check.yml` resolve `RUNNER_TEMP` with `cd -- "$RUNNER_TEMP" && pwd -P` before constructing `$RUNNER_TEMP/regex-target/...` and checking `path.resolve() != path.absolute()` and SHA-256 digests, so OS temp symlinks pass while symlinks inside the checked-out runner directory or script are rejected.
- **r1-F1 and r1-F2 partial repairs:**
  - `Reader.bind()` + `self.interrupted` accurately propagate intermediate bindings inside `try` bodies, nested branches, `orelse`, and `handlers` to `except` handlers and `finalbody`, while preserving `resumed` bindings after `finally` and deduplicating rows via `del self.rows[first_row:]`.
  - `Reader.loop()` properly handles `for`/`async for`/`while` `else:` skipping on `break`, multi-iteration back-edges (`header = joined(entry, self.bindings, *self.continues)`), `while` test conditions on later iterations, and row deduplication without double-counting.
- **Trusted binding, policy validation, counting, inventory history, and exit composition:**
  - `install.py` (`--bind-regex-target`), `regex_review.py` (`bind_target`, `resolve_target`, `read_policy`, `validate_decision`, `calls`, `increases`, `findings`, `scan`, `historical_entry`, `compare`), and `check.py` (`regex_status`, `snapshot`, `--range`) enforce the schema, literal POSIX paths, UTF-8/BOM/coding-cookie 1-based Unicode character columns, byte-identical `M`/`T` policy comparison, ceiling arithmetic `max(0, n - max(b, c))`, ancestry-based `historical_entry`, synthetic merge-commit isolation (`staged_compare`), and `max(status, ...)` exit composition.
- **Delivery, exports, and pin consistency:**
  - Manifest digests match identically across `skills/commit-checks/`, `plugins/dvtm/`, `plugins/dvtp/`, and `examples/components-check.yml`.
  - Release pins in `components-check.yml` (`check.py` `636aca5e...`, `regex_review.py` `3ab5a5c7...`), `devtools/plugin_parity.py` (`CASE_SHA256` `59297eb1...`), `devtools/ci_local.sh`, `devtools/release_plugins.py`, `tests/fixtures/plugin-parity/cells.json`, `devtools/plugin_inventory.json`, `devtools/PLUGIN_VERSION` (`0.2.46`), and `.devtools/components/` are mutually consistent (197 paths, 57 executable pairs, 196 shared inventory entries, 44 observations).
- **Standing-check matchers audited (static analysis):**
  - `regex_review.py:145-146, 170-172` (path split/prefix): tested `""`, `"/a"`, `"a/"`, `"a//b"`, `"a/./b"`, `"../a"`, `"a\\b"`, `"a\0"`, `"."`, `"src2/a.py"` against `roots=["src"]` and `["."]` — holds.
  - `regex_review.py:174-176` (`symbol.split(".")`, `isidentifier()`): tested `"<module>"`, `"<module>.a"`, `"A.<lambda>.<comp>"`, Unicode `"π"`, `"a..b"`, `"a b"` — holds.
  - `regex_review.py:191` (hex check): tested `""`, `"00ff"`, `"0A"`, `"abc"`, `"zz"` — holds.
  - `regex_review.py:341-342` (`item.name.partition(".")[0]`): tested `import re`, `import re as r`, `import re._constants`, `import re._constants as re`, `import regex as re` — holds.
  - `regex_review.py:560` (line splitting `.replace("\r\n", "\n").replace("\r", "\n").split("\n")` + `tokenize.detect_encoding`): tested UTF-8 BOM, `# coding: latin-1`, non-ASCII prefixes (`é`), CRLF/CR/LF, `\u2028` — holds.
  - `regex_review.py:589-593` (`ls-tree -z`, `split(b"\0")`, `split(b"\t", 1)`): tested spaces, tabs, newlines, Unicode, pathspec metacharacters (`:foo`, `a[1]`) — holds (`--literal-pathspecs` + `-z`).
  - `regex_review.py:678-680` (`merge_bases` with `optional=True`) and `check.py:738`: tested 0, 1, and multiple 40/64-char hex bases — holds.
  - `check.py:804` (`len(ref) != len(head)` + `re.fullmatch(r"[a-f0-9]+", ref)`): tested SHA-1, SHA-256, uppercase, empty, tree OID — holds.
  - `components-check.yml` (`cd -- "$RUNNER_TEMP" && pwd -P` + `path.resolve() != path.absolute()`): tested symlinked `$RUNNER_TEMP`, symlinked script, symlinked parent `scripts/` dir — holds.
- Prior review artifacts in the packet (`phase-1-r1/*`, `failed-attempts/*`) were treated strictly as inert historical evidence.

---

## What I Could Not Check

- **Runtime execution:** Tools were prohibited for this review, so no tests, parity probes, Git workflows, or counterexamples were executed; all findings and verifications are based on static inspection of the supplied packet.
- **Unincluded files and unchanged context outside patch hunks:**
  - The approved split corpus (`phase-1-corpus/README.md`, `policy.json`, `expected.md`) and plan (`python-regex-review-plan.md`) were not in the packet, so corpus story-by-story completeness against `expected.md` could not be cross-checked directly.
  - Unchanged regions of `skills/commit-checks/scripts/check.py` (outer `git()` implementation, `check_view()` override normalization, per-commit replay loop), `skills/commit-checks/scripts/install.py` (full CLI parser, `unit_location()`, outer error handling), `skills/commit-checks/scripts/reach_adopt.py`, `skills/commit-checks/scripts/reach_upgrade.py`, `devtools/sync.py`, `devtools/build_plugins.py`, and lines 1–36 / 47–63 of `components-check.yml` were not supplied.
  - Historical Git objects referenced by `references/upgrade-prior.json` and `tests/test_reach_upgrade.py` (`31a88c74...`) could not be independently hashed against Git history.

VERDICT: CHANGES_REQUESTED
