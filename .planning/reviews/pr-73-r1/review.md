# Review of PR #73 (`pr-73-r1`)

The diff's SHA-256 matches the brief (`2b69480…b888`), and the checkout is at `9077c721`.

## 1. Findings

**F1 (hardening): the level 3 hand-off steps need GND 0.7.0 or later, but the readiness checks still pass GND 0.6.0.**

- **Where:** `skills/dev-handoff/SKILL.md:93-95` and `skills/dev-handoff/references/handoff.md:235-236` (and their plugin copies) now point users to GND's `gnd-populate` skill. The version checks were left at 0.6.0:
  - `skills/commit-checks/scripts/check.py:153-155` accepts any release `>= 0.6.0` and its message says "GND 0.6.0 or later required".
  - `skills/adopt-devtools/SKILL.md:134` still tells adopters "GND 0.6.0 or later".
- **What goes wrong:** `gnd-populate` is not in GND 0.6.0. I listed the upstream tree at each revision:
  - `v0.6.0` has only `src/gnd/skills/gnd-extract/SKILL.md`.
  - `v0.7.0` and `391db8de` also have `gnd-populate/SKILL.md`.

  So a machine that installed the pin the docs gave before this PR (GND 0.6.0) gets `ok: true` from `install.py --doctor` and the hand-off doctor. Then, at step 3 of a level 3 hand-off, the agent is told to use a skill that GND does not have.
- **How to reproduce:**
  - `tests/test_commit_checks.py:148`, mode `new`, reports a stub printing `gnd 0.6.0` as OK.
  - `gh api repos/vasiloglou/gnd-public/git/trees/v0.6.0?recursive=1 | grep gnd-populate` finds nothing.
- **Fix:** raise the floor to 0.7.0 in `check.py` and in the adopt-devtools text, or say in the hand-off reference that `gnd-extract` still works on 0.6.0.

**F2 (style, no observable consequence):** some text still names 0.6.0 even though 0.7.1 is now the tested pin:
- `skills/components/references/rules.md:179` ("In GND 0.6.0 the positive `antecedent` atoms…").
- The capture captions in `docs/components.html:284` and `docs/phase.html:195`.
- The caption under the install block in `docs/rules.html`, which still says "Install 0.3.1 from its git tag". This one was already stale before the PR.

## 2. What I checked and found true

- **C1 (pin) is met.**
  - `git grep` finds 24 `gnd-public@` references outside `.planning`, and every one is `391db8dea8f0fd488d1e07fce7fae34d3579bb52`. That covers `gates.yml` (both jobs), `ci_local.sh`, `CONTRIBUTING.md`, the docs, both delivered example workflows, the example TOML, `check.py` and `rules.md`. No `v0.6.0` or `4fa91552` pin is left.
  - Upstream, `git ls-remote` shows `391db8de` is the current tip of `main`. Its `pyproject.toml` says `version = "0.7.1"`.
  - There is no `v0.7.1` tag upstream, so pinning to the commit hash is the only stable reference.
- **C2 (plugins) is met.**
  - `build_plugins.py --check` exited 0.
  - Both `plugin.json` files and `PLUGIN_VERSION` say 0.1.25.
  - `release_plugins.py status` reports "0.1.25 is ready", with the last release at 0.1.24.
- **C3 (hand-off workflow) is met in the text.**
  - GND 0.7.1 ships a `gnd-populate` skill. Its "Document to population" step follows the `gnd-extract` procedure and sidecar contract.
  - GND's `extract/manifest.py:175` requires `skill: Literal["gnd-extract"]`. So keeping `"skill": "gnd-extract"` in the sidecar is correct even when the work is done through `gnd-populate`.
  - `handoff.md` explicitly overrides gnd-populate's default file name (`extracted.population.json`) with the branch-named `.population.json` files.
- **C4 (fresh-clone test) is met.**
  - GND 0.7.1 accepts both `ExtractionSidecar` (schema v1) and `ExtractionSidecarV2` (schema v2 plus `feedback{unplaced, stretched}`). The fixture's v2 shape matches `extract/feedback.py`.
  - `gnd verify` really reads and validates the sidecar (`export/verification_service.py:229-270`: an invalid sidecar is an ill-formed extraction), so the parametrisation actually tests something.
  - `pytest -k fresh_clone` gave 2 passed with GND 0.7.1 installed.
- **Focused tests:** `test_ci_local`, `test_commit_checks`, `test_phase_branch_rules`, `test_phase_trial_rules`, `test_search_rules` and `test_handoff` gave 170 passed.
- **Standing check (code fitted to its examples):** the only new matcher is in `tests/test_ci_local.py:48`, a regex over `gates.yml` that requires a 40-hex commit pin.
  - If I give it a tag pin (`@v0.7.1`) or a single-quoted pin, `findall` returns `[]` and the assert fails. That is what the test is meant to do: it forces a commit pin in double quotes.
  - The substring check `pip install "{pin}"` also matches `python -m pip install "…"` in `components-check.yml`. I found nothing to report.
  - The `check.py` version regex was not changed by this PR.

## 3. What I could not check

- I did not run the full CI suite or the Linux/podman jobs. Per AGENTS.md, only focused tests were in scope.
- I did not do a real level 3 hand-off with an agent running `gnd-populate` end to end. I only checked the skill's text and the sidecar schema.
- I did not run any GND below 0.7.1 against the v1 fixture. The claim that v1 still verifies under 0.6.0 comes from reading the code.

VERDICT: CHANGES_REQUESTED
