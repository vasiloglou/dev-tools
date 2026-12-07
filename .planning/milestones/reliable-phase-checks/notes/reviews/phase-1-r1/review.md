<!-- Edited by review_tool.py sanitize: 1 absolute path(s) replaced with <repo> or <home>. The reviewer's words are otherwise unchanged; run.json holds the SHA-256 of the original. -->
I reviewed the phase 1 diff as the brief asks; my verdict is **CHANGES_REQUESTED**. All 159 file hashes in the brief match the files I read. I changed nothing in the repository and ran every reproduction in temporary folders.

## Findings

**F1 — blocking. The two new symlinks break sync for adopters whose dev-tools checkout is behind.** `devtools/dvt-python` and `devtools/toolchain.json` are committed as symlinks. When a checkout is behind its upstream, `sync.py` reads the upstream commit with `read_commit()` (`devtools/sync.py:455`), which refuses symlinks. Sync then delivers the old checkout instead of the release, so adopters never receive this upgrade.
- Reproduced with a checkout one commit behind: `warning: could not read origin/main2 at 560a107 (devtools/dvt-python is a symbolic link); delivering the checkout as it is`.
- Fix: ship regular files that the build generates and checks for drift, or point the examples at `skills/commit-checks/hooks/dvt-python`.

**F2 — blocking. The hand-off doctor rejects the hook line the installer prints, for a unit synced to a custom folder** (`handoff.py:1008, 1017-1019`). It accepts only the legacy `python3 …` line and never checks that this `python3` is 3.11 or newer.
- Reproduced: the installer's doctor reports the hook as present, but the hand-off takeover reports `ok: False`, "not installed in this clone". Its suggested fix uses `python3`, which exits 2 on the 3.9 `python3` here.

**F3 — blocking (a gate exits nonzero).** `tests/test_handoff.py:944` still looks for `python3 <tool> check` in `skills/dev-handoff/SKILL.md`, which the change rewrote. It fails now and passes at baseline.

**F4 — completeness.** `adopt-devtools` and `move-from-gsd` run `.devtools/bin/dvt-python` for `survey`, `compare` and `convert`, before any sync has delivered that file. On a fresh project this fails with "No such file or directory". `sync.py survey --toml` also never adds the launcher mapping, so projects adopted that way lack the path every synced skill now uses.

**F5 — hardening.** If a hook still has the legacy `python3` line and that `python3` is 3.9, doctor says to *add* the new line rather than *replace* the old one. Reproduced: after following its fix, the commit is still refused because the legacy line runs first.

**F6 — completeness. Some commands that agents and users are told to run still say `python3`, and on 3.9 they now exit 2:**
- `install.py:145` and `:165`
- `handoff.py:1008`
- the gate commands in `gates.json`
- the messages in `components_index.py` and `rules_check.py`

**F7 — hardening.** GND identity requires an exact match on the repository URL. An install of the tested commit by SSH URL, with a trailing slash, or with different capitalization reports `unknown` instead of `match`. Every `unknown` gives the same reason, "unverified installation", though the spec asks it to explain why.

**F8 — hardening.** The pin-drift check (`build_plugins.py:214-217`) recognizes only three spellings and needs just one match per file. A stale pin written as `gnd-public.git@<old>` or `GND_REVISION = '<old>'` survives the rebuild, and `--check` still exits 0.

**F9 — completeness. Tests are thinner than the approved cases:**
- **T2:** no test for a too-old interpreter (I ran it by hand: exit 2).
- **T3:** no test for a legacy hook line with an old `python3`.
- **T5:** `uvx --from`, a package without git metadata, and a different `gnd` first on `PATH` are untested. `test_commit_checks.py` and `test_commit_install.py` were not extended as the spec names.
- **T8:** no step showing the local doctor reporting a match.

**F10–F12 — style and nit:**
- The launcher accepts any program that exits 0 (`DVT_PYTHON=/usr/bin/true` exits 0 without running the script).
- `requires-python` in `toolchain.json` is never read; the 3.11 minimum is written into the code.
- The new paragraph in `docs/adopt.html` and `docs/rules.html` sits after the page footer.

## Checked and found true
- **Old Python:** every source script exits 2 on Python 3.9 with "needs Python 3.11 or newer" and no traceback.
- **Launcher:** it refuses a missing, empty or old selection with exit 2. With a valid one it keeps arguments such as `"a b"` and `$x` and passes the exit code through. The plugin copies behave the same.
- **Hook:** the new shell `pre-commit` finds the project root the same way the old Python version did.
- **Reach workers:** they already needed 3.11 before this change, so the new guard costs the project's test environment nothing.
- **Build:** `build_plugins.py --check` exits 0, and rebuilding after a pin change replaces every occurrence in all 13 consumer files.
- **GND identity:** match and mismatch work for a verified installed `gnd`, and a wrapper script gives `unknown`. The passive doctor never starts a custom command.
- **Focused tests:** 170 passed, 1 failed (F3), 5 skipped because GND is absent.

## Could not check
- GND is not installed on this machine, so the GND-dependent tests fail here: `test_reach_gate`, most of `test_reach_upgrade`, and the phase cases of `test_sync`. The ones I re-ran against a baseline export fail the same way there. For the same reason I couldn't run the trusted-base replay end to end.
- Python 3.10, the Linux CI job, Windows symlink handling, and the identity check against a real `uv tool install` of GND.

The full write-up with reproduction steps is in `<home>/.claude/plans/read-users-nikolaosvasiloglou-codex-work-rustling-muffin.md`.

VERDICT: CHANGES_REQUESTED
