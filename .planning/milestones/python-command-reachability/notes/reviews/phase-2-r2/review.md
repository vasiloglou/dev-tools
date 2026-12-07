<!-- Edited by review_tool.py sanitize: 1 absolute path(s) replaced with <repo> or <home>. The reviewer's words are otherwise unchanged; run.json holds the SHA-256 of the original. -->
The twelve controls fix the six Phase 2 findings for the inputs they test, but I found counterexamples right next to them in the import state, so the verdict is changes requested. The argv side held against every neighbor I tried.

All 37 file hashes in the brief match. Nothing in the repository was changed; my scratch files are in `/tmp/r2rev`. Pinned GND isn't installed here, so I couldn't run the CLI. Instead I ran the analysis step (`Index` → `Extraction.analyze`) directly and followed its call edges from the entry. That check agrees with the tests: the eleven analysis controls pass on `263e6e4` and fail on the code as it was before the fix. The twelfth, the `src` file default, I checked by reading and running the new rule. For every counterexample below I also ran the program itself to confirm `driver:run` never runs.

## Findings

**F1 (blocking): a module changed through any other name is still cited.** `skills/components/scripts/python_reach.py:972-979` and `:251-256`. The module is only marked stale when the change goes through the `val` returned by `importlib.import_module('driver')`, or `val` is passed to an outside call. Each case below still shows `driver:run` reached, with the import span and the call span as its witness. At runtime it fails with `TypeError: 'NoneType' object is not callable`:
- `import driver; driver.run = None`, then `val.run()`
- `sys.modules['driver'].run = None`
- `box = [val]; box[0].run = None`
- `def patch(*mods): mods[0].run = None` with `patch(val)`: the `*mods` form isn't modeled, so the callee never sees the module
- a helper in another module doing `import driver; driver.run = None`

The r1 F5 control passes only because its `patch(module)` takes the module as a plain parameter.

**F2 (blocking): the loader state survives indirect or cross-module changes.** `python_reach.py:854-861`, `:251-256` and `:259-270`. Each of these still cites `driver:run`, and none of them runs it:
- `from sys import modules; modules['driver'] = None` (control imp-2 through a from-import): `ModuleNotFoundError`
- `getattr(sys, 'modules')['driver'] = None`: `ModuleNotFoundError`
- `vars(sys)['modules']['driver'] = None`: `ModuleNotFoundError`
- another module doing `app.importlib = None`: `AttributeError`
- another module doing `setattr(app, 'importlib', Fake)`: `AttributeError`

The same cross-module pattern is safe for argv, because any gap clears argv. The loader state has no such catch-all.

**F3 (completeness): a committed `src` symlink still gives different default folders.** `skills/components/scripts/components_index.py:2834` against `python_reach.py:2170`. With a repository holding `lib/app.py` and `src -> lib`:
- the pinned run picks `.`, because the symlink isn't a regular file in the tree;
- the working tree picks `src`, because `is_dir()` follows the link;
- the snapshots differ (`1dba1331…` against `6f0dc38b…`), so the new F6 test's assertion fails for this input.

## What held

- **Argv:** both routes stay reached for `global sys`, for `cli.sys = Fake` and `setattr(cli, 'sys', Fake)` from another module, and for `sys = Fake` at the end of the module.
- **Code fitted to its examples:** the `sys` attribute-name sets (F2), the `("module","importlib")` check in `stale_module_arguments` (F2) and the `src` rule (F3) each break on a legal input. The `global` rebinding check held.

## Not checked

- The 217 selected tests and both replay lanes, since GND isn't installed and installing it is outside a read-only review. I'm assuming GND proves an existing edge the same way it does for the baselines.
- A submodule named `src`. I expect it to behave like F3, but didn't build one.

The full review, with how to reproduce each case, is in `<home>/.claude/plans/read-users-nikolaosvasiloglou-dapper-marble-of-63a8e033-f2a8-4297-93f7-78954652c41e.md`, because plan mode only lets me write that file. It isn't in the `phase-2-r2` review folder.

VERDICT: CHANGES_REQUESTED
