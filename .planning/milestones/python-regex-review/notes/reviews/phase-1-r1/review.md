
## Findings

### F1. `try`/`except` and `try`/`finally` control-flow joins silently miss legal `re` calls
- **Location:** `skills/commit-checks/scripts/regex_review.py:461-463` (`Reader.visit_Try`)
- **What is wrong:** `visit_Try` runs `self.alternatives([*node.body, *node.orelse], *([handler] for handler in node.handlers))` and then `self.block(node.finalbody)`.
  1. Each `except` handler resets `self.bindings` to `start` (the state *before* `try:`), discarding bindings established inside `try:` before an exception is raised.
  2. When `node.handlers` is empty (`try ... finally`), `alternatives` runs only the single branch `[*node.body, *node.orelse]` without joining the pre-`try` state, so a rebinding late in `try:` unconditionally hides calls in `finally:` even when an earlier statement in `try:` raises.
- **Observable consequence:** New, unapproved `re` calls inside `except` or `finally` blocks are completely omitted from `resolve_calls()`, causing `check.py --staged` and `--range` to exit `0` instead of `1`.
- **Counterexamples (by static trace; code execution unavailable):**
  - `except` case:
    ```python
    def parse(s):
        try:
            import re
            risky(s)
        except RuntimeError:
            return re.compile(r"\bexample\b")
    ```
    *Actual:* `Locals` pre-binds `re` to `{None}`; `visit_Try` resets `bindings` to `start` (`{"re": {None}}`) before visiting `except`, so `resolve_calls()` returns `[]` (exit `0`).
    *Expected:* `re` is bound to `"re"` when `risky(s)` raises; the call must be reported (exit `1`).
  - `finally` case:
    ```python
    def parse(s):
        import re
        try:
            risky(s)
            re = None
        finally:
            if re is not None:
                re.compile(r"\bexample\b")
    ```
    *Actual:* With `node.handlers == []`, `alternatives` leaves `bindings["re"] = {None}` after `try:`, so `finalbody` misses `re.compile(r"\bexample\b")` and `resolve_calls()` returns `[]` (exit `0`).
    *Expected:* If `risky(s)` raises before `re = None`, `finally:` executes `re.compile(...)`; the call must be reported as uncertain (exit `1`).

### F2. Loop `else:` clauses and loop back-edges silently miss legal `re` calls
- **Location:** `skills/commit-checks/scripts/regex_review.py:449-459` (`Reader.visit_For`, `Reader.visit_While`)
- **What is wrong:**
  1. Both `visit_For` (line 452) and `visit_While` (line 459) execute `self.block(node.orelse)` unconditionally rather than joining it as an optional branch, ignoring that `break` inside the loop skips `else:`. Any rebinding of `re` in `else:` permanently shadows `re` after the loop.
  2. Loop bodies are walked only once from pre-loop bindings without joining the post-body state back into the loop (no back-edge), so an `import re` executed in iteration 1 is invisible to a call earlier in the loop body (or in a `while` condition) on iteration 2.
- **Observable consequence:** New, unapproved `re` calls after a `for`/`while ... else:` with `break` or on subsequent loop iterations are silently skipped, returning exit `0` instead of `1`.
- **Counterexamples (by static trace; code execution unavailable):**
  - Loop `else:` with `break`:
    ```python
    def parse(s):
        import re
        for _ in [1]:
            break
        else:
            re = None
        return re.compile(r"\bexample\b")
    ```
    (Same for `while True: break; else: re = None`.)
    *Actual:* `self.block(node.orelse)` unconditionally sets `bindings["re"] = {None}`, so `resolve_calls()` returns `[]` (exit `0`).
    *Expected:* `break` skips `else:`, so `re.compile(...)` runs and must be reported as uncertain (exit `1`).
  - Loop back-edge:
    ```python
    def parse(s):
        ready = False
        for _ in range(2):
            if ready:
                return re.compile(r"\bexample\b")
            import re
            ready = True
    ```
    *Actual:* On the single pass through the loop body, `re` is `{None}` at the `if ready:` branch, so `resolve_calls()` returns `[]` (exit `0`).
    *Expected:* On iteration 2, `re` is bound to the `re` module and `re.compile(...)` runs; it must be reported as uncertain (exit `1`).

### F3. `import re.<submodule>` clobbers the `re` module binding in Python 3.11
- **Location:** `skills/commit-checks/scripts/regex_review.py:326-328` (`Reader.visit_Import`)
- **What is wrong:** Line 328 executes `self.bind(item.asname or item.name.split(".")[0], "re" if item.name == "re" else None)`. In Python 3.11, `re` is a package with submodules (`re._constants`, `re._parser`, `re._compiler`, `re._casefix`). Importing a submodule without `as` (e.g., `import re._constants`) binds the local name `re` to the `re` package itself, not to a non-`re` object. Checking only `item.name == "re"` binds `"re"` to `{None}` and erases any prior `import re`.
- **Observable consequence:** Adding `import re._constants` after (or instead of) `import re` silently hides all subsequent `re.<op>(...)` calls in scope, returning exit `0` instead of `1`.
- **Counterexample (by static trace; code execution unavailable):**
  ```python
  import re
  import re._constants
  def parse(s):
      return re.compile(r"\bexample\b")
  ```
  *Actual:* `visit_Import` binds `"re"` to `{None}` on `import re._constants`, so `resolve_calls()` returns `[]` (exit `0`).
  *Expected:* When `not item.asname` and `item.name.startswith("re.")`, `"re"` must be bound to `"re"`, reporting `src/parser.py:4:12 parse compile occurrence 1 of 1` (exit `1`).

### F4. `inventory_events` crashes with exit 2 on a historical merge inside an unrelated branch
- **Location:** `skills/commit-checks/scripts/regex_review.py:615` (`inventory_events`)
- **What is wrong:** For any reachable merge commit (`len(parents) > 1`), line 615 runs `git(repo, "merge-base", "--all", target, commit).decode().split()` without `optional=True`. When `commit` belongs to an unrelated root history that itself contains a merge commit before being merged into the candidate branch, `git merge-base --all` exits `1` (no common ancestor). `git()` raises `ValueError`, aborting the check with exit `2`, even though `tip` and `target` share a unique merge base `M` and line 617 (`historical_entry(...) if bases else None`) already handles an empty `bases` list.
- **Observable consequence:** A legal repository history that merges an unrelated history containing at least one merge commit fails with `regex review exited 2` instead of recording inventory history normally.
- **Counterexample (by static trace; code execution unavailable):**
  Protected `main` is at `M0` with valid `.devtools/regex-review.json` and inventory. Create two orphan root commits `R1`, `R2` and merge them into `U = merge(R1, R2)`. On `feature` branched from `M0`, create `F = merge(M0, U)` keeping policy and inventory valid. Run `check.py --range main..F` (or `--staged` on `F`).
  *Actual:* `compare()` finds unique base `M0`, then `inventory_events()` reaches `U` (`len(parents) == 2`), calls `git merge-base --all main U` without `optional=True` -> exit `1` -> `ValueError` -> `regex review exited 2`.
  *Expected:* Passing `optional=True` yields `bases = []` and `previous = None`, comparing `U` cleanly without crashing (exit `0`, or `1` if uncovered calls were added).

### F5. Missing-companion fallback crashes with exit 2 on unrelated legacy `--range` histories
- **Location:** `skills/commit-checks/scripts/check.py:737` (`regex_selected`)
- **What is wrong:** When `regex_review.py` is absent, `regex_selected()` runs `git(repo, "merge-base", "--all", target, head)` in `--range` mode without catching Git exit code `1` (no common ancestor). Unlike `regex_review.py:compare()` (line 628, which passes `optional=True` and returns `0` when no policy exists), `check.py`'s `git()` raises `ValueError`, which `regex_status()` catches and turns into exit `2`.
- **Observable consequence:** An unselected legacy project without `regex_review.py` fails `check.py --range A..B` with exit `2` whenever `A` and `B` have unrelated histories, violating §6 ("Preserve unrelated legacy behavior otherwise" / "Unselected legacy projects need no companion").
- **Counterexample (by static trace; code execution unavailable):**
  An unselected repository with no `.devtools/regex-review.json` anywhere, no `regex_review.py` beside `check.py`, and two unrelated root commits `A` and `B`. Run `check.py --range A..B`.
  *Actual:* `git merge-base --all A B` exits `1` -> `ValueError` -> `regex review exited 2`.
  *Expected:* `regex review unselected` and exit `0`.

### F6. Downstream workflow release-pin check rejects valid files when `$RUNNER_TEMP` traverses a symlink
- **Location:** `examples/components-check.yml:87`, `skills/commit-checks/references/components-check.yml:87` (and exported copies under `plugins/dvtm/` and `plugins/dvtp/`)
- **What is wrong:** The inline pin verifier checks `path.resolve() != path.absolute()` on `Path(sys.argv[1]).with_name(name)` where `runner` is `$RUNNER_TEMP/regex-target/.devtools/commit-checks/scripts/check.py`. This compares the *entire* path from filesystem root rather than only the components inside the worktree. On macOS (where `/tmp` -> `/private/tmp` and `/var` -> `/private/var`) or any Linux runner whose `$RUNNER_TEMP` or workspace path contains an OS-level symlink, `path.resolve()` differs from `path.absolute()` even when no file or directory in the repository is a symlink.
- **Observable consequence:** The trusted range workflow falsely aborts with exit `2` (`restore trusted regex review release file check.py`) on clean repositories whenever `$RUNNER_TEMP` is not already canonicalized. (Tests missed this because pytest's `tmp_path_factory` pre-resolves paths.)
- **Counterexample (by static trace; code execution unavailable):**
  Run the workflow job on macOS with `RUNNER_TEMP=/tmp/ci-runner` (or Linux with a symlinked temp directory) on a valid protected repository whose `check.py` and `regex_review.py` match the pinned SHA-256 digests.
  *Actual:* `path.absolute()` is `/tmp/ci-runner/regex-target/.../check.py`, `path.resolve()` is `/private/tmp/ci-runner/regex-target/.../check.py`; `path.resolve() != path.absolute()` is `True` -> exits `2`.
  *Expected:* Resolve the worktree root (or check `is_symlink()` along repo-relative path segments only) so clean files under a symlinked `$RUNNER_TEMP` pass verification and run `check.py`.

### Style / non-breaking observations
- **Style:** `skills/commit-checks/scripts/regex_review.py` uses `str(prefix)` in lines 63, 81, 542, 549, 627, 650 (and `check.py` in lines 727, 738) but `(prefix / POLICY).as_posix()` in line 121. Identical on POSIX; would diverge on Windows.
- **Style:** `skills/commit-checks/scripts/check.py:798` gates `MERGE_HEAD` handling on `heads.exists()`, which returns `False` for a broken symlink (unlike `present()` / `lstat()`).
- **Style (test/probe helpers):** `devtools/plugin_parity.py:1178-1179` parses rendered output lines (`legacy.splitlines()[1]`, `unavailable.split(": ", 2)[-1].split(" from ")[0]`) and `tests/test_commit_checks.py` (`test_regex_review_trusted_workflow`) splits `components-check.yml` by fixed YAML string prefixes rather than parsing YAML. Neither affects production runtime.

---

## What I Checked and Found True

- **Trusted binding and selection (`regex_review.py:62-130`, `install.py:985-1012`):**
  - `bind_target` stores `selection.json` under canonical `--git-common-dir` and `binding.json` under canonical `--git-dir`, keyed by SHA-256 of UTF-8 project prefix, written atomically via temp file + `replace()`, and refuses ref changes without explicit removal of the prior enrollment.
  - `target_record` rejects non-`refs/heads/` / non-`refs/remotes/` refs, invalid ref formats, symbolic refs, the current branch, and non-commit targets.
  - `read_record` rejects symlinks, non-files, duplicate JSON keys, and boolean `version` (`type(value.get("version")) is not int`), making `selected != current` type-safe (all other fields in `current` are `str`).
  - `resolve_target` requires both records to match `current` whenever either is present (even against an unselected target), exits `2` if policy exists in `HEAD` or `tree` without binding, and returns `None` locally unselected only when neither sign exists.
  - `install.py --bind-regex-target` loads `UNIT / "scripts/regex_review.py"` (the installer's own companion, not candidate code) and rejects `--passive`, `--target`, and mutually exclusive mode flags.
- **Policy schema and byte-equality drift (`regex_review.py:133-202, 527-538, 626-649`):**
  - `read_policy` and `validate_decision` enforce exact key sets, unique keys, exact types (rejecting booleans as ints), nonblank strings, valid POSIX paths (`.`, `..`, empty, backslash, NUL rejected; `.` allowed only in `roots`), in-scope `.py` decision paths, valid qualified symbols, supported operations, lowercase even-length hex bytes, empty patterns, nonnegative int flags, positive int `max_count`, and duplicate-identity rejection.
  - `compare` checks absence, regular-file status (`100644`/`100755`), and raw policy bytes (via Git blob OID equality) at `M` and `T`, ignores candidate policy edits/deletions for authorization, and rejects shallow protected repos and non-unique merge bases under any policy indication.
- **Approval counts and excess reporting (`regex_review.py:195-202, 487-513, 662-675`):**
  - `increases()` and `findings()` sort by `(path, line, column)`, compute exact `max(0, n - max(b, c))` excess occurrences from the end, cite matched `review` on covered increases (`b < ordinal <= c`), and keep `uncertain` and `unresolved` identities distinct from approvable decisions.
  - `calls()` converts AST UTF-8 byte `col_offset` to 1-based Unicode character columns while preserving coding cookies and BOM handling (`tokenize.detect_encoding`) and splitting only on Python line endings (`\r\n`, `\r`, `\n`).
- **Inventory history algorithm (`regex_review.py:570-624`):**
  - `historical_entry()` uses unanimous base values directly and otherwise performs a topological-order ancestry walk propagating `superseded` to all ancestors of surviving changes without relying on timestamps or parent order, returning `Ellipsis` on incomparable disagreement.
- **Staging, merge parents, and exit composition (`check.py:723-892`):**
  - Staged checks freeze the selected index (including `GIT_INDEX_FILE`), validate each `MERGE_HEAD` parent against `len(head)`, lowercase hex, and `cat-file -t == b"commit\n"`, construct a synthetic tip commit in a private temporary object store with alternates (`staged_compare`), run `regex_status` before governed/absent-project/project checks, and preserve `max(status, ...)` across gates.
- **Delivery, pins, and parity consistency:**
  - Manifest SHA-256 digests match across `skills/commit-checks/`, `plugins/dvtm/`, `plugins/dvtp/`, and `examples/components-check.yml`.
  - Release pins in `components-check.yml` (`check.py` `3c2fd6c2...`, `regex_review.py` `7912b365...`), `devtools/plugin_parity.py` (`CASE_SHA256`), `devtools/ci_local.sh`, `devtools/release_plugins.py`, `tests/fixtures/plugin-parity/cells.json`, `devtools/plugin_inventory.json`, and `PLUGIN_VERSION` (`0.2.46`) are mutually consistent (197 paths, 57 executable pairs, 196 shared inventory entries).
  - `docs/adopt.html`, `docs/rules.html`, and `skills/commit-checks/SKILL.md` document the contract and client commands consistently.
- **Standing-check matchers audited (static analysis):**
  - `regex_review.py:145-146, 170-172` (`name.split("/")`, `startswith(root + "/")`): tried `""`, `"/a"`, `"a/"`, `"a//b"`, `"a/./b"`, `"../a"`, `"a\\b"`, `"a\0"`, `"."`, `"src2/a.py"` against `roots=["src"]` and `["."]` — holds.
  - `regex_review.py:174-176` (`symbol.split(".")`, `isidentifier()`): tried `"<module>"`, `"<module>.a"`, `"A.<lambda>.<comp>"`, Unicode `"π"`, `"a..b"`, `"a b"` — holds.
  - `regex_review.py:191` (hex check): tried `""`, `"00ff"`, `"0A"`, `"abc"`, `"zz"` — holds.
  - `regex_review.py:328` (`item.name.split(".")[0]` / `item.name == "re"`): tried `import re._constants` — **broke (F3)**.
  - `regex_review.py:519-523` (`ls-tree -z`, `split(b"\0")`, `split(b"\t", 1)`): tried spaces, tabs, newlines, non-ASCII UTF-8, glob/magic path chars (`:foo`, `a[1]`) — holds (`--literal-pathspecs` + `-z`).
  - `regex_review.py:582-584` (`rev-list --parents`, `split()`): tried 40-char and 64-char hex commit OIDs — holds.
  - `regex_review.py:615` (`merge-base --all` without `optional=True`): tried merge commit inside unrelated history — **broke (F4)**.
  - `check.py:737` (`merge-base --all` without catching exit 1): tried unrelated legacy `--range` without companion — **broke (F5)**.
  - `check.py:802` (`len(ref) != len(head)` + `re.fullmatch(r"[a-f0-9]+", ref)`): tried SHA-1, SHA-256, uppercase, tree OID, empty — holds.
  - `components-check.yml:87` (`path.resolve() != path.absolute()`): tried symlinked `$RUNNER_TEMP=/tmp/ci-runner` on macOS — **broke (F6)**.
- Prior review records included in the diff (Files 1 and 26–35) were treated strictly as inert historical data.

---

## What I Could Not Check

- **Runtime execution:** No tools were permitted in this review, so none of the tests, parity probes, Git workflows, or counterexamples could be executed; all findings and verifications are based on static inspection of the supplied packet.
- **Unincluded repository files and unchanged context outside patch hunks:**
  - The approved split corpus files (`phase-1-corpus/README.md`, `policy.json`, `expected.md`) and approved plan (`python-regex-review-plan.md`) were not included in the packet, so exact corpus story coverage and wording against `expected.md` could not be cross-checked directly.
  - Unchanged parts of `skills/commit-checks/scripts/check.py` (including `git()`, `check_view()` exit normalization/override logic, and the per-commit replay loop in `main()`), `skills/commit-checks/scripts/install.py` (full CLI flag parser, `unit_location()`, outer exception handling), `skills/commit-checks/scripts/reach_adopt.py`, `skills/commit-checks/scripts/reach_upgrade.py`, `devtools/sync.py`, `devtools/build_plugins.py`, and lines 1–36 / 47–59 of `components-check.yml` were not in the packet and could not be inspected directly.
  - Historical Git blobs referenced in `references/upgrade-prior.json` and `tests/test_reach_upgrade.py` (`31a88c74...`) could not be independently hashed against Git history.

VERDICT: CHANGES_REQUESTED
