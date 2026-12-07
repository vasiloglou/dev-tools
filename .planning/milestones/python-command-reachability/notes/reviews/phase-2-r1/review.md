Yes. A stale argv binding can hide a route that actually runs, and an unseen loader shadow can cite a handler that never runs. I ran each counterexample below in memory against the worker; nothing in the repository was changed. All 31 file hashes in the brief match.

The baseline for the argv cases is `if sys.argv[1] == 'render': render() else: scan()`, analysed with argv `["cli","render"]`. On its own this correctly keeps `render` and drops `scan`.

## Findings

**F1 (blocking): some code paths can run project code without clearing argv** (`skills/components/scripts/python_reach.py`). Argv is cleared only at a direct `sys.argv` access (820), an unresolved or external call (920), and `with`, `try`, `match`, loops and an `if` with an unknown test. These paths record a gap but keep argv known:
- **Constructor:** `Reset()`, where `__init__` writes `sys.argv[1] = "scan"` (888–892, 906–907).
- **Decorated helper:** `mutate()` wrapped by a pass-through decorator (858–862).
- **Decorator at definition time:** a decorator that writes argv, applied inside `main` (517–518).
- **Operator overload:** `x + 1`, where `__add__` writes argv (925–926). Attribute access on an unknown object (836) uses the same pattern.

In each case `render` was kept and `scan` dropped, but at runtime `scan()` runs. `reach forward` leaves out a reachable handler, and no gap points at the pruned branch. This breaks the spec's "invalidate stale argv through … unsupported effects" and `references/reach.md:54`. The tests only cover direct writes.

**F2 (hardening): a helper can rebind `sys` with `global`.** A helper does `global sys; sys = Fake`, where `Fake.argv` holds `scan`, and `main` calls it before the guard. The worker still drops `scan`. Not tracking `global` writes is an old gap, but this change turns it into wrong pruning.

**F3 (hardening): a write through the module dict is missed.** `sys.__dict__["argv"] = [...]` leaves argv known, because argv is only cleared when the code names `argv` as an attribute.

**F4 (blocking): a loader replaced with `setattr` is not detected, so the wrong handler is cited.** After `setattr(importlib, "import_module", fake)`, `importlib.import_module("pkg.render").handler()` still cites `pkg.render:handler` with an import-and-call witness. At runtime `pkg.scan:handler` runs. Loader state is only set on an attribute store or delete (822–823). The spec says a shadowed loader keeps a gap; here there is a witness, with only an unrelated "unresolved call" gap.

**F5 (completeness, old behaviour): an imported module is only marked stale in the current function.** A project helper `patch(m)` that reassigns `m.handler` leaves the call citing the original handler, with no gap in `main`. `sys.modules["pkg.render"] = scan` behaves the same. A plain `import` behaves this way too, so this isn't new. But the new local invalidation (826–828, 921–922) suggests it was meant to cover this.

**F6 (nit, from reading only): the pinned view's default source folder can differ from the working tree's** (`components_index.py:2834`). When `--source-dir` is omitted, the pinned view picks `src` if any path in the tree is under `src`, including a plain file named `src`. The working tree picks `src` only if it is a real folder. A file, symlink or submodule named `src` therefore gives different defaults. I didn't build a repository to show it.

## What I checked and found true

- These argv writes all clear argv correctly:
  - item and slice assignment
  - `+=`
  - assigning `sys.argv` directly
  - `from sys import argv`
  - an aliased `sys`
  - a project helper
  - `setattr` and `vars`
  - external calls

  I ran the item assignment, the helper and `setattr`.
- A helper called before and after an argv write gets two separate contexts.
- The guard test handles these the way Python does:
  - out-of-range index, step 0, boolean or `None` bounds, and a tuple or non-string comparison: it keeps both branches
  - swapped operands, `!=`, negative indexes and omitted slice bounds: it follows Python's result

  When it prunes, the guard's span stays in the witness.
- Direct and bound-alias literal imports cite the import span and the call span (ran). An external `setattr` on the imported module removes the citation (ran).
- Static analysis and the runtime observer both use the console name as `sys.argv[0]`.
- The pinned view reads only regular files at the named commit, as the observer does.
- **Code fitted to its examples:** I found no breaking input except F6.
  - The guard matcher works on the parsed syntax tree, so quoting and whitespace don't matter.
  - Stripping the `console:` label prefix handles `console:console:x`; that is style only.
  - The pinned view's `.py` selection matches the worker's own file search.

## Not checked

- I didn't run the full suite or the phase replay; the driver reports 205 passed.
- I didn't build a Git repository for F6 or a pinned run on a dirty tree, to stay read-only.
- I checked the plugin copies only by hash; they are identical to `skills/`.

I wrote this review to the plan file, which plan mode allows, not into the repo's review folder.

VERDICT: CHANGES_REQUESTED
