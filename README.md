# dev-tools

A development process for coding agents (Claude Code and Codex), kept in one place and
copied into each project that uses it.

**Documentation: <https://vasiloglou.github.io/dev-tools/>**

![The dev-tools documentation site](docs/assets/shots/home.png)

Status: prototype.

dev-tools is developed with dev-tools. Since 2026-11-21, work on this repository runs
under the milestone workflow it ships: see [Developed with itself](#developed-with-itself).

## Why

A coding agent writes code faster than anyone can read it. What is left to settle is
whether the code does what was asked, whether it rebuilt something that already existed,
and whether the next session can carry on from it. These skills make an agent agree on
the goal, write the tests first, reuse what exists, stop for your approval and leave a
record, and each of those is held by a check that can refuse, not by a sentence in a
prompt. The reasoning is on the site:
[Why it exists](https://vasiloglou.github.io/dev-tools/why.html).

## What it gives an agent

- **Phase workflow.** One roadmap phase at a time, in seven steps: Orient, Discuss (with
  a timeboxed prototype), Specify (acceptance tests, locked before code is written),
  Plan, Implement, Verify, Close. You approve at four of them. Two advisory checks
  compare the plans with the agreed tests and with each other (two plans meant to run side
  by side that name the same file), and the change with the plans.
- **Milestone workflow.** A reviewed plan, a spec you approve before any code, an
  independent review of each change, and numbered records that are never edited. A
  review helper writes the brief, runs the reviewer in the other tool (Codex from Claude
  Code, Claude Code from Codex) and keeps a findings ledger; a repaired file counts as
  unreviewed until a later round reads it.
- **Component index.** A searchable map of what the code already does, so existing code
  is reused instead of written again. The agent can build it for a codebase that has
  none, check it against every change, and review it from the top: repair the index and
  list the code changes it would suggest.
- **Architecture ontology.** Choose whether reviewed ownership is required, advisory or
  disabled at a workflow start. Exact lookup opens a reviewed assertion with its ruling and
  source lines. The component index remains the entry point for free-text discovery.
  [Component ontology walkthrough](https://vasiloglou.github.io/dev-tools/ontology.html).
- **Recorded component searches.** Projects can turn on `require_search` to require
  a search receipt and reuse decision for new or grown modules. The staged check,
  pull-request range and coder brief use the same GND rule vocabulary.
- **Project rules.** A project states which areas of its code may
  use which, and other rules about its components, and every change is checked against
  them: only what the change added is reported. The same file can hold rules about the
  plans of a phase, judged before the plans are approved, and rules about single files,
  such as a private file used only inside its component. Each rule can carry examples it
  must fail and pass on (`rules_check.py test`), and with GND 0.3.1 the check
  also names a rule that matched nothing, a misspelt value, and what an edit of the rules
  hides, and `rules_check.py suggest` reads off the code which areas it already keeps
  apart and where it almost does. The index is exported as plain facts;
  the rules are judged by [GND](https://github.com/vasiloglou/gnd-public), which the
  project installs separately. GND is what makes a rule a line of data and not another
  hand-written check, and what tells a new finding from one that was already there:
  [Project rules and GND](https://vasiloglou.github.io/dev-tools/rules.html).

- **Hand-offs.** Unfinished work moves to another assistant, another account or another
  machine with what the session knew. `dev-handoff` writes a note for the branch (goal,
  what was verified, next step, decisions, your instructions, jobs and data outside git),
  a check says what would be lost (uncommitted files, unpushed commits, empty sections, a
  pasted key), and the files git ignores are copied to the other checkout. `dev-takeover`
  lists the hand-offs, checks the machine, verifies the note against the code and
  continues from its next step. The note informs; it approves nothing.

A project picks the workflow that fits it. Both use the component index, and the hand-off
skills work with either.

## How a project takes it

This repository is the canonical source. A project lists what it wants in a
`.devtools.toml` file, and the sync command copies those skills and scripts into the
project, where they are committed. The project takes no dependency on this repository.

```bash
uv run --no-project --python 3.11 python path/to/dev-tools/devtools/sync.py apply --project .
```

```bash
uv run --no-project --python 3.11 python path/to/dev-tools/devtools/sync.py check --project .
```

- `apply` copies the files and records each one in `.devtools-receipt.json`. It writes
  nothing unless every file can be written: a file the project edited by hand needs
  `--force`, and an existing file it does not manage yet needs `--adopt`.
  When a synced file or an `after_apply` command uses `.devtools/bin/dvt-python`,
  sync also manages that launcher. Existing configurations can pick up the launcher
  with their next `apply`. An explicit mapping for its destination takes precedence.
- `check` compares the managed files with the receipt, then, run from a dev-tools
  checkout (or given `--source`), with dev-tools: it says whether an apply would change
  files, and from which commit the project was synced. `check --receipt-only` does the
  first part alone and needs only the project, for a CI job with no dev-tools checkout.
- Both name a shipped unit the config does not take when a synced file names it (a skill
  that cites `review-pr`, say, when `review-pr` is not synced), and a unit that is new
  in dev-tools since the last sync, until the next `apply`. A workflow the project takes nothing from is not
  named. To stop hearing of a unit, list it in `.devtools.toml`:
  `declined = ["skills/milestone/review-pr"]`; a folder covers every unit under it.
- A keep-only sync can still lack `skills/commit-checks` or `skills/coders`.
  Check the saved sync client's workflow entry and `skills/workflow-routing`
  even for custom destinations. With a source, `check --strict` exits 5 for
  missing required units even when they appear under `declined`.
  [Reconcile feature choices per client](docs/adopt.html#feature-choices) after
  upgrades. Receipt checks and sync never acknowledge a release for the owner.
- The sync reads the latest dev-tools. Before it reads the checkout, `apply` (and
  `check`, `survey`, `compare`) runs `git fetch` for the checkout's upstream; a checkout
  that is only behind it delivers the upstream's files and says so, and the checkout
  itself is not changed. A checkout with commits or uncommitted changes of its own is
  delivered as it is, with a warning, and so is a tag or a detached `HEAD`, which is how a
  project pins a version. `--as-is` skips the fetch and reads the checkout as it is.
- Exits: `check` exits 1 when a synced file differs from the receipt. `check --strict`
  also exits 5 when the project is not current, a required unit is missing, a unit is named
  or new, or the comparison with dev-tools could not be made.

Rules that belong to one project go in a file that project owns,
`references/project.md` beside the synced skill. The sync never touches it.

A project that already has its own copies of these skills moves to the shared ones with
the `adopt-devtools` skill (`skills/adopt-devtools/SKILL.md`, read from this checkout). Two
commands that write nothing do the looking:

```bash
uv run --no-project --python 3.11 python path/to/dev-tools/devtools/sync.py survey --project .
```

```bash
uv run --no-project --python 3.11 python path/to/dev-tools/devtools/sync.py compare --project .
```

- `survey` finds the project's copies of what is shipped here, including copies under
  another name, and `survey --toml` prints a starter `.devtools.toml` that keeps the
  project's paths.
- `compare` lists every file an apply would replace and how many of the project's lines
  are in no shipped file; `compare <path>` prints those lines. The skill decides what
  happens to each one before anything is overwritten.

A project that was planned with GSD moves to the phase workflow with the `move-from-gsd`
skill (`skills/move-from-gsd/SKILL.md`, read from this checkout). Both keep the plan in
`.planning/` and name phase folders the same way, so the folder of a finished phase stays
as it is; the roadmap, the requirements and the state are rewritten in the format the
phase tool reads, and GSD's own files are kept in `.planning/archive/gsd/`:

```bash
uv run --no-project --python 3.11 python path/to/dev-tools/devtools/from_gsd.py survey --project .
```

```bash
uv run --no-project --python 3.11 python path/to/dev-tools/devtools/from_gsd.py convert --project . --dry-run
```

- `survey` writes nothing. It lists the plans GSD keeps (the root plan and any
  workstreams), every phase with the status it will get, the requirements, the decisions,
  GSD's install inside the project, and what needs a decision first: which plan to move,
  a phase GSD did not finish, phases it had put off, a roadmap that restarted its numbers.
- `convert` writes the planning files and a record of every choice it made. Phase numbers
  are kept, and a requirement keeps its id with `REQ-` in front (`AUTH-01` becomes
  `REQ-AUTH-01`). A phase GSD did not finish is taken up again from its discussion, with
  GSD's plans for it kept as input in a `gsd/` folder inside the phase folder. Phases GSD
  had paused or left in its backlog are listed, not queued.

A GSD project whose milestones are each a stretch of work of their own (several
workstreams, phase numbers that start again) can take the milestone workflow instead:
nothing is converted, GSD's files stay as history, and the guide's last section has the
steps.

Only GSD has a converter. `sync.py survey` names a plan kept by another planning tool (Spec Kit,
OpenSpec, Kiro, BMAD, Task Master, Agent OS, or a `.planning/` folder in another format), and
`skills/adopt-devtools/SKILL.md`, "Coming from another planning tool", says how it is carried
by hand.

See `examples/phase-project.devtools.toml` for a complete project file
(`examples/milestone-project.devtools.toml` for the milestone workflow), and
`examples/components-check.yml` for a GitHub Actions job that checks the index on every
pull request (`examples/rules-check.yml` does the same for a project's own rules). A new project on
the phase workflow follows the first sync with
`.devtools/bin/dvt-python .claude/skills/process-phase/scripts/phase_tool.py setup`. The milestone workflow has no
setup command: it needs the planning folder with a `PROJECT.md`, which the project's own
scaffold step writes (its `references/project.md` names it).

dev-tools requires Python 3.11 or newer.
Set `DVT_PYTHON` to the executable name or path of the interpreter to use. The synced launcher is `.devtools/bin/dvt-python`, and each plugin ships it at `bin/dvt-python`. It starts Python with `-B` and exports `PYTHONDONTWRITEBYTECODE=1` to prevent bytecode writes by ordinary child interpreters. For direct Python calls or children that ignore the environment, use `-B` explicitly.

## Or install it as a Claude Code plugin

Choose one plugin from the `dvt` marketplace. In this checkout, either plugin
can route a project to its roadmap or milestone workflow. The offline setup
checks cover both clients. Live discovery and execution need separate verification.

```bash
claude plugin marketplace add vasiloglou/dev-tools
```

```bash
claude plugin install dvtp@dvt
```

Both packages contain 19 skills, five helper agents, the 23 roadmap templates
and pytest support. Use the installed namespace for skills and agents such as
`/dvtp:review-pr`, `/dvtm:review-pr` or `dvtm:phase-researcher`.
The retired `phase-implementer` role remains for compatibility. The supervisor
uses the coder tooling for implementation.
Use `--scope project` to record the plugin in `.claude/settings.json`.

| Workflow | Canonical entry in either namespace | Existing command |
|---|---|---|
| Roadmap | `process-roadmap-phase` requires explicit owner invocation | `/dvtp:process-phase` |
| Milestone | `process-milestone-phase` allows discovery and retains the spec and owner gates | `/dvtm:process-phase` |

The existing commands keep the original arguments and discovery policy. Neither
alias preauthorizes tools. If the selected workflow differs, the alias returns
the qualified canonical command for the owner and stops without writing.
Only the canonical roadmap entry retains the original tool allowlist.

Both canonical entries, `start-milestone` and `process-milestone` check the
requested workflow before starting their protocols. A conflict stops the
invocation without writing. The installed milestone coordinators use
`process-milestone-phase` directly. Synced projects keep `process-phase`.

For a read-only preview across milestones, invoke `/dvtm:process-roadmap NAME`
or `/dvtp:process-roadmap NAME`. Add `preview select=rule-backends` to focus on
specific milestones while retaining their producers as evidence. Each row shows
the first unfinished phase and the inputs or rulings it needs.
Use `status` to inspect an interruption and `resume` through the authorized host to continue the saved selection.
[Six-milestone run and recovery walkthrough](docs/milestone.html#roadmap-preview)

A saved workflow takes precedence over the package default. The shared checks
also consult the sync receipt and existing planning history. An unbound project
defaults to roadmap with `dvtp` and milestone with `dvtm`. Conflicting choices or
ambiguous histories require reconciliation. Switching packages never converts
planning files or grants permission to start trials or capture usage.

An ongoing supervisor can advance an approved milestone, one direct phase or one
explicit roadmap phase from either standalone installation. It checks current
authority and completion receipts before advancing. Measured work requires a
qualified Codex controller and separate authority for the independent review.
An ordinary roadmap can run from either harness without capture.
[Supervisor interface and resume](https://vasiloglou.github.io/dev-tools/coders.html#advance-workflow).

When upgrading from `dvt-phase` or `dvt-milestone`, uninstall the old plugin, refresh the
`dvt` marketplace and install `dvtp@dvt` or `dvtm@dvt`, respectively. Update project
settings and any saved commands that use the old namespace. A disabled old
name can remain alongside its enabled replacement. Enabling both `dvtp` and
`dvtm` for the same client requires an explicit provider choice.

Update every installed plugin and synced admission reader before committing an
ownership mode. A fresh policy can start in advisory mode and report gaps as the
owner builds the census. Required mode keeps a start pending until the reviewed
evidence is complete. Disabled skips the check until the owner re-enables it.
Commit the repair or mode change and resume with the original kind and target.
Existing enforced policies and dated grace periods keep their semantics.
[Ontology adoption and upgrade](https://vasiloglou.github.io/dev-tools/adopt.html#ontology-admission).

After updating dvtm or dvtp, complete the per-project upgrade with the
[required historical backfill and replay check for opted-in projects](https://vasiloglou.github.io/dev-tools/token-accounting.html#post-upgrade).

A plugin is one copy that every project shares, so what a synced copy keeps beside the skill
lives in the project instead:

| Synced copy | Plugin |
|---|---|
| `references/project.md` beside the skill | `.devtools/project.md` |
| `scripts/<script>.settings.json` beside the script | `.devtools/<script>.settings.json` (same keys; none means the defaults) |
| `.devtools/bin/dvt-python .claude/skills/<skill>/scripts/<script>.py` | `${CLAUDE_PLUGIN_ROOT}/bin/dvt-python ${CLAUDE_PLUGIN_ROOT}/skills/<skill>/scripts/<script>.py`, run from the project root |
| `{{devtools:planning_dir}}` filled from `.devtools.toml` | `.planning` in the milestone skills' text |

Complete plugin installation or sync before applying repository routing. For a synced
Codex phase repository, run from the project root:

```bash
.devtools/bin/dvt-python .agents/skills/workflow-routing/scripts/setup.py preview --project . --workflow phase --codex sync
```

Use the actual synced destination for Claude Code, or the installed plugin's
`bin/dvt-python` and `skills/workflow-routing/scripts/setup.py` for a plugin route.
The launcher uses Python 3.11 or newer via `DVT_PYTHON` when needed. Choose plugin,
sync or disabled per harness. For each plugin route, pass its exact installed
root through `--codex-plugin-root` or `--claude-plugin-root` when needed.

For example, to keep a roadmap with both plugins enabled in Codex, set
`P` to the active `dvtm` installation and preview its route from the project root.

```bash
"$P/bin/dvt-python" "$P/skills/workflow-routing/scripts/setup.py" preview --project . --workflow phase --codex plugin --codex-plugin-root "$P" --codex-provider dvtm
```

Each client can select `dvtp` or `dvtm` independently. With two enabled
providers and no saved choice, include `--codex-provider` or `--claude-provider`
for that client. With a single provider, the verified root identifies it.
Setup saves the names under `providers` in the project configuration and
hook receipt. A conflicting root stops setup before writes.

Project plugin flags can be partial. Enabling another plugin leaves the
saved route and guard in force. Explicitly disabling the bound plugin stops
its callbacks. Setup reads only project flags, so supply the provider yourself
when multiple installations are enabled across settings scopes. Older plugin
routes without a saved provider belong to `dvtp` for phase and `dvtm` for
milestone. With both enabled, name the original provider to keep it.

An unchanged sync can still carry a new release, and disabled hooks cannot
announce it. For one optional [readiness review](https://vasiloglou.github.io/dev-tools/adopt.html#readiness-setup)
add `--readiness --target main` to preview, using your integration ref. After
owner approval repeat those options with `apply --approve TOKEN`. This adds
SessionStart to routing. Each developer still chooses local permission for
each client and checkout. Always run the workflow entry check. If monitoring
is off, confirm provider enablement with the developer before work. Live activation
remains unverified. Keep the mandatory fresh-turn gate.

Apply the same arguments with `apply`. Setup owns the delimited routing block,
the Claude import when it adds one, and `.devtools/workflow-routing.json`.
It registers one managed `UserPromptSubmit` handler in each enabled harness's
project hook settings. Keep the companion and receipt under
`.devtools/workflow-routing/` with those settings. The callback uses
`DVT_PYTHON` or `python3` (3.11 or newer) and reads workflow state from the
current worktree. It supplies `unknown` when it cannot establish the state.
The existing workflow still owns the approval gates.
Add `--write-guard` to opt in to a `PreToolUse` check for Codex `apply_patch`
and Claude Code `Write` and `Edit`. A recognized pending gate blocks
implementation destinations while allowing designated planning edits.
For roadmap work, the guard checks the primary or registered branch and the
committed plan inventory from plan approval through completion. Detached HEAD
has no branch authority, so the guard abstains. For milestone work, keep the
delegated ruling in the first paragraph below its phase heading. Commit the
whole ruling with the exact spec digest, including any wrapped lines.
Use `--no-write-guard` to remove the guard. Shell and MCP writes have their
own permission paths. The repository's commit-range check still runs
independently of local hook settings.
In Codex, open the trusted checkout and review new or changed definitions in
`/hooks`. In Claude Code, trust the checkout and restart the session to reload
project settings. Doctor verifies configuration. A real prompt verifies execution.
Keep the rest of the instructions and policy in the adopting repository.
Roadmap setup and routing setup work in either order. In a fresh clone, deliver
the selected artifacts, then run `doctor --project .` with the current plugin roots.
After a delivery upgrade, preview and reapply. Migrate obsolete `dvt-phase` or
`dvt-milestone` selections to `dvtp` or `dvtm` before applying routing.
For noninteractive Claude Code (`claude -p`), grant the selected intake and its
read-only inspection command. For example, for phase 1 in a synced checkout,
pass `--allowedTools 'Skill(route-roadmap-phase)' 'Bash(".devtools/bin/dvt-python" ".claude/skills/workflow-routing/scripts/setup.py" inspect --project . --harness claude --phase 1)'`
before `--` and the prompt. Match the project and phase arguments that the
command uses. For plugin delivery use `Skill(dvtp:route-roadmap-phase)` or
`Skill(dvtm:route-roadmap-phase)` with the selected plugin's absolute launcher
and script paths, keeping the double quotes around each path. Inspection returns the selected provider's
`process-roadmap-phase` command. The owner must invoke it explicitly.

To disable a route or move between sync and plugin, run its current setup script before removing
its delivery. Retire one installation at a time. For example, to disable
Codex while keeping a different Claude Code provider, set `C` and `P` to
the current Codex and Claude Code plugin roots respectively.

```bash
"$C/bin/dvt-python" "$C/skills/workflow-routing/scripts/setup.py" preview --project . --workflow phase --codex disabled --claude plugin --claude-plugin-root "$P"
```

Repeat with `apply` after checking the preview. For sync, run the retiring
client's synced script.

For a provider switch, compare the client's saved name and workflow in
`.devtools/workflow-routing.json` with the receipt under
`.devtools/workflow-routing/hooks.json`. Set `P` to the new enabled plugin
root. For example, keep a Codex roadmap and move from dvtp to dvtm.

```bash
"$P/bin/dvt-python" "$P/skills/workflow-routing/scripts/setup.py" preview --project . \
  --workflow phase --codex plugin --codex-plugin-root "$P" --replace-provider codex dvtp dvtm
```

Include the peer's active delivery and root when applicable. Save the
approved target and active peer delivery outside the project before
repeating with `apply`. An interrupted transfer can only finish forward.
Keep the pending receipt intact, restore the exact approved bytes at the
original roots if needed and retry the identical request.
After success omit the replacement option and check for an empty preview.
For 0.1.96, use first setup with the existing workflow. That release had no
routing receipt. See [upgrade and recovery](docs/adopt.html#provider-upgrade)
for inspection, mixed delivery and previous-release checks.

For guard changes and upgrades, select each active delivery explicitly.
For mixed delivery, upgrade the plugin and sync the tracked copies first. Preview
with both harness selections, reapply from the selected installed launcher,
and run doctor with the current plugin roots. In a fresh session, ask to
resume a numbered roadmap phase and check the selected intake skill, phase and
pending gate. The routing instructions call for opening the installed owning
skill first and reading each authoritative file in a separate tool call.
Wait for each result, including when reading recorded facts to answer a direct
question about current state. For an existing milestone plan or phase spec,
the owning skill checks the on-disk gate before editing. A request to stop at
that gate leaves the existing artifact intact.
If context is missing, confirm the worktree and the active installation with
doctor, then re-trust changed Codex hooks or restart Claude Code. If context is
`unknown`, inspect the recorded state and branch before proceeding. The
manual roadmap execution invocation still applies after successful intake.

The installed-artifact rehearsal verified all 40 Codex cases on plugin
version 0.1.94, including prompt context and intercepted writes in write-capable
worktrees. All 40 native Claude Code cases remain pending, including every
routine-fix and ambiguous-write case. Both callback adapters were tested offline.
[Rehearsal results and coverage limits](.planning/milestones/automatic-workflow-routing/evidence/phase-4/final-codex/README.md)

[Adoption workflow](https://vasiloglou.github.io/dev-tools/adopt.html#workflow-routing)

Codex installs the same plugins from the same marketplace:

```bash
codex plugin marketplace add vasiloglou/dev-tools
```

```bash
codex plugin add dvtm@dvt
```

Codex leaves `${CLAUDE_PLUGIN_ROOT}` empty, so each skill says where the plugin's folder is:
two levels above its `SKILL.md`. `codex plugin add` has no scope option: it installs the
plugin for the user, in every project.

Pick the sync when the project changes the skills themselves, keeps a planning folder other
than `.planning` on the milestone workflow, runs the component index in CI (CI needs a copy
of `components_index.py` in the project), or wants Codex to take the skills for that project
only. Both plugins include `skills/process-phase/pytest/phase_selection.py`.
Copy it to the project's `conftest.py` for `pytest --phase NN` or the explicitly
selected milestone acceptance suite, `pytest --milestone NAME/phase-N`.

### Check a plugin change offline

In a dev-tools checkout with Git and Python 3.11 or newer, run
`bash devtools/ci_local.sh parity`. It exercises each generated installation
alone with the roadmap and milestone workflows under both client configurations.
With both providers enabled it checks unbound refusal and inspects saved
routes before and after replacing each provider. The PR and release checks
require the reviewed runner, catalog, instruction content and observed results.
See [how to review a changed expectation](CONTRIBUTING.md#reviewing-new-expectations).
The result applies to the tested tree. Check the installed version before
using a new entry and
[upgrade existing routes](https://vasiloglou.github.io/dev-tools/adopt.html#provider-upgrade)
without changing the saved workflow. Live client behavior and changes to the
meaning of instructions need separate verification.

`plugins/` is generated from `skills/` and `agents/` by `devtools/build_plugins.py`. Never
edit it by hand. A change to a skill is released as a new plugin version, since Claude Code
keeps an installed version until the version number changes:

```bash
uv run --no-project --python 3.11 python devtools/release_plugins.py bump
```

runs on the branch with the change: it raises `devtools/PLUGIN_VERSION` (patch by default;
`minor`, `major` or `X.Y.Z` also work) and rebuilds `plugins/`, and the result is committed
with the change. After the pull request is merged:

```bash
uv run --no-project --python 3.11 python devtools/release_plugins.py tag --github
```

runs on `main`. It tags `plugins-vX.Y.Z` with notes from the commits since the last release,
pushes the tag and creates the GitHub release. Without `--push` or `--github` it only tags
locally, and `--dry-run` prints the tag and notes. `release_plugins.py status` says whether
a release is due.

## Developed with itself

Since 2026-11-21 this repository is a project that uses dev-tools, as well as the place
dev-tools is kept. Its first milestone, `component-index`, gave the project an index of
its own code; its plan, specs, review rounds and records are in
`.planning/milestones/component-index/`.

- **Which workflow.** The milestone workflow, from the released `dvtm` plugin,
  which `.claude/settings.json` turns on. The released version runs, not the branch: a
  phase that changes a skill is still run by the released text of that skill.
- **Where the work is kept.** Each milestone is a folder under `.planning/milestones/`,
  with its plan, its phase specs, its review rounds and its numbered records.
  `.planning/PROJECT.md` is the one-page statement the skills read first.
- **Where its rules are.** [`.devtools/project.md`](.devtools/project.md): which work
  takes a milestone and which is a plain pull request, the gate commands, how reviews are
  run and kept, the design rules every spec answers, and what needs the owner each time.
  It is a complete example of the file a project writes for itself when it installs a
  plugin.
- **Where its component index is.** [`.devtools/components/`](.devtools/components/COMPONENTS.md):
  one entry for each module of `devtools/` and `skills/`, searched before a module or a
  function is written. `search-cases.md` beside it holds the questions it was tested
  against.
- **How a feature ships.** Use one implementation and test it in each plugin
  installed alone. The [export inventory](devtools/plugin_inventory.json)
  protects existing paths. The [offline cases](tests/fixtures/plugin-parity/cells.json)
  pair success with refusal or absence. The [contribution rule](CONTRIBUTING.md#every-feature-ships-in-both-plugins)
  explains how to register paired additions and check compatibility before release.
- **What it changes for a contributor.** One thing: a test fails while that index is out
  of date, which a change to a script usually makes it, and the failure names the command
  that regenerates it. Otherwise a fix is a pull request, as
  [CONTRIBUTING.md](CONTRIBUTING.md) says, with no milestone and no record.

The site has the same account with the lanes side by side:
[dev-tools runs on this workflow](https://vasiloglou.github.io/dev-tools/milestone.html#own-use).

## What is here

| Path | What |
|---|---|
| `skills/phase/process-phase/` | The phase workflow. `scripts/phase_tool.py` owns the status transitions and checks, and `phase_tool.py setup` writes a new project's starter planning files. `scripts/coder_pool.py show` prints which coding assistants Implement may run in parallel and how many at once, from a team file and each developer's own. |
| `skills/phase/phase-tests/` | How a phase's acceptance tests are written and locked. |
| `skills/phase/pytest/phase_selection.py` | A pytest plugin: `pytest --phase NN` runs one phase's acceptance tests, and plain `pytest` leaves out phases that are not complete. |
| `agents/` | Helper agents the phase workflow's steps hand work to (test writer, researcher, implementer, verifier, code reviewer). Phase workflow only: the milestone workflow's review runs in a different tool. |
| `skills/milestone/` | The milestone workflow: `start-milestone`, `process-milestone`, `process-phase`, and `review-pr` for a pull request. `process-phase/scripts/review_tool.py` writes a review brief, runs the reviewer in the other tool in the background, and reports which files a finished review covers; for a PR, which `review-pr` asks it for, it reviews the diff at its head and posts the result only with the owner's approval. |
| `skills/coders/` | Commit attribution, the check for missing or malformed coder trailers, standing lines by coder and component, the history of repaired and rewritten lines, a periodic question about configured agents and versions, and opt-in phase-workflow trials with separate evidence and per-coder comparisons. See the [coder guide](https://vasiloglou.github.io/dev-tools/coders.html). |
| `skills/components/` | The component index: the skill (consult, update, build, review) and `scripts/components_index.py`, which generates, checks and searches it, drafts entries for unclaimed files, checks a change before a PR, lists leads for a review, and writes the index as facts. `scripts/rules_check.py` also judges the shipped hand-off rules with GND and checks a project's own rules about its components (layers, and rules it writes) with GND, and reports only what a change added. |
| `skills/handle-issue/` | How an agent handles a GitHub issue in either workflow: reproduces and classes it, checks the component index, and routes it to a test-first fix in its own pull request, an amendment to the plan, or a reply. It drafts every comment, label, close and new issue and posts only with the owner's approval. |
| `skills/dev-handoff/`, `skills/dev-takeover/` | Moving unfinished work on a branch to another assistant, account, developer or machine, in either workflow. `dev-handoff/scripts/handoff.py` writes and checks the branch's note, lists and copies the files git ignores between checkouts, lists the hand-offs a machine can take over, and reports whether a checkout and its machine are ready to continue. It commits, pushes and deletes nothing. |
| [gnd-application](skills/gnd-application/SKILL.md) | [Guide and example](https://vasiloglou.github.io/dev-tools/gnd-application.html). On request, turn an approved plan into a new application in an empty directory using a pinned GND revision. Generate the project and verify the model, conformance and public entry point. Each requirement gets replayable evidence. Unbound external lookups leave the plan incomplete. |
| `skills/disk-cleanup/` | What coding agents leave on the disk, in either workflow: `scripts/disk_cleanup.py scan` reports git worktrees, scratch folders in the temp directory, session history, package caches and build output, each in a tier (safe, review, keep) with its evidence; `scan` reads and changes nothing. `remove` removes the rows the user names, each judged again first, by the tool that owns it. |
| `skills/adopt-devtools/` | How an agent moves an existing project from its own process skills to these, without losing the project's rules. Read from this checkout; never copied into a project. |
| `skills/move-from-gsd/` | How an agent moves a project planned with GSD to the phase workflow, keeping its phases, requirements, decisions and history. Read from this checkout; never copied into a project. |
| `devtools/sync.py` | The sync command: `apply`, `check`, and for an existing project `survey` and `compare`. |
| `plugins/`, `.claude-plugin/marketplace.json` | The Claude Code plugins `dvtp` and `dvtm` and the marketplace that lists them. Generated by `devtools/build_plugins.py`. |
| `devtools/build_plugins.py`, `devtools/release_plugins.py` | Build `plugins/` from the skills (`--check` reports a stale build), and release a plugin version (`status`, `bump`, `tag`). |
| `devtools/from_gsd.py` | Reads a GSD planning folder (`survey`) and rewrites it in the phase workflow's format (`convert`). |
| `docs/` | The documentation site (plain HTML, served by GitHub Pages). |
| `tests/` | Tests for the sync command, the GSD converter, the plugin build and release, and the scripts a project runs after a sync or from a plugin. One test fails while dev-tools' own component index is out of date. |
| `.planning/`, `.devtools/project.md`, `.devtools/components/`, `AGENTS.md` | dev-tools' own use of the milestone workflow, which it is developed with: its milestones and their records, its rules for the skills, the component index of its own code, and the words the work uses. Not part of what a project takes. |

## Tests

Install the pinned GND executable on `PATH` for the full suite. See [CONTRIBUTING.md](CONTRIBUTING.md) for the install command.

```bash
uv run --no-project --python 3.11 --with pytest python -m pytest tests -q
```

## Contributing

Contributions come in as pull requests from a fork. `main` takes changes only through a
pull request, and the maintainer reviews and merges each one. See
[CONTRIBUTING.md](CONTRIBUTING.md).

## License

[Apache License 2.0](LICENSE). You may copy the skills and scripts into your own
project, change them and redistribute them; keep a copy of the license and of the
[NOTICE](NOTICE) file with what you redistribute.
