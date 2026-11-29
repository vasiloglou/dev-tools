# Phase 1 spec: a commit names its coder

## 1. Status

Delegated approval (auto=true), 2026-11-29. The gate receipt in this folder binds the spec and corpus. The plan gate remains the owner’s ruling in record 001.

## 2. Provenance

- Derives from `notes/agent-quality-plan.md`, sections 0, 2 ("A coder, and where its name
  is written", "Who wrote what stands today"), 4 (phase 1), 5, 6 and 9, at main
  `d878631`.
- **Plan review r1** (`notes/reviews/plan-r1`, Codex, 2026-11-29) read this spec at
  SHA-256 `335cc97d0336164ac5e34b43302d89db75ba43ace6ef9cc7a44064015602c412`. The
  current bytes are not that artifact: findings F1 to F8, F14 and F15 changed it, each
  marked `(r1 Fn)` where it was applied.
- **Plan review r2** (`notes/reviews/plan-r2`, Codex, 2026-11-29) read this spec at
  SHA-256 `29d311896449045a2b0815f41667458fcece0e38fa2500dafb9dcd347f55504f`. Its
  findings F1 to F9 and F16 changed it again, each marked `(r2 Fn)`. The plan's stop
  rule fired on that round, so no further round reads these bytes: what they get wrong,
  the corpus and the tests find. **The repaired bytes carry no review opinion.**
- No prior phase record exists in this milestone.

## 3. Obligations

| # | Obligation (source) | Discharged in this spec |
|---|---|---|
| O1 | A commit that changes a counted file with no trailer makes `check` exit 1 and name it; with the trailer, exit 0 (plan C1, P1.1) | Section 6, `check`; T1, T2 |
| O2 | A commit of planning or excluded files needs no trailer (P1.2) | Section 6, "Counted files"; T3 |
| O3 | A trailer the grammar refuses exits 1 and says which part, also beside a well-formed one (P1.3) | Section 6, "The trailer"; T4, and the corpus (section 11) |
| O4 | A trailer survives cherry-pick and rebase (P1.4) | T5 |
| O5 | `stamp` from a pool entry writes no account and no `env` (P1.5, S0.5) | Section 6, `stamp`; T7 |
| O6 | `who --json`: lines by coder for each component, summing to the files' line counts as git counts them; no trailer and no mapped co-author is `unknown` (C2, P1.6, S0.1) | Section 6, `who`; T9, T10 |
| O7 | `who` with no index script: the same rows by file, exit 0 (P1.7, S0.8) | T11 |
| O8 | Only commits after the base are checked (P1.8, K11) | T6 |
| O9 | The commit that closes a phase is checked, before and after it is made (P1.9) | Section 6, "The order of a commit"; T8 |
| O10 | A merge that resolves a conflict needs a trailer, one that resolves nothing does not, and a root commit is checked (P1.10) | Section 6, "Counted files"; T18 |
| O11 | `stamp --from-pool` on an entry with no model (P1.11) | Section 6, `stamp`; T7 |
| O12 | `who` and `stamp` run from each delivered layout (P1.12) | T16 |
| O13 | The skill in both plugins, and a unit for the sync (plan section 5) | Section 6, "Plugins and sync"; T15, T16 |
| O14 | Every commit site of both workflows has a named writer of its trailer (plan section 2) | Section 6, "Who writes the trailer" |
| O15 | `AGENTS.md`, `README.md`, a new page, the phase and milestone pages, both examples (plan C9, section 5) | Section 6, "Pages and examples" |
| O16 | The by-hand runs of plan section 9 on this repository | Section 8, "By hand" |
| O17 | The index is current and the plugins match (plan C8) | Section 8, gates |
| O18 | K2: the trailer is a statement, and the record says so | Section 9; the record's boundary |
| O20 | P1.10b and section 5 require both workflow entry points, a stamp at test re-lock, and a check after the merge | T19 reads the shipped instructions. Verify the concrete merge command in a fixture. |
| O19 | K3: a moved or re-indented block keeps its coder | T12 |

## 4. The standing rules, bound to this phase

| Rule | Bound to |
|---|---|
| S0.1 A coder is named or reported as unknown | `coder_of` returns `unknown` for a commit with no trailer and no mapped co-author, and marks an inferred coder; T10, T13 |
| S0.2 A count comes with its denominator, and there is no score | This phase adds counts of lines and no rate. `who` rows hold `lines` and nothing derived; T9 pins the row's keys |
| S0.3 Data is written by the tool and read with a parser | The trailer is written by `stamp` and read by git's own trailer reader, never by a pattern over the message. `who_rows` returns rows; `print_rows` prints them. The map of files to components is the JSON of `components_index.py facts --modules` |
| S0.4 A test brings its own repository and its own tools | Every test builds its repository with `git init` under `tmp_path`. T7 puts a fake `codex` and a fake pool script under `tmp_path`. T16 puts only the fake `codex` there and runs the scripts each layout delivers, so a script the layout lacks is absent (r2 F8). No test reads this checkout's history |
| S0.5 No secret and no person in a committed byte | `stamp` writes tool, model, effort and CLI version. T7 feeds an entry with `account` and `env` and finds neither in the output |
| S0.6 Nothing is installed, updated or paid for without the owner's yes | The phase starts `git`, the index script, `coder_pool.py show --json` and, for `--cli-version auto`, `<tool> --version`. None installs, updates or reaches a paid model |
| S0.7 A trial never reaches the branch | Does not apply: this phase runs no coder |
| S0.8 One file on the standard library, and scripts do not import each other | `coders_tool.py` imports `argparse`, `json`, `re`, `subprocess`, `sys`, `pathlib`. T11 and T14 run it with the other scripts absent |
| S0.9 Today's lines and exits stay | No existing script but `build_plugins.py` changes, and that one gains a skill in each plugin. The record lists `git diff --name-only d878631 HEAD -- '*.py'`: the new tool, its tests, `build_plugins.py` and the built copies, and nothing else (r1 F14) |
| A script change comes with a test | `coders_tool.py` (new): T1 to T14, T17, T18. `build_plugins.py` (`PLUGINS`, `REWRITES`): T15 |
| The plugins are rebuilt, and released under a new version | Four skill files change and one skill is added: `release_plugins.py status`, then `bump`, and `build_plugins.py --check` exits 0 |
| A wording change says what prompted it | Each sentence added to the two `process-phase` skills, `implement.md`, `specify.md` and `close.md` is prompted by this plan's phase 1: a commit had no place to name its coder |
| Shared skills stay general | `skills/coders/SKILL.md` names no project and no vendor. The tools a project accepts are a setting |
| Both agents read the same file | The new skill and the added sentences name `coders_tool.py` by the skill's folder, which `build_plugins.py` rewrites for a plugin. Read once as Claude Code and once as Codex: how each learns its own model id is said for both (section 6, "Who writes the trailer") |
| Captures on the site are real output | `docs/coders.html` shows `check` and `who` from the by-hand run on this repository |
| The page that describes it is updated too | `docs/coders.html` (new), `docs/index.html` (the link), `docs/phase.html` and `docs/milestone.html` (the commit and the gate; r1 F15), `README.md` ("What is here") |

## 5. Goal

In a repository where `skills/coders` is taken, `coders_tool.py check --base B` exits 0
when every commit after `B` that changes a counted file carries a `Coded-By` trailer and
every such trailer is one the grammar accepts, exits 1 and names each commit otherwise,
and exits 2 when it cannot run. `coders_tool.py who --json` prints rows whose `lines` sum
to the lines git counts in the counted text files at `HEAD`, with `unknown` for every
line no trailer and no mapped co-author covers.

## 6. Design

### Reuse

| Capability | Searches run | Found | Decision |
|---|---|---|---|
| Which coder ran a task | `search coder pool`; `search which agent wrote code` | `phase.coder_pool` (`coder_pool.py show --json`: `coders.pool[]` with `tool`, `model`, `effort`, `account`, `env`) | reuse, as a process: `stamp --from-pool` |
| Files to components | `search git history`; `search report metrics` | `components.index` (`components_index.py facts --modules`: `facts.component_has_module[]` with `component`, `path`, one row per component that lists the path) | reuse, as a process |
| Find a sibling script in a synced copy and in a plugin | `git grep -n index_script skills/components/scripts/rules_check.py` | `rules_check.py` resolves `index_script` from a setting, relative to the checkout root, with a default beside itself | adapt: the same shape, for two scripts in two other skills |
| Run git and read its output | `search git history` | `components_index.git`, `release_plugins.git`: one small helper per script | new: the scripts import nothing from each other (S0.8) |
| Read a commit's trailers | `search which agent wrote code`; `git grep -n trailers` (no match) | Nothing | new, on git's trailer reader |

### `skills/coders/scripts/coders_tool.py` (new; about 430 lines)

Standard library only, for the system `python3` (3.9). Settings in
`coders_tool.settings.json` beside the script, or `.devtools/coders_tool.settings.json`
for a plugin install, loaded as `coder_pool.py` loads its own: an unknown key exits 2.

```json
{
  "exclude": [".planning/", ".devtools/components/", "docs/components/"],
  "tools": ["claude", "codex", "gemini"],
  "coauthor_map": {},
  "pool_script": "",
  "index_script": ""
}
```

- `exclude`: path prefixes (ending in `/`) and exact paths that are not counted.
- `tools`: the tools a trailer may name. `human` is always accepted.
- `coauthor_map`: a `Co-Authored-By` name to a coder, for history before the trailer
  (D5). Empty by default.
- `pool_script`, `index_script`: a path relative to the checkout root (r1 F8). Empty
  means the default, `../../process-phase/scripts/coder_pool.py` and
  `../../components/scripts/components_index.py` from the script's folder, which is
  where a plugin keeps them. A script that is not there is absent, and each command
  says what it does then.

**What each layout has** (r1 F8; checked on the built plugins and both examples):

| Layout | Pool script | Index script |
|---|---|---|
| `dvt-phase` plugin | at the default | at the default |
| `dvt-milestone` plugin | none | at the default |
| The phase example, synced | at the default | `scripts/components_index.py`: the example's entry for this skill writes `index_script` |
| The milestone example, synced | none | none: the example declines `skills/components` |

**Exits.** 0: done, nothing refused. 1: `check` refused at least one commit. 2: usage, a
settings file it cannot use, not a git checkout, an unknown base, a script a command
needs and does not find, a merge to read with a git older than 2.36.

#### The trailer

```
Coded-By: <tool>/<model>[; effort=<effort>][; cli=<version>]
Coded-By: human
```

| Part | Grammar | Example |
|---|---|---|
| `tool` | `[a-z][a-z0-9-]*`, and a member of `tools` | `codex` |
| `model` | `[A-Za-z0-9][A-Za-z0-9._:/-]*` | `gpt-6.2-astra`, `qwen/qwen3.8-max`, `default` |
| `effort` | `[a-z]+` | `medium` |
| `version` | `[0-9][0-9A-Za-z.+-]*` | `0.172.0` |

Attributes are separated by `; `, each at most once, in either order. Each part is a flat
token whose whole grammar the pattern states. The model `default` means the CLI's own
default, which the writer did not know (S7).

**How it is read (r1 F3).** The message is not searched. Git returns the trailers, each
with its key, one on a line:

```bash
git -c i18n.logOutputEncoding=UTF-8 -c trailer.separators=: log -z --format='%H%n%(trailers:key=Coded-By,unfold=true)' <range>
```

The two settings are given on the command, so that no git configuration of the project
or the user changes what comes back: with another output encoding one record held 98
NUL bytes, and with another trailer separator the trailer was gone (r2 F1). A pending
message is read by the same reader, `git -c trailer.separators=: interpret-trailers
--parse <file>`. The output is split as bytes, at NUL and then at LF, before any value is
decoded.

The format is one argument: the tool passes it as one element of an argument list, and
the line above is quoted for a shell. Records end with a NUL byte. In a record the first
line is the commit and each other non-empty line is one trailer, split at its first
colon. The key is kept so that an empty `Coded-By:` is a trailer with an empty value,
which the grammar refuses, and not the absence of one. `unfold` puts a folded trailer on
one line, so a line break never separates two trailers' values wrongly, and no separator
byte is chosen that a value could hold.

**The rule.** A checked commit needs at least one `Coded-By` trailer, and every
`Coded-By` trailer it carries must be accepted. One refused trailer refuses the commit,
whatever the others say.

```python
def parse_trailer(value: str, tools: frozenset) -> dict
    # {"tool", "model", "effort", "cli"} with None for an absent part; raises Refused(part, why)

def coder_name(parsed: dict) -> str
    # "<tool>/<model>", or "human"

def coder_of(trailers: list, coauthors: list, settings: dict) -> dict
    # {"coder": str, "inferred": bool}. No trailer and no mapped co-author: {"coder": "unknown", "inferred": False}.
    # Several trailers: the names, sorted, without repeats, joined with " + ".
    # A commit whose trailers are not all accepted is "unknown" in who: check is what refuses it.
```

#### Counted files

A path is counted unless it is in `exclude` or under one of its prefixes.

Which commits `check` reads, and what each changes (r1 F2):

| Commit | Its changed paths | Checked when |
|---|---|---|
| One parent | `git diff-tree --no-commit-id --name-only -r -z <commit>` | a counted path is among them |
| No parent (a root) | the same with `--root` | a counted path is among them |
| Two or more parents (a merge) | `git log -1 --remerge-diff --name-only -z --format= <commit>`: the paths where the commit differs from what git's own merge of its parents gives (git 2.36 or newer) | a counted path is among them: the merge resolved a conflict, whichever side it took, or added something no parent had. A merge git could have made by itself lists none, and needs no trailer |

The merge row is what was observed, not what was argued (r2 F5): on a merge that took
one parent's whole file to resolve a conflict, on a clean merge of two edits to one file,
and on a merge with an added line, `--remerge-diff` listed the file, nothing, and the
file; `diff-tree --cc` listed nothing, the file, and the file. With a git older than
2.36, a merge in the range makes `check` exit 2 and say so.

In `who`, the lines a merge wrote are that merge's coder's, like any other commit's.

#### `stamp`

```
coders_tool.py stamp --tool codex --model gpt-6.2-astra [--effort medium] [--cli-version auto|<version>]
coders_tool.py stamp --from-pool codex[/<account>] [--model <model>] [--effort <effort>] [--cli-version auto|<version>]
coders_tool.py stamp --human
```

Prints one line, the trailer, after `parse_trailer` has accepted it; otherwise exits 2 and
says which part. `--cli-version auto` (the default) runs `<tool> --version` and takes the
first token the `version` grammar matches; a tool that is not on `PATH` gives a trailer
with no `cli` part.

`--from-pool` runs the pool script with `show --json` and takes `model` and `effort` from
the entry; it never reads `account` or `env` into the line. `--model` and `--effort`
replace the entry's (r1 F7): this is how a round on the stuck-task model is named, and
how a model is supplied for an entry that has none, which is the default pool's case.
With no model from either, it exits 2 and names `--model`. With no pool script, it exits 2
and names the setting.

#### `check`

```
coders_tool.py check (--base <commit> | --all) [--pending <message file>] [--json]
```

```python
def check_rows(root: Path, base: str | None, pending: Path | None, settings: dict) -> list
    # one row per refused commit: {"commit", "subject", "why", "paths": int, "first_path"}
```

Reads the commits of `git rev-list <base>..HEAD`, or of `git rev-list HEAD` with `--all`,
which is how a project that names its coders from its first commit checks all of them
(r1 F2). `why` is `no Coded-By trailer` or the refused part of a trailer. With
`--pending`, the staged change (`git diff --cached --name-only -z`) is one more commit
whose message is the file's, with `commit` given as `(pending)`. Prints one `fail:` line
per row and a summary line, `check: <n> commit(s) checked after <base>, <m> refused`, and
exits 1 when `m` is not 0. `n` counts the commits that changed a counted path.

#### The order of a commit (r1 F1)

A check of a message that is not the one committed, or of an index that changes
afterwards, checks nothing. So, in both workflows, for a commit that a record depends on:

1. Stage the commit's files by path.
2. Write the message to a file. Its last paragraph is the trailer block: the line
   `stamp` printed, then the record's path on the closing line, as the record format
   asks (`Record: <path>`). Git reads both as trailers of one block, so neither rule
   gives way (r2 F2).
3. Run `check --base <the phase's base> --pending <that file>`. The record quotes this
   run: it is written next and staged last, as the record format asks. It is a planning
   file, which is not counted, so it changes nothing the check read.
4. Commit with `git commit -F <that file>`: the same file, and no `-m`.
5. Run `check --base <the phase's base>` on the result. It must exit 0 before the phase
   is reported complete. If it exits 1, the commit is amended and the check run again;
   nothing has been pushed.

Step 5 is what binds: it reads the commit that exists, and so refuses one made with
another message than the checked file. It reads attribution and nothing else (r2 F6): a
file staged after step 3 and committed under the same message is under the coder that
message names, which is the committer's statement (K2). The record cannot quote step 5,
since the record is in that commit, so it is reported to the owner, and the close
record's run of `check --base <the milestone's base>` covers every phase's last commit in
a record.

A task commit of the phase workflow depends on no record. The stamp is taken first, for
the model that ran, and the commit is made only when the stamp succeeded (r2 F3): a
stamp inside the commit command can exit 2 and leave git to commit with no trailer. The
shape, with the skill's own path and the task's values in place of the bracketed words:

```bash
line=$(python3 .claude/skills/coders/scripts/coders_tool.py stamp --from-pool <tool> --model <the model that ran>) && git commit -m "<subject>" --trailer "$line"
```

`--model` is left out only where the pool entry names the model that ran. Right after
the commit, `check --base HEAD~1` must exit 0, and a refusal is repaired by amending that
commit while it is `HEAD`. The phase's closing check is the net, not the first check: by
then an earlier commit cannot be amended.

#### `who`

```
coders_tool.py who [PATH ...] [--by component|file|folder] [--json]
```

```python
def who_rows(root: Path, paths: list, by: str, settings: dict) -> list
    # {"group": str, "coder": str, "inferred": bool, "lines": int}, sorted by group, then lines descending
```

One snapshot, `HEAD`, for everything it reads (r1 F4):

- **The files, text, and the count of lines** come from one command, so the set that is
  listed is the set that is counted (r2 F7):
  `git diff --numstat -z --no-renames <the empty tree> HEAD -- PATH ...`, where the empty
  tree is `git hash-object -t tree /dev/null`. `PATH` is a git pathspec and may hold a
  pattern. A file whose count is `-` is binary to git: it is left out and counted in one
  closing line, `skipped: <n> file(s)`. For every other file the count is its number of
  lines: each line that ends in a newline, and a last one that does not.
- **Regular files only.** The modes come from `git ls-tree -r -z HEAD`, read whole and
  joined by path. A symbolic link and a submodule (any mode but `100644` and `100755`)
  are skipped and counted in the same closing line.
- **The coder of each line** comes from `git blame --incremental -w -M -C HEAD -- <file>`,
  whose line counts by commit sum to the same number for a text file.

Groups: with `--by component`, a file's group is its component; a file two or more
components list is in one group named for all of them, sorted and joined with ` + `, so
its lines are counted once (r1 F5); a file no component holds is in `(no component)`.
With `--by file` the group is the path, and with `--by folder` the path's folder. The
default is `component` where the index script is found and exits 0 on `facts --modules`,
and `file` otherwise. `--by component` given by name with no index script exits 2 and
names the setting.

The lines are `HEAD`'s. The map of files to components is the working tree's, since
that is what the index script reads. Where `git status --porcelain` is not empty, `who`
ends with the line `note: the working tree differs from HEAD; components are the working
tree's` (r2 F7).

The lines printed are a table of group, coder and lines, with `(inferred)` after a coder
the map supplied.

### `skills/coders/SKILL.md` (new; about 80 lines)

What a coder is; "Name the coder" (who writes the trailer, below; take the line from
`stamp`; one trailer per coder that wrote the change); "The order of a commit"; "Check"
(the gate and its exits); "Who" (the table and what `unknown` means); what the trailer
does not establish (K2); the settings. It is the one home of these rules: the workflow
skills cite it.

### Who writes the trailer (r1 F2)

| Commit | Workflow | Changes counted files | Who is named, and by whom |
|---|---|---|---|
| A phase's commits | milestone (`process-phase`, steps 3, 4 and 6) | yes | The driving agent names itself: its tool (`claude` or `codex`) and the model id of its own session |
| Phase context, phase plan (`discuss.md`, `plan.md`) | phase | no: planning files | No trailer needed |
| The acceptance tests (`specify.md`, "git commit -m test(NN)") | phase | yes | The driving agent names itself. It wrote them, or its `phase-test-writer` subagent did: then the tool is the driver's and the model is the subagent's |
| A task (`implement.md`, section 2.6) | phase | yes | The supervisor names the pool entry the task ran on, with `stamp --from-pool`; `--model` when a round ran on another model. Where the entry names no model, the model the round's transcript names, and `default` where it names none (S7) |
| A change the supervisor made itself (an integration seam, a regenerated file that is counted) | phase | yes | The driving agent names itself |
| A re-lock of the acceptance tests (`implement.md`, section 2.6: "you (not codex) edit the test") | phase | yes | The driving agent names itself (r2 F4) |
| The phase's close (`close.md`, section 3) | phase | no: planning files and the index | No trailer needed; `check --base <the phase's base>` runs after it and before section 4's merge |
| The merge into the base branch (`close.md`, section 4) | phase | only when the merge wrote something of its own ("Counted files") | The driving agent names itself with `--trailer` on the merge, and `check --base <the merge's first parent>` runs after it (r2 F4) |

The phase's base in the phase workflow is `git merge-base <base_branch> HEAD`. Under
`close.md`'s bootstrap exception the phase branch is the base branch and that range is
empty, so the base is the parent of the phase's first commit, which the supervisor names
(r2 F4).

An agent that does not know its own model id asks. It does not guess (S0.1).

**Before `stamp` exists (r2 F16).** This phase's own commits made before the tool runs,
the red corpus among them, carry a trailer the driving agent writes by hand to the
grammar above. They are the only ones. The phase's closing check reads them like any
other commit.

### Skill text

- `skills/milestone/process-phase/SKILL.md`, step 6, one paragraph after the component
  index's: in a project with the `coders` skill, each commit of the phase that changes
  code carries, in its trailer block, the line `stamp` prints for the driving agent; the
  record's commit
  follows that skill's order of a commit; and `check` is among the record's gates, with
  its command and exit.
- `skills/phase/process-phase/references/specify.md`, the commit of the acceptance tests,
  and `implement.md`, section 2.6 ("Commit"), the task commit and the re-lock commit: the
  stamp is taken first and the commit command gains `--trailer`, as the table and "The
  order of a commit" say.
- `skills/phase/process-phase/references/close.md`, section 3: after the commit,
  `check --base <the phase's base>`; a refusal is repaired before section 4. Section 4:
  after the merge, `check --base <the merge's first parent>`.

### Plugins and sync

- `devtools/build_plugins.py`: `"coders": "skills/coders"` in both entries of `PLUGINS`,
  and `coders` in the skill-name alternation of `REWRITES`.
- `devtools/sync.py` needs no change: `shipped_units` finds any folder with a `SKILL.md`.
- `examples/milestone-project.devtools.toml` and `examples/phase-project.devtools.toml`:
  a `[[sync]]` entry for `skills/coders` (S3). The phase example's entry writes
  `index_script = "scripts/components_index.py"`.

### Pages and examples

`AGENTS.md`: the word "coder". `README.md`: a row in "What is here".
`docs/coders.html`: what is recorded, the gate, the `who` table, and what it does not
establish; linked from `docs/index.html`. `docs/phase.html` and `docs/milestone.html`:
the sentence on a phase's commits and the row of gates (r1 F15).
`.devtools/components/COMPONENTS.md`: a component `coders.attribution`, then `write`.

## 7. Decisions

Delegated ruling, 2026-11-29. S1 through S7 take the proposed column. S7 accepts that a provider default can change without leaving a distinguishable model identity. The plan gate ruled D2 through D6.

| # | Question | Readings and their cost | Proposed |
|---|---|---|---|
| S1 | What is counted by default | **Everything tracked except the planning folder and the generated index:** skill text and pages count, which here are the product; a project trims with `exclude`. **Source files only, by extension:** a list of extensions to maintain, and Markdown that is the product goes unnamed | Everything, less `exclude` |
| S2 | When the check runs | **As a gate at the record, before and after the commit:** one place, in both workflows. **A `commit-msg` hook as well:** refuses at once; a hook is installed per clone and an agent can skip it | The gate |
| S3 | The examples | **Both take `skills/coders`:** a new project names its coders from its first commit. **Both decline it, with a comment:** the examples deliver what they do today | Take |
| S4 | A commit by two coders | **Two trailers, shown as `a + b` in `who`:** nothing is split by guess. **One trailer, the coder of most lines:** simpler rows, and wrong for the rest | Two trailers |
| S5 | This repository's own settings | **`exclude` adds `plugins/`, and `coauthor_map` maps the three Claude names in its history:** `who` here shows the lines of the 178 commits git's trailer reader finds a co-author on as inferred, not unknown (r1 F6); in this repository the committer did write the code. **Leave the map empty:** every earlier line is `unknown` | Add both |
| S6 | The approval instrument (section 11) | Corpus-first for the trailer and `check`, prose for the rest; or prose for all | Corpus-first for those two |
| S7 | A pool entry with no model, which is the default pool (r1 F7) | **The supervisor passes the model the round's transcript names, and `default` where it names none:** every task commit gets a trailer; `codex/default` is one coder across whatever the CLI's default was. `who` does not split by `cli=`, and a default a provider changes under one CLI version leaves no trace at all, so those lines are attributed to a model nobody can name (r2 F9). **Refuse until the project configures a model:** every coder has a real model id; a project on the default pool cannot commit a task until it edits its configuration | The transcript's model, else `default` |

## 8. Tests

`tests/test_coders.py`, new. Each case builds a repository under `tmp_path` and runs the
script as a process.

| # | Case | Expected |
|---|---|---|
| T1 | One commit after the base changes `src/a.py`, no trailer; `check --base` | exit 1; one `fail:` line with the commit's short id and `no Coded-By trailer`; `check: 1 commit(s) checked after <base>, 1 refused` |
| T2 | T1's commit amended with the line `stamp --tool codex --model m1` prints | exit 0; `0 refused` |
| T3 | A commit that changes only `.planning/x.md` and a path of `exclude`, no trailer | exit 0; `0 commit(s) checked` |
| T4 | The refusing lines of the corpus, each as a commit's only trailer, and each again beside a well-formed one; among them an empty `Coded-By:`, a value holding the byte `0x1f`, and a trailer folded over two lines that is well-formed once unfolded (accepted). Then a well-formed trailer followed in its block by `Record: <a path>`, and the whole case again in a repository whose configuration sets `i18n.logOutputEncoding` to `UTF-16LE` and `trailer.separators` to `=` (r1 F3; r2 F1, F2) | exit 1 for each refusing line, alone and beside a good one, with the part the answer key names; exit 0 for the folded one and for the one before `Record:`; the same exits under the other configuration |
| T5 | A trailered commit, cherry-picked to a second branch and rebased onto a third | `check` exits 0 on both; `who` gives the same coder |
| T6 | Two untrailered commits before the base, one trailered after | exit 0; the summary says 1 commit checked |
| T7 | A fake pool script and a fake `codex` that prints `codex-cli 9.9.9`. (a) An entry with `model`, `effort`, `account` and `env`; `stamp --from-pool codex`. (b) The same with `--model m2`. (c) An entry with empty `model` and `effort`, as the default pool gives. (d) That entry with `--model default` (r1 F7) | (a) `Coded-By: codex/<model>; effort=<effort>; cli=9.9.9`, and the account's name and the `env` value appear nowhere in stdout or stderr. (b) the same with `m2`. (c) exit 2, naming `--model`. (d) `Coded-By: codex/default; cli=9.9.9` |
| T8 | (a) A staged counted file; `--pending` with a message file that has no trailer. (b) With one that has; then `git commit -F` that file; then `check --base`. (c) After a pending check that exits 0, the commit is made with another message, which has no trailer; then `check --base`. (d) After a pending check that exits 0, a second counted file is staged and the commit is made from the checked file; then `check --base` (r1 F1; r2 F6) | (a) exit 1 with `(pending)`. (b) exit 0, and exit 0 on the new `HEAD`, whose trailer is the file's. (c) exit 1, naming the new commit. (d) exit 0: both files are under the coder the message names |
| T9 | Two coders and a commit with both trailers; files: ten lines ending in a newline, one line with no final newline, an empty file, a file with a NUL byte, a symbolic link, and a file two components list (a fake index script prints the `facts` JSON); `who --json` (r1 F4, F5) | rows equal to the expected list; each row's keys are exactly `group`, `coder`, `inferred`, `lines`; the lines of each text file sum to the count written in the test (10, 1, 0); the two-component file is one group `a.x + b.y` with its lines once; the commit with both trailers is the coder `c1/m + c2/m`; `skipped: 2 file(s)`. With an uncommitted edit in the working tree, the same rows and the closing `note:` line (r2 F7) |
| T10 | T9 with a third commit that has no trailer | its lines are in a row with `coder: unknown`, `inferred: false` |
| T11 | T9 with no index script present. (a) `who --json`. (b) `who --by folder --json`. (c) `who --by component`. (d) `who --json 'src/*/x.py'`, a pattern that matches two files in two folders (r2 F7) | (a) rows by file, exit 0, no line on standard error. (b) rows by folder, with the same total. (c) exit 2, naming `index_script`. (d) rows for those two files, with their lines |
| T12 | A block one coder wrote is moved within its file and re-indented by another coder's commit | the block's lines stay with the first coder |
| T13 | `coauthor_map` maps `Claude Opus 5.5`; a commit with that `Co-Authored-By` as a trailer and no `Coded-By`; a second commit with the same line in the middle of its message, where git's reader does not return it | `who`: the first commit's lines under the mapped coder with `inferred: true`, the second's under `unknown`; `check` on either: exit 1 |
| T14 | No pool script present; `stamp --from-pool codex` | exit 2, naming `pool_script` |
| T15 | `build_plugins.py` on a copy of the repository (`tests/test_plugins.py`) (r1 F14) | both plugins hold `skills/coders/SKILL.md` and the script; the built script differs from the source only where `REWRITES` applies; `build_plugins.py --check` exits 0 on the copy |
| T16 | Each example config applied to a scratch project, and each built plugin beside a scratch project, with a fake `codex` on `PATH` (r1 F8). In each of the four layouts: `who --json`, and `stamp --from-pool codex --model m1` | The existing examples test still prints no unit report. `who --json` exits 0 in all four. `who --by component --json` exits 0 in the three layouts with an index script (both plugins, and the phase example through its written `index_script`), once that script's `write` has made a catalog in the scratch project, and exits 2 naming `index_script` in the milestone example. `stamp` prints the line in the two layouts with a pool script (the phase plugin, the phase example) and exits 2 naming `pool_script` in the two without (r2 F8) |
| T17 | A settings file with an unknown key; not a git checkout; `--base` naming no commit; a merge in the range with a `git` first on `PATH` that reports version 2.30 and passes every other command to the real one (r2 F5) | exit 2 each, naming the cause |
| T18 | After the base, four merges, each first with no trailer and then with one: (a) one that brings a trailered commit and touches nothing else; (b) one git makes by itself from two edits to different lines of one counted file; (c) one that resolves a conflict in a counted file by taking one parent's whole file; (d) one git makes by itself, with a line added to a counted file before it is committed. Separately, a repository whose root commit changes a counted file, with `check --all` (r1 F2; r2 F5) | (a) and (b): exit 0 with no trailer, not counted among the commits checked. (c) and (d): exit 1 naming the merge, then exit 0. The root: exit 1 naming it without a trailer, exit 0 with |

**Branch coverage.** `check`'s branches: no trailer (T1), accepted (T2), not counted (T3),
each refused part, alone and beside an accepted one (T4), before the base (T6), pending
and the commit made from it (T8), each kind of commit (T18), cannot run (T17).
`coder_of`'s: one trailer (T9), none (T10), mapped and not returned by git (T13), several
(T9). `who`'s: by component (T9), by file and by folder (T11), binary and not a regular
file (T9), two owners (T9). `stamp`'s: arguments (T2), pool (T7a), override (T7b), no
model (T7c), `default` (T7d), no pool script (T14).

**Selection ledger.**

| Obligation | Disposition | Command or evidence | Input boundary | Justification | Invalidation |
|---|---|---|---|---|---|
| O1 to O11, O19 | run | `uv run --no-project --with pytest python -m pytest tests/test_coders.py -q`, exit 0 | `skills/coders/`, the corpus, git on the machine | The tool is new and nothing imports it | Any change to `coders_tool.py` or the corpus |
| O12, O13 | run | `uv run --no-project --with pytest python -m pytest tests/test_plugins.py tests/test_sync.py -q`, exit 0 | `devtools/build_plugins.py`, `examples/`, `skills/` | The two consumers of a new skill folder, and the four layouts it is delivered in | A change to `PLUGINS`, `REWRITES` or an example |
| O17, plan section 9 | run | `uv run --no-project --with pytest python -m pytest tests -q`; `python3 devtools/build_plugins.py --check`; `python3 plugins/dvt-milestone/skills/components/scripts/components_index.py --check --strict`; exit 0 each | The whole tree | The plan's row for every phase | Any change after the run |
| The index against the phase's files | run | `python3 plugins/dvt-milestone/skills/components/scripts/components_index.py changed --base d878631 --strict`, exit 0 | The phase's diff | `process-phase`, step 6 | A commit after the run |
| S0.9 | run | `git diff --name-only d878631 HEAD -- '*.py'`, the list pasted | The phase's diff | No existing script changes but `build_plugins.py` | A commit after the run |
| The CI's jobs | cadence | `devtools/ci_local.sh`, before the push | A fresh clone of the last commit | `.devtools/project.md`, "Gates" | Each push |

**By hand** (O16; r1 F15), from the repository root. The first two run at the phase's
last commit before the one that carries the record, with that commit's files staged and
its message in the file `"$MSG"`, from which the commit is then made (`git commit -F
"$MSG"`), and the record names the commit they were measured at (r2 F16):

```bash
MSG=$(mktemp)
```

```bash
python3 plugins/dvt-milestone/skills/coders/scripts/coders_tool.py check --base d878631 --pending "$MSG"
```

```bash
python3 plugins/dvt-milestone/skills/coders/scripts/coders_tool.py who --by component
```

Both exit 0, and the record pastes both outputs. In `who`, the phase's own lines are
under this session's coder; earlier lines are under an inferred coder where S5 maps one,
and `unknown` where it does not (r1 F6). The third runs after the record's commit and is
reported to the owner:

```bash
python3 plugins/dvt-milestone/skills/coders/scripts/coders_tool.py check --base d878631
```

## 9. Out of scope for this phase

- Repairs, rewrites and any rate (phase 2); the `Repairs:` trailer (phase 2) and the
  `Task:` trailer (phase 4).
- Versions (phase 3), rounds (phase 4), `qwen` and `kimi` (phase 5), trials (phase 6).
- Selecting a pool entry by model: one tool has one model until phase 5 (plan P5.5).
- Whether a trailer is true. The check reads its form (K2).
- Trailers on commits before a project's base, and rewriting history.
- A `commit-msg` hook, unless S2 rules it in.
- Squash merges (Q2).

## 10. Size

Estimates at write time: `coders_tool.py` about 430 lines; `tests/test_coders.py` about
560; `skills/coders/SKILL.md` about 80; the corpus about 50 lines in two files; the other
skills, pages and examples about 150 lines together.

## 11. Approval instrument

To be asked at the owner gate (S6). The trailer is a serialized format and `check` is a
validation predicate with an exit contract, the shapes for which `review-convergence.md`
makes corpus-first the default answer. Proposed: a corpus at
`tests/coders_corpus/`, authored and approved before any code and committed red:

- `README.md`, the entry point: each trailer line and each small history, with a
  sentence saying what it is a case of, and no outcome;
- `expected.json`, the answer key, apart from the entry point: for each line, accepted
  or the refused part; for each history, the exit of `check` and the commits it names.

`stamp`, `who`, the skill text and the pages are approved as this prose.

## Phase 1 gate supplement, 2026-11-29

One reader harvested the plan and both review ledgers. Record 001 matched all eight recorded digests at branch head 9d8aa4d. Only planning files changed since d878631. R2 F9 goes to S7 above. Q8 belongs to phase 2. Phase 1 inherits no residual. K2 limits the authorship claim to the statement on the commit. K3 limits attribution of moves to Git's blame heuristics.

The anchor check located the task and re-lock instructions at implement.md section 2.6, the red acceptance commit at specify.md line 107, the close commit and merge at close.md sections 3 and 4, and the milestone gate at process-phase step 6. Both workflow entry points must link to the coders skill when taken. The builder's PLUGINS and REWRITES, sync.shipped_units, coder_pool.resolve and the index's component_has_module fact exist at the base. Searches for “coder pool” and “git history” confirmed the reuse table. The two example configs and both plugin layouts match section 6.

The implementability sweep yielded these clarifications.

- Git 2.53's merge help offers `-F` for a prepared message. Use that form for a stamped merge. The draft suggested `git merge --trailer`; that option is absent. T19 checks the workflow sites. An octopus merge needs a separate reconstruction because remerge-diff only supports two parents. Compare its tree with a clean octopus replay in an isolated scratch clone. If reconstruction fails, return exit 2 with the merge id. T18 includes a clean octopus and one with a counted edit.
- Under JSON output the sole stdout document is the rows array. Diagnostics for skipped files or dirty trees use stderr. T11(a)'s silent fixture contains only tracked, regular text files. For historical trees read text/binary attributes at the snapshot where supported, and verify blame totals before returning rows.
- The two supplied layouts determine which settings file to use. Non-UTF-8 names round-trip with the filesystem encoding. Python 3.9 signatures avoid evaluating newer union syntax. Standard-library imports may include os, tempfile and shutil for those requirements.
- C9 needs a fixture capture as well as the repository measurement. T19 checks both workflow entry points and the order of stamp, commit and check at the task, re-lock, close and merge sites. T4 uses the approved corpus, runs under both Git configurations, and checks each value alone and beside a good trailer.
- The red corpus commit precedes tool implementation. The owner explicitly authorized local milestone commits and subscription-backed Claude Code reviews in this chat on 2026-11-29. For phase diffs and close the independent reviewer is Claude Code while Codex drives. Prior plan reviews keep their original scope. Budget one initial diff round, at most one follow-up over a reproduced blocking repair, zero optional spec reviews. No paid provider prove run is included.

## Implementation findings, 2026-11-29

The approved spec bytes are retained at 13da6d6 and bound by phase-1-gate.md. The Git line and commit readers, four layouts, and corpus were implemented in 2d0c8f9. The phase review reproduced seven findings, disposed in notes/reviews/phase-1-r1-retry/FINDINGS.md. In particular, the WIP commit sites in Orient, Implement and hand-off also need a named writer under O14. Git reads configured ignore-revision files before processing an empty ignore-file argument. The negated option works with a missing file. A real prepared-message merge retained its attribution through conflict resolution. Repair commit 380043d carries the tests.
