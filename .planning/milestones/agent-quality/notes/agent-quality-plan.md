# Milestone plan: agent-quality

**Goal.** A project that uses dev-tools can say, from its own git history and review
rounds, which coding agent wrote each component, how many of that agent's lines were
later repaired or rewritten, and how often its coding rounds were sent back. dev-tools
asks the owner, on a cadence, whether the coding agents it runs are still the ones to
run. In the phase workflow, a share of the tasks a primary coder implements is also given
to secondary coders (models of DeepSeek, Qwen, Moonshot, Gemini and Z.ai), whose result is
scored by the same gate and never reaches the branch.

**Status.** Approved by the owner at the plan gate on 2026-11-29 ("Approve as proposed"),
with every open decision as the plan proposes: `001-plan.md`. No code is written: phase 1
starts at its spec's owner gate.
- **Lane ruled, 2026-11-29 (o).** The evidence lane, as this milestone of six phases
  (D1).
- **Plan review, round 1 (r1).** Chosen by the owner on 2026-11-29 ("Run the review",
  D17). `notes/reviews/plan-r1`, run 2026-11-29 with the review helper and `--subject
  plan`; reviewer Codex, read-only, its default model at effort `high`; brief SHA-256
  `832203d1764ca9a02b539314542ffbbac7b510317527b44eda0c625dfc03c85e`; this plan as
  reviewed, SHA-256 `0df9d9a5466541e56112142b46715f848e8d26994e80fad31963d95de2583d0d`.
  `VERDICT: CHANGES_REQUESTED`, with 15 findings. All 15 were reproduced, and all 15 are
  repaired here and in the phase 1 spec, marked `(r1 Fn)` at each site. One reviewer is
  one reviewer.
- **Plan review, round 2 (r2).** Chosen by the owner on 2026-11-29 ("Run round 2").
  `notes/reviews/plan-r2`, the same instrument and reviewer; brief SHA-256
  `96a42e5e524539af078ed212a3d67083b2f6d94d93ccdf24522ea9707ed334dc`; this plan as
  reviewed, SHA-256 `97f22d4a8e2601a1fb5b2d535fc86fa133cebd44acfda800e9a0ca2a2bd499ad`.
  `VERDICT: CHANGES_REQUESTED`, with 17 findings. All 17 were reproduced: 15 are repaired,
  marked `(r2 Fn)`, and 2 are deferred (F9 to the owner's ruling on the phase 1 spec's
  S7, F10 to phase 2's spec as Q8). **The repaired bytes carry no review opinion.**
- **The stop rule fired on r2.** 14 of its 17 findings attack text that r1's repairs
  created, which is more than half, and the count rose from 15 to 17 while the share of
  blocking findings fell. By `review-convergence.md` the review is now measuring the
  repairs, not the plan. There is no third round, and the budget allowed none. The next
  instrument is phase 1's corpus and tests.
- **Review budget for this plan**, declared before any round: at most two rounds (r1,
  r2). The stop rule of `review-convergence.md` ends it earlier.

  | Round | Seats | Per-seat counts | Self-inflicted / total | Blocking / total | Severity ceiling | Verdicts |
  |---|---|---|---|---|---|---|
  | r1 | 1 (Codex) | 15 | 0 / 15 (no earlier repair) | 13 / 15 | blocking | CHANGES_REQUESTED |
  | r2 | 1 (Codex) | 17 | 14 / 17 | 9 / 17 | blocking | CHANGES_REQUESTED |
- Written with `start-milestone` (the installed dvt-milestone 0.1.7; the scripts run for
  this plan are the built copies under `plugins/`, at 0.1.9), on main `d878631`.

**Done when** (the completion predicates; each is a gate with an exit code, or a ruling):

- C1. In a fixture repository, a commit that changes a counted file and names no coder
  makes `coders_tool.py check --base <commit>` exit 1 and name the commit; with the
  trailer added, the same command exits 0.
- C2. In a fixture repository with two coders, `coders_tool.py who --json` gives each
  component's lines by coder, and the sums equal the line counts of the files.
- C3. In a fixture repository where a `fix` commit replaces three lines one coder wrote
  and a later commit of another type replaces five lines a second coder wrote,
  `coders_tool.py report --json` gives the first coder 3 repaired lines and 1 repair, the
  second 5 rewritten lines, and every rate with its numerator and denominator.
- C4. With a stamp older than the interval, `coders_tool.py versions --due` prints each
  agent's installed version and the models configured, and exits 3; with a fresh stamp it
  prints nothing and exits 0. A machine with no stamp is due (r1 F15). No test starts a
  real coding CLI or reaches the network.
- C5. A task's coding rounds are rows of a file the tool writes: a round the scope gate
  refused is a row with that outcome, and `report` counts it for the coder that ran it.
- C6. Each secondary coder the owner approves is run on one real task brief through its
  own command line, and the record holds the run's scope-gate exit, the exit of the
  task's test and the transcript's digest. A coder whose run did not end with both exits
  0 is recorded as that, and ships no command line (r1 F15).
- C7. A trial in a fixture repository writes one result file and one patch into a folder
  named before it starts, and changes nothing else of the phase branch: the same `HEAD`,
  the same index tree, and the same digest for every other modified and untracked file,
  in a fixture where the primary's files and the rounds file are already modified. It
  leaves no worktree behind. The result holds the scope gate's exit, the exit of the
  task's test or that it was not run, and the digest of the patch; the supervisor adds
  the row to the rounds file from it (r1 F12; r2 F14, F15).
- C8. `uv run --no-project --with pytest python -m pytest tests -q` exits 0,
  `python3 devtools/build_plugins.py --check` exits 0,
  `python3 plugins/dvt-milestone/skills/components/scripts/components_index.py --check --strict`
  exits 0, and `devtools/ci_local.sh` exits 0 before each push.
- C9. `README.md`, `docs/phase.html`, `docs/milestone.html` and a new page of the site
  describe the behaviour, with captures from real runs; both example configs apply as
  they are.
- C10. A close record, after the close review.

## 0. Binding design rules

Every spec discharges each rule below by name, or argues in one sentence that it does not
apply. The rules are the project's seven standing design rules (`.devtools/project.md`,
"Standing design rules") and the nine that follow.

- **S0.1 A coder is named or reported as unknown.** No command guesses who wrote a line.
  A commit without a coder is counted under `unknown`, and an inferred coder (D5) is
  marked as inferred in every row that holds it.
  - *Prevents:* a report that credits or blames the wrong agent with a confident number.
  - *Discharged by:* naming each function that maps a commit to a coder, and the test
    whose fixture holds a commit with no trailer.
- **S0.2 A count comes with its denominator, and there is no score.** Every rate is
  printed as numerator, denominator and rate. No command prints a rank, a grade or one
  number that combines measures.
  - *Prevents:* a coder with 2 commits read as better or worse than one with 200, and a
    composite that hides which measure moved.
  - *Discharged by:* naming each rate the phase adds, and the test that pins its three
    fields; the absence of a combined field is pinned field for field.
- **S0.3 Data is written by the tool and read with a parser.** What a later command reads
  (the trailer, the rounds file, the stamp) is written by `coders_tool.py` in a format
  with a grammar: a git trailer, JSON Lines, JSON. No command reads a Markdown table or
  its own printed lines back. A report is rows before it is lines: one function returns
  the rows, another prints them.
  - *Prevents:* code fitted to its examples (`standing-rules.md`), and the class issue 40
    names, where a later tool parses prose an agent wrote by hand.
  - *Discharged by:* naming the writer and the reader of each file, and the function that
    returns the rows.
- **S0.4 A test brings its own repository and its own tools.** A test that needs history
  builds it with `git init` under `tmp_path`. A test that needs a coding CLI, `npm` or
  `gh` puts a fake on `PATH`. No test starts a real coding agent, reaches the network,
  spends money or reads this checkout's history as its input.
  - *Prevents:* a suite whose exit depends on the machine, the branch or an account.
  - *Discharged by:* naming each test that runs `git` or a CLI, and where it comes from.
- **S0.5 No secret and no person in a committed byte.** A trailer, a rounds row and a
  report hold a tool, a model, an effort and a CLI version. They never hold a key, a
  token, an account name, a home path or an environment value.
  - *Prevents:* a public repository that names an account or leaks a key through a metric.
  - *Discharged by:* naming every field the phase writes to a committed file, and the
    test that feeds a pool entry with an account and an `env` and finds neither written.
- **S0.6 Nothing is installed, updated or paid for without the owner's yes for it.**
  `versions` prints commands and runs none. A trial runs only for a coder the project's
  configuration lists, within its cap. The shipped default lists none.
  - *Prevents:* a session that upgrades a CLI mid-phase, or spends on five providers
    because a skill said "sometimes".
  - *Discharged by:* naming every process the phase starts that installs, updates or
    reaches a paid model, and the test that shows the default starts none of those. A
    process that only reads (`git`, `coder_pool.py show`) is not one of them (r1 F13).
- **S0.7 A trial never reaches the branch.** A trial's code lives in its own worktree,
  cut from the task's base commit, and leaves as a patch file in the evidence folder. No
  command cherry-picks, merges or copies it into the phase branch.
  - *Prevents:* unreviewed code of a second coder landing beside the primary's.
  - *Discharged by:* the test that compares the phase branch before and after a trial:
    `HEAD`, the index's tree, and the digest of every modified and untracked file. A
    status line alone does not show that an already modified file changed (r1 F12).
- **S0.8 One file on the standard library, and scripts do not import each other.**
  `coders_tool.py` runs on the Python the other shipped scripts run on, and reaches
  `coder_pool.py` and `components_index.py` by starting them, as `phase_tool.py` does.
  - *Prevents:* a synced project that needs an install step, or a script that breaks
    when a project takes one skill without the other.
  - *Discharged by:* naming every import and every process the phase adds, and the test
    that runs the tool where the other script is absent.
- **S0.9 Today's lines and exits stay.** `coder_pool.py show`, `phase_tool.py`,
  `codex_gate.py` and `review_tool.py` print what they print on main for the same input,
  and their exits keep their meaning. A JSON output may gain a key, and keeps every key
  it has (r1 F10). A project with no `[trials]` table and no trailer in
  its history runs Implement exactly as today, except for the new gate where D6 rules it.
  - *Prevents:* a project's phase breaking on an update of dev-tools.
  - *Discharged by:* naming each existing command the phase's code path reaches, and the
    test that compares its output with main's.

## 1. Scope, sources and authority

**Scope:**

- a coder's identity, written on each commit that changes code, and a check that refuses
  a commit without one;
- which coder's lines each component and file holds today;
- a report of repairs, rewrites and coding rounds by coder;
- a periodic question to the owner about the versions and models of the coding agents a
  project runs;
- two more coders the pool can run (`qwen`, `kimi`), and through them and `gemini` the
  models of the five vendors the owner named;
- trials: the same task brief given to a secondary coder, scored and kept apart;
- the skill, the pages and the examples that describe these.

**Sources** (read for this plan):

| Source | What it gives |
|---|---|
| Owner, 2026-11-29, this session | "I want dev-tools to capture which code agent coded what component. The goal is to identify metrics on how many bugs and rewrites of the code were triggered"; "make sure dev-tools periodically asks the user to update the coding agents it depends"; "sometimes when codex does the implementation, also start the implementation with the secondary models that we usually use for panels and see how they do", naming DeepSeek, Qwen, Moonshot, Gemini and Z.ai |
| `.devtools/project.md`, "Which lane a piece of work takes" | A new skill, script or subcommand, or a change to a format a project's files depend on, takes the evidence lane as a milestone. Where the owner has not said which lane, propose one and wait |
| `.planning/PROJECT.md` | Each rule "is held by a check that can refuse, not by a sentence in a prompt"; "A project that synced takes no dependency on this repository"; "A script a project runs is tested here" |
| `CONTRIBUTING.md`, "What makes a change easy to accept" | The standing design rules |
| `skills/phase/process-phase/references/implement.md`, sections 1.1 and 2 | Who codes in the phase workflow: the coder pool, one brief and one red test per task, the scope gate after every round, one commit per task, and the three command lines that exist (codex, gemini, Claude Code) |
| `skills/milestone/process-phase/SKILL.md`, steps 3, 4 and 6 | Who codes in the milestone workflow: the driving agent. Where a phase's findings and its commit are recorded |
| `skills/milestone/process-phase/references/review-tool.md` | The findings ledger and `run.json`, which name a reviewer, a base commit and, for a fixed finding, the commit that repaired it |
| `skills/milestone/process-phase/references/review-convergence.md` | "a raw finding count is not a quality metric" |
| `.devtools/components/`, searched seven times with the built `components_index.py`, and its `review` run once | What exists (section 3, "What exists") |
| The close records of `component-index`, `issue-sweep` and `sync-reports` | No carryover names this milestone. Issue 40's lesson is taken as S0.3 |
| This machine, 2026-11-29 | The installed agents and how the five vendors' models are reached today (section 3, "Baseline") |

**Authority.** This plan is a proposal written by the agent. Nothing in it is approved
until the plan gate is recorded. The owner has not ruled a lane, so no code is written
before the gate. *Amended 2026-11-29 (o):* the plan gate is ruled and recorded
(`001-plan.md`), the lane with it. No code is written before phase 1's spec is approved
at its own owner gate. A merge, a release tag and anything posted to GitHub need the owner each
time (`.devtools/project.md`, "What needs the owner each time"). Running a paid model for
a trial or a prove run needs the owner's yes for that run (S0.6).

## 2. Contract proposal and product behaviour

Each paragraph is a proposal. The decisions it rests on are in section 10, and the exact
grammar, signatures and wording belong to each phase's spec.

### A coder, and where its name is written

A **coder** is the agent that wrote a change: a tool and a model, for example
`codex/gpt-6.2-astra` or `qwen/deepseek-v4-pro`. In the phase workflow it is the pool
entry the supervisor sent the task to. In the milestone workflow it is the driving agent.
A person who writes a change is the coder `human`.

The name is written on the commit, as a git trailer (D2):

```
Coded-By: codex/gpt-6.2-astra; effort=medium; cli=0.172.0
```

A commit two coders wrote carries two trailers. The tool prints the line
(`coders_tool.py stamp`) so an agent does not compose it, and checks it
(`coders_tool.py check --base <commit>`): every commit after the base that changes a
counted file carries at least one `Coded-By` trailer, and every one it carries is
well-formed, or the command exits 1 and names the commits (r1 F3). Planning files,
generated files and the folders the settings exclude are not counted. The check is a gate
in both workflows' phase records (D6).

Every commit that changes a counted file has a named writer of its trailer (r1 F2): the
supervisor for a task commit, naming the pool entry that coded it; the driving agent for
everything it wrote itself or through its own subagents, which in the phase workflow
includes the acceptance tests of Specify. A merge is checked when its result for a
counted file is not what git's own merge of its parents gives: it resolved a conflict,
or added something no parent had (r2 F5). A root commit is checked like any other when
the range holds one. The check is run on the commit
about to be made and again on the commit once made, so the commit that closes a phase is
not the one that escapes (r1 F1).

The trailer travels with a cherry-pick and a rebase, which is how the phase workflow
brings a track's commits to the phase branch. It is a statement by whoever committed:
the check verifies its form and that the tool is one the pool knows, never that it is
true.

### Who wrote what stands today

`coders_tool.py who [PATH ...] [--by component|file|folder] [--json]` reads `git blame`
at `HEAD` for the counted files, maps each line's commit to its coder, and prints lines by
coder for each component, taking the map of files to components from `components_index.py
facts --modules`. A file two components list is one group named for both, so no line is
counted twice (r1 F5). A project with no component index gets the same by file or by
folder. Only regular files that git reads as text are counted, and a line is what git
counts as one (r1 F4).

### What happened to it: repairs, rewrites and rounds

`coders_tool.py report [--since <commit|date>] [--by coder|component] [--json]`:

- **Lines written and lines still standing**, by coder.
- **Repairs** (D7; r1 F9). A repair is a commit of type `fix`, or a commit that carries a
  `Repairs:` trailer naming the review finding it repairs (`Repairs: phase-2-r1/F3`),
  which the agent that fixes a reproduced finding writes with the fix. The lines it
  replaces or removes are charged to the coders that wrote them. A commit is one repair
  however many findings it names. The report gives repairs and repaired lines by coder,
  and by the coder that made the repair. The findings ledger, a table filled by hand, is
  not read (S0.3).
- **Rewrites** (D8). Lines a coder wrote that a later commit that is not a repair
  replaces or removes, split into rewrites by the same coder and by another. A commit is
  a repair or it is not: no line is both repaired and rewritten.
- **Lines two coders share.** A commit with two trailers is the coder `a + b`, a row of
  its own. Git cannot say which of the two wrote a line, so none is split, and "the same
  coder" means the same set of names (r1 F9).
- **Rounds** (phase workflow, from phase 4). Tasks, rounds per task, tasks accepted on
  the first round, and rounds the scope gate refused, by coder. A task commit names its
  task in a `Task:` trailer, which is how a round finds its commit after a cherry-pick
  (r1 F11).
- **Trials** (from phase 6). For each secondary coder: trials run, how many ended with
  the scope gate and the task's test both exiting 0, and lines added beside the
  primary's (r1 F12).

Every rate has its numerator and denominator (S0.2). The report says how many counted
lines have the coder `unknown`.

### The question about the agents

`coders_tool.py versions` lists each agent the project runs: the installed version, the
latest the package registry names when it answers within a time limit (D11), and the
models the configuration names with the date the owner last confirmed them. Each row
has a role (D18; r1 F10; r2 F11): a coder the pool configures, with its model; the
reviewer the review helper would run, with its model and a mark where that is the
helper's built-in default; and the driving tool, which the skill names and for which no
model is claimed. The tools a trailer may name are not a source: they say what history
may hold, not what runs. Trial coders join the list in phase 6, when `[trials]` exists. `versions --due` prints that table and exits
3 when the last answer on this machine is older than the interval (D10; 14 days by
default), and prints nothing and exits 0 otherwise. The skills that start work
(`start-milestone`, `process-milestone`, both `process-phase`) run it first. When it is
due the agent shows the table and asks the owner: update (the tool prints the commands,
and the agent runs them only on a yes), keep, or ask again later. `versions --answered`
writes the answer and the date to a file of this machine, which git ignores.

It never updates anything itself, and never blocks: a registry that does not answer is
the word `unknown` in a column.

### Secondary coders

The pool learns two tools, `qwen` and `kimi`, each with its command line in
`implement.md`, which stays the one owner of the coder command lines. A pool entry may
name a model of the tool, so that one tool runs several (D12). On this machine `qwen`
already has models of Qwen, DeepSeek, Z.ai and Moonshot configured, `kimi` runs
Moonshot's, and `gemini` is a coder today.

### Trials

A project's coder configuration may hold a `[trials]` table (D13, D14):

```toml
[trials]
coders = ["qwen/deepseek-v4-pro", "qwen/qwen3.7-max", "kimi", "gemini", "qwen/glm-5.1"]
primaries = ["codex"]    # trials run beside these primary coders only (D19)
every = 5                # one task in five, chosen by a hash of the task's id; 0: on request only
max_runs_per_phase = 3   # a run is one trial coder on one task, its follow-up round included
```

When a task is chosen, the supervisor gives its brief, unchanged, to trial coders in
worktrees of their own cut from the task's base commit, while the primary coder works as
today. Each run is reserved against `max_runs_per_phase` before it starts, under a lock,
so tracks that run at once share one count and five coders on three tasks cannot become
fifteen runs (r1 F13). A run's rounds get the scope gate and then the task's test, each
with its own exit, as the primary's do (D15; r1 F12). Its result is a file beside its
patch in the evidence folder, from which the supervisor adds a row with `trial: true` to
the rounds file between tasks: the trial itself writes nothing the primary may be
writing (r2 F14). Its worktree is removed and nothing of it is merged (S0.7). At
the start of Implement the supervisor says in one line which tasks get trials and with
which coders.

The shipped default has no `[trials]` table, and without one no coder is started, no
worktree is made and no row is written (S0.6; r1 F13). The table, within its cap, is the
owner's yes for those runs (D14).

## 3. Dependencies and artifact homes

### Baseline, observed on 2026-11-29

- **Main is `d878631`**, plugin version 0.1.9, `release_plugins.py status`: "no change
  since the last release". The session branch `claude/agent-quality-metrics-0db534` held
  no commit of its own and was 22 commits behind; it was fast-forwarded to `d878631` for
  this plan.
- **Who codes today.** Phase workflow: `coder_pool.py show` resolves the pool
  (`KNOWN_TOOLS = ("claude", "codex", "gemini")`, default `["codex"]`), and
  `implement.md` holds a command line for each. The default pool entry has no model and no
  effort (`coder_pool.py show --root /dev/null --json`). No file records a round's
  tool and model as fields: the SUMMARY template's rounds table has a column "Codex
  rounds" and none for a tool or a model. `implement.md` keeps the transcripts out of
  git and commits a manifest of their file names, digests and task ids, from which a tool
  can sometimes be read and the model that ran cannot (r1 F6, F7; r2 F17). Milestone workflow: the driving agent codes, and nothing names
  it.
- **What history holds.** Of this repository's 198 commits at `31249da`, 161 have a
  message with a `Co-Authored-By` line naming a Claude model, written by Claude Code, and
  git's trailer reader returns it for 158 of them: in three the line is not in the last
  paragraph. At `d878631` the reader returns it for 178 of 220 (r1 F6). None carries a
  coder. In a phase-workflow project that trailer names the supervisor that committed,
  not the coder that wrote the code (D5).
- **Findings.** A review round's `FINDINGS.md` is a Markdown table filled by hand;
  `review_tool.py status` reads it (`ledger_rows`). `run.json` names the reviewer and
  model, `brief.json` the base commit.
- **Agents on this machine.** `codex-cli 0.172.0`, Claude Code `2.1.322`, `gemini 0.61.0`
  and `qwen 0.24.4`, each an npm global package; `kimi 2.1.0`, from its own installer.
  `qwen --help` shows `-m`, a positional prompt and `--approval-mode yolo`; `kimi --help`
  shows `-p`, `-m` and `--auto`. `qwen`'s settings name models of Qwen, DeepSeek
  (`deepseek-v4-pro`), Z.ai (`glm-5.1`) and Moonshot (`kimi-k2.6`). No DeepSeek or Z.ai
  CLI is installed. Neither `qwen` nor `kimi` was run for this plan: whether either can
  implement a brief is not established (K7).
- **The panel the owner means** is not in this repository. GND's review panel
  (`gnd-review-panel`) seats Claude, Codex, Qwen, Gemini, Kimi and a GLM seat that runs
  the `claude` CLI redirected to Z.AI by environment; GND also has a skill that updates
  those CLIs (`gnd-update-review-panel`). dev-tools ships no panel and no roster.
- **The suite on this machine** at `d878631`, before any change:
  `uv run --no-project --with pytest python -m pytest tests -q` printed `605 passed, 3
  skipped in 587.57s (0:09:47)`. The run was piped through `tail`, so pytest's own exit
  code was not captured; the plan-gate record reruns it and quotes the exit.

### What exists (component index, searched 2026-11-29)

| Capability | Searches | Found | Decision |
|---|---|---|---|
| Which coders a project may use | `coder pool`; `which agent wrote code` | `phase.coder_pool` (`coder_pool.py`: `resolve`, `coder_accounts`) | Reuse for the pool, by running `show --json`. It records nothing about who wrote what |
| A gate after a coding round | `coder pool` | `phase.codex_gate` (`codex_gate.py`) | Reuse unchanged for a trial's rounds |
| Findings and their repair commits | `findings ledger` | `review.rounds` (`review_tool.py`: `ledger_rows`, `ledger_problems`). Its "Repaired at" takes a commit or a tag, and is checked only for resolving to a commit | Not read. A repair commit names its finding in a trailer (D7; r1 F9) |
| Files to components | `git history`; `report metrics` | `components.index` (`components_index.py facts --modules` prints `component_has_module` rows as JSON) | Reuse, as a process |
| Reading git history | `git history` | `components_index.py` (`git`, `files_at`), `release_plugins.py` (`git`, `notes`) | Each script keeps its own small `git` helper today (S0.8); the new tool has one too |
| Asking whether something is out of date | `tool version update` | `sync.copies` (`source_identity`, `resolve_source`): the dev-tools checkout, not the agents | Nothing to reuse |
| Naming who wrote a commit, a report by coder, a version check of the agents, a trial | all seven | Nothing | New |

`components_index.py review` lists 33 leads, 2 of them entries older than their code. That
is few, so the plan relies on the index as it is. A review of the index remains on offer.

### What the code depends on

- `git` for `blame`, `log`, `interpret-trailers` and `worktree`, and 2.36 or newer for
  `--remerge-diff`, which is how a merge is read (r2 F5).
- The system `python3` (3.9 or newer) for `coders_tool.py`, as for `coder_pool.py` and
  `phase_tool.py`. It reads JSON and git's output, and leaves TOML to `coder_pool.py`.
- For `versions`: each agent's own `--version`, and `npm view <package> version` where the
  agent is an npm package. Both are optional at run time.
- For phases 5 and 6: the `qwen`, `kimi` and `gemini` CLIs, the owner's accounts with
  those providers, and the owner's yes for each paid run.

### Artifact homes

| Artifact | Home |
|---|---|
| Plan, specs, review rounds | `.planning/milestones/agent-quality/notes/` |
| Records | `.planning/milestones/agent-quality/NNN-<scope>.md` |
| The tool and its skill | `skills/coders/scripts/coders_tool.py`, `skills/coders/SKILL.md` (D4), in both plugins |
| Its settings | `coders_tool.settings.json` beside the script; `.devtools/coders_tool.settings.json` for a plugin install |
| The coder's name | The commit's trailer |
| The rounds file | One per phase, in the phase's folder of the project's planning folder, committed (phase 4's spec fixes the path) |
| A trial's patch and transcript | The phase's evidence folder, as transcripts are today |
| The stamp of the last answer | `.devtools/coders.local.json`, ignored by git |
| The pool and `[trials]` | `.devtools/coders.toml` and `.devtools/coders.local.toml`, as today |
| Tests | `tests/test_coders.py`, with repositories and fake CLIs under `tmp_path` |
| The component entry | `.devtools/components/`, regenerated with each change |
| Pages and examples | `README.md`, `docs/coders.html` (new), `docs/phase.html`, `docs/milestone.html`, `docs/index.html`, both `examples/*.devtools.toml`, `AGENTS.md` (the words "coder" and "trial") |

### Phase dependencies

| Phase | Depends on |
|---|---|
| 1 (a commit names its coder) | the plan gate |
| 2 (the report from history) | phase 1: the map from a commit to a coder |
| 3 (the question about the agents) | phase 1: the skill and the tool's file. None of its behaviour |
| 4 (rounds are data) | phase 1 (identity) and phase 2 (the report it adds a section to) |
| 5 (secondary coders can code a task) | phase 1 (identity), and the owner's yes for one paid run per coder |
| 6 (trials) | phases 4 and 5 |
| Close | every phase that the gate keeps in this milestone (D1) |

No phase depends on one the plan calls optional. If D1 moves phases 5 and 6 to a
milestone of their own, phases 1 to 4 and the close stand without them, and C6 and C7
move with them.

## 4. Phases, deliverables, named criteria and inherited residuals

### Phase 1: a commit names its coder

*Outcome:* in both workflows a commit that changes code says which coder wrote it, a
check refuses one that does not, and the lines standing today can be listed by coder and
component.

*Deliverables:*

- `skills/coders/SKILL.md` and `skills/coders/scripts/coders_tool.py` with `stamp`,
  `check` and `who`; the settings file; `devtools/build_plugins.py` adds the skill to both
  plugins;
- both `process-phase` skills: the commit step takes its trailer from `stamp`, and the
  record lists `check --base` among its gates; `implement.md`: the supervisor's task
  commit names the pool entry that coded it;
- `tests/test_coders.py`; `tests/test_plugins.py` for the new skill in both plugins;
- `AGENTS.md` (the word "coder"), `README.md`, `docs/coders.html`, the rows of
  `docs/phase.html` and `docs/milestone.html` that describe a phase's commits and gates
  (r1 F15), both example configs;
- `.devtools/components/`, regenerated; the plugin version raised.

*Criteria:*

- P1.1. A commit that changes a counted file with no trailer: `check` exits 1 and names
  it (C1). With the trailer: exits 0.
- P1.2. A commit that changes only planning or excluded files needs no trailer.
- P1.3. A trailer the grammar does not accept (no model, an unknown tool, a field that is
  not `effort` or `cli`, an empty value) exits 1 and says which part, also when the same
  commit carries a well-formed one (r1 F3).
- P1.4. A trailer survives `git cherry-pick` and `git rebase` in the fixture, and `check`
  exits 0 on the result.
- P1.5. `stamp` given a pool entry with an account and an `env` writes neither (S0.5).
- P1.6. `who --json` on a two-coder fixture: lines by coder for each component, summing to
  the files' line counts as git counts them (C2); a line from a commit with no trailer
  and no mapped co-author is `unknown` (S0.1; r1 F6). The fixture holds a file with no
  final newline, a binary file and a file two components list (r1 F4, F5).
- P1.7. `who` where `components_index.py` is absent: the same rows by file, exit 0 (S0.8).
- P1.8. The base's own history is not checked: `check --base` reads only commits after
  the base, so a project adopts the gate without rewriting history.
- P1.9. The commit that closes a phase is checked: the pending check and the commit use
  one message file, and `check` on the resulting `HEAD` exits 0; a commit made with
  another message, which has no trailer, makes the second check exit 1. The check reads
  attribution: a file staged after the pending check and committed under the checked
  message is under that message's coder, and the check exits 0 (r1 F1; r2 F6).
- P1.10. A merge that resolves a conflict in a counted file, whichever side it takes, or
  adds a line of its own, needs a trailer; a merge git makes by itself does not, also
  when both parents edited the same file; a root commit in the range is checked (r1 F2;
  r2 F5).
- P1.10b. In the phase workflow no counted commit comes after the last check: the task
  commit is checked while it is `HEAD`, a re-lock of the acceptance tests has a named
  writer, and the merge into the base branch is checked after it is made (r2 F3, F4).
- P1.11. `stamp --from-pool` on the default pool entry, which has no model, exits 2 and
  names `--model`; with `--model` it prints the line (r1 F7).
- P1.12. In a project synced from each example and in each built plugin, `who` exits 0,
  and `stamp --from-pool` prints the line where the layout has a pool script and exits 2
  naming the setting where it has none (r1 F8).

*Spec:* `notes/phase-1-spec.md` (draft).

### Phase 2: repairs and rewrites, from history

*Outcome:* `report` says, by coder and by component, how many lines were written, how
many still stand, and how many were repaired or rewritten, and by whom.

*Deliverables:* `report` in `coders_tool.py` (rows, then lines; `--json`); how a repair
commit is recognised (the commit type, and the `Repairs:` trailer, which `stamp` prints
and `check` reads for form); one sentence in each workflow's review step, so the commit
that fixes a reproduced finding carries that trailer; tests with fixture histories; the
skill's Report mode; the page (r1 F9).

*Criteria:*

- P2.1. The fixture of C3, with its exact counts.
- P2.2. A commit of type other than `fix` that carries a `Repairs:` trailer is counted as
  a repair, once, though it names two findings; the report gives the findings named as a
  count of its own. The report opens no `FINDINGS.md` (r1 F9).
- P2.2b. Every line a later commit replaces is repaired or rewritten, never both and
  never neither: the two sums equal the lines replaced in the fixture (r1 F9).
- P2.2c. A line of a commit by `a + b` that `a` later replaces is counted as replaced by
  another coder (r1 F9).
- P2.3. Every rate is three fields, and the rows hold no combined field (S0.2).
- P2.4. A repair that removes no line is counted as a repair with 0 repaired lines and is
  charged to no coder (Q1).
- P2.5. A file renamed between the coder's commit and the repair keeps its coder.
- P2.6. `--since` bounds the repairs counted, and the report prints the bound.

*Spec:* an outline until phase 1 is recorded. It owes a ruling on Q8, with a fixture
whose merge has two parents holding different coders' lines (r2 F10).

### Phase 3: the question about the agents

*Outcome:* a session that starts work asks the owner, at most once per interval on a
machine, whether to update the agents the project runs, with the installed and the latest
versions and the configured models in front of them.

*Deliverables:* `versions`, `versions --due` and `versions --answered` in
`coders_tool.py`; in `coder_pool.py show --json`, one added key that lists every
configured coder with its model, on `PATH` or not, with the printed lines unchanged (D18;
r1 F10); the stamp file and its ignore entry; one step at the head of `start-milestone`,
`process-milestone` and both `process-phase`; tests with fake CLIs and a fake `npm`; the
skill's Versions mode; the page.

*Criteria:*

- P3.1. C4, both ways.
- P3.2. An agent not on `PATH` is a row that says so, with the model its configuration
  names, exit unchanged (r1 F10).
- P3.2b. In a layout with no pool script (the milestone plugin, the milestone example),
  `versions` lists the driving tool and the reviewer's row, exit unchanged. A model that
  is the review helper's built-in default is marked as that, and no row presents a
  reviewer's model as a coder's (r1 F10; r2 F11).
- P3.3. A registry that fails or outlives the time limit gives `unknown`, exit unchanged,
  and `--no-latest` starts no registry process.
- P3.4. `versions` starts no process that installs or updates: the fake CLIs record their
  arguments, and only `--version` and `view` are seen (S0.6).
- P3.5. `--answered` writes the date and the answer; the next `--due` inside the interval
  prints nothing and exits 0.
- P3.6. A linked worktree with no stamp of its own reads the main checkout's, as
  `coder_pool.py` reads the local configuration.
- P3.7. With no stamp anywhere, `--due` prints the table and exits 3 (r1 F15).

*Spec:* an outline until its turn.

### Phase 4: Implement's rounds are data

*Outcome:* in the phase workflow each coding round is a row the tool wrote, and the
report counts rounds and refusals by coder.

*Deliverables:* `coders_tool.py round` (one row per round: the task, the coder, the round
number, the outcome, the gate's exit, lines added, seconds); the rounds file's schema with
a version; the `Task:` trailer on a task commit, printed by `stamp` (r1 F11);
`implement.md`: the supervisor logs each round after the scope gate, and says in the row
whether the round's work was kept; `check` refuses a task whose kept rounds do not
resolve to exactly one commit, and a task commit whose coders are not those of its kept
rows (r2 F12); the report's rounds section; tests.

*Criteria:*

- P4.1. C5.
- P4.2. A task accepted on round 2 is one task, two rounds, not accepted on the first.
- P4.3. A round on the stuck-task model is a row with that model as its coder.
- P4.4. A rounds file with a version the tool does not know exits 2 and names it.
- P4.5. A project with no rounds file gets a report with no rounds section and exit 0
  (S0.9).
- P4.6. Two tasks of one plan with the same description are two tasks: each commit's
  `Task:` trailer finds its own rows, after a cherry-pick too (r1 F11).
- P4.7. A second row for the same task, run and round number exits 2, unless it is given
  as a replacement. A run is the primary's or one trial coder's, so a primary and two
  trials each have a round 1 of one task, and a run's outcome is its last round's (r1
  F11; r2 F13).
- P4.8. A task whose second round ran on another model and kept the first round's work
  has a commit with both coders' trailers; it is one task, counted for each coder, and
  "accepted on the first round" is counted for the first round's coder only. A commit
  that names only the second coder is refused, since the first round's row says its work
  was kept (r1 F11; r2 F12).
- P4.9. At the phase's close, a task with a kept round and no commit carrying its
  `Task:`, and a task with two such commits reachable from `HEAD`, are each refused (r2
  F12).

*Spec:* an outline until its turn.

### Phase 5: secondary coders can code a task

*Outcome:* the pool can send a task to `qwen` and `kimi`, and to a named model of a tool,
and each coder the owner approves has implemented one real brief.

*Deliverables:* `coder_pool.py`: `qwen` and `kimi` in `KNOWN_TOOLS`, and a model as part
of a pool entry; `implement.md`: one command line per new tool, each taken from a run
that worked; the parity of each with the existing three (the brief on standard input or
by file, the network, what "resume" means); tests of the pool; the page.

*Criteria:*

- P5.1. `coder_pool.py show` with no configuration prints what it prints on main (S0.9).
- P5.2. A pool that names `qwen/deepseek-v4-pro` and `qwen/qwen3.7-max` gives two entries
  with one tool and two models.
- P5.3. C6: for each approved coder, one real task brief, with the scope gate's exit, the
  task's test's exit and the transcript's digest in the record. A coder whose run did not
  end with both exits 0 is recorded as that, and its command line does not ship.
- P5.4. Each new command line passes no key and names no account (S0.5).
- P5.5. `stamp --from-pool` selects a pool entry by tool and model, so two models of one
  tool on one account give two different trailers, and the tools a trailer may name
  include `qwen` and `kimi` by default from this phase (r1 F7).

*Residual, stated before the phase:* a coder that runs shell commands with network access
is held by the scope gate after the round, not by a sandbox, as `implement.md` already
says of gemini.

*Spec:* an outline until its turn. Its exact command lines are unresolved until the prove
run (K7).

### Phase 6: trials

*Outcome:* a configured share of tasks is also implemented by secondary coders, scored by
the same gate, kept as evidence and never merged; the report compares them.

*Deliverables:* `[trials]` in the coder configuration and in `coder_pool.py show`;
`coders_tool.py trial` (which tasks are chosen; the worktree's start and end; the row;
the patch); `implement.md`: when the supervisor starts a trial and what it says first;
the report's trials section; tests with a fake coder; the page, with a capture of one
real trial.

*Criteria:*

- P6.1. C7.
- P6.2. With no `[trials]` table, and with a configuration that holds only `[roles]`,
  `trial` chooses no task, starts no coder, makes no worktree and writes no row (S0.6;
  r1 F13).
- P6.3. The choice of tasks is the same on every run for the same task ids and `every`.
- P6.4. `max_runs_per_phase` is not exceeded when every task would be chosen: with five
  coders, `every = 1` and a cap of 3, three runs start, also when two tracks ask at once
  (r1 F13).
- P6.4b. A task whose primary coder is not in `primaries` is never chosen (D19; r1 F13).
- P6.5. A trial whose coder exits non-zero, writes outside the allowlist or outlives its
  time limit is a row with that outcome, and its worktree is removed.
- P6.5b. A fake coder that stays inside the allowlist and leaves the task's test failing
  gives a row with scope exit 0 and a non-zero test exit, and the report does not count
  it among the trials that ended well (r1 F12).
- P6.5c. A run that ends before the task's test starts gives a result whose test exit is
  `not run`, written as that and never as a number. It is not among the runs that ended
  well, and it gets no follow-up (r2 F15).
- P6.6. A trial's row never counts in the primary coder's rounds, and after a trial ends
  no branch and no worktree holds its commits. That its coder may own lines of the
  branch from a task it coded as a primary is not a failure (r2 F15).

*Spec:* an outline until its turn.

### Close

The close review (the review helper with `--subject close`), the question sweep, plan
repairs and the close record (C10).

**Inherited residuals:** none. No closed milestone assigns this one a carryover. Issues
39, 40, 54 and 55 are open and are not this milestone's (section 7).

## 5. Documentation, skill and compatibility surfaces

| Surface | Phase | Note |
|---|---|---|
| A new shared skill, `coders` | 1 | In both plugins and a new unit for the sync. A project that syncs is told of it by the unit report (`sync-reports`); both examples take it or decline it (D4) |
| Commit messages: the `Coded-By` trailer | 1 | New. Tools that read trailers ignore one they do not know. A squash merge folds several commits' trailers into one message (Q2) |
| Commit messages: the `Repairs:` and `Task:` trailers | 2, 4 | New, and optional for a project that wants only `who`: without them the report has `fix` commits only, and no rounds section (r1 F9, F11) |
| `coder_pool.py show --json` | 3 | One added key for the configured coders. A reader of today's keys is unaffected (r1 F10) |
| Both `process-phase` skills, `implement.md` | 1, 4, 5, 6 | Each wording change names what prompted it: this plan's phase. Both agents read the same file: the trailer step names a command, no plugin path of its own |
| `start-milestone`, `process-milestone` | 3 | One step at the head. A project without the `coders` skill skips it, as the component steps are skipped without an index |
| The record's gates | 1 | `check --base` joins the gates of a phase record. A project that has not taken the skill has no such gate |
| `.devtools/coders.toml`: `qwen`, `kimi`, a model in an entry, `[trials]` | 5, 6 | New and optional. An older `coder_pool.py` drops an unknown tool with a warning and ignores an unknown table, which its docstring promises |
| The SUMMARY template's rounds table | 4 | Stays, for the stuck-task approvals it records. The rounds file is where a tool reads a round (r1 F6) |
| The rounds file | 4 | New, versioned from its first row |
| `.devtools/coders.local.json` | 3 | New, and kept out of git: the skill says to ignore it, as `implement.md` says of `coders.local.toml` |
| `coder_pool.py show` | 5, 6 | Lines for new tools and for trials appear only when configured (S0.9) |
| `README.md`, `docs/` | 1 to 6 | A new page, `docs/coders.html`, and rows in the phase and milestone pages. Captures from real runs on a scratch project |
| `AGENTS.md`, "Words" | 1, 6 | "coder" and "trial" |
| Plugin version | each phase that changes a skill | `release_plugins.py status` first; `bump` when it says a release is due |

## 6. Risks and required controls

| Risk | Control |
|---|---|
| K1. A number is read as a verdict on a model when it rests on a handful of commits, or on tasks of unequal difficulty | S0.2. The report prints denominators and no rank. The page says what the numbers do not establish: tasks are not assigned at random, except in trials, where two coders get the same brief |
| K2. The trailer is wrong: an agent names itself where a coder wrote the code, or copies a stale line | `stamp` composes the line from the pool entry or from arguments. In the phase workflow `check` compares a task commit's trailer with the task's rounds row (phase 4). Stated as a boundary: the check cannot know who typed |
| K3. A repair is charged to the wrong coder: blame follows a line that was only moved or re-indented | `git blame -w -M -C` in the fixture tests, with a moved block and a re-indented one as cases; what blame cannot follow is a boundary of the record |
| K4. The report reads `FINDINGS.md`, a table filled by hand, and is fitted to the rounds this repository has; or it trusts "Repaired at", which may be a tag on an unrelated commit | The report does not read the ledger. A repair names its finding in a trailer on the commit that makes it (D7; r1 F9). A repair with no such trailer and no `fix` type is not counted, and the page says so |
| K5. Review findings counted as bugs reward a coder whose phases had lenient reviewers | A repair is counted once per commit, by the lines it replaces, and the findings named are a separate count. `review-convergence.md`: a raw finding count is not a quality metric |
| K6. `versions --due` nags, or stalls a session on a registry that hangs | One question per interval per machine; a time limit; `--no-latest`; never a non-zero exit that a skill treats as a stop |
| K7. `qwen` or `kimi` cannot implement a brief as the pool needs: no way to pass a long prompt, no non-interactive write mode, a permission prompt that waits | Phase 5 proves each with one real brief before its command line ships (P5.3). A coder that fails is recorded and left out |
| K8. A trial sends the project's code to a provider the owner did not mean it to reach | S0.6: a trial coder runs only when the project's configuration lists it. The page says what a trial sends and to whom. D14 rules which file may list one |
| K9. A trial coder with shell access writes outside its worktree | The worktree is a folder, not a sandbox: stated as phase 5's residual. The scope gate runs in the trial's worktree; P6.5; the phase branch's state is compared before and after (S0.7) |
| K10. Trials spend more than the owner expects | `max_runs_per_phase` counts runs, not tasks, and is reserved before a run starts (r1 F13); `every`; `primaries`; no default; the one line the supervisor says before Implement. The report counts trials run |
| K11. The gate breaks a project on update: its history has no trailers | P1.8: only commits after the base are checked. The gate exists only where the project took the skill |
| K12. The milestone is large: six phases and a close | D1 offers the cut after phase 4. Each phase ships in its own pull request and release |

## 7. Out of scope

- Whether a coder's code is good: correctness, style, design. The report counts what
  history shows.
- A score, a ranking or a leaderboard (S0.2).
- The quality of reviewers: how many of a reviewer's findings were not reproduced. The
  ledgers hold it. Q4.
- Trials in the milestone workflow, where the driving agent codes a whole phase. Q3.
- Finding the newest model of a provider from its documentation. `versions` asks the
  owner about the models configured. Q5.
- A review panel in dev-tools, and GND's panel.
- Cost in money or tokens across vendors. Phase 4 logs seconds. Q6.
- Rewriting history to add trailers to old commits.
- Issues 39, 40, 54 and 55.

## 8. Execution, approval and review protocol

- **Workflow.** `process-milestone agent-quality`, phase by phase with `process-phase`,
  `auto=false` unless the owner says otherwise: the plan gate, each spec's owner gate and
  the close stop for the owner.
- **Branches** (D16). Phase 1 on `claude/agent-quality-metrics-0db534`, where this plan
  is. Each later phase on a branch cut from the one before, its pull request based on
  that branch until it merges. The plan and the milestone's planning files go in with
  phase 1's.
- **Reviews.** The review helper (`review_tool.py`) with Codex as reviewer: `--subject
  plan` before the plan gate if the owner chooses a plan review, `--subject phase` over
  each phase's diff, `--subject close` at the close. Rounds follow
  `review-convergence.md`. A repaired file is unreviewed until a later round reads it.
- **Paid runs.** Phase 5's prove runs and phase 6's one real trial are asked for by name
  and coder, each time.
- **Records.** `001-plan.md` at the plan gate, one per phase, and the close record.
- **Owner actions no delegation covers.** Merging each pull request; a release tag;
  anything posted to GitHub; installing or updating an agent; a paid run.

## 9. Per-phase verification story, expected results and affected consumers

Commands run from the repository root.

| Phase | Gate command | Expected | Affected consumers |
|---|---|---|---|
| 1 to 6 | `uv run --no-project --with pytest python -m pytest tests/test_coders.py -q` | exits 0 | Projects that take the `coders` skill |
| 1 to 6 | `uv run --no-project --with pytest python -m pytest tests -q` | exits 0 | Every project |
| 1 to 6 | `python3 devtools/build_plugins.py --check` | exits 0 | Plugin users: a new skill in both plugins from phase 1 |
| 1 to 6 | `python3 plugins/dvt-milestone/skills/components/scripts/components_index.py --check --strict` | exits 0 | dev-tools' own sessions |
| 1 | By hand, on this repository, at the phase's last commit before the one that carries the record: `python3 plugins/dvt-milestone/skills/coders/scripts/coders_tool.py check --base d878631 --pending "$MSG"`, where `MSG` names the file the record's commit is then made from (r2 F16), and `python3 plugins/dvt-milestone/skills/coders/scripts/coders_tool.py who --by component` (r1 F15) | exit 0 each; both outputs pasted into the record, which names the commit they were measured at. The phase's own lines are under this session's coder; earlier lines are under an inferred coder where the phase 1 spec's S5 maps one, and `unknown` otherwise (r1 F6) | The owner, who reads it |
| 1 | After the record's commit: `python3 plugins/dvt-milestone/skills/coders/scripts/coders_tool.py check --base d878631` (r1 F1) | exit 0, reported to the owner; the close record's own run of it is the one a record quotes | Same |
| 2 | By hand, on this repository: `python3 plugins/dvt-milestone/skills/coders/scripts/coders_tool.py report --since d878631 --json` | The rows pasted into the record | Same |
| 3 | By hand, on a machine with no stamp: `python3 plugins/dvt-milestone/skills/coders/scripts/coders_tool.py versions --due`, then the same command with `--answered keep`, then `--due` again (r1 F15) | The table and exit 3; then exit 0 and no line | Every session that starts work |
| 4 | `uv run --no-project --with pytest python -m pytest tests/test_tools.py -q` | exits 0 | Phase-workflow projects: `implement.md` gains a step |
| 5 | One real brief per approved coder, in a scratch repository (the commands are unresolved until the phase's spec) | Each run's scope-gate exit, test exit and transcript digest in the record | Phase-workflow projects that add a coder |
| 6 | One real trial in a scratch repository (the command is unresolved until the phase's spec), with `git rev-parse HEAD`, `git write-tree` and the digests of the modified and untracked files of the phase branch before and after (r1 F12) | The row and the patch's digest; all three unchanged | Phase-workflow projects that configure trials |

## 10. Owner decisions and open questions

### Decisions for the plan gate (ruled by the owner on 2026-11-29 (o): "Approve as proposed"; each row's ruling is its Proposed column; D17 was ruled earlier that day)

| # | Question | Readings and their cost | Proposed |
|---|---|---|---|
| D1 | The lane, and how much is one milestone | **This milestone, six phases:** everything asked for under one plan and one close; a long milestone (K12). **Two milestones:** `agent-quality` is phases 1 to 4, and phases 5 and 6 become `coder-trials`, planned when the report exists to read their results; the trials wait. **Fast lane:** not open to a new skill, script and formats (`.devtools/project.md`) | This milestone, six phases |
| D2 | Where a coder's name is written | **A trailer on the commit:** survives cherry-pick and rebase, needs no file, is read by `git log` and `git blame`; a squash merge folds several into one message (Q2). **A committed ledger of commit ids:** one file to read; ids change on cherry-pick and rebase, which the phase workflow does to every track, and two branches edit one file. **Git notes:** not pushed or fetched by default | The trailer |
| D3 | What identifies a coder | **Tool and model, with effort and CLI version as attributes:** `codex/gpt-6.2-astra` is one coder across efforts and versions, and a report can still split by them. **Tool only:** cannot tell two models of `qwen` apart. **All four as the name:** every CLI update starts a new coder with no history. The account is never written (S0.5) | Tool and model, with attributes |
| D4 | Where the code lives | **A new shared skill `coders` with one script, in both plugins:** both workflows name their coder, and one tool holds stamp, check, who, report, versions, round and trial; one more unit for a project to take or decline. **In `coder_pool.py` and `review_tool.py`:** no new unit; the phase plugin and the milestone plugin each get half, and a milestone-workflow project has no `coder_pool.py` to name its coder with | The new skill |
| D5 | History before the trailer | **`unknown`, unless the project's settings map a `Co-Authored-By` name to a coder, and then marked inferred:** honest for a phase-workflow project, where that trailer names the supervisor; this repository can map the 178 commits git's trailer reader finds it on (r1 F6). **Always read `Co-Authored-By`:** fills the report at once, and is wrong wherever the committer did not write the code | `unknown`, with the map as an option |
| D6 | Whether the check can refuse | **A gate of the phase record in both workflows, exit 1:** the name is held by a check, as `PROJECT.md` asks; an agent that forgets is stopped at the record. **A warning:** nothing breaks, and the history fills with `unknown` | A gate |
| D7 | What counts as a bug (r1 F9) | **A repair commit (type `fix`, or a `Repairs:` trailer naming the finding), charged by the lines it replaces:** one mechanism for bugs found in review and after, written where the fix is made and read by git; a repair that only adds lines charges no one (Q1), and a fix committed with neither mark is missed. **The ledger's "Repaired at":** nothing new to write; it may hold a tag or a later commit, so an unrelated coder can be charged, and it is a table filled by hand. **Every reproduced finding against the phase's coder:** needs no blame; a phase with several coders cannot be split, and it counts findings, which `review-convergence.md` warns against. **Issues labelled bug:** only what reached GitHub | The repair commit, with the trailer |
| D8 | What counts as a rewrite | **Lines a later commit of another type replaces or removes, split into by the same coder and by another, with rounds counted apart (phase 4):** separates code that was thrown away from code that was sent back before it was committed. **One figure for both:** simpler, and mixes churn of a living design with a coder that needed three rounds. Under either, a repair wins: a line a repair replaces is never also a rewrite (r1 F9) | Split, rounds apart |
| D9 | One number per coder | **None (S0.2).** **A weighted score:** easy to read and compare; the weights are an opinion, and small denominators vanish inside it | None |
| D10 | What "the coding agents it depends on" covers, how often, and where it asks | **The CLIs a project runs (versions) and the models its configuration names (confirmed by the owner), every 14 days per machine, at the head of the four skills that start work:** asked when work begins, never in the middle. **Only the CLIs.** **Only when the owner runs a command:** nothing periodic. A second reading of the request, dev-tools' own lists of known tools and default models, is what phase 5 changes once and the page documents | CLIs and models, 14 days, at the head |
| D11 | Whether `versions` asks the registry for the latest | **Yes, time-limited, `unknown` on failure, `--no-latest` to skip:** the owner sees "0.172.0, latest 0.180.1"; a session start reaches the network once per interval. **No:** only the installed version and the days since the last answer | Yes |
| D12 | How each vendor's models are reached | **Through the CLIs already installed: `qwen` for Qwen, DeepSeek and Z.ai models, `kimi` for Moonshot, `gemini` for Gemini:** three tools, two of them new command lines; a model served by `qwen`'s provider is that vendor's model through a third party. **Z.ai through the `claude` CLI redirected by environment, as GND's panel does:** the vendor's own endpoint; a coder that is the `claude` tool with a base URL and a token in its environment, which the pool's `env` must carry without writing a key. **A CLI per vendor:** none is installed for DeepSeek or Z.ai | The installed CLIs first; the `claude` route decided in phase 5's spec, after the prove runs |
| D13 | When a trial runs | **One task in `every`, chosen by a hash of the task id, capped per phase by runs (one coder on one task), and on request:** "sometimes", repeatable and testable, and the cap bounds spend whatever the roster's length (r1 F13). **Random:** not repeatable. **Every task:** the most data and the most spend. **Only on request:** nothing happens unless asked | The hash, the cap, and on request |
| D14 | Which file may list trial coders, and what the listing authorises (r1 F13) | **The developer's local file only, and the table within its cap is the yes for those runs:** the code leaves the machine on that developer's accounts and yes; a team cannot turn it on for someone else; no question per run. **Either the team file or the developer's:** a team can share its roster. **The table, and a question before each phase's trials:** one more stop in every Implement | The local file only, and the table is the yes |
| D15 | How many rounds a trial gets | **The first round and at most one follow-up with the failure, word for word, never the stuck-task model:** bounded spend, and close to what the primary gets on an ordinary task. **As many as the primary took.** **One round** | First round and one follow-up |
| D16 | Pull requests | **One per phase, each based on the one before.** **One for the milestone:** one merge, a very large diff | One per phase |
| D17 | Whether to run a plan review before the gate | Ruled by the owner on 2026-11-29: "Run the review" (o). Round r1 ran; whether r2 runs over the repaired bytes is the owner's | Ruled |
| D18 | Where `versions` learns the agents and their models (r1 F10; r2 F11) | **Rows by role: the coders the pool configures (one added key that keeps a coder not on `PATH`), the reviewer the review helper would run, and the driving tool the skill names:** works in both workflows, lists a tool that is not installed with its model, and never shows a reviewer's model as a coder's; a built-in default is marked. **The tools a trailer may name:** one list; it says what history may hold, so it asks about tools the project does not run. **The pool's `show --json` as it is:** nothing to add; a coder not on `PATH` disappears with its model, and a milestone-workflow project has no pool | Rows by role |
| D19 | Beside which primary coders a trial runs (r1 F13) | **Codex only, by default, as a key a project can widen:** what the owner asked for. **Any primary:** more tasks qualify, and the comparison mixes primaries | Codex, as a key |

### Open questions (carried to the close sweep)

- Q1. A repair that only adds lines (a missing check) replaces no one's line. Charge the
  coder of the function it lands in, or keep it uncharged as P2.4 does?
- Q2. A squash merge puts several commits' trailers in one message. `who` then shows a
  file's lines under several coders. Count such lines as mixed, or split them evenly?
- Q3. Trials in the milestone workflow: the approved spec and the base commit given to a
  second agent in a worktree. A phase is hours of work, not a task.
- Q4. The same ledgers measure reviewers: findings not reproduced, by reviewer and model.
- Q5. Should `versions` read each provider's current model list, as GND's
  `gnd-update-review-panel` does from documentation?
- Q6. Tokens and cost: each CLI reports them differently, and some not at all.
- Q7. `reread-answers` has four records and no close record. Is it closed?
- Q8 (r2 F10). A repair or a rewrite that is a merge: against which parent are its
  replaced lines counted? Against the first, one coder is charged; against both, two; and
  the order of the parents can change who. Owner: phase 2's spec.

### Obligation-to-phase map

| Obligation (source) | Phase and gate |
|---|---|
| Capture which coding agent coded what component (owner) | 1: P1.1, P1.6, C1, C2 |
| How many bugs were triggered (owner) | 2: P2.1, P2.2, D7, C3 |
| How many rewrites were triggered (owner) | 2: P2.1, D8, C3; 4: P4.2, C5 |
| Evaluate and track the quality of the coding agents (owner) | 2 and 4: the report; S0.2; K1 |
| Periodically ask the user to update the coding agents dev-tools depends on (owner) | 3: P3.1 to P3.6, D10, C4 |
| When codex implements, sometimes start the implementation with the secondary models too (owner) | 6: P6.1 to P6.6, D13, C7 |
| DeepSeek, Qwen, Moonshot, Gemini, Z.ai (owner) | 5: P5.2, P5.3, D12, C6 |
| See how they do (owner) | 6: the report's trials section; P6.6 |
| Held by a check that can refuse (`PROJECT.md`) | 1: P1.1, D6 |
| A script a project runs is tested here (`PROJECT.md`) | 1 to 6: `tests/test_coders.py`, S0.4 |
| A project that synced takes no dependency on this repository (`PROJECT.md`) | S0.8; P1.7 |
| A script change comes with a test (standing rule) | 1 to 6: section 9 |
| Rebuild and release under a new version (standing rule) | 1 to 6: section 5, last row; C8 |
| A wording change says what prompted it (standing rule) | 1, 3 to 6: section 5 |
| Shared skills stay general (standing rule) | 1 to 6: the skill names no project, vendor rosters live in a project's configuration |
| Both agents read the same file (standing rule) | Section 5, the `process-phase` row |
| Captures on the site are real output (standing rule) | 1 to 6: C9 |
| The page that describes it is updated too (standing rule) | 1 to 6: C9 |
| The component index stays current (`.devtools/project.md`, "Gates") | 1 to 6: C8 |
| Run the CI's jobs here before a push (`.devtools/project.md`, "Gates") | C8 |

## Close amendments — 2026-11-29

The owner approved the original bytes at the plan gate (record 001, SHA-256 663be9fa21b4c797795626be86ebdff620415338ea89b6240e8b9a2a7ea1e20e). The proposal, criteria and historical observations above are retained verbatim. Under the delegated close ruling these amendments describe the implemented contracts and the measured boundaries.

| Source | Original premise or example | Final disposition |
|---|---|---|
| 002-phase-1.md | Merge after stamping; the draft used git merge --trailer. | Prepare a merge message containing the stamp and use git merge -F. Carry the separate Claude helper delimiter repair to the review-helper maintainer. |
| 003-phase-2.md | Q8 left the source of merge-resolution replacement lines open. | Use first-parent ownership on resolution paths. Addition-only fixes charge no removed lines. |
| 004-phase-3.md | Version roles depend on available providers and helpers. | Preserve the driver and remaining roles when a helper is unavailable. Unknown registry data remains unknown, and partial availability is documented. |
| 005-phase-4.md | The scope gate already supplies added lines; a close check can start with recorded tasks alone. | Add structured scope output, measure supervisor edits as primary rounds, and check for task trailers missing primary evidence. |
| 006-phase-5.md | The example roster used qwen3.7-max and glm-5.1, and exact commands were unresolved. | Owner-selected qwen4-max and glm-5.2 were proved for live use. Kimi used its default. Gemini's working-tree gates succeeded while its CLI timed out. C6 remains partial for Gemini’s existing command. The owner may commission a new proof of that command. |
| 007-phase-6.md | The phase evidence folder holds patch and transcript while C7 limits checkout additions to a result and patch. | Store the two named checkout artifacts together. Retain raw transcripts privately in Git's common directory, with digests in the result. The live runner has a digest but its exact source was not retained. The final committed runner was checked by offline replay. Import between tasks. Test a copy of the coder tree and include only measured runs in the success denominator. |
| Records 002–007 | D16 proposes a stacked pull request for each phase. | Each phase has a local topic branch. External delivery, pre-push CI parity, merges and release publication remain with the owner. |

[Close sweep and criterion evidence](close-sweep.md) contains Q1–Q8, retained residuals, owners and targets.
