# Phase 2 spec: the removal, the page and the rehearsal

## 1. Status

Owner-decided (2026-12-04) (o). To "Do you approve the phase 2 spec as proposed (P2-D1
to P2-D4 as recommended, the spec text as what you approve, no separate review of the
spec)?" the owner answered "Approved". That rules P2-D1 to P2-D4 as proposed, this prose
as the approval instrument (section 11), and no review round over the spec bytes; it is
the go-ahead for step 3. Earlier wording: "Awaiting owner review (`process-phase` step
2), 2026-12-04. No implementation file is written before that ruling." Written by
`process-phase` steps 0 and 1 on 2026-12-04 at `ae696ad`, phase 1's tip (h).

## 2. Provenance

- Derives from `notes/disk-cleanup-plan.md`: section 0 (S0.1 to S0.8), section 2 (the
  commands, the exits, the tier tables, "What the skill tells the agent"), section 4
  (phase 2, P2.1 to P2.7), sections 5, 6, 7 and 9, and D9, D12, D13.
- Phase 1's spec, `notes/phase-1-spec.md`: the report of 6.8 (what `remove` reads), the
  promises it made to phase 2 (6.1, 6.4, 6.7, 6.8; O13 to O16 below), and its
  implementation findings I1 to I13.
- Phase 1's record, `002-phase-1.md`: its boundary, its open question on nested
  worktrees, its refuted premises, and the note that round `phase-1-r1`'s repairs are
  unreviewed.
- The component searches were run on 2026-12-04 at `ae696ad` with the built
  `components_index.py search --record`; their receipts are named in section 6.
- Observed for this spec on 2026-12-04, in a scratch folder of the session, with a home
  and a cache folder of its own (h):

  | What | Observed |
  |---|---|
  | `uv cache clean` (uv 0.10.10) with `UV_CACHE_DIR` naming a folder that holds a file in a subfolder | Exited 0, printed "Removed 2 files", and removed the folder itself. A file beside the folder and the empty home were left |
  | `pip3 cache purge` (Homebrew's `pip3`) with `PIP_CACHE_DIR` naming a folder holding `http-v2/a/f`, `wheels/b/x.whl`, `selfcheck/s.json` and `other.txt` | Exited 0, "Files removed: 1". Only the HTTP cache file went; the folders, the misnamed wheel and the other two files stayed. `pip cache purge` removes what pip recognizes as its own, which can be less than the folder the row measured |
  | `pip` on this machine's `PATH` | Absent; only `pip3`. `PACKAGE_TOOLS` looks for `pip`, so the scan here reports no pip row (section 9) |
  | `lsof -a -d cwd -Fn`, timed | 0.72 s wall clock |
  | `os.open`, `os.stat`, `os.unlink`, `os.rmdir` with `dir_fd`, `os.stat` with `follow_symlinks=False`, `os.scandir` of a descriptor, `O_NOFOLLOW` and `O_DIRECTORY` | Present in the system `python3` 3.9.6 and in 3.14.4 on macOS. Linux has had them since before 3.9 |
  | The site's navigation | Each of the ten pages has one `<nav>` with the same seven links (why, phase, milestone, components, handoff, adopt, contribute) |
  | Tests that read the site | None. No test compares a page's capture with a command's output today |

- **The implementability sweep** (h), each requirement walked against the script at
  `ae696ad`. It changed five things in the first draft. T64: a commit makes the
  worktree recent, so the test ages its git files to isolate `head`. T74: a row edited
  to list a path outside its root is refused by `judge_again` before `unlink_member` is
  reached, so the containment refusal gets a direct case. T75: a member two levels
  below its root is needed for a link to sit on the way. T87, and 6.4: whether a
  stopped unlink leaves "removed in part" depends on what it reached first. 6.4: `git`
  in the script has a 120 s limit, too short for a large worktree. 6.8: the size margin
  holds for each tier's total too, not only each row's. G3 is narrowed to the two tests
  that run the build script (`grep build_plugins tests/`); the examples do not change.
- Tags: `(o)` an owner ruling, `(h)` written at this harvest and sweep. Nothing here
  carries a review opinion.

## 3. Obligations (the step 0 harvest)

| # | Obligation | Source | Discharged in this spec |
|---|---|---|---|
| O1 | Without `--yes` nothing is removed, and the command says what would be | Plan P2.1, section 2 | 6.1, 6.6; T58 |
| O2 | A `safe` row is removed when named; a `review` row only when also in `--reviewed`; a `keep` row is refused | Plan P2.2, D9 | 6.2; T59 to T61 |
| O3 | A row whose tier or facts changed since the scan is refused, with a test per fact that can change: a process moved in, a file modified, a commit made, an ignored file appeared or was replaced, the entry or a member or a session replaced at the same path, a file under a member replaced by one of the same size | Plan P2.3, S0.3, K3 | 6.3; T62 to T67, T88 |
| O4 | A uv or pip row is held to its folder's identity and its tier only | Plan P2.3 | 6.3; T68 |
| O5 | A plan file with a version it does not know, or one id on two rows, is refused whole with exit 2 | Plan P2.3, section 2 | 6.2; T69 |
| O6 | A worktree is removed by `git worktree remove <path>` with no `--force`, a missing one included; `git worktree prune` never runs; W5 and W6 are refused whatever is passed, also under another row's tier; no branch is deleted | Plan P2.4, S0.2 | 6.4; T70 to T72 |
| O7 | A cache is cleaned by its tool's command with a time limit, or unlinked (npm, Homebrew); an unlinked path is inside a folder the machine and settings give, no link, reached through no link up to the unlink, and owned by the user; a history row removes only the sessions it listed | Plan P2.5, S0.2, K12, K13 | 6.4, 6.5; T73 to T77, T79, T87 |
| O8 | The command prints the free space before and after; the exit is 1 when any named row was refused, and the others are still handled | Plan P2.6, section 2 | 6.6; T59, T78 |
| O9 | The rehearsal: a real scan, one group the owner approves removed, the free space before and after | Plan P2.7, C7, section 9 | Section 8, "By hand" |
| O10 | The skill's section on acting, and the approval rule | Plan section 4 (phase 2), section 2 "What the skill tells the agent" | 6.7; T84 |
| O11 | `docs/cleanup.html` with captures a test builds and compares, and its link in every page's navigation | Plan D13, C6, section 5, section 9 (`-k capture`) | 6.8; T82, T83 |
| O12 | No test reads the real home or temp folder, and none deletes outside its own temporary folder | Plan C3, S0.7, K2 | 6.1, section 8; T74, T80 |
| O13 | Phase 2 keeps the scan's containment between its last look and the unlink | Phase 1 spec 6.1 | 6.5; T75 |
| O14 | A row whose `blocked` is not empty is refused, whatever is passed | Phase 1 spec 6.4 | 6.2; T71 |
| O15 | The spec shows what each tool's cleaning command removes | Phase 1 spec 6.7 | Section 2 (observed), 6.4 |
| O16 | An unlink row's members are unlinked, and nothing else | Phase 1 spec 6.8 | 6.4, 6.5; T74, T79 |
| O17 | Whether `remove` offers a worktree that holds another once the nested one is gone | Phase 1 record, open questions ("Owner: phase 2's spec") | P2-D2; T86 |
| O18 | A worktree with a split index is refused (its `blocked` names the unread index) | Phase 1 record, boundary; phase 1 spec I13 | 6.2 (O14); T71 |
| O19 | The review brief takes its base at `c2aa3cc`, so the round reads phase 1's repairs too | Phase 1 record, review; milestone README | Section 8, "Verification selection", G12 |
| O20 | The plan's first five gate commands of phase 1 exit 0 again | Plan section 9, row "2" | Section 8, G1 to G6 |
| O21 | The capture test: `-k capture` exits 0, with a fixed clock and free space and ids that do not depend on where the fixture is built | Plan section 9; phase 1 spec T55 | 6.8; T82 |
| O22 | The plugin version: `release_plugins.py status` first, then rebuild or bump | Plan section 5 | 6.9 |
| O23 | Both agents: the skill names its script by the synced path; the build rewrites it | Plan section 5 | 6.9; T40, T84 |
| O24 | Each pin site that describes the skill as removing nothing is changed | Plan section 5 (the lists); phase 1 record (what shipped) | 6.9, measured |
| O25 | The recorded searches and the reuse decision are staged with the change | `.devtools/project.md` (`require_search`) | Section 6, reuse table; 6.9 |
| O26 | The component index changes with the code, and `changed --base <phase base> --strict` exits 0 | `.devtools/project.md`, "Gates"; plan C4 | 6.9; G5 |
| O27 | Each risk K1 to K14 named, with its control or the phase that owns it | Plan section 6 | Section 8, "Risk coverage" |
| O28 | A commit that changes a counted file names its coder | `process-phase` step 6 | G9 |
| O29 | Phase 2 on a branch cut from phase 1's tip, one pull request for the phase | Plan D12 | Section 8, "Branch" |
| O30 | The rehearsal deletes files on the owner's machine only with the owner's approval of that group at that moment | Plan section 1 ("Authority"), section 8 | Section 8, "By hand" |

Plan section 10's open questions: Q1 is answered (phase 1, I7); Q2 to Q4 name no phase
and carry to the close sweep. No residual is assigned to phase 2.

## 4. The standing rules, bound to this phase

| Rule | Bound here |
|---|---|
| S0.1 The scan changes nothing | `scan` is unchanged except where 6.3 splits `cache_rows` into two producers (a behaviour-preserving refactor, held by T25 to T29, T46, T53, T54 and T33). `remove` without `--yes` changes nothing: T58 takes T33's snapshot before and after a dry run |
| S0.2 Removed by the owning tool, no more than the row shows | 6.4, the table of actions: `git worktree remove <path>` (never `--force`, never `prune`), `uv cache clean`, `pip cache purge`, and `unlink_member` for the members a row lists and nothing else. T70 logs git's arguments; T73 the tools'; T74 and T79 show what stays |
| S0.3 Judged again when acted on | `judge_again` (6.3) builds the row afresh with phase 1's producers and `differences` compares it with the plan's. The folders it may unlink in come from `roots` (6.5), built from the machine, the settings and git, never from the plan file. T62 to T68, T74, T75, T88 |
| S0.4 Unknown is never `safe` | A fresh probe that cannot answer makes worktree and scratch rows `review` again; their tier then differs from a `safe` plan row and the row is refused (T88's second case). A tool that outlives its time limit is a refusal (T73) |
| S0.5 A name never decides a tier | `remove` decides nothing by a name: it reuses the scan's producers and `AGENT_PLACES`. T19 stays green |
| S0.6 Rows before lines | `remove_rows` returns one result per named id; `render_removal` prints them. `remove` reads the JSON plan, never the printed report (T81) |
| S0.7 A test brings its own machine | `remove_rows` takes the `Machine`, a `probe` and a `free` function. Every test builds its machine under `tmp_path`; T80 runs the command as a process with the fixture's `HOME`, `TMPDIR`, `PATH` and `DISK_CLEANUP_TEMP` |
| S0.8 One file on the standard library | No new import. `remove` uses `os`, `stat`, `json`, `subprocess`, `signal` and `shutil`, already imported |
| A script change comes with a test | `disk_cleanup.py`: `remove_rows`, `read_plan`, `judge_again`, `differences`, `roots`, `unlink_member`, `clean_with_tool`, `render_removal`, `package_row`, `build_row`, `main`. Each has a case in section 8 that fails without it |
| The plugins are rebuilt, and released under a new version | The skill changes. `release_plugins.py status` first: today 0.1.34 is in the tree and unreleased, so `build_plugins.py` rebuilds; if 0.1.34 has been tagged by then, `release_plugins.py bump`. Gate: `build_plugins.py --check` exits 0 |
| A wording change says what prompted it | Every changed sentence of `SKILL.md`, `openai.yaml`, `README.md`, `docs/contribute.html` and the build's two descriptions is prompted by `remove` existing; the record lists them. The new page states the plan's tier tables and S0.2 |
| Shared skills stay general | The skill and the page name no path of the owner's machine, no project and no host. The page's captures come from a fixture machine (D13, K8) |
| Both agents read the same file | `SKILL.md` names `.claude/skills/disk-cleanup/scripts/disk_cleanup.py remove`; the build's rewrite already covers `disk-cleanup`. T40 reads both built plugins; T84 checks the built text names `remove` |
| Captures on the site are real output | Every capture on `docs/cleanup.html` is what the command prints on the page's fixture machine, and T82 fails when one differs (6.8). No other page's capture changes |
| The page that describes it is updated too | `docs/cleanup.html` (new), the navigation of the ten pages, `README.md` line 288, `docs/contribute.html` line 106 (6.9) |

## 5. Goal

`disk_cleanup.py remove --plan FILE --ids ID[,ID ...] [--reviewed ID[,ID ...]] [--yes]`,
run on a fixture machine against a report `scan` wrote, removes exactly the named rows
that a fresh look gives the same tier and facts, by the tool that owns each, refuses
every other named row with its reason, prints the free space before and after, and
exits 0 when nothing was refused, 1 when something was, and 2 on a plan file or
arguments it cannot use, before anything is touched. `docs/cleanup.html` shows `scan`
and `remove` as the command prints them on a fixture machine. The gate commands of the
plan's section 9 for phase 2 exit 0, and one group the owner approves on the owner's
machine is removed.

## 6. Design

**Reuse table.**

| Capability | Searches run | Found | Decision |
|---|---|---|---|
| Judging a row again | (phase 1's) | `worktree_row`, `scratch_entry`, `sessions`, `cache_rows` in this script | **reuse**: `judge_again` calls them. `cache_rows` is split into `package_row` and `build_row` so that one cache row can be judged alone (6.3) |
| Removing a folder without following a link | `remove folder without following links` (receipt `7633258a1a3b45fa9a634239df45145a`); `git grep` for `rmtree`, `unlink`, `rmdir`, `O_NOFOLLOW` in `devtools/` and `skills/` | `sync.py` removes its own temporary folder with `shutil.rmtree` and its managed files by receipt; `codex_gate.py` opens one log file with `O_NOFOLLOW`. Nothing removes a tree through descriptors | **new**: `unlink_member` (6.5). `shutil.rmtree` takes no `dir_fd` before Python 3.11 and the script runs on 3.9 (S0.8), and nothing else checks the member's identity at the moment it is opened |
| A dry run until `--yes` | `delete files dry run yes` (`556ca32f8a4348389c236ef6cd86331d`) | `handoff.py carry`, a dry run until `--yes` (phase 1's reuse table); the hits of this search are `review_tool.py`'s settings and diff helpers, none of them a dry run | **adapt** the shape: the same flag and the same rule (the dry run prints what the real run would do, and changes nothing) |
| Running a tool with a time limit, its process group stopped | `run a command with a time limit kill process group` (`5a41dfc3fd1546559341f03a5bcbb689`) | `ask` in this script; nothing in `sync.py` | **reuse**: `clean_with_tool` runs through the same body as `ask`, which is generalized to return the exit and standard error (6.4) |
| Free space before and after | `free disk space before and after` (`e95df308e4304aaf890235bc39c52c6e`) | Only `Machine.free_bytes` in this script | **reuse** `Machine.free_bytes` for "before"; a `free` function for "after" (6.6) |
| Comparing a page's capture with a command's output | `page capture compared with command output` (`9442cedcf7a34e4aa562368c3699b7f0`) | None; `phase_tool.py`'s plan parsing is unrelated | **new**, in the test file only: T82 |
| The site's navigation | `site navigation pages html` (`83d17cf024424aee9379d5ad7b752637`) | None: the pages are written by hand | **new**, in the test file only: T83 holds the ten pages' navigation alike |

### 6.1 The command

```
disk_cleanup.py remove --plan FILE --ids ID[,ID ...] [--reviewed ID[,ID ...]] [--yes]
```

```python
CLEAN_SECONDS = 600            # a tool's cleaning command is stopped after this

def read_plan(path: Path) -> dict                                        # exit 2 on a plan it cannot use
def remove_rows(machine: Machine, settings: dict, plan: dict, ids: "list[str]", reviewed: "set[str]",
                *, yes: bool, probe=None, free=None, clean_seconds: float = CLEAN_SECONDS) -> "list[dict]"
def render_removal(results: "list[dict]", *, yes: bool, before: int, after: "int | None",
                   home: str) -> "list[str]"
def main(argv=None, *, machine: "Machine | None" = None, probe=None, free=None) -> int
```

- `main` builds the machine with `real_machine()` as `scan` does, reads the settings
  file fresh (never the plan's `settings`), reads the plan, then calls `remove_rows`.
- `probe`, by default `lambda: live_cwds(uid=machine.uid, path=machine.path)`, is
  called before each row is judged, and the row is judged on the machine with that
  answer (P2-D3). A test passes its own, or none to keep the machine's `cwds`.
- `free`, by default `lambda: shutil.disk_usage(str(machine.home)).free`, gives the free
  space after the run. "Before" is `machine.free_bytes`, read when the run started.
- Rows are handled in the order of `--ids`; an id named twice is handled once.
- Exits, as the plan's section 2 gives them: 0 when every named row was removed (with
  `--yes`) or would be (without); 1 when at least one was refused; 2 before anything is
  judged, for the cases of 6.2.

### 6.2 Reading the plan, and the refusals that need no look

`read_plan` exits 2, with a message on standard error, when the file:

- cannot be read, or is not JSON (the printed report included: T81);
- is not an object with `"version": 1` and a list `rows`;
- has a row that is not an object with a string `id`, `kind` in `KINDS`, `tier` in
  `TIERS`, a string `path`, a list `blocked`, an object `facts`, an object `action` with
  a string `by`, and a list `members` when `action.by` is `"unlink"`;
- holds one id on two rows (plan P2.3, phase 1's T49).

`main` also exits 2 when an id of `--ids` is not in the plan, when an id of `--reviewed`
is not in `--ids`, or when `--ids` is empty. Nothing is judged or removed before these
checks pass (T69).

Then, for each named row, the first that holds refuses it, before any look at the disk:

| # | The plan's row | Result |
|---|---|---|
| R1 | tier `keep` | refused: "keep: something is using it" |
| R2 | `blocked` is not empty | refused: "blocked: " and the list. This covers W5, W6, a nested worktree, an unread split index, an unreadable W1 registration and a git checkout as scratch, whatever tier another row gave (O14, O18) |
| R3 | tier `review`, and its id is not in `--reviewed` | refused: "a review row is removed only when also named with --reviewed" |

### 6.3 Judging a row again

```python
def judge_again(machine: Machine, settings: dict, row: dict) -> "tuple[dict | None, str]"
def differences(row: dict, fresh: dict) -> "list[str]"
def package_row(machine: Machine, entry: tuple, seen: set, *, ask_seconds: float = 30) -> "dict | None"
def build_row(machine: Machine, checkout: Path, taken: "frozenset[Path]") -> "dict | None"
```

`judge_again` returns the row as the scan would make it now, or `None` with the reason
it cannot be made. Every input comes from the machine, the settings and git; from the
plan it takes only the row's kind, path, and, for a worktree whose folder is gone, the
repository to ask (git then confirms it).

| Kind | Made again by | `None` when |
|---|---|---|
| `worktree` | The folder exists: `main_checkout(machine, path)` must equal `facts.repository`. It does not: `facts.repository` must be a main checkout by `main_checkout`. Then the record of `listing(machine, main)` whose `worktree` is the path, and `worktree_row` with `repos` = `repositories(machine, settings)` plus `main`, and `taken` = `registered(repos)` | git names another repository, or no longer lists the path |
| `scratch`, one entry | `scratch_entry` for the path, with the agent and `is_own` of its folder in `scratch_folders(machine, settings, repos)`, `repos` as above with every repository git confirms for a `.claude/worktrees` folder that holds the entry | The entry's folder is not one of them; under a worktrees place, the entry now holds a checkout; the entry is a registered worktree; `scratch_entry` gives no row (S1) |
| `scratch`, gathered (`gathered(row)`) | `scratch_entry` for each member, with the row's folder found as above | The row's folder is not a scratch folder |
| `history` | `sessions(place, machine)` of the `AGENT_PLACES` row whose `place_path` is the row's path | No history place has that path, or it is not a real folder |
| `cache`, by a tool (`action.by` is `uv` or `pip`) | `package_row` for that tool of `PACKAGE_TOOLS` | The tool is not on the machine's `PATH`, its lookup fails, or it names another folder |
| `cache`, `unlink` of a package tool (`facts.tool` is `npm` or `brew`) | `package_row` for that tool | as above |
| `cache`, build output (`facts.checkout`) | `build_row` for the checkout, with `taken` from the repositories as above, after `main_checkout` confirms the checkout is a checkout git lists | git does not list it |

`package_row` and `build_row` are the two halves of today's `cache_rows`, moved out
unchanged so one row can be judged alone; `cache_rows` calls them (T25 to T29, T46,
T53 and T54 hold the refactor).

`differences` names each field that differs. What is compared depends on the kind, and
`id` and `evidence` are never compared (evidence names ages, which move with the clock):

| Kind | Compared |
|---|---|
| `worktree` | `tier`, `path`, `bytes`, `blocked`, `facts` whole (repository, head, branch, device, file number, newest, the ignored paths with their sizes and digests), `action` |
| `scratch`, one entry | `tier`, `path`, `bytes`, `blocked`, `members` (path, device, file number, bytes, files, newest, digest), `action` |
| `scratch`, gathered | For each member: the fresh entry's `tier` is the row's, its `blocked` is empty, and its one member equals the listed member field by field. Entries the row did not list are not looked at |
| `history` | For each listed session: a fresh session with the same path, device, file number, bytes and newest time, not `partial`, still older than `history_age_days`, and its `beside` equal (path, device, file number, bytes, digest). Sessions the row did not list, and the row's counts, are not compared: the agent writes new sessions all the time |
| `cache` by a tool | `tier`, `path`, `facts.device`, `facts.inode`, `action` (plan P2.3: the contents change with every use) |
| `cache`, unlinked | `tier`, `path`, `bytes`, `blocked`, `members`, `action` |
| `cache`, build output | `tier`, and each listed member equal to the fresh member of the same path. New rebuild paths are not looked at |

A row with any difference is refused: "changed since the scan: " and the fields
(P2-D1: the whole row, not the unchanged part of it). The owner scans again and names
the new row.

### 6.4 Acting

With `--yes`, a row that passed 6.2 and 6.3 is acted on at once, before the next row is
judged:

| Row | Action | Reaches |
|---|---|---|
| `worktree` | `git(machine, main, "worktree", "remove", path)`, through the script's `git`, so `--no-optional-locks -c core.fsmonitor=false` comes first. Never `--force`, never `prune`. A W1 row (the folder gone) is removed the same way | The worktree's folder and its registration. git refuses on its own a modified or untracked file and a locked worktree (P2.4). The branch and its commits stay |
| `cache` by `uv` | `clean_with_tool(machine, ["<uv on PATH>", "cache", "clean"], clean_seconds)` in the home folder, in `tool_env(machine)` | The folder `uv cache dir` names, which is the row's path: removed whole (observed, section 2) |
| `cache` by `pip` | the same with `pip cache purge` | The files pip recognizes in that folder; others stay (observed). The free space after says what went |
| `cache` unlinked (npm, Homebrew) | `unlink_member` of the one member, with its root the folder's parent as `package_row` found it | That folder, removed whole |
| `scratch` | `unlink_member` of each member, its root the entry's scratch folder | The members, nothing beside them |
| `history` | `unlink_member` of each listed session file, then of its `beside` folder, its root the place | The listed sessions and their folders; `memory/`, other files and newer sessions stay |
| `cache`, build output | `unlink_member` of each listed member, its root the checkout | The listed paths. `.git`, tracked files and other ignored files stay |

- `clean_with_tool` is `ask`'s body, generalized: it returns the exit, the output and
  standard error, stops the whole process group at the limit, and reports the limit
  (`uv cache clean` waits while a `uv` process holds the cache: the personal skill's
  lesson). An exit other than 0, or the limit, refuses the row with git's or the tool's
  own message.
- A git exit other than 0 refuses the row with git's standard error. `worktree remove`
  runs with `CLEAN_SECONDS` as its time limit, not the scan's 120 s: it deletes a whole
  folder (h).
- After an action the row is "removed". An `unlink_member` that stopped after it had
  unlinked something leaves the row "removed in part"; one that stopped before leaves it
  "refused". Both count as refused for the exit (h).

### 6.5 Unlinking inside a root

```python
def roots(machine: Machine, settings: dict, row: dict, fresh: dict) -> "list[Path]"
def unlink_member(root: Path, member: dict, machine: Machine) -> "str | None"   # None, or what stopped it
```

- **The root** is the folder `judge_again` found the row in: a scratch folder of
  `scratch_folders`, a history place, a checkout git lists, or the parent of the cache
  folder a package tool's lookup named. It never comes from the plan file (S0.3, plan
  P2.5).
- `unlink_member` does this, in this order, and stops at the first refusal with its
  reason:
  1. `real_dir(root)`, then `os.open(root, O_RDONLY | O_DIRECTORY | O_NOFOLLOW)`.
  2. The member's path, relative to the root, has at least one part and no `..`; else
     "outside the folder it was found in".
  3. Each part but the last is opened from the one before with `O_RDONLY | O_DIRECTORY
     | O_NOFOLLOW` and `dir_fd`: a link on the way fails to open ("reached through a
     link").
  4. The last part: `os.stat(name, dir_fd=..., follow_symlinks=False)`. It is a link:
     refused. Its device and file number are not the member's: "replaced since it was
     judged". Its owner is not `machine.uid`: "another user owns it".
  5. Not a folder: `os.unlink(name, dir_fd=parent)`.
  6. A folder: opened with `O_NOFOLLOW`, `os.fstat` must again give the member's device
     and file number (it was not swapped between 4 and 6), then each entry of
     `os.scandir(fd)` is removed the same way, depth first, every folder opened with
     `O_NOFOLLOW` from its parent's descriptor, and last `os.rmdir(name,
     dir_fd=parent)`.
- So a folder that becomes a link between the last look and the unlink is not
  followed, at any depth, and nothing outside the root is reached (O13). What the
  descriptors cannot hold: a file inside the member replaced between `judge_again`'s
  walk and the unlink is removed as it is then (section 8, "Boundary").

### 6.6 What the command prints

`remove_rows` returns, per named id, `{"id", "kind", "path", "bytes", "result",
"reason"}`, `result` one of `"would remove"`, `"removed"`, `"removed in part"`,
`"refused"`. `render_removal` prints:

```
disk-cleanup remove: 3 rows named from the scan at 2026-12-01T09:00:00+00:00 (dry run: nothing is removed)
  would remove  worktree-3f2a9c1e04b7     3.0 MB  ~/src/proj/.claude/worktrees/x  by git worktree remove
  refused       scratch-9b1d55c2a870      2.0 MB  ~/tmp/run-7  changed since the scan: members
  refused       history-0aa1b2c3d4e5     12.0 MB  ~/.claude/projects  a review row is removed only when also named with --reviewed
free space now: 50.0 GB
```

With `--yes` the first line ends "removing", the result words are `removed`, `removed
in part` or `refused`, and the last line is `free space: 50.0 GB before, 50.1 GB after`.
Paths print as `render` prints them (home as `~`, control characters escaped). One line
per named row, in the order handled.

### 6.7 The skill

`skills/disk-cleanup/SKILL.md` (121 lines today), each change prompted by `remove`:

- The description: "Removes nothing itself yet; it names the command for the rows a
  tool already removes safely" becomes: removes only the rows the user approves, each
  judged again first, by the tool that owns it.
- "This version removes nothing" and the paragraph after it go. In their place: `scan`
  reads; `remove` removes the rows named, after a second look; the K4 and K14
  boundaries stay.
- Step 4, "Ask per group", stays. Step 5 becomes the plan's section 2 items 4 and 5:
  1. With the group the user approved, run `remove --plan "$SCRATCH/disk-scan.json"
     --ids <the group's ids>` (and `--reviewed <its review ids>`), without `--yes`,
     and show the user what it prints (P2-D4).
  2. Then the same with `--yes`, only with the user's yes to what the dry run showed.
  3. A refused row: say why, from the line. Never remove by hand what `remove`
     refused. A row "changed since the scan" needs a new scan and a new approval.
- Step 6 reports from the command's own lines: each row removed, and the free space
  before and after.
- The table of step 5 (the commands to run by hand) goes; one line says that a `keep`
  row and a blocked row are never removed, and why.
- "What this skill does not do": "Remove anything itself, in this version" goes;
  `git worktree prune`, `brew cleanup`, `npm cache clean` stay, with "a branch" added
  (plan section 7).
- `agents/openai.yaml`: `short_description` becomes "Find what coding agents left on
  the disk, and remove what you approve"; the default prompt stays.

### 6.8 The page

`docs/cleanup.html`, in the layout of `docs/handoff.html` (head, navigation, page head,
features, footer):

- What it finds: the four kinds, and the three tiers with what makes each, from the
  plan's section 2 tables (only three things can be `safe`).
- A capture of `scan`; the approval rule (one group at a time, `--reviewed` for a
  review row, a dry run first); a capture of the dry run; a capture of the real run
  with one row refused because it changed since the scan; what it never does (plan
  section 7, S0.2).
- Each capture is a `<pre data-capture="NAME">` whose first line is `$ ` and the
  command, and whose other lines are its output, escaped as HTML.
- **The page's machine** is built by a function of the test file, `page_machine(root)`:
  a fixture machine whose temp folder is inside its home (as T55's), with a clock fixed
  at 2026-12-01T09:00:00Z, free space before fixed at 50 GiB and the `free` function
  returning it plus the bytes the run removed. Its rows depend on no user id: it has no
  Claude scratch folder, whose name holds the id. Its large files are whole numbers of
  megabytes, and what each row and each tier's total holds beyond them stays under 40
  KB on either file system, so each size the report prints, to one decimal, is the same
  on APFS (a folder takes no block) and on ext4 (a folder takes 4 KB) (h). T82 asserts
  that margin on the machine it runs on, so a fixture that outgrows it fails there and
  not only on the other file system.
- **T82** builds that machine under `tmp_path`, runs each capture's command through
  `main` with it, and compares each capture with the output, line for line, after
  unescaping. It fails on the first line that differs, and names it.
- **The navigation.** One link, `<a href="cleanup.html">Disk cleanup</a>`, after
  "Hand-offs" in the `<nav>` of each of the ten pages and of the new one, which marks
  itself `aria-current="page"`. T83 holds every page's navigation to the same list.

### 6.9 Delivery, pin sites and the index

Pin sites, measured at `ae696ad` (h):

| File | Line | Now | After |
|---|---|---|---|
| `skills/disk-cleanup/SKILL.md` | 3, 12 to 14, 78 to 90, 114 | "Removes nothing itself yet", "This version removes nothing", step 5's table, "Remove anything itself, in this version" | 6.7 |
| `skills/disk-cleanup/agents/openai.yaml` | 3 | "Find what coding agents left on the disk, in tiers" | 6.7 |
| `devtools/build_plugins.py` | 61, 95 | "a scan of what coding agents leave on the disk (disk-cleanup)" | "a scan and removal of what coding agents leave on the disk (disk-cleanup)" |
| `README.md` | 288 | "It reads and changes nothing; this version removes nothing." | `scan` reads; `remove` removes the rows the user names, judged again first |
| `docs/contribute.html` | 106 | "a read-only scan of worktrees, ..." | "a scan of ... and the removal of the rows you approve" |
| `docs/adopt.html` | 241, 243 | the comment lines name `disk-cleanup` | unchanged |
| `docs/*.html`, 10 pages | one `<nav>` each | 7 links | 8 links (6.8) |

- `plugins/` rebuilt; `.claude-plugin/marketplace.json` by the build.
- `.devtools/components/COMPONENTS.md`: component `cleanup.scan` keeps its id (its
  module is the same file); its `does` and `verbs` gain the removal (`remove`, judged
  again, unlinked inside a root, cleaned by a tool, the free space before and after).
  `components_index.py decision --file skills/disk-cleanup/scripts/disk_cleanup.py`
  with the six receipts of the reuse table, staged with the change; `write`, and the
  generated pages committed.

## 7. Decisions

Every row is ruled as proposed by the owner, 2026-12-04 (o) (earlier: "Every row is open. The proposed column is the agent's reading, not a ruling.").

| # | Question | Readings and their cost | Proposed | Ruling |
|---|---|---|---|---|
| P2-D1 | One listed path of a row changed since the scan (a gathered scratch row of 1,734 files, a history row of 126 sessions) | **Refuse the whole row:** S0.3 as written ("for the row and for each path it lists"); the owner scans again and approves the new row; a large gathered row can be refused for one file. **Remove the unchanged paths, report the rest:** frees more on the first try; the owner approved a row whose content is then no longer what was approved | Refuse the whole row || Ruled as proposed, 2026-12-04 (o) |
| P2-D2 | A worktree that holds another (phase 1's open question; its `blocked` says so) | **Refused, like every blocked row; after the nested one is removed, a new scan judges the outer one on its own rows:** two scans and two approvals, and no rule of its own. **`remove` removes the nested one first, then the outer, in one run, when both are named and the nested one passes:** one approval; an order rule and a case that exists only for it | Refused; a new scan after || Ruled as proposed, 2026-12-04 (o) |
| P2-D3 | When liveness is read | **Before each row** (0.72 s with `lsof` here): a process that started in a folder after the run began is seen for every row after it. **Once per run:** faster for a large group; a process that starts during a long run is not seen | Before each row || Ruled as proposed, 2026-12-04 (o) |
| P2-D4 | What the skill has the agent run | **A dry run first, shown to the user, then `--yes` on their yes:** the user sees the second look's answer (refusals included) before anything goes; one more command per group. **`--yes` directly after the approval of the scan's rows:** one command; a refusal is seen only after the rest was removed | Dry run first || Ruled as proposed, 2026-12-04 (o) |

## 8. Tests

`tests/test_disk_cleanup.py`, the same `Box` fixture as phase 1. A case that removes
works on the fixture under `tmp_path` and nowhere else. "Run" is `main(["remove",
...], machine=box.machine, ...)` after `box.scan(json=...)` unless it says otherwise;
"unchanged" is T33's `snapshot` equal before and after.

| # | Case | Expected |
|---|---|---|
| T58 | Without `--yes`: a `safe` worktree, a `safe` scratch entry in Claude's scratch folder, a stub `uv`'s cache | Exit 0; one "would remove" line each; the fixture unchanged, the stub's marker of a cleaning run absent (P2.1) |
| T59 | The same with `--yes`, `free` returning a fixed figure | Exit 0; the worktree's folder gone and git lists it no more, its branch still there; the entry gone; the stub's cleaning command run once; the last line names the free space before and after (P2.2, P2.6) |
| T60 | A `review` scratch entry (S9) and a W9 worktree (an ignored `.venv/`), named without `--reviewed`; then with it | Exit 1, both refused (R3), unchanged; then exit 0, the entry gone, the worktree removed with its ignored folder |
| T61 | `keep` rows: a live worktree, a scratch entry holding a pipe, named with `--reviewed` and `--yes` | Exit 1, each refused (R1), unchanged |
| T62 | A process moved in: after the scan, the machine's `cwds` holds a `safe` worktree's folder and a `safe` scratch entry | Each refused, "changed since the scan: tier"; unchanged (P2.3) |
| T63 | A file modified: a tracked file of a `safe` worktree edited; a file in a `safe` scratch entry rewritten with another size | Each refused with the fields that differ; unchanged |
| T64 | A commit made in a `safe` worktree, pushed, and its git files aged past the cut so that the tier stays `safe` | Refused, "facts" (`head`) |
| T65 | An ignored file appeared in a `safe` worktree; in a `review` W9 worktree the ignored file replaced by another of the same size | Each refused; unchanged |
| T66 | Replaced at the same path: a `safe` scratch folder removed and made again with the same files; one member of a gathered row replaced; one listed session of a history row replaced by a copy | Each row refused whole; no member and no session removed (P2-D1) |
| T67 | A file under a member replaced by one of the same size and time | Refused, the member's digest named |
| T68 | A stub `uv` cache: files added to it after the scan; then the folder replaced by another at the same path | Cleaned, exit 0; then refused, "facts" (P2.3) |
| T69 | Plan files: version 2; one id on two rows; a row without `blocked`; `--ids` naming an id not in the plan; `--reviewed` naming an id not in `--ids`; an empty `--ids` | Exit 2 each, the problem on standard error; unchanged |
| T70 | Two W1 worktrees (folders deleted) and one W10, with a logging `git` on the fixture's `PATH` that runs the real one | The named W1 (with `--reviewed`) and the W10 removed; the other W1 still registered; the log holds `worktree remove <path>` for each, and no `--force`, `-f` or `prune`; every branch still there (P2.4) |
| T71 | Blocked rows under another tier: a recent worktree (W8, `review`) with a commit no ref reaches; a worktree with a nested worktree; a worktree with a split index; a checkout directly in Claude's scratch folder; each named with `--reviewed --yes` | Exit 1, each refused (R2); unchanged (O14, O18) |
| T72 | git refuses: the logging `git` exits 128 for `worktree remove` with a message | Refused with git's message, exit 1, the worktree still there |
| T73 | Tools: a stub `uv` whose clean sleeps past `clean_seconds=1`; a stub `pip`; a stub `brew` and `~/.npm/_cacache` (unlinked) | `uv` refused, "stopped after 1 s", its process group gone; `pip`'s clean run; the `brew` and npm folders gone, their parents and siblings left |
| T74 | Outside the roots: a plan file edited by hand so that a scratch row's path is a folder of `tmp_path/elsewhere`; one so that a history row lists a file outside its place (device and file number copied right); and `unlink_member` called with a member outside its root | Refused: "not in a scratch folder"; "changed since the scan: members"; "outside the folder it was found in". The three still there (S0.3, O16) |
| T75 | A link swapped in after the look: `judge_again` wrapped by the test so that, once a history row is judged, the project folder that holds its listed session is replaced by a link to a folder outside the place holding a file of the same name | Refused, "reached through a link"; the file outside untouched (O13) |
| T76 | `unlink_member` with a machine whose `uid` is not the member's owner | "another user owns it"; the member still there |
| T77 | History: a row with two old sessions, one with its folder beside it, beside a newer session, `memory/` and `notes.jsonl` | Exit 0 with `--reviewed`; the two sessions and the folder gone; the newer session, `memory/` and `notes.jsonl` still there |
| T78 | Two rows, one refused (it changed) and one `safe` | Exit 1; the `safe` one removed; both lines printed (P2.6) |
| T79 | Build output (X3), with `--reviewed` | `.venv/` and `node_modules/` gone; tracked files, `.git` and an ignored `carry` file still there |
| T80 | The command as a process: working directory a fixture checkout, `HOME`, `TMPDIR`, `PATH` and `DISK_CLEANUP_TEMP` of the fixture, a plan from `scan`, one `safe` scratch entry named with `--yes` | Exit 0; that entry gone; no path outside `tmp_path` changed (a snapshot of a sibling folder of decoys equal) (C3) |
| T81 | `--plan` naming the printed report of `scan` | Exit 2 (S0.6) |
| T82 | The page's captures, `-k capture` (6.8) | Each capture equals what its command prints on `page_machine`, line for line |
| T83 | The navigation of every page of `docs/` | The same links in the same order on every page, `cleanup.html` among them, one `aria-current="page"` per page, on its own link |
| T84 | The built skill of both plugins (T40's case, extended) | `SKILL.md` names `disk_cleanup.py remove` and `--reviewed`, does not say it removes nothing; `check_skill` returns no finding |
| T85 | Removing gathers nothing: a gathered `safe` row of twelve old entries, removed | The twelve gone; an entry of the same folder the row did not list still there |
| T86 | P2-D2: an outer worktree holding a nested one, both named | The nested one removed, the outer refused (R2); a new scan gives the outer its own tier and no `blocked` |
| T87 | `unlink_member` stopped part way: a scratch entry (`review`: S5, its walk could not read a folder) holding a file and a folder of mode 0, named with `--reviewed` (skipped as root) | Exit 1; "removed in part" when the file went first, else "refused"; either way the reason names the folder that could not be opened |
| T88 | `probe`: one that puts a process in the second named row's folder; one that cannot answer | The first row removed, the second refused ("tier"); with the second probe, a `safe` worktree refused ("tier": it is `review` now) |

Phase 1's T1 to T57 and the `test_r1_` cases stay green; T25 to T29, T46, T53 and T54
hold the split of `cache_rows`.

**Branch coverage**, counted per branch: each exit 2 of 6.2 (T69, T81); R1 to R3 (T61,
T71, T60); each kind of `judge_again` and each of its `None` causes (T62 to T68, T74,
T77, T79); each compared field group of `differences` (T62 to T68); each action of 6.4
(T59, T70, T73, T77, T79) and each failure (T72, T73, T87); each refusal of
`unlink_member` (T74 to T76, T87); the dry run (T58); the probe (T88); the decisions
(T66, T86).

**By hand, on the owner's machine** (O9, O30). `$SCRATCH` is a folder of the session.

```bash
python3 skills/disk-cleanup/scripts/disk_cleanup.py scan --json "$SCRATCH/rehearsal.json"
```

The agent shows the owner the tables and proposes one group; the owner approves a group
by its ids, at that moment. Then, with `$IDS` that group and `$REVIEWED` its `review`
ids (left off when there are none):

```bash
python3 skills/disk-cleanup/scripts/disk_cleanup.py remove --plan "$SCRATCH/rehearsal.json" --ids "$IDS" --reviewed "$REVIEWED"
python3 skills/disk-cleanup/scripts/disk_cleanup.py remove --plan "$SCRATCH/rehearsal.json" --ids "$IDS" --reviewed "$REVIEWED" --yes
```

Expected (plan section 9): the scan exits 0; the dry run names what would go and
removes nothing; the real run exits 0, reports each row removed and prints the free
space before and after. A run that refuses a row exits 1 and is not the rehearsal. The
record holds the group's kind, tier, row count and size, the two free-space figures,
and no path.

**Branch.** Phase 2 runs on a branch cut from phase 1's tip `ae696ad` (D12), named
`claude/disk-cleanup-phase-2`, with one pull request for the phase. If phase 1's pull
request is merged first, the branch is rebased on `main` before its own.

### Risk coverage

| Risk | In this phase |
|---|---|
| K1 `safe` on unique work | `remove` acts only on what a fresh look still gives the same tier; a `review` row needs `--reviewed` (T60); `blocked` is never removed (T71) |
| K2 a test deletes the developer's files | Every removal is on a `Box` under `tmp_path`; T80 runs the command as a process and checks a sibling of decoys; `unlink_member` refuses a path outside its root (T74) |
| K3 a path changes between scan and removal | 6.3 and 6.5: T62 to T68, T75, T88 |
| K4 a process uses an entry without sitting in it | Unchanged from phase 1, and the probe before each row (P2-D3, T88). A boundary the skill states |
| K5 liveness cannot be read | A fresh unknown makes the row `review`, so a `safe` plan row is refused (T88) |
| K6 a long walk | `judge_again` measures the named rows only; the rehearsal records the time |
| K7 the places change | `judge_again` reads `AGENT_PLACES` again; a place gone gives "not found" (T74's second case) |
| K8 a capture shows the owner's disk | The page's captures come from `page_machine` (6.8, T82) |
| K9 two skills answer one request | Unchanged; Q4 at the close |
| K10 a release with `scan` and no `remove` | Answered: this phase adds `remove`, and the text says so (6.7) |
| K11 `handoff.py` missing | `build_row` gives no row, so a build-output row is refused as "not found" |
| K12 an action reaches more than its row | 6.4's "Reaches" column; T70, T73, T77, T79, T85 |
| K13 a checkout unlinked past git | R2 (a checkout as scratch is blocked); `measure`'s `repository` is in the compared facts; X3 leaves out a rebuild path holding a repository (phase 1) |
| K14 the scan makes a tool write | `remove` runs a tool's lookup again and its cleaning command, which writes by design; the dry run runs the lookup only (T58: no cleaning marker) |

### Verification selection

The base of the phase is `ae696ad`. Every gate runs from the repository root.

| G | Obligation | Disposition | Command, and expected exit | Input boundary | Justification | Invalidation |
|---|---|---|---|---|---|---|
| G1 | O1 to O8, O12 to O18, O21; plan section 9 row 2 | run | `uv run --no-project --with pytest python -m pytest tests/test_disk_cleanup.py -q`, exits 0 | `skills/disk-cleanup/`, `tests/test_disk_cleanup.py`, `docs/*.html`, `handoff.py` as a helper | The direct tests | A change to those files |
| G2 | O23; row 2 | run | `uv run --no-project --with pytest python -m pytest tests/test_plugins.py tests/test_sync.py -q`, exits 0 | the build, `plugins/`, the examples | The plan's row; the skill and the build's descriptions change | A change to the build, an example or the sync |
| G3 | The impact closure of the build script and the index | run | `uv run --no-project --with pytest python -m pytest tests/test_release_plugins.py tests/test_own_index.py -q`, exits 0 | the build, `.devtools/components/` | Phase 1's G3 named five files; three of them read the examples, which this phase does not change | A change to an example |
| G4 | O22; row 2 | run | `python3 devtools/build_plugins.py --check`, exits 0 | `skills/`, `plugins/` | The plan's row | A change to a skill |
| G5 | O26; row 2 | run | `components_index.py --check --strict` and `components_index.py changed --base ae696ad --strict`, each exits 0 | `.devtools/components/` | The plan's row, and step 6 | A module changed |
| G6 | O20; row 2 | run | `python3 skills/commit-checks/scripts/check.py --range origin/main..HEAD`, exits 0, after the last commit | The branch's commits | The plan's row | A new commit |
| G7 | O25 | run, by the commit hook | `check.py --staged`, exits 0 at each commit | The staged tree | Installed in this clone | None |
| G8 | O9, O30; row 2 (by hand) | run, by hand, with the owner's approval of the group | The three commands of "By hand" | The owner's machine | The plan's row | A change to `disk_cleanup.py` after the run |
| G9 | O28 | run | `coders_tool.py check --base ae696ad`, exits 0, on the last commit | The commits since the base | Step 6 | A new commit |
| G10 | O21; row 2 (`-k capture`) | run | `uv run --no-project --with pytest python -m pytest tests/test_disk_cleanup.py -q -k capture`, exits 0 | `docs/cleanup.html`, the script | The plan's row | A change to the page or the report's lines |
| G11 | The capture on Linux (6.8: block sizes differ by file system) | run, before the push | `devtools/ci_local.sh`, exits 0 on its three jobs | All | The user's standing rule (run the local CI before a push), and the one place T82 meets ext4 before the close | A new commit |
| G12 | O19 | run | `review_tool.py brief ... --subject phase --base c2aa3cc`, then `run`, `sanitize`, `status` | The diff from `c2aa3cc` | Phase 1's record: the round reads phase 1's repairs with phase 2's diff | A change after the round |
| G13 | The whole suite and the `rules_check.py` example gates | cadence: milestone close | as `.devtools/project.md` gives them | All | `.devtools/project.md` | None |

## 9. Out of scope for this phase

- `pip3` and other names of a package tool (section 2: this machine has only `pip3`, so
  no pip row is found). A completeness item for the close sweep.
- A cache that an `.npmrc` file moved (P1-D6).
- Deleting branches, `git worktree prune`, `--force`, `brew cleanup`, `npm cache clean`.
- Linux places of the three agents (Q2), the personal skill (Q4).
- Any change to `scan`'s tiers or the report's fields. The split of `cache_rows` changes
  no output.
- A `--json` output for `remove`.
- The plan's section 7.

## 10. Size

Estimate: `disk_cleanup.py` about 330 more lines (6.1 to 6.6); `tests/test_disk_cleanup.py`
about 650 more; `SKILL.md` about the same length; `docs/cleanup.html` about 200 lines;
ten navigation lines; the pin sites about 10 lines. Phase 1 came in at 1.8 times its
estimate (its I8).

## 11. Approval instrument

Proposed: this prose, with the tests landing red first, as for phase 1. The phase has a
validation predicate (6.2's plan file) and an exit-code contract (0, 1, 2), for which
`review-convergence.md` makes a corpus first the default. The argument for prose is
phase 1's: the fixtures are machines (repositories with a remote, worktrees, a pipe, a
process table, a clock, a page), built by each test under `tmp_path`, so a corpus would
be the test file itself; section 8 narrates each case with its expected exit; and the
first commit of step 3 is the test file with every new case red. The other reading:
the owner reads that test file, about 650 lines, before any code.

Also for the owner: whether a review round runs over these bytes. Proposed: none; the
diff review (G12) reads the spec beside the code.

Ruled by the owner, 2026-12-04 (o): this prose, with the tests landing red first, and no
review round over the spec bytes.

## Implementation findings, recorded as they are found

Step 3, 2026-12-04, on `claude/disk-cleanup-phase-2`.

- **I1. T83's "one `aria-current` per page, on its own link" is not what the site does.**
  Measured while writing the red tests: `index.html` and `coders.html` mark no link, and
  `rules.html` marks `components.html` (rules sits under the component index). T83 now
  holds every page to the same links in the same order, at most one `aria-current` per
  page, and the new page's on its own link. The navigation's meaning is unchanged.
- **I2. T73 as written red had no `brew` or `npm` stub.** Its fixture stubbed `uv` and
  `pip` only, so the scan found no Homebrew row inside the fixture and the test failed
  looking it up, not on what `remove` does. The test now stubs `brew` to name the
  fixture's Homebrew cache. It also stubs `npm` to exit 1, as a guard only: the script
  never runs npm and finds its cache under the fixture home's `~/.npm`. What the test
  asserts about each of the four rows is unchanged.
- **I3. T80's row was `review`, not `safe`, because liveness was `unknown`.** The fixture
  `PATH` held only the stubs, so `lsof` was not found and the scan's rule (no worktree or
  scratch row is `safe` when liveness is unknown) held. The test links the host's `lsof`
  into the fixture's `bin`. The rule was right; the fixture was short.
- **I4. Names and shapes the design left open, fixed while implementing.**
  - `render_removal` takes `taken_at`, the plan's scan time, so its header names the scan
    it removes from.
  - `run_tool(machine, argv, seconds)` returns the exit (None when stopped), output,
    errors and whether the time limit stopped it; the scan's `ask` is now a call to it.
  - `shown_path(path, home)` was factored out of `render` and is shared with
    `render_removal`.
  - `cache_rows` was split into `package_row` and `build_row`, so `judge_again` rebuilds
    one cache row with the scan's own producers. Behaviour-preserving: the 12 cache tests
    of phase 1 exited 0 before and after.
  - The remove side's helpers: `plan_error`, `scan_row_shape`, `read_plan`, `unique`,
    `place_repos`, `lists_checkout`, `judge_scratch`, `judge_again`, `differences`,
    `open_failure`, `clear_folder`, `unlink_member`, `how`, `act`, `remove_rows`,
    `main_remove`.
  - T82's free-space stub counts only the named rows that are gone, so the capture's
    "after" is the before plus what was really removed, not what was named.

Step 4, 2026-12-04, after review round `phase-2-r1` (12 findings, `notes/reviews/phase-2-r1/FINDINGS.md`).

- **I5. What the round's repairs changed in the approved design and cases.**
  - 6.3 is strengthened, not changed: `remove` now takes nothing from the plan but the kind,
    the path and, for a worktree whose folder is gone, the repository. What runs comes
    from the fresh row (F1), a history row and a gathered scratch row are rebuilt by the
    scan's own code, and a named id must be the id the scan's key gives the row's path
    (F2). A plan edited by hand is refused before any look, with "the plan gives this id
    to a row the scan did not give it to".
  - T74 edits a scratch row's path in the plan. The id check now refuses that row before
    the folder check that T74 was written for. T74 gives the edited row the id its new
    path would get, so the folder check still refuses it with the approved reason. The
    expected answers are unchanged.
  - Three blocked reasons are new in the scan: a walk stopped by the file limit (F5), an
    ignored folder of a worktree that holds a git repository (F6), and git failing to
    answer for a worktree (F7). Build output leaves out a path whose walk did not reach
    the end (F5). No approved case expected otherwise.
  - `docs/cleanup.html`: the dry run and the removal each name one group (F11), and T82
    and T83 read the page with an HTML parser and the command with `shlex` (F12).
  - A history row with no session older than the cut is refused ("nothing in it to
    remove"), and a removal line gives the size the removal reaches (F10).
