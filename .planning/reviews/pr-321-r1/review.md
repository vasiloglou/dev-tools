# Review of PR 321 (round pr-321-r1)

Both brief files match their SHA-256, and the checkout is at head `06200d91`. The saved patch differs from `git diff base..head` only in the abbreviation length of the `index` lines, and it reverses cleanly on HEAD.

I ran no tests and no project code. I hashed files, recomputed digests with small standard-library snippets of my own, read the GND 0.8.0 source installed on this Mac, and made read-only queries to GitHub (`git ls-remote`, `gh pr view`, `gh run view`, `gh variable list`, `gh release view`).

All six claims hold on the bytes. The findings are two gaps in proof and two minor notes; none is a defect in the diff.

## 1. Findings

**F1. No hosted run has installed or used the new GND pin (missing proof).**
- Where: `.github/workflows/gates.yml:84` and `:203`.
- What: run 52241583689 at this head ran only "Phase checks", which has no GND step. "Plugin checks", "Commit checks", "Manual PR checks" and the matrix were skipped. That is by design, since the manual checks are dispatched by the owner.
- Consequence: `uv tool install --python 3.14 …@cec8cc36`, `ci_local.sh parity`, `ontology_admission.py start` and `check.py --range` are backed only by the PR body's statement about beast-3. No log of those runs is saved in the repository. A failure would first appear on the next manual dispatch, possibly on a later PR.
- Reproduce: `gh run view 52241583689 --json jobs`. To close it, dispatch `gates` with `pr_number=321`.

**F2. C4 is proven only as self-consistency (missing proof).**
- Where: `skills/coders/references/gnd-decisions.json:22-24`.
- What: the manifest's `revision`, `evaluator` and `sha256` can be written without GND. `tests/test_release_plugins.py:367-376` does exactly that as a stand-in for a compile. `build_plugins.py --check` accepts a current manifest without calling GND (`devtools/build_plugins.py:417-419`).
- Consequence: nothing saved shows that GND 0.8.0 itself returned `false→false, true→true` for both tables. If it answered differently, the shipped `usage_accounting.py` tables would be wrong and no automatic check would notice.
- Reproduce on beast-3 with GND at `cec8cc36`: in a scratch copy, change `revision` in the manifest, run `build_plugins.py`, and compare the rewritten manifest with the committed bytes. I only read this.

**F3. The marketplace pin and the toolchain pin now name different GND revisions (hardening, low).**
- Where: `.claude/settings.json:7` against `CONTRIBUTING.md:13`.
- What: the released 0.3.9 `check.py` carries `GND_REVISION = a3d23770…`, while contributors now install `cec8cc36…`.
- Consequence: the released plugin's `install.py --doctor` prints `revision mismatch (tested a3d2…, observed cec8…)`. It does not refuse: `ok` comes from the version test at `skills/commit-checks/scripts/check.py:519-524`, and I found no code that acts on `mismatch`. This lasts until 0.3.10 is released and the ref moves.
- Read only.

**F4. Leftover `0.7.4` labels in test stubs (style).**
- Where: `tests/test_toolchain.py:87, 156-168`.
- What: fake `gnd` stubs still print `0.7.4` and `v0.7.4`. The assertions do not read the version, so there is no observable consequence.

## 2. What I checked and found true

| Claim | Result | Evidence |
|---|---|---|
| C1 | Met | No occurrence of `a3d23770` in tracked files outside `.planning`. All 26 `gnd-public@…` pins are `cec8cc36…`. The only `0.7.4` left is F4. `refs/tags/v0.8.0^{}` on gnd-public is `cec8cc36…`, and the release is published. |
| C2 | Met | `refs/tags/plugins-v0.3.9^{}` on origin is `e7535bf4…`, the ref in `.claude/settings.json:7`. That commit has `PLUGIN_VERSION` 0.3.9, and the release is published. The old ref `8ba0e795` appears nowhere else. |
| C3 | Met | `PLUGIN_VERSION` and both `plugin.json` files say 0.3.10. The source and plugin copies of `check.py`, `phase_tool.py`, `usage_accounting.py`, `components-check.yml` and `toolchain.json` hash identically. The hosted steps "Compare plugin exports with the trusted merge base" and "Check generated plugins" succeeded at this head. |
| C4 | Met statically (see F2) | The manifest differs from base only in `evaluator`, `revision` and `sha256`. `evaluator` equals the hash of `rules_check.py`. Both `model` digests equal the files in `.devtools/gnd-decisions/`. I recomputed `sha256` with the `fingerprint` form and it matches. Both tables in `usage_accounting.py:22-23` are unchanged. |
| C5 | Met | Every refreshed pin matches its file: `plugin_parity.py` and `cells.json` (in `ci_local.sh`, `release_plugins.py`, `CASE_SHA256`), `gates.yml` (`WORKFLOW_SHA256`), `check.py` (the four workflow copies), `phase_tool.sha256`, and all six changed `documents.json` rows. No old SHA-256 of any of the 59 changed files remains in tracked files. The six changed `source_sha256` rows in `verification.json` are the six components whose Python source changed. The hosted "Check the component index" step succeeded. |
| C6 | Met | The 21 exclusion roots are identical at base and head, and the PR adds or deletes no file. Both `ruling_sha256` values match their files. I recomputed both `inventory_sha256` values with the reader's formula and they match. The new `scope.json` digest `d709044b…` is in the repository variable and in this clone's approval. |

**GND 0.8.0 contract, by reading the installed source.** `Requires-Python` is `>=3.11`. Report schema versions 15, 16 and 17, `gnd-guarded-cases/1` and `gnd-rule-edition-comparison/1` are still emitted. The flags `--rule-ids`, `--baseline-model`, `--guarded-diagnostics` and `--guarded-cases` still exist. These are what `rules_check.py:89-95` and `:500` accept.

**Standing check.** The diff adds or changes no matcher, split, slice or branch; every change is a literal, a digest or prose. I built no breaking input because there is no changed code to feed one to. One style note: the pins in `examples/prove-lending/README.md:16` and `generate.py:10` are edited by hand, and I found no test tying them to `toolchain.json`. `tests/test_gnd_application.py:452-456` does guard the other two hand-edited pins.

**GND-first.** No public outcome changes. The decision owners are the two unchanged models, and the manifest rule at `build_plugins.py:336` is satisfied by the updated manifest.

## 3. What I could not check

- Any behaviour that needs execution: GND 0.8.0 verdicts on the shipped rule examples, parity, commit replay, the lending replay and the focused pytest cases. The brief forbids running them here, and no beast-3 output is saved.
- Whether GND 0.8.0 with the `synth` extra installs on Python 3.14 on the hosted runner (F1).
- Why the index check succeeds in the hosted job without the scope approval being set there. I did not trace that path. It predates this PR.
- The upgrade route for a consumer on 0.3.9. `upgrade-prior.json` does not list the 0.3.9 `components-check.yml` or `check.py`, so the upgrade relies on the plugin bytes or `--previous-release`. That design predates this PR and I did not exercise it.

VERDICT: APPROVE
