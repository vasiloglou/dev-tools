# Contributing

Contributions are welcome. Every change reaches `main` through a pull request, and the
maintainer ([@vasiloglou](https://github.com/vasiloglou)) reviews and merges each one.
Nobody else can approve or merge.

## How a change gets in

Install the commit hook once in your clone. Use the GND version used by CI so
the search requirement can be judged locally.

```bash
uv tool install --python 3.11 "get-nick-done[synth] @ git+https://github.com/vasiloglou/gnd-public@cec8cc3673df6e32307e6969930f3cd453db62a5"
uv run --no-project --python 3.11 python skills/commit-checks/scripts/install.py
```

For a new module, run the component index's `search --record` before creating it,
then record the reuse decision and stage both records with the change. The hook
checks staged bytes. To reproduce the PR check locally after fetching `origin/main`,
run `uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --range origin/main..HEAD`. A
later fix leaves an earlier failing commit visible in that range.

1. **Open an issue for anything larger than a fix.** Say what went wrong or what is
   missing. For a defect, include the command you ran and what it printed.
2. **Fork the repository and branch from `main`.** You need no access to this
   repository.
3. **Make the change and run the tests** (Python 3.11 or newer), choosing the affected test file. For a change to CI routing, run:

   ```bash
   uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_ci_local.py -q
   ```

   One test fails while dev-tools' index of its own code (`.devtools/components/`) is out
   of date, which a change to a script under `skills/` or `devtools/` usually makes it.
   The failure names the command that regenerates the index; commit the result with the
   change.

   In Claude Code, this repository's `.claude/settings.json` turns on the released
   `dvtm` plugin (`/dvtm:review-pr`, `/dvtm:handle-issue` and the
   rest). Claude Code offers to add the `dvt` marketplace and install it the first time you
   trust the folder. It is the released version, not your branch: to try a changed skill,
   run `claude --plugin-dir plugins/dvtm` after `uv run --no-project --python 3.11 python devtools/build_plugins.py`.

4. **Open a pull request against `main`.** Say what changed and why. Use `Refs #N`
   for partial work. Put `Closes #N` in the final PR body for each issue it resolves
   with the owner's approval. Verify the issue state after merge.
   One purpose per pull request. On every PR the macOS Phase checks job
   compares plugin exports, checks generated files, verifies the component index and
   runs the offline auto-close check in both plugins. Changes to governed files must
   include current ownership evidence and reviewed rulings. Run focused tests locally.

   In GitHub Actions, run `gates` on the PR branch with its number for installed behavior checks and commit replay. Leave the number blank to run the full macOS suite with Python 3.11 and 3.14 on the selected revision. Grant fixtures have a separate manual workflow. On macOS, `devtools/ci_local.sh` checks generated plugins and the index. Use `devtools/ci_local.sh macos-3.11` or `devtools/ci_local.sh macos-3.14` to run the full suite for one Python version.
5. **Review.** You may be asked for changes before it is merged.

### Preparing a test checkout on another machine

Five things about a machine can fail tests on an unchanged `main`:

- **Tags.** Tests that compare with a released plugin read `plugins-v*` tags. A bundle,
  a shallow clone or a copied tree may lack them. Run `git fetch origin --tags` and
  check that `git tag -l 'plugins-v*'` lists the releases.
- **Path.** A command sent over SSH gets a short `PATH`. Put the folder that holds `uv`
  and `gnd` on it, for example `export PATH="$HOME/.local/bin:$PATH"`.
- **Disk.** Each test builds its own repositories. For many workers, check free space
  first and pass `-o tmp_path_retention_policy=none`, so finished tests leave nothing.
- **Temporary folder.** Keep pytest's temporary folder outside your home folder. The
  `agy` tests refuse a workspace below a folder that holds agent settings such as
  `.gemini` or `.agents`.
- **Load.** The parity and release tests have deadlines. Run them alone, with no other
  suite on the machine.

## dev-tools is developed with dev-tools

The maintainer's own larger work on this repository runs under the milestone workflow it
ships: each milestone has a plan, phase specs and numbered records in
`.planning/milestones/`. The project's rules for the skills are in `.devtools/project.md`,
and `AGENTS.md` lists the words the work uses (milestone, phase, spec, owner gate, record,
review round), which an agent working here reads first.

A contribution needs none of it. A fix is a pull request, as above; if a change is large
enough to need a plan, the issue is where that is agreed.

### Every feature ships in both plugins

Both plugins listed 14 skills at the start of the parity work. Four of eight
[setup previews](.planning/milestones/plugin-feature-parity/notes/comparison.md#reproduced-routing-failure)
still refused the selected workflow. Matching names alone cannot prove that
either installation can run a feature.

- Implement each feature once and ship it in both `dvtp` and `dvtm`. Test each
  installation in isolation, including a refusal case. Document compatibility
  with existing commands, project settings and invocation permissions.
- [The inventory](devtools/plugin_inventory.json) defines the exported paths
  and executable files. Review every inventory change with the implementation
  and its independent regression cases in the same pull request. Keep the
  [baseline](.planning/milestones/plugin-feature-parity/notes/file-inventory.csv)
  intact. Never regenerate the expected results from the proposed packages.
- Add skills to the shared `SKILLS` catalog in `devtools/build_plugins.py`.
  Keep both transitional maps empty. The build copies canonical phase resources
  to their original `skills/process-phase/` paths for existing commands. Edit
  the source once. Keep the alias template in `skills/process-phase.md` outside
  skill discovery. Only the installed namespace, package identity and legacy
  invocation policy vary.
- Edit the shared reviewer in `skills/milestone/process-phase/scripts/review_tool.py`.
  The builder generates the executable copy in `skills/phase/process-phase/scripts/`
  for projects that sync only the roadmap directory. Both plugins take their
  reviewer directly from the milestone source. Run the builder after editing it.
- Exercise both installations with the same saved workflow. The shared readers
  must select plan rules, commit checks, reach wiring and automatic pool use
  from that workflow. An additional installed script cannot authorize execution.
  Test a mixed history and a conflicting provider without changing project files.

After fetching the target branch, run these checks from the repository root.
The first checks the build. The second compares the installed files with the
merge base, so deleting an export from both packages and their inventory fails.
The third exercises the installed behavior with Python 3.11 or newer and Git.

```bash
uv run --no-project --python 3.11 python devtools/build_plugins.py --check
uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base "$(git merge-base origin/main HEAD)"
bash devtools/ci_local.sh parity
```

### When a decision table or the GND pin changes

The standalone usage reader runs without GND. Its two decision tables come from
`skills/coders/references/gnd-decisions.json`, which records the models, the
evaluator, the GND revision that produced the results, and a digest.

- **A build needs no GND** while that file matches its models, the evaluator
  (`skills/components/scripts/rules_check.py`) and the pin in
  `devtools/toolchain.json`.
- **After changing any of those,** run the builder where the pinned GND is on
  `PATH`. It checks the installed revision first. If the revision differs or
  cannot be established, it writes nothing. `--check` reports the same refusal.
- **Commit together** every file the build changed. A new pin also rewrites the
  scripts, examples and docs that name it. The digest shows that the file was not altered by accident. It is
  not a signature, so review a changed result like code.
- **A source-only export** has no models. It can build and check from the
  decision file but cannot compile a new one. Installed plugins do not carry
  the file because they never build.
- **To roll back,** revert that commit as a whole. Do not edit the tables or
  the decision file by hand.

The PR job runs the second check with the merge base's builder. For a base
that predates the inventory, the job and release helper read the phase 1
checker from Git by blob ID and verify its SHA-256 before running it. Keep
that blob in history when changing the renderer. Release `bump` and `tag`
compare with the latest release, or the verified initial inventory in a
tagless repository. A build refusal exits 1. A release refusal exits 2 before
changing the version or creating a tag.

Commit the complete migration **before** editing the paired protocols or any formerly one-sided file. Keep
that commit reachable through the merge. The checker reads the first union
from Git, verifies the original payloads and invocation controls against the
split packages, then preserves every path and mode in that union. Squashing
away the proof can cause later edits to be refused. Keep local caches
untracked. The build rejects tracked exports under `__pycache__` or
`.DS_Store`, even if Git normally ignores them.

The split regression cases use the guarded tree at `bdece9da` and its verified
comparator. The first paired tree at `b868fec5` preserves the original protocols.
Keep both revisions available to the release fixtures. Test later paired edits
separately, including the read-only workflow check before either installed
phase protocol or milestone coordinator starts. Keep synced skill names intact.
Run the focused migration checks with Python 3.11 or newer.

```bash
python -m pytest -q tests/test_plugins.py -k paired
python -m pytest -q tests/test_release_plugins.py tests/test_ci_local.py -k parity
```

#### Automatic milestone close

Phase checks and the release gate run the same offline scenario for `dvtm`
and `dvtp`. Each installation takes one owner answer covering all reviews,
refuses missing evidence, retries within scope and verifies the close record
after independent review. A second prompt, missing or skipped case, timeout
or incomplete close blocks the gate. The full suite stays manual.

Put the pinned `gnd` from [the install command](#how-a-change-gets-in) on
`PATH`. Both commands need pytest in the invoking interpreter. Run the first
to reproduce the PR check. The release dry run also checks the exact committed
candidate before any tag is created.

```bash
uv run --no-project --python 3.11 --with pytest python -I -B devtools/auto_close.py
uv run --no-project --python 3.11 --with pytest python devtools/release_plugins.py tag --dry-run
```

#### Installed behavior

Two identical commands can both exit 0 without doing any work. The offline
gate runs installed entry points in disposable projects and compares their
results to reviewed answers. For example, component search must find a
particular symbol and refuse to show a missing component. The hook installer
runs passive diagnosis. Usage checks read synthetic records.
Run the probes directly with `python3 -I -S -B devtools/plugin_parity.py`.
The manual PR and local checks use `bash devtools/ci_local.sh parity`, which also
verifies the runner and catalog before requiring the complete summary.
The full local suite runs it in the clone of HEAD. Before a dry run or tag,
`release_plugins.py tag` reads the runner, cases, PR workflow and installations
from the commit being tagged. A failed or incomplete check exits 2 before
changing refs. A disabled manual parity step or one that tolerates failure blocks the
local and release checks too.

- In [cells.json](tests/fixtures/plugin-parity/cells.json), name each feature's
  owning paths, applicable workflow, expected effect and refusal or absence.
  Workflow-specific probes use the declared saved workflow. Shared readers
  exercise both settings. The paths cover the first paired tree and later additions. Keep the
  original minimum intact and register new paths alongside their controls.
- Pair each executable with a probe in [plugin_parity.py](devtools/plugin_parity.py).
  Use its filename without the extension, replace hyphens with underscores
  and prefix the method name with `@` in the case catalog. Exercise the CLI
  when the file has one. For an imported helper, call its public interface.
  Specify both expected results under `observations`. Check output or file
  changes and the specific refusal or absence. When adding
  an export, update the independent counts and their consumers in the same PR.
  For example, changing attribution in place still needs paired cases even
  though the inventory stays the same. Show a failing mutation in
  [test_plugin_parity.py](tests/test_plugin_parity.py) before the repair.
- Exercise both workflows and clients in each installation alone (eight cases).
  For each workflow and client enable both providers, bind each in turn and
  leave them unbound (12 controls). Inspect both saved bindings, transfer
  each with `--replace-provider`, then inspect again. Verify that the former
  provider and a stale transfer are refused without writes. Require the
  selected namespace, preserved settings and matching effects. A skip, missing
  runner or divergent result blocks shipment. Rerun the gate after a change.
  Its digest covers the inputs and observations for that run.

##### Measuring scheduling

The ci-performance investigation follows a 126-minute macOS job. Keep the four
workflow selectors until complete replay and comparable wall measurements qualify
a change. Run local tests on beast-3 with the prepared Python environment and pinned
GND. Hosted matrix jobs now capture timings under the existing selectors and
upload a file named for the platform, Python, group, run and attempt. This enables
measurement only. It does not activate assignments or establish a speed gain.
Capture uses explicit arguments so nested pytest runs retain their own settings.

Print the original selectors with `python -m devtools.ci_matrix selectors`.
For each of the four groups, run the entire `tests` directory with its printed
`-k` expression and a distinct output file.

```bash
python -m pytest tests -q -p devtools.ci_matrix \
  -k 'not test_tools and not (test_plugin_parity or test_release_plugins or test_ci_local)' \
  --ci-matrix-group core --ci-matrix-run training --ci-matrix-revision REVISION \
  --ci-matrix-output train-core.json
python -m devtools.ci_matrix freeze train-{plugins,core,tools-phase,tools-other}.json > proposal.json
python -m devtools.ci_matrix replay proposal.json validation-{plugins,core,tools-phase,tools-other}.json
python -m devtools.ci_matrix compare baseline-{plugins,core,tools-phase,tools-other}.json candidate-{plugins,core,tools-phase,tools-other}.json
```

Supply the actual revision and a unique run label. Keep all four groups in each run
on the exact same platform and Python. Capture requires empty configured addopts,
PYTEST_ADDOPTS and PYTEST_PLUGINS, with no ordering, filtering or early-stop controls.
It records item paths, pytest's original group membership, selection, every phase and
elapsed session time. Replay refuses failing original runs, incomplete phases, split
units, changed membership, mismatched identities and changed outcomes. Comparison
requires distinct runs and retains failures, skips, setup errors and xfail states.

Freeze once from the first complete run, then collect an independent matching run
under the original selectors. LPT assigns whole modules and the two existing tools
partitions. Replay uses the same pooled mean collection and remaining session
overhead for every group in both schedules. Relabeling groups cannot improve the
estimate. The original actual peak is reported separately. Changed fixture repetition,
interpreter startup and contention still require actual candidate measurements.
A new module requires fresh training and validation. Preserve collection order within
each group. The six-module beast-3 Python 3.11 JUnit sample is a regression example.
Its additional units and overhead are synthetic and provide no platform speed claim.

For parity, alternate baseline/candidate order across three idle beast-3 pairs using
`/usr/bin/time -p bash devtools/ci_local.sh parity` with identical packages and caches.
For each provider, the shared, phase and milestone probes run in separate
installations. Those groups and the independent routes share four workers.
Each group runs sequentially in a private project, with the staged mismatch
last in its project. Group results must match their assigned paths exactly.
Validation of the merged observations stays in catalog order. Compare full observations and refusals separately
from input digests. Record median parity wall time, maximum pytest group time, total
compute and queues separately. Require the plan's targets on each qualifying platform
before activating new assignments or claiming speed gains. Review the workflow before
refreshing its runner pin, then review the runner and refresh both caller pins.

##### Reviewing new expectations

1. Review the source change, the intended installed diff in each namespace
   and a failing mutation. Check instructions for authority, tool restrictions,
   guard commands, links and template fields. Even a legitimate prose edit
   requires review. An incidental mention of `setup.py` leaves the guard intact.
2. Update only the reviewed SHA-256 values in
   [documents.json](tests/fixtures/plugin-parity/documents.json). Review these
   with the source diff in the PR. For wording alone the pins in the runner,
   CI and release stay unchanged. Start from the last reviewed installed bytes
   and apply the intended edit in each namespace. The manifest digest
   uses sorted Python JSON after removing the separately verified version.
   The phase tool checksum must match the installed script exactly.
3. The pinned `documents` section of `cells.json` fixes the exact paths and
   whether each uses one shared digest or one per provider. Only when the
   catalog changes, review it and update `CASE_SHA256` in the runner.
4. For any change to `.github/workflows/gates.yml`, review the entire workflow.
   Check that only Phase checks runs automatically and the manual PR run
   requires both plugin and commit checks. Check the shell and confirm earlier steps leave
   the parity script intact. Even a comment changes the digest. After review,
   run `shasum -a 256 .github/workflows/gates.yml` and set `WORKFLOW_SHA256`
   in `devtools/plugin_parity.py` to that value.
5. If the runner changed, review it and refresh its SHA-256 in **both**
   `ci_local.sh` and `release_plugins.py`. Update the catalog pins there
   only if the reviewed catalog changed. Calculate both digests with
   `shasum -a 256 devtools/plugin_parity.py tests/fixtures/plugin-parity/cells.json`.
   Run the PR command and the focused parity tests, including the disposable
   release fixtures. Keep the PR step unconditional and required.
6. Whenever any file listed in `devtools/auto_close.py` under `INPUTS`
   changes, including `tests/test_tools.py`, refresh the affected pin.
   Review the runner, its inputs and the refusal cases in
   `tests/test_auto_close_runner.py`. Phase checks and the release gate
   verify both pins before running the scenarios.
   In `devtools/release_plugins.py` set `AUTO_CLOSE_SHA256` to the runner's
   SHA-256 from `shasum -a 256 devtools/auto_close.py`. For every other
   `INPUTS` path, including `devtools/plugin_parity.py`, map its exact path
   to the lowercase SHA-256 hex digest of its committed bytes. Set
   `AUTO_CLOSE_DEPS_SHA256` to `build_plugins.fingerprint` of that map.
   Review both pins with the diff and rerun the paired check and tag dry run.

Reviewers must judge the meaning of prose and any change to the checks and
their expected answers together. Live discovery, trusted hooks, paid runs
and independent reviews require separate evidence and authority.

#### Plugin metadata and invocation controls

Keep the manifest keys `name`, `version`, `description`, `author`, `repository`,
`license` and `keywords`. The marketplace has `name`, `owner`, `description` and
`plugins`. Each entry has `name`, `source`, `description`, `category` and
`keywords`. Descriptions and categories are strings and keywords are lists of
strings. A new key, including an inline hook or component path, requires a
change to the contract.

Use the following YAML subset for installed skills. Separate keys and values
with a colon and spaces. Use spaces for indentation. Blank lines, comment
lines and trailing comments separated by spaces are allowed.

- Enclose `SKILL.md` frontmatter between lines containing only `---`. Write
  unique, unindented lowercase keys made of letters and hyphens. Use a
  nonempty one-line scalar, plain, single-quoted with doubled apostrophes,
  or double-quoted with JSON escapes. The `name` must match its directory.
  For a multiline `description`, use `>` or `|` with an optional `-` or `+`
  and indent the text. An `allowed-tools` list may use one `- item` per line
  at a common indentation. Write `disable-model-invocation` as an unquoted
  `true` or `false`. Avoid nested mappings, anchors, aliases and tags.
- For phase entries use only `name`, `description`, `argument-hint` and
  `disable-model-invocation`. Only `process-roadmap-phase` may retain the
  original roadmap `allowed-tools` scalar. Both legacy `process-phase`
  aliases require a description and both exact canonical names qualified
  with the installed plugin's namespace. Neither alias grants tools.
- In `agents/openai.yaml` use only `policy` with one indented
  `allow_implicit_invocation` boolean, or the equivalent single-line
  `policy: {allow_implicit_invocation: false}`. Use lowercase, unquoted
  booleans. Extra keys, duplicate keys and extra grants are refused.
- The canonical roadmap entry and the `dvtp` alias require
  `disable-model-invocation: true` and `allow_implicit_invocation: false`.
  The canonical milestone entry and the `dvtm` alias leave model invocation
  enabled and allow implicit invocation. Only the canonical milestone entry
  can omit that policy file. The roadmap intake also allows implicit invocation.

### Changing a managed startup declaration

An upgrade must recognize the exact handler that the earlier installer wrote.
Before changing the bootstrap, timeout or client arguments, use the outgoing
release to compute `fingerprint(startup_group(client))` for each client.
Review the whole group in both exports. Keep those digests under their exact
release in `STARTUP_HISTORY` in `hook_setup.py`. Register the outgoing pair
for every release that shipped it. Never derive trusted entries from a
consumer receipt. Rehearse the update and a forged receipt refusal before
bumping. A changed group or release requires a fresh local permission decision.

### When ownership affects a start

During the automatic-workflow-routing milestone, the component index exited 0
at `414091d8` and phase 2 admission exited 3 on `routing-planning-root.md`.
The index could find code by capability. The ownership census also asked who
had reviewed responsibility for each governed file. Six additions needed a
scope decision.

- For `skills/workflow-routing/scripts/setup.py`, determine which component owns
  setup and obtain a ruling bound to its source.
- The `agents/openai.yaml` files under `skills/phase/process-phase/` and
  `skills/route-roadmap-phase/` control invocation. The owner decides whether
  those controls belong in scope.
- `skills/milestone/process-phase/references/routing-planning-root.md` supplies
  a planning template. Review its role in selecting the planning folder.
- The `SKILL.md` files in `skills/route-roadmap-phase/` and
  `skills/workflow-routing/` can reuse the established guidance exclusion when
  its reason applies.

A committed grace policy at `c9fe2620` let the same request resume. For the
proposed advisory migration, upgrade all readers first, then rehearse on a
disposable copy of the policy with the existing mappings, rulings and exclusions.
Bring the live mode change to the owner after release. Restore the previous
policy before rolling back a reader. [Ownership policy](docs/ontology.html#policy)

### When a release changes the component scope

`.devtools/components/scope.json` excludes the generated folders `plugins/dvtm`
and `plugins/dvtp` by their file list (`"pin": "paths"`), because
`build_plugins.py --check` already proves their bytes. A version bump or wording
edit with its rebuild and updated document hashes leaves `scope.json` unchanged
and needs no new scope approval. A skill or agent edit still changes an indexed source, so
regenerate the index proof (`.devtools/components/verification.json`) with
`workflow-check --verify-stdin --scope-from-index`, as for any indexed edit.

Adding, removing or renaming a code file the index counts under those folders
(today, their Python files) changes their rows.
Every other exclusion, including `devtools/ci_local.sh`, the examples and the
milestone evidence folders, is pinned by the bytes of every counted file, so any
edit to one changes its row. Either way: run `components_index.py scope-refresh`. The owner
approves the `scope.json` digest it prints, as below. Then regenerate the index
proof and commit. The commit hook refuses the rewritten rows until the approval
names them
([the format](skills/components/references/build.md#scope-exclusions-and-their-approval)).

The owner adds a new digest beside the old one, in the clone's
`devtools.componentScopeApproval` and in the repository variable
`DEVTOOLS_COMPONENT_SCOPE_APPROVAL`, before dispatching the manual PR checks, so
`main` and other open pull requests keep passing. After the change merges, the
owner removes the old digest from both. A clone shared by several worktrees has
one approval for all of them: list every digest its open branches need.

## What makes a change easy to accept

The skill text is the product: changing a sentence changes how an agent behaves in every
project that takes the next update. The bar is the same for prose as for code.

- **A script change comes with a test.** `devtools/sync.py` and the scripts under
  `skills/` are tested in `tests/`. A fix arrives with a test that fails without it.
- **The plugins are rebuilt, and released under a new version.** `plugins/` is generated:
  after changing a skill or an agent, run `uv run --no-project --python 3.11 python devtools/release_plugins.py bump`, which
  raises the plugin version and rebuilds `plugins/`, and commit both with the change. The
  tests fail while `plugins/` is stale. The maintainer tags the release after the merge
  (`uv run --no-project --python 3.11 --with pytest python devtools/release_plugins.py tag --github`).
- **A wording change says what prompted it.** Name the run where the agent went wrong,
  or the sentence it misread.
- **Shared skills stay general.** A rule that only makes sense in one project belongs in
  that project's own `references/project.md`, not here.
- **Both agents read the same file.** A skill is copied for Claude Code and for Codex
  byte for byte, so it has to be correct for either.
- **Captures on the site are real output.** If a change alters what a command prints,
  replace the capture in `docs/` with a new run. Do not edit the old one by hand.
- **The page that describes it is updated too.** The site is plain HTML in `docs/`, with
  no build step. A change in behaviour and its description go in the same pull request.

## License

The project is under the [Apache License 2.0](LICENSE). A contribution you submit is
taken under the same license, as its section 5 says, with no separate agreement to sign.

## How `main` is protected

- Changes arrive by pull request with an approving review.
- `.github/CODEOWNERS` gives every path to the maintainer, and the review that counts is
  the owner's.
- The branch cannot be force-pushed or deleted.

The site at <https://vasiloglou.github.io/dev-tools/> is served from `docs/` on `main`,
so a merged change to a page is live a minute or two later.
