# PR #78 review, round r2

**I recommend holding the merge: the repair fixes round one's F1 inside functions, but not when the loop is at module level.** A literal `for` at module level still produces the same no-gap wrong witness, and the called function is still marked "outside modeled paths". The repair also adds two regressions that make queries exit 2.

The SHA-256 of `.planning/reviews/pr-78-r2/diff.patch` matches the brief (`8e39ba1e…`), and HEAD is `9a2195a9…`. I changed nothing in the repository. All test projects, a `git archive` of HEAD, an export of the round-one head `3879200` and the packaging 24.2 sdist (sha256 `c228a6dc…`) are under `/tmp/pr78r2probe`.

## 1. Findings

**F1 (blocking): a literal `for` at module level still hides a reassigned callback** (`skills/components/scripts/python_reach.py:97-115`, read at `:256`)
- **What is wrong:**
  - A function starts from the module's name table (`:256`).
  - That table is built only from top-level `Assign` statements (`:112-115`). It never looks inside a module-level literal loop.
  - The module initializer does run the loop through the new code, but adds no gap. So nothing in the report qualifies the stale value.
- **Reproduction:**
  ```python
  def helper(): pass
  def other(): pass
  action = helper
  for _ in (1,):          # or: for action in (other,): pass
      action = other
  def main():
      action()
  ```
  - `forward --entry demo:main` exits 0 with `gaps: []`.
  - It reports `main → helper` at `demo.py:7:4-7:12`. At runtime `main` calls `other`.
  - `candidates` marks `demo:other` as `outside modeled paths`.
- **Consequence:** this is round one's reproduction A (no gaps, wrong witness, live function labelled unused), reached through a global instead of a local.
- The base and round-one heads behave the same, so the repair did not cause it. But the case is a literal loop, which C1 covers, so F1 is not resolved.
- A module-level `if` or `try` that reassigns the name is bounded: each reports a gap (`conditional truth test` or `possible exception flow`).

**F2 (hardening; regression from round one): code after an `if`, `try` or literal loop whose every path exits now fails the whole root with exit 2** (`:269-271`, `:470-471`, check at `:280`)
- **What is wrong:**
  - `suite` now stops at the first statement that exits (`return`, `raise`, `break`, `continue`, or a call to a helper that always raises).
  - The function body now stops after a statement that returns `False`.
  - The later syntax check then finds calls nobody evaluated and raises `missing call disposition`.
- **Reproduction:** each of these bodies inside `def main(flag)` gives exit 2 at the PR head and exit 0 at `3879200`.
  - `if flag: return; other()` followed by `helper()`
  - `try: return; other()` followed by `except Exception: pass`
  - `if flag: return 1` / `else: fail()` (where `fail` always raises), followed by `other()`
  - `if flag: return` / `else: return`, followed by `action()`
  - `for i in (1, 2): action = other; return`, followed by `action()`
- **Consequence:** dead code after an exit makes every query from that root return incomplete. It fails safe: there is no wrong witness, and the base gave wrong witnesses for the same input.

**F3 (hardening; regression; the brief's check for code fitted to its examples): too broad a check rejects ordinary literal loops** (`:403-407`)
- **What is wrong:** the loop check looks for `Break` or `Continue` anywhere under the loop body with `ast.walk`. That includes a `break` belonging to a nested `while` or `for`, which is legal and doesn't affect the outer loop. A starred item is rejected too.
- **Reproduction:** each of these gives exit 2 at the PR head and exit 0 at `3879200`:
  - `for k in ('a', 'b'): if k in d: continue; helper()` gives `unsupported control transfer in literal loop`.
  - `for k in ('a', 'b'): while d: break; helper()`: the `break` belongs to the inner loop, yet exit 2 with the same reason.
  - `for k in ('a', *d): helper()` gives `unsupported unpacking in literal loop`.
- **Consequence:** it fails safe, but a literal loop with a `continue` is common, and any root containing one now returns incomplete. The check should at least stop at nested loops and function bodies.

## 2. Checked and found true

- **Round one's F1, inside functions:**
  - Reproduction A now gives `other` reachable and `helper` "outside modeled paths". Candidate reports carry `"advisory": true`.
  - The seven new parameterized cases match runtime behaviour.
  - `if` and `elif` branches with sequential calls, `if` nested in a literal loop, a literal loop nested in an `if`, `try` around an `if`, `match`, and `if` inside `with` all give the right answer or are gap-qualified.
- **Wrong `helper` witnesses that do carry a gap:** each of these has a gap on the owner, so the reference's rule to read paths together with gaps covers them. All behave the same at the base, so none is caused by the PR.

  | Case | Gap reported |
  |---|---|
  | `while` body | `unsupported statement While` |
  | non-literal `for` (e.g. `for x in range(flag)`) | `unsupported statement For` |
  | tuple target in a `for` | `unsupported statement For` |
  | tuple assignment at function top level | `unsupported statement Assign` |
  | annotated assignment at function top level | `unsupported statement AnnAssign` |
  | walrus in an `if` test | `possible implicit NamedExpr dispatch` |
  | closure using `nonlocal` | `unresolved call` |

- **The always-raises helper check:** it requires an undecorated plain function whose last statement is `raise` and which contains no `return`, `yield` or `yield from` anywhere. I found no input where it wrongly removes an exit.
- **C1, shipped copies:** `python_reach.py` is byte-identical in `skills/` and both plugins, and `build_plugins.py --check` exited 0.
- **C2:**
  - `test_reachability.py` plus `test_own_index.py` gave 48 passed, with GND installed.
  - All five published witness rows across the four queries reproduce exactly: packaging 2 + 1 and dev-tools 1 + 1. Gap counts are unchanged (433 and 226).
  - Packaging candidates are still 12 reachable and 85 gap-qualified.
  - The dev-tools snapshot and gap-qualified count differ only because the PR adds files.
- **The brief's check for code fitted to its examples:**
  - The main-guard match uses `ast.unparse` (unchanged).
  - `literal_loop` accepts any `Name` target over a `Tuple` or `List`.
  - The new `writes` and `suite` are the existing `try` helpers moved up, not a second copy.
  - The only matcher I found too broad is the `ast.walk` control-transfer check (F3); the nested-`while` input above is the input I used.

## 3. Not checked

- I did not run the full suite or the hosted CI matrix (Ubuntu with Python 3.11, macOS).
- I did not test without GND (round one's F2, deferred).
- I read the GND model only through its outputs.

VERDICT: CHANGES_REQUESTED
