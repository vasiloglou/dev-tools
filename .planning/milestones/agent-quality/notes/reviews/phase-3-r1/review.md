# Review phase-3-r1: the `coders versions` cadence (43a691d to feb3083)

I found three hardening problems, each of which makes `versions` exit 2 with no table. When that happens the owner is never asked the question. I found no case where the table shows a wrong date. I also found no case where it labels a role or a version wrongly when the configuration is in the shapes the tests use.

All 32 SHA-256 values in the brief match, and HEAD is `feb30836dccd`. This session was read-only (plan mode), so I wrote no fixture files. I tested the code in memory instead: I imported the modules and swapped out the stamp path, the version probes and the role lookup. Anything I only read is marked as such.

## 1. Findings

**F1 (hardening): one unusual model name aborts the whole table.** `skills/coders/scripts/coders_tool.py:599`
- **What is wrong:** each row's model must match the commit-trailer `MODEL` grammar. `coder_pool.py` does not check model names, so a pool can hold one that fails it. For example, `[coders.claude] model = "sonnet[1m]"` is a 1M-context model name that `claude --model` takes.
- **What you would see:** the command raises `invalid tool or model in version role configuration` and exits 2. Nothing is printed, including the driver and reviewer rows. The check runs inside the probe loop, so the probes for earlier rows have already run.
- **Reproduced in memory:** with roles `[driver claude, coder claude/sonnet[1m]]`, `versions(..., due=True)` raised. The probe log was `[['claude','--version']]` and stdout was empty.
- **What it should do:** show the table, either leaving that one row's model as it is or marking it.

**F2 (hardening, plausible, read only): linked worktrees fail on Git older than 2.36.** `coders_tool.py:526`
- **What is wrong:** `stamp_path` runs `git worktree list --porcelain -z`, and the `-z` flag arrived in Git 2.36. On older Git, for example Ubuntu 22.04's 2.34, `git` rejects the flag. `git()` turns that into a ValueError.
- **What you would see:** in any linked worktree without its own stamp, every `versions` call exits 2, including `--answered`. Linked worktrees are how Claude Code runs this very session.
- **Why it matters:** the spec says to "reuse the pool's linked-worktree rule". The pool's `local_config_path` (`coder_pool.py:338`) uses `rev-parse --git-common-dir`, which works on old Git. The new code is a second, different matcher.
- **Not run:** I could not test old Git here; the local version is 2.53.

**F3 (hardening, read only): a failing helper drops every row.** `coders_tool.py:567`, `:575` and `:136-139`
- **What is wrong:** a non-zero exit from `coder_pool.py show --json` or `review_tool.py reviewer` raises `X exited N`, and the whole command exits 2. The pool exits with an error on configuration it rejects, such as a non-table `roles` or bad `accounts`. The reviewer helper raises `Stop` when the reviewer is `auto` and no driver is known.
- **Reproduced in memory:** with `CLAUDECODE` and `CODEX_*` unset, `pick_reviewer(driver=None)` raised `Stop`. So a plain `coders versions` run from a terminal, or under Gemini, exits 2.
- **Why it matters:** the spec says "A missing pool leaves the driver and reviewer visible", but a broken pool does not. The four workflow entry points always pass `--driver`, which limits the reviewer half of this to manual runs.

**F4 (style, read only):** in a bare repository with worktrees, the first worktree entry is the bare directory. The stamp would then go to `repo.git/.devtools/coders.local.json`, while the pool's rule points to `repo.git/../.devtools/`. This is a second difference from the rule the spec says to reuse; the answer is still shared correctly.

**F5 (style):** when the configured coders are not on PATH, the Claude fallback appears as an ordinary `coder` row. Nothing marks it as the fallback, so the owner cannot tell it from a configured Claude coder.

## 2. What I checked and found true

- **C1, cadence:** checked in memory against `read_answer` with today = 2026-11-29.
  - A stamp aged 13 days stays silent. Exactly 14 days is due, and a missing stamp is due.
  - `--due` with a fresh stamp returns 0 before any role lookup or probe.
  - A future date, an unpadded date, wrong types or invalid JSON give exit 2 with the cause.
  - `--answered` writes atomically in the same directory and needs no valid earlier stamp.
  - A linked worktree reads and writes the main checkout's stamp unless it has its own, and the committed test covers this. A main checkout with a separate Git directory resolves to itself.
- **C2, role rows:**
  - `configured_coders` is built from the configured candidates before PATH filtering, with the same model order the pool uses (coder, then the `[tools]` table).
  - Driver rows claim no model (`session`).
  - The reviewer row reads as `opus`/`built-in` or `default`/`built-in`. An explicit setting becomes `configured`, read from the same `SETTINGS_FILE` that `load_settings` uses.
  - Account names and environment are never copied into rows.
- **C3, probes only:** each unique tool runs only `TOOL --version` and `npm view PKG version`, both with a timeout. Failures, timeouts and non-zero exits give `unknown`, and `--no-latest` skips npm. The update command is only a string; nothing installs or updates.
- **Real CLI output:** `claude` (2.1.322), `codex` (0.172.0) and `gemini` (0.61.0) all parse correctly. All three are npm-global installs here, so the suggested `npm install -g` command fits.
- **Standing check, matchers I tried:**
  - Version token (`split` + `VERSION`): parses `0.9.0-nightly.20261129` correctly. `v0.9.0` and ANSI-wrapped output give `unknown`. A stdout that printed an "Update available 2.1.330" line first would return 2.1.330. None of the three real CLIs does that, so this is style only.
  - `MODEL` on role models: broken by `sonnet[1m]` (F1).
  - Worktree porcelain `line[9:]`: correct under `-z` (F2 is about Git versions).
  - `CODEX_` prefix detection: the same rule `review_tool` uses.

## 3. What I could not check

- I made no on-disk fixtures, real worktrees or bare repositories, because the session was read-only. F2 and F4 are reasoned from Git's documented behaviour.
- I did not run Git older than 2.36.
- I did not run the full test suite or `build_plugins.py --check`.

VERDICT: CHANGES_REQUESTED
