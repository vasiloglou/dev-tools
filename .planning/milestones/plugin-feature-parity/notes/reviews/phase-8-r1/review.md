**Phase 8 review (`phase-8-r1`): one reproducible defect in the new reach-adoption path, two lesser findings, and none of the three claims refuted for the pinned baselines.**

All 50 SHA-256 values in the brief match. I worked read-only on the repository: reproductions ran in self-deleting temp directories outside it, and `git status` is unchanged at `3ace0a69`. Plan mode was active, so I wrote no plan file; the brief's output is this reply.

## 1. Findings

**F1 (completeness). `skills/commit-checks/scripts/reach_adopt.py:299` (same line in both plugin copies).**
- **What is wrong:** `previous_bundle` accepts an old bundle only when its manifest name is literally `dvtp` or `dvtm`. `check.py:128` maps the legacy names `dvt-phase` and `dvt-milestone` to those providers, so the wrong-provider refusal fires for them, but the new recovery branch never does.
- **Consequence:** a project carrying an unmodified 0.1.53 bundle that switches provider cannot complete `enable`, even with `--previous-release` pointing at the exact old installation. The documented recovery in `skills/commit-checks/SKILL.md` and `docs/adopt.html` fails. The refusal writes nothing.
- **Reproduce:**
  1. Extract `plugins/dvt-phase` from `plugins-v0.1.53` and run its `install.py --root <project> --prepare-manual` on the `test_reach_upgrade.py` project fixture.
  2. Add `.planning/STATE.md` and apply routing from current `dvtm` with `--workflow phase --codex plugin --codex-provider dvtm`; commit.
  3. Run `reach_upgrade.py enable --target <base> --root demo --previous-release <old root>`.
- **Result:** exit 2, `commit checks: wrong provider dvtp; use dvtm`, tree unchanged. It should have exited 0, as the control does: a 0.1.54 `dvtp` bundle switched to `dvtm` exits 0 with `ok=True`. `dvt-milestone` switched to `dvtp` fails the same way.
- **Fix direction:** apply the same name map as `check.py:128` before the membership test.

**F2 (hardening, documented limit). `skills/workflow-routing/scripts/setup.py:211-216` with `hook_setup.py:216`.**
- **What is wrong:** an interrupted replacement can only be completed forward, and only with the new installation's original bytes. There is no way back to the old binding.
- **Consequence:** if the new plugin changes between the interruption and the retry (a plugin update, say), every command refuses and routing stays unusable until someone restores the bytes or edits the receipt by hand.
- **Reproduce:** use the `replacement()` fixture, raise `OSError` on the `.devtools/workflow-routing.json` write, then append a line to the new plugin's `prompt.py`.
- **Result (all exit 1, tree unchanged):**
  - retry with the same request: `rerun interrupted apply with the original delivery options and bytes`;
  - ordinary apply from the old installation: `interrupted provider change; retry with the original --replace-provider request`;
  - reverse request `codex dvtm dvtp`: `expected dvtm, but the saved provider is dvtp`;
  - `doctor` and `resolve`: `retry apply`.
- **Context:** the docs do say to retry with identical installation bytes, and ordinary interrupted transitions behave the same way.

**F3 (completeness, pre-existing). `skills/commit-checks/references/upgrade-prior.json` and `reach_adopt.py:163`.**
- **What is wrong:** the catalog covers 0.1.53 to 0.1.66 but not the pinned 0.1.96 baseline, nor 0.2.0. The 0.1.96 case is run below; for 0.2.0 I only checked that the digests of its `check.py`, `install.py`, `review_tool.py` and `setup.py` are absent from the catalog.
- **Consequence:** an unmodified 0.1.96 project upgrading with the same provider is refused unless `--previous-release` is supplied, and the message blames a local edit. Every positive reach case in the new tests passes the previous release, so they do not show this.
- **Reproduce:** 0.1.96 `dvtp` bundle, phase workflow, current `dvtp`, `enable --target <base> --root demo`.
- **Result:** exit 2, `.devtools/commit-checks/scripts/check.py differs from release; preserve and reconcile the local file`. With `--previous-release` it exits 0.
- **Context:** `docs/adopt.html` says to keep a copy of the previous installation, but the new `SKILL.md` paragraph mentions `--previous-release` only for a provider switch.

## 2. Checked and found true

- **Focused tests:** the 75 cases selected by `-k "parity_upgrade or upgrade_prior or supported_releases or edited_verification"` across the four named modules exited 0. `build_plugins.py --check` exited 0.
- **C1, missing success case:** the tests take `enable` on a switched provider only to a refusal, then call `prepare` directly. I ran `enable --previous-release` with the existing policy to completion from 0.1.96 in all four workflow and provider cells: exit 0, `ok=True`, `evidence_ok=True`.
- **C1, two-client legacy project:** a 0.1.111 project with both clients on unbound `dvtp`, moving Codex only to `dvtm`.
  - Preview left the tree unchanged and apply exited 0.
  - The result was `providers={codex: dvtm, claude: dvtp}` with the guard kept and text outside the managed section kept.
  - `doctor` exited 0 from both installations and the ordinary preview showed no diff.
  - The old provider's ordinary apply was then refused with `wrong provider dvtp`, tree unchanged.
- **C2 and C3:** I found no misbinding and no write before a refusal in any probe; every refusal above left the snapshot identical.
- **Catalog digests:** all four added digests trace to released Git objects (0.1.58, 0.1.60 and 0.1.67–0.2.0 catalogs, and the `verification-selection.md` shipped through 0.2.0).

Matchers tried for the standing check:

| Matcher | Input | Result |
|---|---|---|
| `previous_bundle` literal provider names | 0.1.53 `dvt-phase` and `dvt-milestone` manifests | F1 |
| `check_prior_guidance` exact-render comparison | renderer at 0.1.110, 0.1.111, 0.2.0 and `origin/main`; extra text outside the section; two-client legacy | Renderers are hash-identical; all accepted |
| Catalog digest membership | 0.1.96 and 0.2.0 files | F3 |
| New regex, split or slice over structured text | the diff, by reading | None added |

## 3. Not checked

- Live Codex or Claude Code sessions loading the hooks after a rebinding.
- The other selected gates: hooks, guard, plugins, toolchain, commit-checks and own-index test modules, the strict component index checks, the staged check, the reach gate with `$P` and `$N`, and the parity-base build check.
- Projects set up by the unreleased 0.2.1 to 0.2.12 trees.
- Hand-off and sync beyond the existing tests; their source is unchanged in this diff.
- Symlinked or out-of-tree settings files against the new apply-time input recheck; I only read that code.
- Any platform other than macOS.

VERDICT: APPROVE
