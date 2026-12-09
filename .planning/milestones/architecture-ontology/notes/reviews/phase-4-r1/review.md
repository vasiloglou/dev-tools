# Phase 4 review: ontology maintenance — CHANGES_REQUESTED

**Basis.** This is a static review of the packet only; nothing was executed, so each reproduction below is derived from reading the code. Line anchors are post-image numbers computed from the hunk headers. Faults 1, 2 and 4 are conditional on behaviour I could not see, as noted in each.

## Faults

**F1 — Major — Git hook environment leaks into the isolated checkout** (`devtools/ontology_snapshot.py:237-252`)
- `env` copies `os.environ` and only overrides `GIT_CONFIG_GLOBAL`. Under a real `git commit`, hooks inherit `GIT_INDEX_FILE` (and in some setups `GIT_DIR`), so `git -C <checkout> checkout --detach` can write the caller's index or repository instead of the clone's.
- The later `git(view, …)` calls in `snapshot()` inherit the same variables.
- Repro: install the hook command as an actual pre-commit hook and run `git commit -a` from a subdirectory or a linked worktree. Then inspect the index and `HEAD` of the real repository.
- The test never exercises this, because it calls `check.py` directly (`tests/test_ontology_snapshot.py:201-205`).
- Disposition: must fix. Strip the `git rev-parse --local-env-vars` set for every view-directed Git call, keep it for `write-tree` on the root, and add a test driven through `git commit`.

**F2 — Major — `--hook-view` guesses the view instead of receiving it** (`ontology_snapshot.py:341-344`)
- The mode is inferred from whether `git diff --cached` is non-empty, and the range is always `previous["revision"]..HEAD`. The range that `check.py` was given is ignored.
- Repro A: commit a code-only edit that makes evidence stale, stage the repair without committing, then run `check.py --range BASE..HEAD`. The verifier checks the staged repair and exits 0 for a broken committed range.
- Repro B: run `check.py --range A..B` with `B != HEAD`. The verifier checks `HEAD` regardless.
- Both depend on `check.py` running commands in the live working tree; that file is not in the packet.
- The report at line 365 omits the mode and base, so the wrong choice is invisible. The equality assertions at test lines 217 and 241 cannot detect it.
- Disposition: must fix. Pass the mode and range explicitly from the commit check, fail closed on mismatch, and print `view` and `base`.

**F3 — Major — consultation binding can be dropped or forged** (`ontology_snapshot.py:264-274`)
- Line 273 skips the snapshot binding for any falsy `ontology` value. A receipt with `"ontology": {}` or `null` passes as a plain receipt.
- An enhanced receipt's `head` is never compared with `previous["revision"]`, though a search against that snapshot can only have run at that revision.
- A single committed `{"version":1,"head":"<root commit>","hits":[],"query":""}` satisfies every future check. The spec wording arguably allows this, so it needs an owner ruling.
- The only receipt tested is hand-written (test lines 189-191). There is no receipt produced by `components search --record` and no negative case.
- Disposition: must fix the first, second and fourth points; the third needs the owner's decision.

**F4 — Major — the staged view has no continuity check** (`ontology_snapshot.py:342-350`, `:150`)
- For `--staged`, and for `--hook-view` when anything is staged, `base` is `None`. The snapshot revision is never required to be an ancestor of `HEAD`.
- If the previous snapshot has no mappings, line 150 never resolves that revision at all.
- Repro: run `--staged --check-only` on a branch that does not contain the snapshot revision.
- This stands unless `snapshot()` lines 119-146 already enforce ancestry; those lines are not in the packet.
- Disposition: must fix. Apply the same ancestor check as range mode.

**F5 — Medium — two inputs still come from the live filesystem** (`ontology_snapshot.py:355`, `:338`)
- The exporter script is resolved outside the view. On dev-tools, an unstaged edit to `components_index.py` changes the facts for a staged check.
- `--previous` is read live and unauthenticated. If the snapshot is tracked, an unstaged edit that inserts the new mapping makes `changed` false at line 157 and skips ruling and review checks.
- Disposition: fix by resolving an in-repo exporter inside the view and reading or pinning the snapshot from the base commit. Otherwise record it as an owner-accepted limitation.

**F6 — Medium — withdrawal is under-constrained and untested** (`ontology_snapshot.py:173`, `:167`; `components_index.py:1944`)
- "Must cite the preceding mapping" compares only `components`. A withdrawal can rewrite the assertion, responsibility, relation and evidence.
- Outside maintenance, the review binding at line 167 is skipped. The legacy `--output` route accepts a withdrawal with the old `review_sha256` and only a new ruling string.
- No test covers withdrawal or the new `withdrawn` state in the search path.
- Disposition: must fix. Require equality on all fields except disposition, ruling and review digest; refuse or bind withdrawals on the legacy route; add tests.

**F7 — Medium — the test does not exercise what the spec lists** (`tests/test_ontology_snapshot.py:145-244`)
- It covers one same-component rename and one re-review.
- Missing cases: new, extended, cross-component move, withdrawn, shared, and unrelated-edit.
- A code-only refusal is never isolated. A `run("--staged", expected=2)` is needed after line 221, before the mapping changes.
- Symlink refusal, range-base mismatch, and output preservation on refusal under `--range-base --output` are untested.
- Every refusal asserts only exit code 2 (lines 184, 204-205). That is also the argparse usage code and the catch-all at `ontology_snapshot.py:368`, which now includes `AttributeError`, so a refusal can pass for the wrong reason.
- Disposition: must fix. Add the cases and assert the stderr reason.

**F8 — Low — review artifact format** (`ontology_snapshot.py:204`; `docs/components.html:287-288`)
- Exact-equality matching makes the artifact a pure function of the mapping, with no room for reviewer-supplied content. Phase 5 authentication will need a format break.
- The docs do not describe `devtools-ontology-review/1` or `disposition`, so a user cannot produce a passing artifact without reading the source.
- Disposition: document now; revisit the format before Phase 5.

**F9 — Low — smaller issues**
- `GIT_CONFIG_GLOBAL` is nulled for the clone and checkout only (`:237`). Later `git()` calls see the global config, so a global `autocrlf` or filter setting can make the clean check fail falsely.
- The staged `revision` in the report is a synthetic commit that varies with inherited `GIT_AUTHOR_*` and `GIT_COMMITTER_*` and disappears with the temporary directory (`:245-250`).
- `--consultation` is silently ignored outside maintenance (`:328`).
- Disposition: follow-up.

## Not verifiable from this packet
- `skills/commit-checks/scripts/check.py`, which decides F2.
- `snapshot()` lines 119-146 and 179-190, covering ancestry and history retention for withdrawals.
- `mapping_state` lines 82-111, which decide whether a byte-identical move into a different component is caught.
- Generated documentation copies.
- The direct, orchestrated and resumed route reports and false-refusal thresholds, which are in the excluded trial results.

## What holds up on reading
- The `-z` rename parsing accepts only `R100`.
- `mechanical_move` allows path substitution only.
- View reads refuse symlinks.
- Range mode binds the base to the snapshot revision with an ancestor check.
- Changed mappings need a new ruling and a digest-bound artifact.
- Publication stays atomic.

**CHANGES_REQUESTED**
