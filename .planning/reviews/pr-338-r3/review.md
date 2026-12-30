F1: File-wide subtraction of `header_lines` refuses an outer `removed_arm` whose body is on its own line when that body is a one-line compound statement (`skills/commit-checks/scripts/reach_evidence.py:275-288`, `:505-509`, and identical copies in `plugins/dvtm/skills/commit-checks/scripts/reach_evidence.py` and `plugins/dvtp/skills/commit-checks/scripts/reach_evidence.py`).
- **Consequence:** A provably reachable outer `removed_arm` whose header is on line `L - 1` and whose body is on line `L` (e.g., `if x:\n    if x > 1: return 3`) is falsely reported as `outcome="unexercised"` and refused (`ok=False`), even though the replay entered the outer arm and ran line `L`. (`test_body_on_its_own_line_and_one_line_function_count` at `tests/test_reach_evidence.py:134-146` only passed because the outer `if x:` had a second body line `return helper()` on line 5 to keep `points` non-empty.)
- **How to reproduce (by code trace; execution unavailable in this text-only review):**
  - Base `app.py`:
    ```python
    def root(x):
        if x:
            if x > 1: return 3
        return 0
    ```
  - Head `app.py`: `def root(x):\n    return 0\n` (threshold `30`, root `app.py:root`).
  - Evidence: disposition on every row, base and head scenario `{"args": [1], "expect": 0}`, no `unexercised` reason.
  - Trace: `root(1)` enters the outer `if x:` arm and evaluates line 3, producing base hits `[2, 3, 4]`. `header_lines(old.tree("app.py"))` returns `{3}` because of the inner `if x > 1: return 3`. At `:507`, `points -= {3}` leaves `{2, 4}` for every obligation in the file, including the outer `if x:` arm (`removed_arm`, `span=(3, 3)`), whose header is on line 2 and does not share line 3 with its body. `base_span_observed` becomes `False`, so the outer arm is refused as `unexercised` (the same refusal happens on `{"args": [2], "expect": 3}` when `return 3` also runs). Expected: line 3 is stripped only for the inner `if x > 1:` arm whose header occupies line 3; the outer `if x:` arm counts as `exercised`.

F2: `header_lines` strips lines of unconditional `try:`, bare `except:`, and irrefutable unguarded `case` statements whose bodies provably ran (`skills/commit-checks/scripts/reach_evidence.py:275-288`, `:505-509`, and identical copies in `plugins/dvtm/...` and `plugins/dvtp/...`).
- **Consequence:** Unlike `if`, `for`, `while`, `with`, typed `except T:`, and refutable/guarded `case`, neither `try:` (`ast.Try` / `ast.TryStar`), bare `except:` (`ast.ExceptHandler` with `node.type is None`), nor an irrefutable unguarded `case _:` / `case y:` (`ast.MatchAs(pattern=None)` with `guard is None`) can hit its header line without executing `body[0]`. Subtracting those lines refuses removed code that actually ran, and (via F1) also refuses an outer `if x:` arm whose only executed line inside a multi-line span is `try: return 1`.
- **How to reproduce (by code trace; execution unavailable in this text-only review):**
  - Input A (one-line `try` inside `if x:`):
    - Base `app.py`:
      ```python
      def root(x):
          if x:
              try: return 1
              except KeyError:
                  return 2
          return 0
      ```
    - Head `app.py`: `def root(x):\n    return 1 if x else 0\n`; scenario `{"args": [1], "expect": 1}` with a disposition.
    - Trace: `ast.Try` has `lineno=3`, `body[0].lineno=3`, and no non-`(stmt, excepthandler)` child nodes, so `ends=[3]` and `header_lines` returns `{3}`. Base hits are `[2, 3]`; `points` becomes `{2}`. Both the `try` body and the outer `if x:` arm (`span=(3, 5)`) have `base_span_observed=False`, returning `outcome="unexercised"` and `ok=False` even though `return 1` ran.
  - Input B (bare `except:`):
    - Base `app.py`:
      ```python
      def root(x):
          try:
              return 1 // x
          except: return 0
      ```
    - Head `app.py`: `def root(x):\n    return 0 if x == 0 else 1 // x\n`; scenario `{"args": [0], "expect": 0}` with a disposition.
    - Trace: `ast.ExceptHandler(type=None)` has `lineno=4` and `body[0].lineno=4`, so `ends=[4]` and `header_lines` returns `{4}`. Base hits are `[2, 3, 4]`; `points` becomes `{2, 3}`, so the removed bare `except` arm (`span=(4, 4)`) returns `outcome="unexercised"` and `ok=False` even though `return 0` ran.
  - Expected: `try: return 1`, bare `except: return 0`, and irrefutable unguarded `case _:` count as `exercised` when hit by the base replay (consistent with `else:` and `finally:`, which `header_lines` already leaves unstripped).

## What I verified (from reading `.planning/reviews/pr-338-r3/diff.patch`)

- **Ledger F1 (one-line conditional/loop/typed-except/pattern arms):** For the false-accept class (`if x: return 1`, multiline `if (x and\n x): return 1`, `for i in range(x): n += i`, `while x: ...`, `with cm(): ...`, `case 5: return 1`, `except KeyError: return 7`), `header_lines` (`reach_evidence.py:275-288`) computes `max(ends)` from `node.lineno` and descendant `end_lineno` values of non-`(stmt, excepthandler)` children and adds `body[0].lineno` when equal. This closes the original r2 F1 bypass (and introduces F1/F2 above on valid exercised code).
- **Ledger F2 / Claim 2 (GND-first model vs Python verifier agreement):**
  - `reach_evidence.orm.json:130-143` adds the `unsupplied(id, root)` fact type, and `:360-478` replaces the two `removal + (fallback|bounded)` rules with four rules requiring `(unsupplied | observed)` in addition to `required`, `removal`, and `fallback` or `bounded`.
  - `reach_evidence.py:388`, `:482-484`, and `:510` emit `unsupplied` only when `removal and route != "witness" and not {"base", "head"} & set(record)` (before `continue`), and emit `observed` only after both `base` and `head` replays succeed.
  - Checked cases: (1) unproved/unanalyzable removal with no row or no `base`/`head` keys -> `unsupplied` emitted -> model certifies, Python accepts; (2) supplied scenario with failing `head` or partial `base`-only scenario -> neither `unsupplied` nor `observed` emitted -> model reports `missing` with no certificate, Python records the error (`ok=False`); (3) supplied scenario where both sides succeed -> `observed` emitted -> model certifies, Python accepts.
- **Ledger F3 / Claim 3 (missing disposition message):** `reach_evidence.py:535-538` checks `fact in facts["disposition"]` for unexplained missing removals, reporting `"supply a disposition"` when absent and `"the base replay never ran the removed code; exercise it or give an unexercised reason"` when a disposition is present.
- **Claim 4 (growth and root transitions unchanged):** `unsupplied` is gated on `removal` (`reach_evidence.py:482`), all four new/updated ORM rules require `removal`, `header_lines` subtraction is gated on `side == "base"` and `row["kind"] in ("removed_arm", "removed_lines")` (`:504-507`), and the missing-disposition error loop is gated on `fact in facts["removal"]` (`:538`).
- **Generated copies and docs:** `skills/`, `plugins/dvtm/`, and `plugins/dvtp/` hold identical git blobs for both `reach_evidence.py` (`7777870d`) and `reach_evidence.orm.json` (`a8efd211`). Function line numbers in `.devtools/components/modules/skills.md` match the `+16` / `+20` shifts in `reach_evidence.py`. `.planning/milestones/reach-gate-reduction/notes/phase-1-spec.md` matches the 3 new facts / 5 new rules count.
- **Standing check (matchers and inputs tried by static trace):** No regexes, string splits/slices over structured text, or re-parsing of rendered output were added.
  - `header_lines(tree)` (`reach_evidence.py:275-288`): tried with `if x: return 1`, multiline `if (\n x\n): return 1`, `elif`, `for`, `while`, `with`, `try: return 1`, bare `except: return 0`, typed `except KeyError: return 7`, `else: return 2`, `finally: return 3`, `case 5: return 1`, `case _: return 0`, and nested `if x:\n    if x > 1: return 3`. Broke on the nested outer-arm input (F1) and the unconditional `try:` / bare `except:` / unguarded `case _:` inputs (F2).
  - `row["kind"] in ("removed_arm", "removed_lines")` (`:506`): tried with `deleted_definition`, `deleted_module`, `removed_arm`, `removed_lines`.
  - `not {"base", "head"} & set(record)` (`:482`): tried with `{}`, `{"disposition": "x"}`, `{"unexercised": "x"}`, `{"base": {...}}`, `{"base": {...}, "head": {...}}`.
  - `fact in facts["disposition"]` (`:537`): tried with all combinations of `(disposition present/absent, exercised/acknowledged/unexercised)`. (Note: when both disposition and replay coverage/reason are absent on a proved removal, only `"supply a disposition"` is emitted on the first run; once supplied, the next run reports the unexercised error.)

## What I could not check, and why

- **Execution of tests and reproduction scripts:** This review environment has no shell or Python runtime; every trace above is from reading the diff.
- **Full repository files beyond the diff hunks:** The supplied packet was truncated (`<truncated 6914147 bytes>`) mid-way through `.devtools/components/COMPONENTS.md`, so the full text of `reach_evidence.py` (including `removal_outcome` and lines `511-532`), `reach_evidence.orm.json`, `reach_changes.py`, `reach_probe.py`, and `tests/test_reach_evidence.py` could not be inspected.
- **Nested `def` / lazily imported `def` under `deleted_definition`:** Because `reach_changes.py` and `reach_probe.py` were truncated from the packet, I could not verify whether a nested one-line `def inner(): return 1` inside a traced function (or a one-line `def` in a module imported inside the trace window) is classified as a `deleted_definition` or `removed_lines` and proved statically reachable — if it is, `MAKE_FUNCTION` hits its line during `root()` without executing its body, and both `header_lines` (which skips `ast.FunctionDef` / `ast.AsyncFunctionDef`) and `:506` (which skips `deleted_definition`) would count that line as exercised.
- **SHA-256 digests and parity/CI checks:** Could not recompute the updated SHA-256 in `tests/fixtures/plugin-parity/documents.json`, `.devtools/components/verification.json`, or `.devtools/reach-evidence.json`, nor run pytest or `build_plugins.py --check`.

VERDICT: CHANGES_REQUESTED
