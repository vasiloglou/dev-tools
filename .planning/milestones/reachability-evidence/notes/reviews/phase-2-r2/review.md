# phase-2-r2 review: do the fixes close round one's four blockers?

Three of the four are closed (identity, retirement, local transition). The replacement fix is incomplete: an unchanged function in a renamed file still passes, so claim C1 is false.

The SHA-256 values I checked all match the brief. That covers `diff.patch`, `COMPONENTS.md`, `phase-2-spec.md`, round one's `FINDINGS.md` and `review.md`, and all three copies of each script, model and test. I did not hash the other rows. Plan mode was active, so I made no scratch repos and did not install `gnd`. My checks are from reading the code plus probes that run in memory and write nothing, on Python 3.12.

## 1. Findings

### Blocking

**F1. An unchanged function in a renamed file is accepted as the replacement.** `skills/commit-checks/scripts/reach_evidence.py:249-253`
- **What's wrong:** `replacement_anchored` looks up the replacement in the base under its head path. When the file was renamed with identical content, that path doesn't exist in the base, so the lookup returns `None`. `None != definition` is then true, and the unchanged function counts as "new". The same file already follows exact renames for roots (`relocate` uses `paired_paths`), but this check does not.
- **Consequence:** round one's F3 example comes back with one extra rename:
  - Base has `app.py:root` and `other.py:unrelated`.
  - Head deletes `root` and renames `other.py` to `other2.py`, unchanged.
  - The evidence names `other2.py:unrelated` as the replacement, and it is accepted. All that is then required is replays whose expected results the evidence author chooses.
- **Reproduce:** I ran this in memory with fake snapshots where `other2.py` has `other.py`'s old blob. `replacement_anchored(old, new, {"path":"app.py","name":"root"}, {"path":"other2.py","name":"unrelated"})` returned `True`; it should return `False`. Without `gnd` I could not run `verify` end to end. By reading, nothing after line 341 checks the anchor again.
- **Fix:** before comparing definitions, map the replacement's path back to its base path through the inverse of `paired_paths`. Add a rename fixture beside `test_unchanged_replacement_refuses`.

### Hardening

- **H1.** `reach_evidence.py:252`: any changed function qualifies as a replacement. A docstring edit to an unrelated function is enough. This limit comes from the chosen anchor rule and is not a regression. Read only.
- **H2.** `reach_evidence.py:306-308` vs `:326-332`: a `phase_base` holding both `replacement` and `retired` is accepted.
  - The history run checks the replacement and skips the retirement check on the base.
  - The outer run treats the root as retired.
  - I found no false acceptance, because the head must still show the old entry is gone. The document should still be refused as ambiguous. Read only.
- **H3.** `reach_evidence.py:259`: console-script migration needs an exact string match. A legal entry point such as `"app.api:main [cli]"` or `"app.api: main"` is refused. It fails closed. Read only.
- **H4.** `reach_evidence.py:170-191` (the brief's standing check): the import matcher still gives wrong labels. I ran `changed_calls` in memory on these inputs:

  | Input | Got | Should be |
  |---|---|---|
  | `from .helpers import h` inside the function, then `h()` | `pkg.app:h` | `pkg.helpers:h` |
  | `from pkg.mod import Cls; Cls.m()` | `pkg.mod.Cls:m` | `pkg.mod:Cls.m` |
  | `h` imported in a `try`/`except ImportError` | `pkg.app:h` | the imported module's `h` |
  | `import pkg.sub; pkg.sub.f()` | `unresolved:pkg.sub.f` | `pkg.sub:f` |

  The worker answers `unsupported_target` for these (`python_reach.py:1039`), so each row falls back to replay. This is the same class as round one's F6.
- **H5.** `reach_evidence.py:311-312`: when the phase-start check fails, the result lists only its own rows. A caller needs a second run to see the rest.

### Completeness

- **H6.** `tests/test_reach_evidence.py:210-216` only asserts that a root-transition row appears. No test shows a valid phase-start replacement passing end to end, or an unrelated one being refused. That leaves the first half of C1 untested.
- **H7.** `docs/adopt.html:48` doesn't describe the `transitions` section (`replacement`, `retired`, `phase_base`). It also doesn't say that the released worker loses its proof certificates, which the spec requires. Round one raised the second point too.

## 2. Checked and found true

- **Round-one F1, same-line calls:** dependency positions now include columns (`:192`). Two `helper(x)` calls on one line got the separate positions `[2,2,11,20]` and `[2,2,23,32]`. I found no other way to produce a duplicate obligation key.
- **Round-one F2, retirement while still callable:**
  - A top-level `def` that still exists is refused (`:388`).
  - The probe reports `present` for an alias, a re-exported import, a lambda, a class, a conditional `def` or a module `__getattr__`, and `present` always refuses (`:393`).
  - Dotted roots can't reach this check; they fail earlier with "missing mandatory base root".
- **Round-one F3, same path:** an unchanged replacement kept at the same path is refused unless a console script moves from the old target to the new one.
- **Round-one F4, phase-start override:**
  - If any root doesn't map exactly from `policy_base` to `base`, a separate check of `policy_base..base` runs first and returns early if it fails.
  - That check uses the same anchor, replays, retirement checks and proof judging.
  - The outer run reads `phase_base` from the same evidence that check validated. Its one gap is the rename in F1 above.
- **Round-one F7:** the retirement probe now runs on a copy of the snapshot.
- **Round-one F8:** malformed rows and transitions are now refused with a diagnostic.
- **Matchers tried:** import resolution with the four inputs in H4; console-script equality with extras and whitespace (read only); and `paired_paths` for exact renames, which is correct, but `replacement_anchored` doesn't use it, hence F1.

## 3. Not checked

- No `verify` run end to end, so neither the existing nine tests nor the new ones. That needs `gnd` and scratch Git repos, which plan mode ruled out. F1 is shown only at the `replacement_anchored` level.
- How the probe behaves when the project is also installed in the verifier's own environment. By reading, it can only refuse wrongly, never accept wrongly.
- `build_plugins.py --check`.

The review is also saved in the plan file, `~/.claude/plans/read-users-nikolaosvasiloglou-codex-work-nested-pizza.md`, the only file plan mode let me write. I didn't write `phase-2-r2/review.md`.

VERDICT: CHANGES_REQUESTED
