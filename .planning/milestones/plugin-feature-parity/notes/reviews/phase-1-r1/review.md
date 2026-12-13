# Review: phase 1 diff (`10decd40..1eab0828`)

All 34 SHA-256 values in the brief match the files I read. Everything below was run read-only: the builder's own functions loaded with `python3.13 -I -B` and fed real Git trees, with candidate trees built in memory. No tests were run and no commits were made.

## 1. Findings

### F1. A migration plus any later paired edit in one base-to-head span is refused, and `tag` cannot run on the single merge commit

**Where:** `devtools/build_plugins.py:757-766`, `devtools/release_plugins.py:152-157` and `:183-187`, `.github/workflows/gates.yml:58-75`.

**What is wrong:** the comparator sees only two endpoints. When the base is split and the candidate is the union, every formerly one-sided file must equal its base bytes. The release tool's replay (`merged_union`) only walks `base..merge-base(HEAD, main)`, which is empty on a topic branch. `release_floor` requires the first first-parent commit touching the inventory to hold the frozen split inventory.

**Reproduction:**
- `before = git_packages(ROOT, 16672573)`, `parent = bootstrap_inventory(before)`, then the union built as `tests/test_plugins.py::migrate_packages` builds it.
- Exact migration: `minimum_errors + package_errors + transition_errors` returns `[]`.
- Same union with one paragraph appended to both copies of `skills/phase-tests/SKILL.md`: `['dvtp/skills/phase-tests/SKILL.md: missing or changed original payload from skills/phase-tests/SKILL.md']`.
- The same edit judged against the union as base: `[]`.
- `verify_bootstrap(<union inventory>)`: `ValueError: devtools/plugin_inventory.json: unrecognized bootstrap minimum`.
- First-parent selection on real history: `git rev-list --first-parent -1 16672573 -- devtools/PLUGIN_VERSION` returns the merge `16672573`, not `8dfd01a6`, which made the change.
- At HEAD, `release_floor` returns base `16672573` and the `1eab0828` builder as checker; `merge-base HEAD refs/heads/main` is `16672573`.

**Consequence on the nine-phase branch before its single merge:**
- The PR gate exits 1 once any of the 57 formerly one-sided files (50 dvtp, 7 dvtm) changes after the migration commit.
- `bump` exits 2 for the same reason, and `AGENTS.md` requires a bump after every skill change.

**Consequence on the final merge commit:** `tag` exits 2 even with no later edit, because the inventory's first-parent introduction is the merge itself, whose inventory is the union. A squash gives the same result. Only a merge whose tree still holds the split inventory works.

**Separation:** these are false refusals; no export is lost. The defect is in the phase 1 bytes, but it is first observable at phase 2 (`tag`) and phase 3 (first edit). It needs a ruling before the phase 2 migration commit. This confirms items 2 and 3 of `migration-replay.md`.

### F2. On the bootstrap merge base the comparator is the candidate's own builder, and phase 2 must repin it

**Where:** `.github/workflows/gates.yml:60-65`. Read only; not run.

**What is wrong:** for merge bases `34a21502` and `16672573` the job runs HEAD's `devtools/build_plugins.py` after checking it against a SHA-256 that lives in the same PR's workflow file. The pin equals the current builder (`933da7cf…`). `PLUGINS` lives in the builder, so phase 2 must edit it, and so would any repair from this review. Each such edit fails `sha256sum -c` until the branch rewrites its own pin.

**Consequence:** with one merge for nine phases, the merge base stays `16672573`. Phases 2 to 9 are then judged by whatever builder the branch ends with. A late edit that weakens `parity_base_errors` and repins passes its own gate, so the comparison C2 calls trusted exists only for the phase 1 bytes.

**Direction:** run the reviewed blob taken from history, as `check_exports` already does over stdin. That in turn needs F1 solved.

### F3. The base comparison accepts any extra manifest or marketplace field

**Where:** `devtools/build_plugins.py:453` and `:468`.

**Reproduction:** HEAD packages against HEAD as base, with dvtp's `plugin.json` gaining `hooks`, `mcpServers`, `skills: "./bin"` and a new description, and the marketplace entry gaining `hooks`, `commands`, `strict`. All four checks with `rendered=False` return `[]`. With `rendered=True` the same manifest returns four `wrong <field>` errors, but that path runs HEAD's builder, whose `manifest()` the same PR can edit.

**Consequence:** a one-sided capability declared inline in a manifest (a hook, an MCP server, a component path) merges with both gates exiting 0. No file is added, so the inventory never sees it.

**Not verified:** whether a `skills` path replaces the default folder, which would be a lost export with all 117 paths present. That depends on Claude Code's manifest rules, which I did not look up.

### F4. A tracked file under a `__pycache__` or `.DS_Store` path component passes both gates, then blocks every later PR

**Where:** `devtools/build_plugins.py:727` (and `:661`, `:791-793`).

**Reproduction:**
- `SKIP.intersection(Path("dvtp/skills/__pycache__/SKILL.md").parts)` is true, so `disk_packages` and `stale` both skip it.
- On a real directory: another checkout has `plugins/dvtp/skills/process-phase/scripts/__pycache__/phase_tool.cpython-312.pyc` on disk, and `disk_packages` returned none of it.
- `.gitignore:1` ignores the path, but `git add -f` commits it.
- The base side (`git_packages`) has no skip. With that file in a base tree, `package_errors(base, inv)` returns `dvtp/skills/__pycache__/SKILL.md: unregistered export`.

**Consequence:** a one-sided, unregistered skill merges with both gates at 0. After that, every PR gets `invalid base: …` at `:793` before its candidate is judged, including the PR that removes the file. The end-to-end commit was not run.

### F5. Completeness, phase 9 obligation: content of shared files is not protected

**Where:** `devtools/build_plugins.py:574-591`.

**Reproduction:** both copies of `skills/coders/scripts/coders_tool.py` emptied and the body of `skills/coders/SKILL.md` removed on both sides returns `[]`. The two canonical protocols do require a non-empty body (`:516`); the other shared skills do not.

**Consequence:** C1's "protected" and C2's "blocks coordinated loss" hold for paths, modes and the frozen one-sided digests only. Spec §6.6 says as much, so I do not count this as a phase 1 defect.

### F6. Standing check: two hand-written YAML readers refuse legal input

**`skill_parts`** (`devtools/build_plugins.py:488-494`), run on every shared `SKILL.md` in each build, header for `skills/coders/SKILL.md`:

| Input | Returned | Should have |
|---|---|---|
| `description: >-` folded over two lines | `invalid skill frontmatter` | accepted |
| `name: "coders"` | `skill name differs from its directory` | accepted |
| `name:  coders` (two spaces) | `skill name differs from its directory` | accepted |
| a `# note` line | `invalid skill frontmatter` | accepted |
| `allowed-tools:` with a list | `invalid skill frontmatter` | accepted |

The repository already has frontmatter readers: `devtools/from_gsd.py:105` (which strips quotes and whitespace), `skills/dev-handoff/scripts/handoff.py:690`, `skills/phase/process-phase/scripts/phase_tool.py:335` and `skills/workflow-routing/scripts/prompt.py:57`. `component-review.md` does not list this pair.

**`implicit_invocation`** (`:499-506`):

| Input | Returned |
|---|---|
| trailing `# stay explicit` comment | `expected one boolean policy.allow_implicit_invocation` |
| leading comment line | `too many values to unpack (expected 2)` |
| `policy: {allow_implicit_invocation: false}` | `not enough values to unpack (expected 2, got 1)` |
| an added `interface:` block | `too many values to unpack (expected 2)` |

**Consequence:** the build is refused with a reason that does not name the cause. Both fail closed; nothing is lost.

### F7. Style: the `HISTORICAL` branch has no test and cannot be reached by the release tool

**Where:** `devtools/build_plugins.py:779-783`, `devtools/release_plugins.py:149`.

No file under `tests/` names `9d289256`, `0.1.96` or `HISTORICAL`. `released()` picks `plugins-v0.2.0`, so the branch runs only by hand. `--check --parity-base plugins-v0.1.96` exits 0 today.

### F8. Style: the alias target pattern accepts a longer name

**Where:** `devtools/build_plugins.py:531`.

`dvtp:process-roadmap-phase-v2` matches as `process-roadmap-phase`; it should not count. Separately, read only: `:521` checks `allowed-tools` for the milestone protocol alone, while the docstring says neither protocol confers tools.

## 2. Checked and found true

- **Counts (C1).** The inventory holds 60 shared paths, 50 dvtp-only and 7 dvtm-only, for a union of 117. The real trees at `34a21502` and `16672573` each hold 111 and 68 files with 6 executables per side. `bootstrap_inventory(16672573)` equals the committed inventory exactly.
- **Base comparison exits.** `--check --parity-base` exits 0 for `16672573`, `34a21502`, `plugins-v0.1.96` and HEAD. It exits 1 for `10decd40` (`missing base devtools/plugin_inventory.json`); `plugins-v0.1.92` and an unknown ref also print a refusal (exit codes not captured for those two).
- **The real migration is admissible.** The exact union from 0.2.0 returns `[]`. The only namespace tokens in one-sided files are the five backticked helper names in dvtp; dvtm has none.
- **No write before refusal (read only).** `main` builds before `write` (`:823`, `:831`). `cmd_bump` calls `release_build` before writing the version (`:223-224`). `cmd_tag` validates before `git tag` (`:247`, `:262`). `check_exports` writes only to a temporary directory.
- **Isolation (read only).** The comparator reads Git with `--no-replace-objects` and `--end-of-options`, never imports candidate Python, and runs under `-I -S -B`. Under 3.13 a script on stdin gets `__file__ == '<stdin>'`, so the blob loads.
- **No delivered content changed.** `plugins/` is absent from the diff.
- **Missing-inventory message (read only).** `:355`, `:602` and `:647` yield exactly `devtools/plugin_inventory.json: missing inventory`, the string the new `reach-evidence.json` rows expect.
- **Other matchers tried.**
  - `literal_path` accepted `skills/a b/ü.md`, `skills/x ` (trailing space), `-rf` and `skills/~x`. It refused `skills/a:b.md`, `skills/[x].md`, `skills/../x`, `skills//x`, `/abs`, `skills/x\n` and `skills/a\b`. No finding.
  - `peer_payload` maps only the five backticked helper names. It left bare `dvtp:phase-researcher`, `` `dvtp:phase-planner` `` and `` `dvtp:phase-tests` `` unchanged, as the policy states.
  - The `ls-tree -rz` parse in `git_packages` read four real trees correctly.
  - The `name: process-phase\n` byte replace at `:764` produced a passing migration on the two real frozen protocols.

## 3. Could not check

- **The three test files.** Not run: the session is read-only and they create repositories. Their claimed exit 0 is unverified.
- **The PR job on a hosted runner** (Linux, Python 3.14, `sha256sum`). I ran the comparator on macOS with 3.13.
- **Real merge and squash commits.** F1 uses the builder's functions on the real 0.2.0 tree with an in-memory union.
- **Whether the gate is required.** A `pull_request` run takes its workflow from the PR head, so a PR can remove the step. Branch protection is not visible from the repository.
- **`file-inventory.csv` and the answer key.** I compared against Git trees, not those files.
- **The original-policy reachability replay itself.**

VERDICT: CHANGES_REQUESTED
