
## Summary of Round 6 Repair and Author Claim Under §12

Checked the phase diff against `phase-1-spec.md` (including §12 and `phase-1-uncertainty.md`) at `d261c24166c0c364612860144fe68d2fc0c19b39` (`skills/commit-checks/scripts/regex_review.py` SHA-256 `6fdf3e21fdd36cfa55c5ade4221bd583275c51766eab0ac3e5aa9413897ab95d`, exported identically to `plugins/dvtm/` and `plugins/dvtp/`):

- **Round 6 repair (parenthesized valueless annotation inside a function):** **Preserved under the new design.** Because `_Scope` delegates local/free/global classification to `symtable.symtable()` and `_Syntax.visit_AnnAssign` skips `self.visit(node.target)` when `node.value is None` and `isinstance(node.target, ast.Name)`, `(re): int` inside a function leaves `re` resolved to the global/enclosing scope while a simple `re: int` still shadows it via CPython's symbol table. Covered by `test_regex_review_parenthesized_annotation` and `test_regex_review_expression_bindings`.
- **Claim ("Explicit uncertainty replaces jump simulation. Every possible supported operation at a new ambiguous call requires review."):** **Not met.** The jump/transfer simulation (`_FinallyInput`, `Reader.loop`, `self.interrupted`, etc.) has been replaced by the two-pass `_Index`/`_Reader` model, and basic ambiguous/multi-operation calls emit one uncertain row per possible operation. However, three defects in `_Reader`'s delayed-scope and cross-scope tracking (**F1–F3** below) still silently miss legal, unapproved `re` calls and exit `0` instead of `1`.

---

## Findings

### F1. `ast.GeneratorExp` never runs `_Reader.delayed()`, silently missing legal `re` calls when `import re` follows the generator expression
- **Location:** `skills/commit-checks/scripts/regex_review.py:256-257, 325-326, 544-556` (`_COMPS`, `_Scope.child`, `_Reader.nested`; identical exports in `plugins/dvtm/` and `plugins/dvtp/`).
- **What is wrong:** `_COMPS` includes `ast.GeneratorExp`, so `_Scope.child` (lines 325–326) always sets `child.targets` to a `set` (never `None`) for generator expressions. In `_Reader.nested` (lines 549–556):
  ```python
  if self.scope.targets is not None:
      self.invalidate(external)
  elif isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.Lambda, ast.GeneratorExp)):
      self.delayed(node)
      self.deferred.update(external)
  ```
  Because `self.scope.targets is not None` is always `True` for `ast.GeneratorExp`, `ast.GeneratorExp` in the `elif` branch is unreachable dead code. Neither `self.delayed(node)` nor `self.deferred.update(external)` ever executes for a generator expression, violating §12 ("Apply the same rule to writes inside expressions, delayed closures and cross-scope writes where order is unclear").
- **Observable consequence:** Legal, unapproved `re` calls inside a generator expression created before `import re` (or after `re = None` and before a subsequent `import re`) and consumed afterward are omitted from `calls()`, causing `check.py --staged` and `--range` to exit `0` instead of `1`.
- **Counterexample (by static trace; tools prohibited):**
  ```python
  def parse(xs):
      gen = (re.compile(r"\bexample\b") for _ in xs)
      import re
      return list(gen)
  ```
  (Also reproduces at module level: `gen = (re.compile(r"\bexample\b") for _ in [1]); import re; list(gen)`.)
  - *Runtime (`parse([1])`):* Creating `gen` evaluates only `xs`; `import re` binds `parse`'s closure cell `re`; `list(gen)` runs `re.compile(r"\bexample\b")` and returns `[re.compile('\\bexample\\b')]`.
  - *Actual:* `_Reader.nested` takes `if self.scope.targets is not None:`, calls `self.invalidate(set())`, skips `self.delayed(node)`, and visits `re.compile(...)` with `self.known.get((parse, "re"), UNKNOWN) == {None}`. `calls()` returns `[]` (exit `0`).
  - *Expected:* `src/parser.py:2:12 parse.<comp> compile occurrence 1 of 1 uncertain — re may be unbound or rebound. Use a dedicated import alias.` (exit `1`).

### F2. Cross-scope delayed writers (`self.deferred`) are discarded by `suite()`/`nested()` and missed before definition order, silently missing legal `re` calls
- **Location:** `skills/commit-checks/scripts/regex_review.py:544-560, 588-592, 657-662` (`_Reader.nested`, `_Reader.suite`, `_Reader.visit_Call`; identical exports in `plugins/dvtm/` and `plugins/dvtp/`).
- **What is wrong:**
  1. **Compound statements and comprehensions discard `visit_Call` invalidations:** Every compound statement (`visit_If`, `visit_While`, `visit_For`, `visit_With`, `visit_Try`, `visit_Match`, `visit_IfExp`, and `optional()` for `visit_BoolOp`, `visit_Compare`, `visit_Assert`) runs its sub-suites inside `self.suite(...)`, which copies `self.known` on entry and resets `self.known = saved` on exit (line 592; similarly `nested()` resets `self.known = outer` at line 559). Because `_Index.effects` records only lexical writes inside the AST subtree—not calls to other functions—any `self.deferred` invalidation performed by `visit_Call` inside a compound statement or comprehension is lost as soon as `suite()` or `nested()` exits.
  2. **`self.deferred` is populated lazily in AST visit order:** `self.deferred.update(external)` (line 556) runs only when `_Reader` visits the writer definition. When a function `run()` appears earlier in source order than a `global` or `nonlocal` writer `setup()`, `setup`'s import is not yet in `self.deferred` while `_Reader` walks `run()`. A straight-line `re = None` in `run()` overwrites `self.known[(owner, "re")] = {None}`, and the subsequent `setup()` call fails to re-invalidate it.
- **Observable consequence:** Legal, unapproved `re` calls after a `global`/`nonlocal` import helper called inside any compound statement (`if`, `for`, `try`, `with`, `and`, etc.) or called from a function defined before the helper are omitted from `calls()`, causing `check.py --staged` and `--range` to exit `0` instead of `1`.
- **Counterexamples (by static trace; tools prohibited):**
  - *Writer called inside a compound statement:*
    ```python
    def setup():
        global re
        import re

    re = None
    if flag:
        setup()
    re.compile(r"\bexample\b")
    ```
    *Runtime (`flag = True`):* `setup()` sets global `re` to the `re` module and `re.compile(r"\bexample\b")` executes cleanly.
    *Actual:* `setup` adds `(module, "re", "re")` to `self.deferred`; `re = None` sets `self.known[(module, "re")] = {None}`. In `visit_If`, `self.index.effects.get(node, ())` is empty; `self.suite(node.body)` invalidates `(module, "re")` in the copy during `visit_Call(setup())`, then line 592 restores `self.known = saved` (`{None}`). Line 8 resolves `re` to `{None}`, so `calls()` returns `[]` (exit `0`).
    *Expected:* `src/parser.py:8:1 <module> compile occurrence 1 of 1 uncertain — re may be unbound or rebound. Use a dedicated import alias.` (exit `1`).
  - *Writer defined after the calling function:*
    ```python
    def run():
        global re
        re = None
        setup()
        return re.compile(r"\bexample\b")

    def setup():
        global re
        import re
    ```
    *Runtime (`run()`):* Sets global `re = None`, calls `setup()` (importing `re` into module globals), and returns `re.compile(r"\bexample\b")`.
    *Actual:* `_Reader` visits `run` before `setup`, so `(module, "re", "re")` is not yet in `self.deferred`. `self.delayed(run)` invalidates `(module, "re")`, `re = None` overwrites `self.known[(module, "re")] = {None}`, and `visit_Call(setup())` sees no import in `self.deferred`. Line 5 resolves `re` to `{None}`, so `calls()` returns `[]` (exit `0`).
    *Expected:* `src/parser.py:5:12 run compile occurrence 1 of 1 uncertain — re may be unbound or rebound. Use a dedicated import alias.` (exit `1`).

### F3. `_Reader.delayed()` skips earlier-line writes in enclosing scopes, silently missing legal `re` calls in closures created inside loops
- **Location:** `skills/commit-checks/scripts/regex_review.py:533-542` (`_Reader.delayed`; identical exports in `plugins/dvtm/` and `plugins/dvtp/`).
- **What is wrong:** Line 538 skips any write in an enclosing `owner` whose `(lineno, col_offset)` is less than or equal to the delayed node's position:
  ```python
  if origin is owner and (site.lineno, site.col_offset) <= (node.lineno, node.col_offset):
      continue
  ```
  That position check assumes an earlier statement in the same scope cannot execute again after the closure is created. Inside a loop (`for`, `async for`, `while`), an earlier `import re` re-executes on a subsequent iteration after a later `re = None` and closure creation. Because the loop body is walked sequentially inside `suite()`, `re = None` sets `self.known[(owner, "re")] = {None}`, and `delayed()` skips the earlier `import re`.
- **Observable consequence:** Legal, unapproved `re` calls inside a function or `lambda` defined in a loop after `re = None` when an earlier statement in the same loop imports `re` are omitted from `calls()`, causing `check.py --staged` and `--range` to exit `0` instead of `1`.
- **Counterexample (by static trace; tools prohibited):**
  ```python
  def parse(xs):
      funcs = []
      for x in xs:
          if x:
              import re
          else:
              re = None
              def inner():
                  return re.compile(r"\bexample\b")
              funcs.append(inner)
      return funcs
  ```
  (Also reproduces without `if`/`else` using a `lambda`: `fn = None; for _ in xs: import re; if fn: return fn(); re = None; fn = lambda: re.compile(r"\bexample\b")`.)
  - *Runtime (`parse([False, True])[0]()`):* Iteration 1 (`x=False`) sets `re = None` and appends `inner` capturing `parse`'s cell `re`. Iteration 2 (`x=True`) runs `import re`, updating that cell to the `re` module. Calling `funcs[0]()` executes `re.compile(r"\bexample\b")` and returns the compiled pattern.
  - *Actual:* In `visit_For` -> `visit_If` -> `suite(node.orelse)`, `re = None` (line 7) sets `self.known[(parse, "re")] = {None}`. Entering `def inner()` (line 8), `delayed(inner)` sees `(alias('re'), parse, 're')` at line 5 <= line 8 with `origin is parse` and skips it at line 539. `self.known[(parse, "re")]` remains `{None}`, so `calls()` returns `[]` (exit `0`).
  - *Expected:* `src/parser.py:9:20 parse.inner compile occurrence 1 of 1 uncertain — re may be unbound or rebound. Use a dedicated import alias.` (exit `1`).

### Style / Non-Breaking Observations
- **Style:** `skills/commit-checks/scripts/regex_review.py` uses `str(prefix)` / `str(prefix / ...)` (lines 65, 83, 777, 784, 867, 890) and `skills/commit-checks/scripts/check.py:740` uses `str(prefix / ...)`, whereas `regex_review.py:123` uses `(prefix / POLICY).as_posix()`. Equivalent on POSIX; would diverge on Windows.
- **Style:** `skills/commit-checks/scripts/check.py:800` gates `MERGE_HEAD` handling on `heads.exists()`, which returns `False` for a dangling symlink (unlike `lstat()`).
- **Style (standing check — test/probe helpers):** `devtools/plugin_parity.py:1178-1179` slices rendered checker stdout (`legacy.splitlines()[1]`, `unavailable.split(": ", 2)[-1].split(" from ")[0]`), and `tests/test_commit_checks.py` (`test_regex_review_trusted_workflow`) extracts the workflow shell block from `components-check.yml` via string splits on YAML indentation prefixes rather than a YAML parser. Neither affects production runtime.

---

## What I Checked and Found True

- **Two-pass lexical indexing and explicit uncertainty (`regex_review.py:241-730`):**
  - `_Scope` properly handles class-private name mangling (`spelling()`), `ClassDef` skipping for nested function/comprehension `outer`, `LOAD_NAME` fallback to module globals before a class-local store and after `del` in a class body, PEP 695 `type_params` and function parameters (`self.parameters`), PEP 709 inlined comprehension targets (`self.targets`), and same-line ambiguous scopes (`len(tables) != 1`).
  - `_Syntax` covers `import re` / `import re.<submod>` vs `import re.<submod> as alias`, absolute `from re import ...` (operations and flags), `MatchAs`/`MatchStar`/`MatchMapping`, `ExceptHandler`, `AnnAssign` (including parenthesized valueless annotations in functions), `FunctionDef`/`AsyncFunctionDef`/`ClassDef`/`Lambda`, and comprehension evaluation order (`first.iter` in enclosing scope, `target` before `ifs`, `key`/`value` for `DictComp`).
  - `_Reader` removes the old jump/transfer machinery, evaluates `Assign`, `NamedExpr`, `AugAssign`, `Dict`, `BoolOp`, `Compare`, `Assert`, and `Call` flag arguments in order, emits one uncertain row per distinct possible operation at ambiguous sites, includes reason/remedy text outside `identity()`, and prevents literal decisions from matching uncertain rows (`identity()` includes `row.get("uncertain", False)`).
  - `resolve_calls(tree, *, path)` aligns AST nodes to unparsed `symtable` line numbers without pairing siblings by traversal order, and `calls(path, data)` converts UTF-8 byte offsets to 1-based Unicode character columns while preserving coding cookies and BOM handling.
- **Trusted binding, policy validation, counting, inventory history, and exit composition (`regex_review.py:24-239, 733-915`, `check.py:53-62, 722-896`, `install.py:30, 985-1014`):**
  - `bind_target` and `resolve_target` enforce canonical `--git-common-dir`/`--git-dir` paths, atomic writes, direct `refs/heads/` or `refs/remotes/` refs, refusal of ref replacement without removing prior enrollment, and exit `2` on stale/partial records or unbound policy entries.
  - `read_policy`, `validate_decision`, `scan`, `historical_entry`, `inventory_events`, and `compare` enforce exact schema keys/types, literal POSIX paths, byte-identical `M`/`T` policy blobs, shallow-repo/gitlink/non-tree rejection, exact `max(0, n - max(b, c))` excess counts, and timestamp-/parent-order-independent `historical_entry` with `merge_bases(..., optional=True)`.
  - `check.py` freezes the selected index (`GIT_INDEX_FILE`), validates `MERGE_HEAD` parents, runs `regex_status` before project checks with missing-companion fallback (`optional=True` on `merge-base --all` for unrelated `--range`), and composes exits via `max(status, ...)`.
- **Delivery, pins, spec §12, docs, and parity consistency:**
  - SHA-256 digests match identically across `skills/commit-checks/`, `plugins/dvtm/`, `plugins/dvtp/`, and `examples/components-check.yml`.
  - Release pins in `components-check.yml` (`check.py` `636aca5e...`, `regex_review.py` `6fdf3e21...`), `devtools/plugin_parity.py` (`CASE_SHA256` `79b2bf8b...`), `devtools/ci_local.sh`, `devtools/release_plugins.py`, `tests/fixtures/plugin-parity/cells.json`, `devtools/plugin_inventory.json`, `devtools/PLUGIN_VERSION` (`0.2.46`), `.devtools/components/COMPONENTS.md`, and `.devtools/components/modules/skills.md` are mutually consistent (197 paths, 57 executable pairs, 196 shared entries, 44 observations).
  - §12 of `phase-1-spec.md`, `phase-1-ruling.md`, `phase-1-approval.json`, `docs/adopt.html`, `docs/rules.html`, and `skills/commit-checks/SKILL.md` bind the exact `phase-1-uncertainty.md` SHA-256 (`6a6733ac...`) and describe the two-pass uncertainty contract consistently.
- **Standing-check matchers audited (static inspection):**
  - `regex_review.py:147-148, 172-174` (path split/prefix): tried `""`, `"/a"`, `"a/"`, `"a//b"`, `"a/./b"`, `"../a"`, `"a\\b"`, `"a\0"`, `"."`, `"src2/a.py"` against `roots=["src"]` and `["."]` — holds.
  - `regex_review.py:176-178` (`symbol.split(".")`, `isidentifier()`): tried `"<module>"`, `"<module>.a"`, `"A.<lambda>.<comp>"`, Unicode `"π"`, `"a..b"`, `"a b"` — holds.
  - `regex_review.py:193` (hex check): tried `""`, `"00ff"`, `"0A"`, `"abc"`, `"zz"` — holds.
  - `regex_review.py:313` (`_Scope.spelling` private mangling): tried `"__rx"`, `"__rx__"`, `"_rx"`, `class _:` inside `class Outer:` — holds.
  - `regex_review.py:366-367` (`item.name.partition(".")[0]`): tried `import re`, `import re as r`, `import re._constants`, `import re._constants as r`, `import regex as re` — holds.
  - `regex_review.py:722-729` (`tokenize.detect_encoding` + `.replace("\r\n", "\n").replace("\r", "\n").split("\n")` + UTF-8 byte-to-char column): tried UTF-8 BOM, `# coding: latin-1`, non-ASCII `é`, CRLF/CR/LF, `\u2028` — holds.
  - `regex_review.py:754-758` (`ls-tree -z`, `split(b"\0")`, `split(b"\t", 1)`): tried spaces, tabs, newlines, Unicode, pathspec metacharacters (`:foo`, `a[1]`) — holds.
  - `regex_review.py:843-845` (`merge_bases` with `optional=True`) and `check.py:738`: tried 0, 1, and multiple 40-/64-char hex bases — holds.
  - `check.py:804` (`len(ref) != len(head)` + `re.fullmatch(r"[a-f0-9]+", ref)`): tried SHA-1, SHA-256, uppercase, empty, tree OID — holds.
  - `examples/components-check.yml:47, 87` (`cd -- "$RUNNER_TEMP" && pwd -P` + `path.resolve() != path.absolute()`): tried symlinked `$RUNNER_TEMP`, symlinked script, symlinked `scripts/` directory — holds.
- Prior review artifacts and nested prior patches (`phase-1-r1/*` through `phase-1-r6/*`, `failed-attempts/*`, prior patches 1–6) were treated strictly as inert historical evidence.

---

## What I Could Not Check

- **Runtime execution:** No tools were permitted for this review, so tests, parity probes, Git workflows, Python 3.12+ PEP 709 edge cases, and the F1–F3 counterexamples could not be executed; all findings and verifications are from static inspection of the supplied packet.
- **Unincluded repository files and unchanged context outside patch hunks:**
  - The approved split corpus (`phase-1-corpus/README.md`, `policy.json`, `expected.md`) and approved plan (`python-regex-review-plan.md`) were not included in the packet, so corpus story-by-story completeness and wording against `expected.md` could not be cross-checked directly.
  - Unchanged regions of `skills/commit-checks/scripts/check.py` (outer `git()`, `check_view()` override normalization, per-commit replay loop), `skills/commit-checks/scripts/install.py` (CLI parser, `unit_location()`, outer error handling), `skills/commit-checks/scripts/reach_adopt.py`, `skills/commit-checks/scripts/reach_upgrade.py`, `devtools/sync.py`, `devtools/build_plugins.py`, and lines 1–36 / 47–63 of `components-check.yml` were not supplied.
  - Historical Git objects referenced by `references/upgrade-prior.json` and `tests/test_reach_upgrade.py` (`31a88c74...`) could not be independently hashed against Git history.

VERDICT: CHANGES_REQUESTED
