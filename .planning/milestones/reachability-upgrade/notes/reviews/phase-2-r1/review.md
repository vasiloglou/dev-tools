# Review phase-2-r1: Claude, reviewing the phase 2 diff from `a1db894` to the working tree

All 22 SHA-256 values in the brief match the files I read. I edited nothing in the repository. I built my test projects in scratch directories under `/tmp`, outside the repository.

**C1 is not met.** Preparation does use an isolated clone. But the project's existing files are checked only for the companion files. The policy, the index settings and the generated index files are never checked before they are published.

## Findings

**F1 (blocking): data loss or inability to adopt, depending on what the caller passes.** `skills/commit-checks/scripts/reach_adopt.py:174-184` (`publish`), with `prepare` at `:148-171`.
- **What is wrong:** `prepare` always returns `.devtools/reachability.json` and every index file the writer changed in the shadow. For these files the only guard is `publish`'s caller-supplied `initial`, and nothing defines what `initial` should hold. The shadow is a clone of committed HEAD. Nothing compares the project's working-tree bytes with the bytes the shadow started from.
- **Consequence if `initial` is a snapshot of the project before preparing** (the reading the error message "changed during preparation" implies):
  1. Adopt, commit, then add an uncommitted `"threshold": 50` to the policy and an owner note to `docs/components/modules/demo.md`.
  2. Commit a new source file and re-run `prepare(..., [])` followed by `publish(initial=snapshot)`.
  3. The result is `published ['.devtools/reachability.json', 'docs/components/modules/demo.md']`, and the edits are gone: `threshold kept: None owner note kept: False`.
  4. This breaks "an existing valid policy keeps every original byte" and the spec's dirty-file preservation.
- **Consequence if `initial` is `{}`** (what the tests pass): a project with the 0.1.46 unit committed cannot upgrade. `publish` refuses with `.devtools/commit-checks/plugin/.claude-plugin/plugin.json changed during preparation`.
- **Fix:** the correct preimage is the shadow's HEAD bytes for each name. `prepare` could record and check those itself.
- **Reproduce (run):** scratch scripts `exp2.py` and `exp3.py`, which call the shipped `plugins/dvt-milestone` `reach_adopt`.

**F2 (blocking for some checkouts): identical files refused because of their executable mode.** `reach_adopt.py:145`.
- **What is wrong:** the check compares all three execute bits (`& 0o111`). Git records only the owner's.
- **Consequence:** I installed 0.1.46 with its own `install.py --prepare-manual`, set the unit's modes as a umask of 027 would (0o750), and committed. `prepare` then refused: `.devtools/commit-checks/hooks/pre-commit: reconcile local executable mode`. The bytes are identical to the release. The comparison should be `& 0o100`.
- **Reproduce (run):** `exp.py umask`. The same project with default modes prepares and publishes, and a later inspect shows policy, verifier, worker, index and pr all `present`.

**F3 (inability to adopt): any workflow that mentions `--range` blocks adoption.** `reach_adopt.py:122`.
- **What is wrong:** `b"--range" in raw` is a substring test over the whole YAML of every workflow, not a check for a commit-checks range job.
- **Consequence:** a project's unrelated `lint.yml` with `run: semver --range '>=1.0' 1.2.3` was refused: `manual PR integration required: .github/workflows/lint.yml`. It should have prepared, because no range job of commit-checks exists. The same substring also matches `--range-check` and comments.
- **Reproduce (run):** `exp3.py`.

**F4 (hardening, no data loss):**
- `reach_adopt.py:115-123`: the workflows are walked in unsorted `glob` order. With a stock copy and a custom `--range` job both present, whether `prepare` refuses or proceeds depends on which file comes first. I found this by reading only.
- `prepare` and `publish` do not resolve `project` (`inspect_project` does). Passing `/tmp/...` on macOS, where `/tmp` is a symlink, fails with "expected an in-project path without symlinks". I ran this.

## What I checked and found true

- The project's files and git status stay unchanged until `publish`. A clean repeat publishes nothing, as the tests show and as I re-ran.
- The decline and reconsider path works. Other choices (`standalone`) are preserved, and preparing refuses while the project is declined.
- A modified stock workflow at `.github/workflows/components-check.yml` is refused and keeps its bytes.
- The 0.1.46 stock workflow is byte-identical to the current template, so it is recognised.
- `upgrade-prior.json` holds exactly the 0.1.46 digests of `install.py`, `reach_gate.py` and both `plugin.json` files, which are the delivered files that changed since 0.1.46. An end-to-end upgrade from 0.1.46 prepares and publishes.
- The new `.git` check in `local()` works.
- `delivery_sources` is a behaviour-preserving extraction from `install.deliver`.
- The focused tests ran: 12 passed.

**Matchers tried (the standing check):**

| Matcher | Input | Result |
|---|---|---|
| `b"--range" in raw` | unrelated `semver --range` workflow | false positive (F3) |
| `choice.split("=",1)` / `partition(":")` | script root without a callable | sound; a command containing `=` cannot be a candidate, because the workflow regex allows no arguments |
| `name.isidentifier()` | manual root names | sound |
| `ls-files -mo` over the docs directory | regenerated, modified and deleted index files | correct for my fixtures |

## What I could not check

- **Sync projects with mapped worker and index destinations.** `prepare` always delivers the `plugin/` package, while `install.deliver` does not for sync adoption. I did not build a fixture for this, so it is unverified wiring.
- **The `--previous-release` path.**
- **Phase 3's shadow creation and trial:** they are out of scope, and no command-line entry point exists for `reach_adopt` yet.

VERDICT: CHANGES_REQUESTED
