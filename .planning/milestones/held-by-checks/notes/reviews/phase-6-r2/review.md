I could not check the SHA-256 values the brief names. This session only had Read, Grep and Glob, with no shell, so I could not run `shasum` and could not confirm I was reading the named bytes. For the same reason I ran nothing: no tests, no Git, no fixtures. Every finding below comes from reading the code, and each says which inputs I traced by hand.

## 1. Findings

**F1: Projects that already have Git hooks get a failing sync every time, and the doctor never shows them as set up** (applies to Git LFS, husky, the pre-commit framework, and any global `core.hooksPath`)
- **Where:** `skills/commit-checks/scripts/install.py:83-89` (returns 1 when hooks exist) and `:70,75` (the doctor only reports ok when `core.hooksPath` points at the unit). Both examples put the installer in `after_apply` (`examples/phase-project.devtools.toml:9`, `examples/milestone-project.devtools.toml:852` in the diff). `devtools/sync.py:531-544` returns 4 when any `after_apply` command exits non-zero. `skills/adopt-devtools/SKILL.md` step 7 says both "keep the installer in `after_apply`" and "if the project already uses Git hooks, use the manual invocation".
- **What you'd see:** In a clone with an executable non-sample hook (for example the `post-checkout` hook `git lfs install` writes), `sync.py apply` with either example prints `after_apply failed: python3 .devtools/commit-checks/scripts/install.py` and exits 4. This happens on the first apply and on every later apply that changes a file, even after the user adds the printed line to their own hook. The installer still finds `configured`/`active` hooks that are not the unit's and returns 1. After that manual wiring, `handoff.py doctor` and `install.py --doctor` still show `commit hook: not installed in this clone`. The suggested fix is the installer, which again exits 1. In a monorepo the second subproject to adopt hits the same thing, because only one `core.hooksPath` exists.
- **Reproduce (traced by reading):** `git init`; add an executable `.git/hooks/post-checkout`; copy in the phase example; run `sync.py apply --project .`. Expected exit 4.
- **Control:** the same steps with only `*.sample` hooks give installer exit 0 and sync exit 0 (`test_repeatable_install_fresh_clone_and_hook_dispatch`). No test runs sync together with existing hooks.

**F2: For projects using the plugin, every commit and every PR is refused with exit 2**
- **Where:** `skills/commit-checks/scripts/check.py:73-85` and `:203-206`. The documented route is `skills/commit-checks/SKILL.md:20`.
- **Why:** For a plugin project, `.devtools/components_index.settings.json` either has no `script_path` (the components script then uses `${CLAUDE_PLUGIN_ROOT}/…`, `components_index.py:170-171`) or points at the plugin cache outside the checkout. In check.py:
  - With no `script_path`, line 75 falls back to `skills/components/scripts/components_index.py` under the project. That file is not there, line 77's `parents[3]` plugin test fails, and line 83's fallback is not there either.
  - A literal `${CLAUDE_PLUGIN_ROOT}/…` resolves to a missing file in the same way.
  - An absolute path raises `path leaves checkout` from `inside()`.
  - The project has `docs/components/COMPONENTS.md`, so line 203 is reached. It prints `required component index could not run: … missing from the judged tree` and sets status 2. This does not depend on `require_search`.
- **What you'd see:** after running the plugin installer as SKILL.md says, `git commit` of any change is refused, and the example PR job fails every commit.
- **Control:** a synced project with `scripts/components_index.py` vendored, and dev-tools itself (whose `script_path` points at its own tracked `plugins/…`), run the index. No test runs the plugin route against a project that has a catalog.

**F3: The shipped PR workflow no longer runs `changed --strict`, so two checks are silently gone**
- **Where:** `examples/components-check.yml` (diff lines 817-818 removed `changed --base origin/<base> --strict`). `check.py:193-202` only runs `--check --strict`, plus `changed --range` when `require_search` is on. With `--range`/`--staged`, `components_index.py:2884` sets `legacy = 0`, so `changed()` and its strict checks never run.
- **What you'd see:** adopters who sync the new workflow lose two PR failures without notice:
  - a commit that changes a component's code without answering its `reread:` line;
  - a new caller of a deprecated or duplicate component.

  In both examples `require_search` is off, so `changed` does not run at all.
- **Reproduce (traced by reading):** commit a change to a module owned by a canonical entry without editing the entry. The old job's `changed --base main --strict` exits 1 with a `reread:` line. The new `check.py --range main..HEAD` exits 0.
- **Control:** dev-tools' own `gates.yml:62-66` kept a (non-strict) `changed --base "$BASE_SHA"` step, so its own CI keeps part of this.

**F4: The hook refuses unrelated commits in projects that still have unassigned modules**
- **Where:** `check.py:193-194` runs `--check --strict` on every staged commit and every range commit. `components_index.py:1931` fails on every module that has no component and is not in the baseline. The old PR job's `changed` failed only on added files (`status == 'A'`, `components_index.py:2166`).
- **What you'd see:** an existing adopter partway through building the index takes the updated example. Their next commit, even one that only touches a README, exits 1 and lists every legacy module. The adoption guidance and SKILL.md do not mention `stats --write-baseline`.
- **Control:** after `components_index.py stats --write-baseline` (where `allow_baseline` is true) the same commit passes.

**F5: The GND version matcher only accepts the test fixture's exact output** (standing check)
- **Where:** `check.py:126-128`. It joins stdout and stderr with no separator, strips, and requires `re.fullmatch(r"gnd\s+(\d+)\.(\d+)\.(\d+)")`.
- **Inputs traced by hand:**
  - `gnd 0.6.0\n` plus stderr `Installed 3 packages in 12ms`: the joined string does not fully match, so the result is `ok: False`. That stderr line is what a first `uvx` run prints, and the phase example suggests `uvx --from … gnd` as `gnd_command` (line 97).
  - `gnd 0.7.0rc1` and `gnd 0.6.1.dev2+g1a2b3c4`: also `ok: False`.

  All three should be `ok: True`, because each is 0.6.0 or later. The result is that every commit is refused with exit 2 and the message `GND 0.6.0 or later required: gnd 0.6.0…`.
- **Control:** a plain `gnd 0.6.0` matches. The test fixture (`test_commit_checks.py:148`) prints exactly that. Elsewhere, `rules_check.py` detects GND features from `--help` output (`features()`, line 436) rather than parsing the version.

**F6: The first acceptance control passes without the component check ever running** (completeness)
- **Where:** `.planning/.../phase-6-corpus/check.py:518-528` stages only `src/myapp/unassigned.py`. The synced equipment is never staged, so the index script is not in the judged tree.
- **Why:** `check.py:203-205` then prints `required component index could not run …` and `changed files: src/myapp/unassigned.py` (exit 2), which satisfies the control's `name in output` check. For the phase example, missing GND also gives exit 2. The control would still pass if the component judgment were deleted, so it does not show P6.2's "refused and names it … passes once assigned".
- **Control:** commit the synced files first, then stage the module. Expect `no component: src/myapp/unassigned.py` and `component index exited 1`. The capture in `docs/adopt.html` shows that flow.

**F7 (low): The hand-off doctor always reports a custom-destination unit as failing**
- **Where:** `skills/dev-handoff/scripts/handoff.py:997-1001`. If the receipt names the installer anywhere other than `.devtools/commit-checks`, the row is `ok: false` ("installed at a custom destination"), even when the hook is active.
- **Why it matters:** sync allows any `dest`, and the installer and hook support it (`test_nested_project_dispatches_to_its_synced_unit` uses `automation/commit checks`). Takeover does not block on this row, so the effect is a doctor row that is always red.
- **Control:** a unit at the default destination gets a real hook row.

**Style, no breaking input found:**
- `hooks/pre-commit:9`: the `unit.parent.name == ".devtools"` branch keys on one literal name. Only an unusual destination such as `config/.devtools/x` picks the wrong project.
- When two override records name the same command, the later one silently wins (`check.py:170`).

## 2. What I checked and found true
- **Staged bytes:**
  - `--git-path index` follows `GIT_INDEX_FILE`.
  - Checks run against a private copy of the index, so the caller's index is untouched.
  - The private checkout borrows the repository's objects (through alternates) and uses the same object format.
  - `--local-env-vars` are stripped before commands run.
  - An unborn HEAD gets an empty base commit.
  - The alternate-index and nested-project tests cover these.
- **Range:**
  - `rev-list --reverse --topo-order --parents BASE..TIP` judges each commit against its first parent, and the final status is the worst across commits.
  - A merge uses `--base <first parent>`.
  - `A...B`, `..B` and `a..b..c` are rejected.
  - BASE and TIP are resolved with `--verify --end-of-options ^{commit}`.
  - The CI and example jobs pass `pull_request.head.sha` and `base.sha`, with `persist-credentials: false`.
- **Overrides vs. unavailable judgments:**
  - Only a project command that exits exactly 1 can be excused. Exit codes outside 0/1, missing equipment and GND readiness all give 2 and cannot be excused.
  - An override must be in the same commit, name every changed file, and (in phase projects) name an existing `DEC-NNN`.
  - The `DEC-\d{3}` matcher has the same grammar as `phase_tool.DEC_ROW`, so it is not a finding.
- **Existing hooks:**
  - The installer leaves `.git/config` and the existing hook bytes unchanged.
  - It sets `core.hooksPath` only with `--local`.
- **Takeover stays passive:**
  - Takeover passes `passive=True`. A custom `gnd_command` is not executed (test with a marker file).
  - The project's own installer copy is never run, unless its receipt hash and origin match.
  - Commit-check rows are not in takeover's `blocking` list.
- **Older adopters:** a project with no commit-checks unit gets no hook row (handoff returns `[]`). The new-unit report is tested (`test_sync.py:563`).
- **dev-tools' own use:** `require_search: true` is set. The hook resolves to `skills/commit-checks/hooks`. `ci_local.sh` and `gates.yml` run the same range command.
- **Also seen:** r1's `review.md` is empty (`e3b0c442…`) and `run.json` shows `state: failed, exit 1`. r1's FINDINGS.md has no rows and still lacks the "No findings." line.

## 3. What I could not check
- **Not run:** the SHA-256 values, the test suite, `build_plugins.py --check`, and every reproduction above. There was no shell.
- **Git version:** check.py relies on `--path-format=absolute` (Git 2.31 or later) and `init --object-format`. Older Git would put the flag text into the alternates file. The rest of the repository uses these options too, so I did not count this as a finding.
- **Not verified, needs a run:**
  - Git LFS or other smudge filters while building the private checkout (`read-tree -u` with no LFS remote could make every commit exit 2).
  - Partial clones in range mode.
  - `os.execv` on Windows, which may not pass the exit code back to Git.
  - Whether the `4fa9155…` pin in the example equals the `v0.6.0` tag.
  - The exact output of a real `gnd --version`.

VERDICT: CHANGES_REQUESTED
