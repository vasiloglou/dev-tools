# PR #78 review (round r1)

I recommend holding the merge. The analyzer can report a call path to a function the code never calls, and it can mark a function that *is* called as unused while reporting no gaps, which is a clean signal that it can be deleted. The three claims themselves reproduce: C1 and C2 hold, and C3 holds only where GND is installed.

The SHA-256 of `.planning/reviews/pr-78-r1/diff.patch` matches the brief (`281d1a2e…`), and HEAD is `387920030d8f…`. I changed nothing in the repository. Every run used an exported copy (`/tmp/pr78`), scratch projects (`/tmp/pr78exp`) and the GND revision the PR pins (`391db8de`).

## 1. Findings

**F1 (blocking): `if` and literal `for` bodies lose variables reassigned inside them** (`skills/components/scripts/python_reach.py:389-390` and `:393-400`)
- **What is wrong:**
  - In an `if`, each statement in the body gets a fresh copy of the variables, so a reassignment is invisible to the next statement in the same body.
  - Neither `if` nor literal `for` updates the variables, or marks them unknown, after the block. The `match` (356-378) and `try` code already does this.
- **Reproduction A (no gaps at all):**
  ```python
  def main():
      action = helper
      for item in (1,):
          action = other
      action()
  ```
  - `forward --entry demo.app:main` exits 0 with `gaps: []`.
  - It reports a path to `demo.app:helper` at `app.py:13`, which `main` never calls.
  - It reports no path to `other`, which is the function actually called.
  - `candidates` marks `demo.app:other` as `outside modeled paths`. That is the strongest "safe to delete" label the tool gives, and here it is wrong.
- **Reproduction B (`if` body):**
  ```python
  action = helper            # at module level

  def inner(flag):
      if flag:
          action = other
          action()
  ```
  - `forward` reports `inner → helper`, citing `app.py:20:7` and `22:8`.
  - `reverse --target demo.app:other` returns no results, with reason `only general gaps`.
- **Consequence:** wrong call paths, missing call paths, and a misleading "unused" label.
- **Fix:** handle `if` and `for` bodies the way `match` already does. Run the body as one sequence of statements, then mark any variable it changed as unknown.

**F2 (hardening): the reachability tests fail instead of skipping when GND is missing** (`tests/test_reachability.py:15-16`)
- When `gnd` is not on PATH, the tests fall back to `sys.executable`.
- Repro: without `gnd` on PATH, 30 failed and 1 passed.
- The other GND tests in the repo use `skipif(not shutil.which("gnd"))`, so a public checkout without GND passes them.
- **Consequence:** the full-suite command in `AGENTS.md` fails on such a checkout.

**F3 (hardening): any repeated top-level function name ends every query** (`python_reach.py:109-110`)
- One `@typing.overload` group in any indexed module, even one no entry point reaches, makes every query return incomplete with exit 2: `multiple definitions of demo.conv:conv`.
- It fails safe, but the tool can't be used on typed codebases that use `@overload`.

**F4 (hardening): the default source directory sweeps `.venv`** (`python_reach.py:752`)
- A flat-layout project (no `src/`) with an in-checkout `.venv` returns incomplete: `multiple definitions of .venv.lib.python3.13.site-packages.pip._vendor.pkg_resources:get_provider`.

**F5 (hardening): a recursive helper that builds a new path each call hits the 1,000-context limit**
- Example: `walk(p / "child", depth - 1)` gives `incomplete: analysis context limit reached` (`python_reach.py:225`).
- The limit is documented, but this is a common way to walk directories.

## 2. Checked and found true
- **C1:**
  - `python_reach.py`, `python_reach.orm.json` and `components_index.py` are byte-identical in `skills/` and in both plugins.
  - The two plugin copies of `reach.md` differ from `skills/` only in the script path.
  - `build_plugins.py --check` exited 0.
  - Candidate reports carry `"advisory": true`.
- **C2:**
  - I downloaded the packaging 24.2 sdist (sha256 `c228a6dc…`). Its snapshot `f7ec1b64df8e` matches the evidence file.
  - `canonicalize_name` was found from both roots (`utils.py:114` and `:154`).
  - `parse_tag` was found from the wheel parser (`utils.py:11` and `:133`). The sdist parser is listed as unproved with 196 gaps.
  - Candidates came out as 12 reachable and 85 gap-qualified.
  - The dev-tools `build_plugin` forward and reverse queries give the same four sites as the evidence on this head. The snapshot differs because the PR adds files.
  - That makes five rows across four queries, as claimed.
- **C3:**
  - `test_reachability.py` plus `test_own_index.py` gave 41 passed with GND installed.
  - The mixed-root regression is `test_empty_reverse_explains_each_root` (line 429).
  - Without GND these tests fail rather than skip (F2).
- **The brief's check for code fitted to its examples:**
  - The main-guard match uses `ast.unparse`, which normalises quotes and parentheses. `if (__name__ == "__main__"):` matches. A compound guard falls back to treating both branches as conditional, which is the cautious choice.
  - Console entries are parsed with `importlib.metadata.EntryPoint` and `pyproject.toml` with `tomllib`, so neither re-parses by hand.
  - I found no matcher fitted to the fixtures.

## 3. Not checked
- I did not run the full CI matrix (Ubuntu with Python 3.11, macOS), nor the full suite.
- I read the GND model's rules (`python_reach.orm.json`) only through its outputs.

VERDICT: CHANGES_REQUESTED
