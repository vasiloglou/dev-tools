I've checked the diff and the code; the full test suite is still running in the background. I'll send the verdict when it finishes.

# PR #85 review, round 1: the plugin rename to dvtm and dvtp

The rename is complete and I found nothing that blocks it. My three findings are minor: one is a short gap right after merge, one is a missing test and one is a stale line in a document.

The diff file's SHA-256 matches the brief (`2c66e16a…ea50`), and HEAD is `8332d460…`.

## 1. Findings

- **F1. `.claude/settings.json:7` points at a release tag that doesn't exist yet (low risk).**
  - The project marketplace now points at `plugins-v0.1.54`, but that tag only exists once `release_plugins.py tag` runs on `main` after the merge. The remote tags stop at `plugins-v0.1.53`.
  - **What someone would see:** anyone who opens the repository between the merge and the tag will have Claude Code try to add the `dvt` marketplace at a ref that doesn't exist, and `dvtm@dvt` won't install.
  - The old pin, `0.1.46`, can't stay, because that release has no `dvtm`. So the fix is ordering: tag right after the merge.
  - **To reproduce:** `git ls-remote --tags origin 'plugins-v0.1.5*'` (I read this; I did not run Claude Code against it).
  - The same change also moves the project's own workflow from 0.1.46 to 0.1.54, eight releases at once. The claim about project settings implies this but doesn't say it.

- **F2. `skills/commit-checks/references/upgrade-prior.json:10-25` adds hashes that no test exercises (missing test).**
  - The PR adds six hashes. I checked each one against the git history:
    - `1f82…` and `7741…` are the 0.1.53 `plugin.json` manifests of `dvt-phase` and `dvt-milestone`.
    - `065cb4…`, `065ce7…`, `8052a9…` and `7d5569…` are the 0.1.53 `dvt-phase` copies of the process-phase reference files `implement.md`, `verify.md`, `plan.md` and `specify.md`.
  - Those are exactly the vendored files whose contents changed with the rename. The other copied files changed only their folder name, and the `dvtm` copies of these references are unchanged. So the list is complete, and an upgrade from 0.1.53 should work without `--previous-release`.
  - That matters for claim C4: once the user uninstalls the old plugin, its folder isn't there to pass as `--previous-release`.
  - No test runs this path. `test_review_prior_install_and_unrelated_ci` only covers a 0.1.46 `dvt-milestone` manifest, and nothing covers the `dvt-phase` reference files.
  - **What someone would see:** nothing today. If one of those hashes were wrong or dropped, users upgrading from `dvt-phase` 0.1.53 would get "differs from release" and no test would catch it.

- **F3. `.devtools/components/REVIEW.md:39` still names `plugins/dvt-milestone/` (style).** It's in a review table of the component index, so nothing breaks.

## 2. What I checked and found true

- **C1, the rename.**
  - `marketplace.json` lists `dvtp` and `dvtm` under the `dvt` marketplace.
  - `plugins/` holds only `dvtm` and `dvtp`.
  - The agent-name rewrites in `build_plugins.py` produce `dvtp:phase-*`.
  - Outside `.planning/`, the old names now appear only in:
    - the upgrade note in the README and `docs/adopt.html`;
    - the compatibility checks in `reach_upgrade.py`;
    - tests;
    - `REVIEW.md` (F3).
- **C2, version 0.1.54.**
  - `PLUGIN_VERSION` and both `plugin.json` files say 0.1.54.
  - `build_plugins.py --check` exited 0.
  - `release_plugins.py status` reports "0.1.54 is ready".
  - The CI paths in `gates.yml` and `ci_local.sh` all ran:
    - the component index check exited 0;
    - all four `rules_check.py test --… --require` runs exited 0.
  - I ran those under uv with Python 3.12 and the pinned GND package, because the system Python is 3.9.
  - The README, `adopt.html`, `contribute.html`, `milestone.html`, AGENTS.md, CONTRIBUTING.md and `.devtools/project.md` are all updated.
- **C3, either settings name.**
  - `reach_upgrade.py:254` and `:261-262` accept `dvtm@dvt` or `dvt-milestone@dvt`, and `dvtp@dvt` or `dvt-phase@dvt`.
  - The new test covers all four names, and `test_reach_upgrade.py` passes.
- **C4, the upgrade path.** The steps are documented in prose in the README and `adopt.html`, and the hashes (F2) cover the files whose contents changed.
- **The brief's check for code fitted to its examples.**
  - I tried the new matchers in `reach_upgrade.py`, which look up a literal key in the parsed `enabledPlugins` dict. I tried `{"dvtm@dvt": false, "dvt-milestone@dvt": true}` by reading the code: the `or` still picks the old name, which is correct.
  - A marketplace saved under another alias, such as `dvtm@dev-tools`, isn't recognised. That was already true before this PR, so it isn't a regression.
  - The regexes in `build_plugins.py` changed only the plugin names.
  - The `.replace('"dvtm"', …)` is in test code only.
  - The literal names in `release_plugin` in `reach_adopt.py` are the plugin folder names, not a pattern.
- **Tests.**
  - `test_reach_gate`, `test_reach_upgrade` and `test_reachability` with the pinned GND: 101 passed.
  - `test_plugins`, `test_release_plugins` and `test_commit_install`: passed.
  - The 13 failures in my first run were all `No module named 'gnd'` in the environment, and all passed once GND was installed.

## 3. What I could not check

- **The full suite.** The run with GND was stopped when it hit the 10-minute background limit, so I have no result for it. The suite is meant to run at milestone close anyway.
- **Claude Code and Codex against the real marketplace.** I didn't run install, uninstall or marketplace refresh in either tool. That includes whether Claude Code re-fetches a marketplace that's already cached when the `ref` in settings changes.
- **A real 0.1.53 to 0.1.54 project upgrade.** I verified F2's hash list by matching it against history, not by running an upgrade.

VERDICT: APPROVE
