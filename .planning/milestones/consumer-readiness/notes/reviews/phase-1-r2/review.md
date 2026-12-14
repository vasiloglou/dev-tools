## 1. Findings

All 89 SHA-256 values in the brief match. Every reproduction starts from corpus baseline C1, built with `review_project` in `tests/test_commit_install.py` (dvtm, claude, phase unless stated). Each ran through the real launcher with `--doctor --features --root PROJECT --target HEAD --harness CLIENT --inspect-local [--delivery-root DELIVERY] --json` and one change applied. Line numbers are in `skills/commit-checks/scripts/`; the dvtm and dvtp copies are byte-identical. "New" means introduced by the repairs at 43ccc302; "surviving" means present before them.

**F1. Hooks disabled in the file the doctor reads are reported as configured, exit 0** — `install.py:600-604` (surviving; widened by the F5 repair, which added `.claude/settings.json` as a source)
- **Wrong:** `capture_setup` reads only the `hooks` key of each Claude settings file.
- **Reproduce:** add `"disableAllHooks": true` to `.claude/settings.local.json`, or to `.claude/settings.json`.
- **Actual:** `capture selected configured handlers`, all nine rows configured, exit 0 (both placements).
- **Expected:** a capture row that is not configured, exit 1; this is the "disabled wiring" in C1.
- **Not checked:** whether the installed Claude Code honours that key; I rely on its documented meaning.

**F2. The comparison row calls a trial setup broken that the delivered pool accepts** — `install.py:683` against `coder_pool.py:441` (surviving, same class as r1 F4c)
- **Wrong:** the doctor defaults the role candidates to `[]`; `coder_pool.resolve` defaults to `roles.implementer`, then `["codex"]`.
- **Reproduce (a):** delete `.devtools/coders.toml`, keep the fixture's `[trials]` in `coders.local.toml`.
- **Reproduce (b):** make `coders.toml` hold only `[roles]\nimplementer="codex"`.
- **Actual:** `comparison selected broken partial`, exit 1, in both.
- **Expected:** `configured trials`. `coder_pool.py show --json` on the same checkouts exits 0 with `configured_coders` `['codex']`, no warnings and the trial policy intact.

**F3. In-project skill links other than one literal spelling still exit 2 with no report** — `check.py:78-85` (surviving r1 F4b; the repair is a branch on one literal target)
- **Reproduce (a):** `.claude/skills/components -> ../../.agents/skills/notes`, a per-skill link to an existing in-project directory.
- **Reproduce (b):** `.claude/skills -> ../.codex/skills`.
- **Actual:** exit 2, `commit checks: invalid feature input or unsafe path`, in both.
- **Expected:** a report. Legacy `--doctor --passive` and `--phase-readiness --target HEAD` exit 0 on both checkouts.
- **Control:** `.claude/skills -> ../.agents/skills` and `../.agents/./skills` exit 0.

**F4. Equivalent journal and trace spellings are still `broken partial`** — `install.py:510-515`, `install.py:568-569` (surviving r1 F5; only the observer position was repaired)

Both handlers were rewritten identically:

| Change to both handlers | Actual capture row |
|---|---|
| `--journal "$HOME/j/journal.json"` | `configured handlers` |
| `--journal "${HOME}/j/journal.json"` | `broken partial` |
| `--journal $HOME/j/journal.json` (unquoted) | `broken partial` |
| `--journal ~/j/journal.json` | `broken partial` |
| `--trace-root "${HOME}/traces"` | `broken partial` |

- **Expected:** configured, or `unknown unsupported` as the same spellings now give in the observer position.
- **Consequence:** a matching pair is reported as a defect; false gaps only.

**F5. The module-page matcher still disagrees with the generator on legal catalogs** — `install.py:347-361`, `install.py:379`
- **(a) surviving:** rename `src/reader.py` to `src/reader.ts` and drop the catalog link. The generator's `write` and `--check` both exit 0 with zero module pages. Actual: `index broken partial`, exit 1. Expected: configured.
- **(b) new:** set `extra_source_dirs` to `[".claude"]` with `.claude/hooks/guard.py`. The generator exits 0 and writes `modules/.claude.md`. Actual: exit 2 with no report, because the new walk refuses the path as private.
- **(c) surviving, regex fitted to the fixture link:**
  - `[notes](modules/my%20notes.md)` with the page present gives `broken partial`.
  - A prose example `` `[Name](modules/NAME.md)` `` gives `broken partial`.
  - `[notes](modules/../notes.md)` gives exit 2.

**F6. The parity gate exits 0 on six mirrored faults** — `devtools/plugin_parity.py:789`, `:857`, `:872` (surviving r1 F7 class)
- **Wrong:** the probe always passes `--inspect-local`, and it renders text only for all-configured reports.
- **Reproduce:** apply each mutation to `skills/commit-checks/scripts/install.py`, rebuild both plugins and run the gate, as `test_feature_mutations` does. Each returned the normal summary line and exit 0:
  1. Text prints `configured` in the setup column of every row.
  2. Text prints `-` for every action.
  3. Text drops the `select_workflow` line.
  4. `capture_setup` skips the consent check for Claude.
  5. `local_trials` skips the consent check.
  6. The F1 guard `(configured is None and hook.exists())` is removed.
  7. The missing-page branch (`elif not pages or …`) becomes `elif False`.
- **Controls:** the unchanged tree exits 0. The gate exits 1 for the r1 text-row mutation, for `feature_exit` ignoring `unknown`, and for Claude ignoring `.claude/settings.json`.
- **Not run:** the corpus against these mutations. By reading, `check_feature_text` and C2 would catch 1–5 under V1; T9 asks the parity runner to.

**F7. A manual hook that Git does run is `unknown`, and the guidance does not say how to resolve it** — `install.py:445-451` (new, documented at `SKILL.md:86-89`)
- **Reproduce:** unset `core.hooksPath`, write the exact manual line into an executable `.git/hooks/pre-commit`, no global or system override. `git rev-parse --git-path hooks` returns `.git/hooks`.
- **Actual:** `hook selected unknown unsupported`, exit 1, for sync/codex and dvtm/claude. The text guidance is `install_hook  Review existing wiring before changing the pre-commit hook.`
- **Expected per T4 ("exact manual … 0"):** `configured manual`. Legacy `--doctor --passive` says `manual invocation present` and `--phase-readiness` says `"state": "manual"` on the same checkout.
- **Consequence:** `SKILL.md:20` tells an owner to add the printed line to an existing hook. Doing exactly that now exits 1 until `core.hooksPath` is bound locally, which no action text mentions. This is a deliberate trade for r1 F1; I list it because the two doctors now disagree.

**F8. A hooks directory inside the Git directory exits 2** — `install.py:453-457` with `check.py:66` (surviving r1 F4a class)
- **Reproduce:** `core.hooksPath=.git/custom-hooks` holding the exact manual line.
- **Actual:** exit 2, no report. Legacy `--doctor --passive` exits 0 with `manual invocation present`.
- **Expected:** a hook row, exit 0 or 1.

**Style (no contract breach shown):** when no argument is a prefix of a feature option, the legacy parser still echoes values. `--doctor --passive --Harness fixture-secret-value` and `--featuresx --harnessx=fixture-secret-value` print the value in argparse's error. Any exact or abbreviated feature option gives the fixed diagnostic.

## 2. Checked and found true

- **r1 F1:** with a local binding to `.git/hooks`, the exact manual line gives `configured manual`, exit 0. A linked worktree with that relative binding exits 2, and Git itself fails there (`fatal: Invalid path`), as does the legacy doctor.
- **r1 F3:** `--d --passive` and `--do --pas` exit 0 with the legacy list. A trailing `--` was already an error at bb213bef, so only the message changed.
- **r1 F4c:** `gemini/pro 2` in `roles.coders` is dropped and the row stays configured, matching the pool's warning. `kimi/` exits 2, and `coder_pool.py` also refuses it.
- **r1 F5, observer position:** a bare `python3`, `/usr/bin/env python3`, a trailing `# comment` and the `dvt-python` launcher all give `unknown unsupported`. I found no shell form that reached `configured` falsely (by reading: chains, redirects, globs, newlines and subshells are refused).
- **r1 F6:** `-harness VALUE` prints help and exits 0 without echoing the value.
- **r1 F8:** the dot is escaped at `install.py:715` (read only).
- **This repository:** a passive run from source against `origin/main` gives `index configured pages` for both clients, so the new inventory matches the project's own catalog.
- **No writes:** every `review_cli` run compared a before and after snapshot of the sandbox; none differed.
- **Matchers tried:**
  - Catalog link regex: encoded, code-example and `..` links.
  - `module_pages` walk: no Python sources, a hidden extra directory.
  - `capture_words` and `capture_command`: the ten spellings above.
  - Skill-link branch: four targets.
  - Pool defaults: three role shapes.
  - Option-prefix detection: eight argument lists.

## 3. Could not check

- **Excluded by the brief:** live clients, hook execution, real plugin caches, private settings, journals and transcripts.
- **Codex hook enablement:** whether a project-level Codex setting can disable `.codex/hooks.json` the way `disableAllHooks` does for Claude.
- **Gates:** I did not run V1–V11 or the full suite; only the parity gate, on eleven scratch copies.
- **dvtp and milestone variants:** probes ran on dvtm and one sync fixture. dvtp shares the same bytes, so I did not repeat them.
- **Pre-repair behaviour:** "surviving" for F3, F4, F5a, F5c and F8 is from reading the 90820aeb code, not from running it.
- **How I ran things:** this session was in plan mode with no way to submit a plan, so this review is the whole output. Reproductions used a scratch folder under the OS temp directory, removed afterwards. `git status` in the worktree is the same as at the start.

VERDICT: CHANGES_REQUESTED
