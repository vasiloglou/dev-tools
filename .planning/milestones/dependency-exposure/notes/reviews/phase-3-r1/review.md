# Review: phase 3 diff, round `phase-3-r1`

All 39 SHA-256 values in the brief match, and `diff.patch` equals `git diff d840b9a4 dce2d477` byte for byte.

This session was restricted to commands that write nothing, so I did not run pytest, the gates or `compare.py`. The findings below were reproduced by loading `skills/phase/process-phase/scripts/phase_tool.py` in memory and calling `_exposure_compare` with the Git reader stubbed to serve trees and blobs from dictionaries.

## 1. Findings

**F1. A new function reached through a non-direct binding is dropped while coverage stays "complete".** `skills/phase/process-phase/scripts/phase_tool.py:3396-3402` (the `elif key not in additions` branch, exclusion at line 3400).

- **What is wrong:** when the imported name is bound in the target but is not a unique direct `def` or `class`, the site is excluded as "no unique new definition" and no gap is added. That is correct for a name that existed at the base (the `DAILY_LIMIT` control). It is wrong for a binding that is new in the candidate.
- **Consequence:** the report says `coverage: complete`, lists the preview's correct alert under `extra_alerts`, and gives `first_matches: []`. With no alert, `missed_pairs` is `[]`. The spec (§6 steps 3 and 4) asks for unresolved changes to be explicit and coverage qualified. Comparable uncertainty (duplicate def, absent name, submodule import) already produces a gap.
- **Reproduce:** base has `src/books/stops/policy.py` and `src/books/translate.py`; scopes are 01-01 `src/books/stops/`, 01-02 `src/books/translate.py`; the preview alerts 01-01 → 01-02.
  - Track 01-01 adds `src/books/stops/impl.py` with `def ask(): pass` and `src/books/stops/__init__.py` with `from books.stops.impl import ask`.
  - Track 01-02 adds `from books.stops import ask` to `translate.py`.
  - Returned: `coverage complete, tracked [], matches [], first_matches [], extra_alerts [[01-01, 01-02]]`.
  - Expected: the tracked pair, or partial coverage with `extra_alerts: null`.
- **Same result for other inputs:** a def under `if sys.version_info >= (3, 11):`, and `class _Permit: pass` followed by `Permit = _Permit`. The fixtures cover only the pre-existing-name case of this branch.

**F2. A definition moved out of a file that survives earns first credit as "new".** `phase_tool.py:3353-3358` and `3366-3372`.

- **What is wrong:** move detection collects names only from removed `.py` files.
- **Consequence:** a helper that existed and was imported at the base is reported as a new cross-track definition with `coverage: complete` and a `first_matches` entry.
- **Reproduce:** base `policy.py` is `LIMIT = 7\ndef ask(): pass\n` and `translate.py` is `from books.stops.policy import ask`. The candidate moves `ask` to a new `offers.py` (track 01-01) and changes the import to `from books.stops.offers import ask` (track 01-02).
  - Returned: `tracked [[01-01, 01-02]], first_matches [[01-01, 01-02]], coverage complete, excluded []`.
  - Control: the same move with `policy.py` deleted returns `coverage partial`, "uncertain definition or move", no pair.
- **Class:** hardening. The skill does say "A move can leave a removal and an addition", but the two forms of the same move disagree.

**F3 (style). Two binding forms are not seen by `_exposure_bindings`.** `phase_tool.py:3319`. `case {**f}:` at module level and `global f` inside a function are not recorded as other bindings, so a `def f` beside them counts as unique. I found no realistic input where this changes a pair.

**F4 (style). `missed_pairs` is `[]` under partial comparison coverage.** `phase_tool.py:3474`. It becomes null only when the preview was incomplete, whereas `extra_alerts` becomes null on any gap. A reader has to rely on `coverage` to know the empty list is a lower bound.

## 2. Checked and found true

**Retroactive credit and attribution (run in memory):**
- `--stage repair` returns `first_matches: null` with `matches` kept separate.
- A track tip whose file differs from the candidate, one track owning both ends, and an integration-only consumer edit each give no tracked pair and partial coverage; `planned` stays separate.
- A relative import, `import pkg.mod` and `from pkg import module` each leave a gap and `extra_alerts: null`.
- `@overload` duplicates give "uncertain definition", partial.
- A Unicode class name imported with an alias in a parenthesised multi-line import inside a function gives the correct site and line.

**Matchers tried for the standing check:**
- The `key not in additions` branch, with a re-export, a guarded def, an alias assignment and a new constant: F1.
- Removed-file move detection, with a move between surviving files: F2.
- `_exposure_bindings`, with 12 forms (def plus assignment, duplicate def, def under `if`, `import a.b as f`, star import, `case [*f]`, `case {**f}`, same-named method, `global`, decorated async def, `with … as`, `except … as`): correct except F3.
- The attempt pattern, with real integration-branch shapes (`dedup/12.5.5/wave-2-x-y`, `…-r2`), a trailing newline, `a/../b`, `a//b`, `a/`, `/a`, `-a`: all correct.

**By reading only:**
- **Preview unchanged:** the `_exposure_syntax` / `_exposure_imports` split preserves behaviour and has no other caller. The only `USAGE` raise inside the command is the new one at line 3427, so the added pass-through cannot alter earlier refusals.
- **Admission unchanged:** `wave-start` and `wave-accept` code is not in the diff.
- **Refusals:** `Refusal` subclasses `ValueError`, so manifest path and JSON refusals come out as `WAVE_INPUT`, exit 1. Commit IDs are checked against the full-hex pattern before reaching Git.
- **Distribution:** the five `phase_tool.py` copies are identical and both `phase_tool.sha256` pins match. `ci_local.sh`, `release_plugins.py` and `CASE_SHA256` carry the current digests, and no old digest or `0.2.15` remains outside `.planning`.
- **Docs:** links and the `#compare` anchor resolve in both plugins, and the page capture matches the `compare.py` print formats and the line numbers in `repair/`.

## 3. Not checked

- Gates G1–G8, pytest and `compare.py` were not run: they create temporary repositories and caches, which this session did not permit.
- Git-level controls (graft, replace refs, commit-graph, ancestry, symlinked manifest, redirected track) were read, not executed.
- M1 (browser, keyboard and narrow layout) was not done.
- I did not open `review.md`, `FINDINGS.md` or `run.json` in the round folder.

VERDICT: CHANGES_REQUESTED
