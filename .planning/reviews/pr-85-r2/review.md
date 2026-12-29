# Review of PR #85, round 2: plugin rename to `dvtp` / `dvtm`

The PR does what it claims for anyone upgrading from 0.1.53, and I found nothing that blocks it. The upgrade tests pass and CI's commit judgment exits 0, run here locally. Upgrades from older releases are still refused, but that was already true at the base, so the rename didn't cause it.

I checked the files the brief names first. `diff.patch` has the SHA-256 the brief gives (`38334337…154f`), and the checkout is at `314499028d90`. Since 8332d46 the PR adds two things: a test in `tests/test_reach_upgrade.py` and four entries in `.devtools/reach-evidence.json`.

## 1. Findings

**F1 (hardening): the replays in the new evidence never run the lines they cover.**
- **Where:** `.devtools/reach-evidence.json:888-955`.
- **What's wrong:** each of the four entries covers lines 247–263 of `reach_upgrade.py`, but the command it replays on both revisions is `build_plugins.py --check`. That command copies the inspector without calling `inspect_project`, and the entries' own text says so. Only the test the text names, `test_enabled_plugin_takes_precedence_over_standalone`, actually exercises those lines.
- **What you'd see:** if those lines were wrong, the replay would still exit 0 with empty output. The record shows packaging is unchanged, not that the behaviour is right. The test it names exists and passes, so the claim holds today; the evidence just doesn't prove it on its own.
- **Reproduce:** read the four `argv` fields. All are `["--check"]`.

**F2 (pre-existing, not caused by this PR): upgrading a vendored copy of the commit checks only works from a few releases.** This limits C2.
- **Where:** `skills/commit-checks/references/upgrade-prior.json:8-13`.
- **What's wrong:** that file lists the `plugin.json` hashes of 0.1.46 and now 0.1.53, but not 0.1.51 or 0.1.52. A 0.1.46 install of the old phase plugin is also refused, on `skills/process-phase/references/discuss.md`.
- **What you'd see:** a project that installed the commit checks with `install.py --prepare-manual` from 0.1.51 or 0.1.52 (either plugin), or from 0.1.46 `dvt-phase`, gets this when it runs `reach_upgrade.py enable` from `plugins/dvtp` or `plugins/dvtm`:
  `exit 2  upgrade refused: .devtools/commit-checks/plugin/.claude-plugin/plugin.json differs from release; preserve and reconcile the local file`
  (or the same message for `.../discuss.md`).
- **Base comparison:** the base's 0.1.53 build refuses the same 0.1.52 and 0.1.46-phase installs in the same way.
- **Reproduce:** the steps of `test_upgrade_from_last_release_before_rename`, with the clone checked out at `plugins-v0.1.52` instead. I ran this as a throwaway script against temporary repos.

**F3 (completeness):**
- **The new test needs local tags:** it clones `--branch plugins-v0.1.53` from the working checkout. In a clone without tags it fails with a git error instead of skipping. CI is not affected, because both jobs use `fetch-depth: 0`.
- **Settings pin an untagged release:** `.claude/settings.json` pins the marketplace to `plugins-v0.1.54`, which doesn't exist on origin yet (the latest is 0.1.53). Until `release_plugins.py tag` is run after the merge, the marketplace in this repo's own settings can't resolve. This is unavoidable, because `dvtm` doesn't exist in 0.1.53, so it is a release step to remember, not a defect.
- **The upgrade docs give no commands:** the README and `docs/adopt.html` say to "refresh the `dvt` marketplace" but don't give the command, and don't give the Codex equivalent either.

## 2. What I checked and found true

**C1: upgrade inspection recognises settings under either name.** True.
- `reach_upgrade.py:254` and `:261-262` accept both `dvtm@dvt` / `dvt-milestone@dvt` and `dvtp@dvt` / `dvt-phase@dvt`.
- The four test cases each reach the expected manual state and reason.

**C2: existing users can move from the old plugin to the new one.** True for 0.1.53, both plugins.
- I reran the new test for `dvt-phase → dvtp` and `dvt-milestone → dvtm`: it reports `evidence_ok`, and every file in the vendored bundle is byte-identical to the new plugin.
- Because the test opens each bundle file's counterpart in the new plugin, a leftover old-name file would also make it fail.
- A 0.1.46 install of the milestone plugin upgrades to `dvtm` and reports `evidence_ok`.
- The limits are in F2.

**C3: version 0.1.54 updates packages, namespaces, settings, CI paths and docs.** True.
- `build_plugins.py --check` exited 0.
- `release_plugins.py status` reports the tree at 0.1.54 and the last release at 0.1.53.
- The marketplace, `.claude/settings.json`, `gates.yml`, `ci_local.sh`, README, `docs/adopt.html`, the agent rewrite rules and `reach_adopt.release_plugin` all use the new names.
- `git grep 'dvt-(phase|milestone)'` outside `.planning` turns up only:
  - intentional mentions: the upgrade docs, the two lookups of the former IDs, and the tests;
  - one stale mention, in the old review notes `.devtools/components/REVIEW.md:39`, which has no effect.

**Tests and gates:**
- With the `gnd` dependency pinned as CI pins it, `pytest tests/test_reach_upgrade.py` gives 29 passed. Without it, 8 fail on `No module named 'gnd'`, which is a setup issue, not a defect.
- Replaying CI's "Judge every pull-request commit" step locally (base runner, `--range 4ab142d..3144990`): every step exited 0, and cumulative reachability reports 4 obligations with 0 missing.

**Standing check (code fitted to its examples):**

| Matcher | Input I tried | Result |
|---|---|---|
| `enabled.get("<id>@dvt")` | All four IDs, plus a project with no settings file | Exact identifiers, so this is the right tool. |
| `"skills/milestone/process-phase" in mapped`, `"process-phase" in key` | Not changed by this PR | Not judged. |
| The `build_plugins.py` agent rewrite regexes | Only the prefix changed | `--check` exits 0. |
| The test's `.replace('"dvtm"', '"dvt-milestone"')` | Test setup only | Not product code. |

None of these broke on a legal input.

## 3. What I could not check

- **The real install flow:** I didn't run `claude plugin uninstall/install` or `codex plugin add` against the marketplace. That would change the user's real installs, and the 0.1.54 tag isn't published yet.
- **The full suite:** I didn't run it. The brief asked for focused tests.

VERDICT: APPROVE
