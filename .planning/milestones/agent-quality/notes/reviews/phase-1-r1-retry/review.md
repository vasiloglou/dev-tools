# Review of phase 1, round r1-retry

I checked the SHA-256 of every file the brief names, and all of them match. The previous round (`phase-1-r1`) produced nothing: its `review.md` is empty and its `run.json` shows `exit: 1`. Its findings ledger has no rows. This round reviewed the diff from `9d8aa4d` to the working tree.

On this machine (git 2.53.0, Python 3.14.4), `pytest tests/test_coders.py tests/test_plugins.py tests/test_sync.py` exited 0 with 210 passed, and `build_plugins.py --check` exited 0. I built every fixture below under `/private/tmp` with `GIT_CONFIG_GLOBAL=/dev/null`, and wrote nothing into the repository.

## 1. Findings

**F1. A git setting makes `check` and `who` stop with exit 2.** `skills/coders/scripts/coders_tool.py:223` and `:265`
- **What is wrong:** both `git log` reads take their records from the custom format, but they do not turn off `log.showSignature`. The spec (section 6, "How it is read") says the settings given on the command mean "no git configuration of the project or the user changes what comes back". This one does.
- **What you would see:** in a repository with signed commits and `log.showSignature=true`:
  - `check` exits 2 with `coders: fatal: invalid object name 'Good "git" signature for a@x with ED25519 key SHA256'`.
  - `who` exits 2 with a `KeyError` on a commit id.
  - Both commands exit 0 on the same repository once the setting is removed.
- **How to reproduce:**
  1. Set up SSH signing in a scratch repository (`gpg.format ssh`, `commit.gpgsign true`).
  2. Make two commits, the second with `--trailer 'Coded-By: codex/m1'`.
  3. Run `git config log.showSignature true`.
  4. Run `check --base HEAD~1` and `who --json`.
- **Fix:** pass `--no-show-signature`, or add `-c log.showSignature=false` to `GIT_CONFIG`.

**F2. `who` depends on the git setting `blame.ignoreRevsFile`.** `coders_tool.py:289`
- **What is wrong:** the `blame` call does not reset the ignore-revs list. Many users set this globally.
- **What you would see:**
  - If the named file is missing, `who --json` exits 2 with `coders: fatal: could not open object name list: .git-blame-ignore-revs`.
  - If the file exists, lines move silently to other commits, so the coder counts depend on the user's own configuration.
- **How to reproduce:** in any fixture, run `git config blame.ignoreRevsFile .git-blame-ignore-revs`, then `who --json`.
- **Fix:** pass `--ignore-revs-file=` (an empty value clears the list).

**F3. The root commit cannot be checked before it is made.** `coders_tool.py:219-223`
- **What is wrong:** `check --all --pending MSG` always runs `git log HEAD`, and on an unborn branch HEAD does not exist yet. The spec gives `--all` to a project that names its coders from the first commit, and C1 claims counted roots and pending changes are covered. The pending root is the combination that fails.
- **What you would see:** exit 2 with `coders: fatal: bad revision 'HEAD'`, where exit 0 is expected when the message has a good trailer and exit 1 when it has none.
- **How to reproduce:** run `git init`, stage a file, write a message file containing `Coded-By: codex/m1`, then run `check --all --pending msg`.

**F4. Some workflow commits that can hold counted code have nobody named to write their trailer.**
- **Where:** I found these by reading the skill text:
  - the phase workflow's pause commit, `wip(NN): pause at NN-MM-T<k>` (`skills/phase/process-phase/references/implement.md:202`);
  - the WIP commit offered in orient (`skills/phase/process-phase/references/orient.md:59`);
  - the `wip:` commit of `dev-handoff`, step 1 (`skills/dev-handoff/SKILL.md:61`), which ships in both plugins.
- **What is wrong:** each can carry half-finished task code, and none of them tells the agent to stamp. The plan (section 2) says "Every commit that changes a counted file has a named writer of its trailer". The spec's table of who writes the trailer omits these sites, and so does test T19 (`test_workflows_locate_the_attribution_gates`).
- **What you would see:** the phase's closing check (`close.md` section 3, `--base <merge-base>`) exits 1 and names the WIP commit. By then that commit is no longer HEAD. The skill says to repair a refusal only "while the commit is still HEAD", and rewriting history is out of scope. That leaves no allowed repair.

**F5. `who PATH` gives an empty answer when run from a subdirectory.** `coders_tool.py:272` and `:325`
- **What is wrong:** every git call runs from the checkout root, so the path is read as relative to the root. Normal git pathspec behaviour reads it relative to where you are.
- **What you would see:** in a fixture with `src/a.py`, `cd src && who --json a.py` prints `[]` and exits 0. It should print the rows for `src/a.py`; `who --json` with no path, from the same folder, does print them.
- **Fix:** pass `--relative`-style handling, or prefix each path with `git rev-parse --show-prefix`.

**F6. Style: two links dangle in the source tree.** `skills/milestone/process-phase/SKILL.md:317` and `skills/phase/process-phase/SKILL.md:157`
- `[coders](../coders/SKILL.md)` points to `skills/milestone/coders/` and `skills/phase/coders/`, which do not exist.
- The links work in both plugins and in both synced layouts, so no user of the plugins would see a problem.

**F7. Completeness: the merge command in `close.md` is never run by a test.**
- O20 asks to "verify the concrete merge command in a fixture". T19 only checks the order of words in `close.md`; it never runs `git merge --no-ff -F MESSAGE_FILE PHASE_BRANCH`.
- I ran it by hand. With a clean merge the trailer was kept and `check --base HEAD^1` exited 0. With a conflict resolved by `git commit --no-edit`, the trailer was also kept and the check exited 0. The command works; it is just untested.

## 2. What I checked and found true

**C1, roots and merges:**
- An untrailered second root brought in by `--allow-unrelated-histories` is refused, and the clean merge that joins it is not counted.
- An octopus merge is reconstructed correctly on a branch, and also on a detached HEAD with no refs left.
- A conflicted merge made with `merge -F` and finished with `commit --no-edit` keeps its trailer.

**C2, line counts and grouping:**
- The counts and `skipped:` totals hold for a non-UTF-8 path that exists only in the git tree, in text output, in JSON, and under `LC_ALL=C`.
- `color.ui=always`, `diff.noprefix`, `diff.relative`, `log.showRoot=false`, `core.quotePath=false` and `diff.mnemonicPrefix` change neither `check` nor `who`.
- The component index lists files only, so a file listed by two components is counted once, under the combined group.

**C3, layouts:**
- The four layouts match section 6. The phase example's `index_script` setting is written to the synced settings file, the milestone example has no pool script and no index, and the plugins' `SKILL.md` text is rewritten to `.devtools/coders_tool.settings.json`.
- The by-hand `check --base d878631` from the plugin copy prints `2 commit(s) checked … 0 refused` and exits 0. That matches the capture in the uncommitted `docs/coders.html`.

**The standing check (matchers fitted to the examples).** None of these produced a breaking input:
- **Installed-mode detection** (`parents[3]/.claude-plugin/plugin.json`): the same convention `coder_pool.py` and `rules_check.py` use.
- **`parse_trailer`'s split on `"; "`**, tried with a doubled space, a trailing `"; "` and a model containing a slash: each is refused or parsed as its grammar says.
- **The blame header pattern**: it is anchored, and the `summary`, `filename` and `author` lines start with a prefix, so it matched correctly with a non-UTF-8 file name.
- **The git version pattern in `changed_paths`**: correct on `git version 2.53.0`, and on the Apple form by reading.
- **The `cli` version-token picker**: it correctly skips `codex-cli` and takes `9.9.9`.
- **`trailer_fields`' split at the first colon**: its key and value come from git's own trailer reader, not a pattern over the message.

## 3. What I could not check

- **The octopus reconstruction with merge drivers or attributes** set in the repository's `.git/config`: the temporary clone does not copy that config, so it could reconstruct a different result. I built no breaking input, so this stays a suspicion.
- **Shallow clones** (for example in CI), for `--remerge-diff`, octopus merges and blame: not run.
- **A git older than 2.36**: checked only through the test's fake `git` that reports 2.30.
- **`who --by component` on the whole of this repository**: skipped for time. I ran only `check`.

VERDICT: CHANGES_REQUESTED
