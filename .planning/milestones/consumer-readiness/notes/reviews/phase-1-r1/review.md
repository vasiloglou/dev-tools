## 1. Findings

All reproductions start from the corpus baseline C1, built with `feature_project` and `feature_handlers` in `tests/test_commit_install.py`, case 1. Each was run through the real launcher with `--doctor --features --root PROJECT --target HEAD --harness CLIENT --inspect-local [--delivery-root DELIVERY] --json`, with one change applied. Line numbers are in `skills/commit-checks/scripts/` unless a path is given; both plugin copies are byte-identical.

**F1. A hook Git will never run is reported as configured, exit 0** — `install.py:300-302`, used at `install.py:419-424`
- **Wrong:** `feature_git` forces `GIT_CONFIG_GLOBAL=/dev/null` and `GIT_CONFIG_NOSYSTEM=1`, so `hook_setup` never sees a user-level or system-level `core.hooksPath`.
- **Reproduce:** C1, sync, codex, phase.
  1. `git config --local --unset core.hooksPath`.
  2. Write an executable `.git/hooks/pre-commit` containing `#!/bin/sh` and the exact manual line `./.agents/skills/moved/commit-checks/hooks/dvt-python .agents/skills/moved/commit-checks/scripts/check.py --root . --staged || exit $?`.
  3. Point the user's global Git config at `[core] hooksPath = <some other directory>`.
- **Actual:** all nine rows configured, exit 0, although `git rev-parse --git-path hooks` in that environment returns the global directory.
- **Expected:** a hook row that is not configured, and exit 1.
- **Consequence:** on the same checkout and environment, legacy `install.py --doctor --passive` prints `"commit hook", "ok": false, "detail": "existing Git hooks at …/global-hooks"`. The spec's "effective executable hook for this worktree" and T4's "compare the shared facts against readiness" both fail.

**F2. The index row cannot see a missing module page in a catalog the project's own generator writes** — `install.py:348-357`
- **Wrong:** module pages are found by the regular expression `\]\(([^)\n]*?\.md)\)` over `COMPONENTS.md`. Only the fixtures contain such links; this repository's `.devtools/components/COMPONENTS.md` has none. The fallback globs `modules/*.md` and accepts whatever is left.
- **Reproduce (a):** fresh clone of `90820aeb`, `rm .devtools/components/modules/skills.md`, run with `--target origin/main --harness claude`. Actual: `index selected configured unverified pages`. Expected: `broken partial` (C3, T3 "partial module pages").
- **Reproduce (b):** C1, dvtm, claude, phase. Remove the `[Modules](modules/_root.md)` line, add a second page `modules/pkg.md`, delete `modules/_root.md`. Actual: exit 0, nothing non-configured.
- **Same matcher, other legal inputs:**
  - Appending `See [design notes](../modules/notes.md).` to the catalog gives exit 2 with no report.
  - Appending `See [upstream](https://example.com/modules/readme.md).` gives `index broken partial`.

**F3. Legacy modes are not intact for two legal inputs**
- **(a)** `check.py:302` (via `check.py:235`): the legacy path now calls `inside()` where the base called `(root / "docs/components/COMPONENTS.md").is_file()`.
  - Reproduce: C1, dvtm, claude, phase. Delete `.devtools/components_index.settings.json` and make `docs` a symlink to a directory outside the checkout.
  - Base `bb213bef` (both `skills/` and `plugins/dvtm`): `install.py --doctor --passive` exit 0 with its JSON list, `install.py --phase-readiness --target HEAD` exit 0, `check.py --doctor-gnd --passive` exit 0.
  - Working tree: all three exit 2 with `path leaves checkout: 'docs/components/COMPONENTS.md'`.
- **(b)** `install.py:831`: adding `--delivery-root` makes the abbreviation `--d` ambiguous.
  - `install.py --d --passive --root X` exited 0 with the doctor list at the base.
  - It now exits 2 with `ambiguous option: --d could match --delivery-root, --doctor`.

**F4. Legal, safe inputs are refused with exit 2 and no report**

Each returns `commit checks: invalid feature input or unsafe path`, which names nothing.
- **(a)** `install.py:423-426` with `check.py:78`: unset `core.hooksPath` and symlink `.git/hooks/pre-commit` to a project script `scripts/pre-commit`. Expected per §6 ("custom unrecognized wiring is unknown"): `hook unknown unsupported`, exit 1, eight other rows. Actual: exit 2.
- **(b)** `check.py:78`: an in-project symlink `.claude/skills -> ../.agents/skills`. Actual: exit 2. Legacy `--doctor --passive` and `--phase-readiness` on the same checkout exit 0. The spec refuses symlink escapes; this is not one.
- **(c)** `install.py:622-625`: `.devtools/coders.toml` with `coders=["codex/fixture-a","qwen/fixture-b","gemini"]`. Actual: exit 2. The delivered `coder_pool.py --root PROJECT show` exits 0 on the same file with `warning: coders: gemini is not one of …, dropped`.
- **(d)** `check.py:119`: a `--delivery-root` spelled through a symlinked parent (macOS `/var/folders/…` rather than `/private/var/…`). Actual: exit 2. `--root` is resolved leniently. This one is arguably by design; I list it because the diagnostic does not say which input.

**F5. The capture parser is fitted to one command spelling** — `install.py:461-519`, `install.py:538`

On C1 (dvtm, claude, phase), rewriting both handlers identically, with the same observer, journal and trace root:

| Change to both handlers | Actual capture row |
|---|---|
| `--harness=claude --journal=FILE --trace-root=DIR` | `broken partial` |
| `python -u SCRIPT hook …` | `broken partial` |
| `exec` prefix, or a `2>/dev/null \|\| true` tail | `broken partial` |
| unquoted `$HOME/…` or `"${HOME}/…"` for the observer, plugin under HOME | `broken partial` (`"$HOME/…"` gives configured) |
| sync delivery with `--journal "$HOME/journal.json"` | `broken partial` |
| pair moved from `.claude/settings.local.json` to `.claude/settings.json` | `undecided missing absent` |

- **Expected:** configured for the equivalent spellings, or at least `unknown unsupported` (§6: "a visible unsupported controller remains unknown"; `broken` is for a partial or inconsistent installation).
- **Consequence:** false gaps only, so the direction is safe. The last row is the risky one: it tells an owner with a live pair that none exists, which invites a second producer.

**F6. Abbreviated feature options bypass the fixed diagnostic** — `install.py:821-827`
- **Wrong:** the fixed-error parser is installed only when an exact option spelling is present, while `allow_abbrev` stays on otherwise.
- **Reproduce:** `install.py --doctor --feat --root X --target HEAD --harn fixture-secret-value`.
- **Actual:** argparse usage plus `argument --harness: invalid choice: 'fixture-secret-value'` on stderr, exit 2.
- **Expected:** `commit checks: invalid feature arguments`, as the exact spelling gives. `--feat --harn claude --js` runs the report normally.

**F7. The parity runner misses identical faults outside Codex, JSON and a resolved route** — `devtools/plugin_parity.py:768`
- **Wrong:** the installed probe only runs `--harness codex --json` with a resolved route.
- **Reproduce:** apply each mutation to `skills/commit-checks/scripts/install.py`, rebuild both plugins and run the gate, as `test_feature_mutations` does. All four returned parity exit 0; T9 requires exit 1 for behavioral mutations.
  1. `for row in report["features"][:-1]:` in the text renderer.
  2. Claude reads `.claude/settings.json` instead of `.claude/settings.local.json`.
  3. `feature_exit` ignores the report-level action.
  4. Claude rows emit `verification="verified"`.
- **Not run:** I expect the corpus tests to catch these, but did not run them against the mutations.

**Style (no breaking input found):** `milestone_trials` leaves the dot in `-progress.json` unescaped (`install.py:641`).

## 2. Checked and found true

- All 69 SHA-256 values in the brief match.
- **Fresh clone:** on `90820aeb`, the dvtm, dvtp and source inspectors give identical nine rows for both clients. Hook is `missing absent` with `install_hook`, exit 1, every row `unverified`, and a before/after snapshot of files, modes and mtimes is unchanged.
- **Baseline:** C1 reproduces with exit 0 for four plugin variants and two sync variants.
- **No writes:** every run above, at exits 0, 1 and 2, left the sandbox snapshot unchanged (checkout, both Git directories, delivery, private folder).
- **Refusals:**
  - An unborn repository with `--target HEAD` or `main` exits 1 with `select_workflow` and null ids.
  - An unborn repository with `--target other` exits 2 with the fixed diagnostic.
  - A subdirectory root or a non-repository exits 2.
  - An effective view with `version: 2` exits 2.
- **Effective view:** a wrong `checkout` (trailing slash) or the other harness gives `unknown unread`. A disabled old-version pair plus an enabled current pair gives `broken partial`.
- **Accepted variants:** handlers that omit `--journal` and `--trace-root`, the `${CLAUDE_PLUGIN_ROOT}` display label in `script_path`, and a `"$HOME/…"` observer all stay configured.
- **Legacy compatibility on ordinary inputs:** four commands, two inspectors (source and dvtm) and three fixtures give identical exits and output between base and working tree. `check.py --staged` differs only in its random temp directory name.
- **By reading only:**
  - Output carries fixed tokens and validated versions only.
  - `stale_observer` is lexical and never stats the old path.
  - Routing values are validated in `setup.py:119-132` before they reach output.
  - The trial keys, receipt mode grammar and track fields match `coder_pool.py:417-433`, `sync.py:290-291` and `milestone_execution.py:115-128`.
  - Without `--inspect-local`, capture and trials return before any local read.
- **Matchers tried:**
  - Catalog link regex: no links, a `..` link, an external URL.
  - `capture_words` and `capture_command`: the six spellings in F5.
  - Coder-name regex: `gemini`.
  - Option detection in `main()`: abbreviations.
  - Read only, judged sound as flat tokens: the version regexes, the `process-phase` origin regex and the `ls-tree` split.

## 3. Could not check

- **Excluded by the brief:** live clients, hook execution, real plugin caches, private settings, journals and transcripts.
- **C34–C38:** I did not rerun the corpus cases individually. I ran variants of C37 only and read the rest against the answer key and the parity cells.
- **Gates:** I did not run V1–V11 or the full suite; the hosted matrix is out of reach.
- **F3(a) on the hook path:** `check.py --staged` judges an exported snapshot, so an untracked symlink did not reach it. A tracked `docs` symlink was not tried.
- **Windows** command spellings.
- **How I ran things:** all reproductions used a scratch directory under the OS temp folder, removed afterwards. `git status` in the worktree is the same as at the start.

VERDICT: CHANGES_REQUESTED
