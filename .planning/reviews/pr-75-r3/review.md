# Review pr-75-r3: one blocker, two hardening findings and one style note

The checkout is at `7f0477c84dc207a7afb14027d9c6367ea03e2b83`. I checked the SHA-256 of all six files the brief names, and every one matches. Plan mode was on, so I only read code and ran read-only git and in-memory Python checks. I created no repositories and ran no test suites.

## 1. Findings

**F1 (blocker, introduced by this repair): a re-lock can now carry product files past the audit.** `skills/phase/process-phase/scripts/phase_tool.py:2765-2769`

- **What's wrong:** The new exemption allows a path if any of these holds:
  - it is in the prior lock's fixtures;
  - it is under `tests/` or the acceptance directory;
  - it is under one of the prior lock's `fixture_sources`.
  
  The only things still protected are `pl.dir` and the configured source roots (`package_dir` plus `extra_source_dirs`). But the audit uses a wider definition of product. `audit_packet`'s `product()` (`phase_tool.py:2411-2422`) counts every path whose first part isn't `tests`, `.git`, `.devtools`, `.codex`, `.claude` or `.github`. Its comment says unknown files must go to the reviewer.
- **What gets through:** any product path outside the roots that sits inside a declared fixture source. In dev-tools that is `agents/`, `docs/`, `examples/` and `plugins/` (roots are `devtools` and `skills`). The ledger note ("configured product roots… remain protected") states the narrower boundary, not the one the audit uses.
- **Regression:** Before `7f0477c` the exemption also required `Path(f).is_relative_to("tests")`, so this gap is new.
- **What someone would see:**
  1. A phase declares `--fixture oracles` at its first lock.
  2. After a wave's reviewed candidate, a commit adds a DEC row, re-locks, and adds `oracles/helper.py` with `def run(): return 3`. That function duplicates `src/widget/jobs.py:run`.
  3. `wave_unchanged(tip, head)` returns True, and `wave-start 01 2` admits the wave with `base=head`.
  4. The next audit's range starts after that commit, so the new definition is never in any packet.
  
  The DEC check is only that a row ID exists (`DEC_ROW.findall`), and `DECISIONS.md` rows may be added on the same branch.
- **How to reproduce:** The committed test `tests/test_tools.py:4588-4622` already does this. `oracles/orders_v3.json` is inventoried as product by `audit_packet`, because the test roots are under `src/`. It passes through `relock(3)` and `wave-start 01 2` exits 0. To see the duplicate itself, swap that file for `oracles/helper.py` with the definition above. I did not run that (read-only mode).
- **Suggested fix:** Factor `product()` out of `audit_packet` into one helper. `wave_supervisor_paths` should then exempt only fixtures that this helper says are not product.

**F2 (hardening, same kind as r2/F3): legal POSIX paths are still rejected.** `phase_tool.py:1008-1009`

`dedup_path` still refuses any path containing `\` or a newline. Git allows both on POSIX. A changed product file named `docs/a\b.md` would make `dedup-audit` fail with `AUDIT_FAILED: invalid repository path` for the whole scope. That blocks the scope's waves until the file is renamed. I found this by reading the code; it is a refusal, not a silent pass.

**F3 (hardening, pre-existing): one unparseable Python file stops the whole audit.** `phase_tool.py:2454` and `2457`

`audit_definitions` calls `ast.parse` on every changed product `.py` file. A file it cannot parse raises `SyntaxError`, which becomes `AUDIT_FAILED` for the whole scope, so nothing is inventoried. Examples are a cookiecutter-style template or a Python 2 file. I confirmed in memory that `ast.parse(b'name = {{ cookiecutter.name }}\n')` raises `SyntaxError`. A `<file>` fallback for such files would keep claim C1 true.

**Style:** `phase_tool.py:2452`. The matcher loop `for left, right, size in …` overwrites the `left` and `right` Git entries from line 2440. They aren't used again afterwards, so nothing goes wrong today, but a later edit could easily trip on it.

## 2. What I checked and found true

- **C1 (inventory): true, apart from F3.** I traced each case through `audit_packet`:
  - **Symbolic links and submodules:** a dangling link or a gitlink on either side gets a `<file>` row and a `modes` field, and nothing is dereferenced.
  - **Symlink becoming a regular `.py` file:** the result is a `<module>` row, all its definitions, and a `<file>` row.
  - **Regular `.py` file becoming a symlink:** the result is a `<file>` row.
  - **Deleted non-Python file:** it gets a `<file>` row, which over-includes safely.
  - **`.pyi`, `Foo.PY` and scripts with no extension:** each gets a `<file>` row.
  - **`audit_check`:** it now reads the source only when definitions are listed, so a link with `definitions=[]` validates.
- **C2 (interrupted acceptance): true.**
  - The restart refusal now applies when any pending integration's tip is an ancestor of the head (`2940-2944`). A pending record whose `update-ref` failed still allows a restart.
  - The retry path requires `pending == result` and that the reviewed tip is an ancestor of the head, with only supervisor changes in between.
  - It reattaches only a detached checkout that sits at the head. A product commit after an installed candidate is refused by both retry and restart, which is correct.
- **F3 of round 2 (`x:` paths):** the drive-letter rejection is gone, and the test covers `x:/y.py` through the real Git inventory.
- **`testlock`:** `fixture_sources` carries a declared directory forward, so files added under it are picked up. Older locks fall back to their file list, as before.

**Standing check (code fitted to its examples).** Each matcher I tried, with its input:

| Matcher | Input tried | Result |
|---|---|---|
| `dedup_path` split on `/` and its character blacklist | `x:/y.py`; `a\b.md` | accepted; rejected (F2) |
| Link-mode test `("120000","160000")` | — | covers Git's whole set of link modes |
| `path.endswith(".py")` | `.pyi`, `.PY`, extensionless | each falls back to a `<file>` row, so nothing is missed |
| `ls-tree ':(literal)…'` | `AGENT*` | no glob expansion |
| `Path.is_relative_to` with root `"."` | — | protects everything |
| Literal `"tests"` in the exemption | — | matches `product()`'s literal, so it is consistent |

The branch on fixture sources is not fitted to the examples. Its problem is that the boundary doesn't match the audit's (F1).

## 3. What I could not check

I ran no behavioral tests: plan mode forbids creating the temporary repositories they need, and the brief leaves the suites to the driver. F1's consequence comes from reading the code plus the committed test's own assertions. I did not execute the `helper.py` variant. I did not review the rest of the 171-file diff beyond what the repair commit touched.

VERDICT: CHANGES_REQUESTED
