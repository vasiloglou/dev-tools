# Phase 1 spec: the scan, and a skill that reports

## 1. Status

Owner-decided (2026-12-04) (o). To "Do you approve the phase 1 spec as proposed: P1-D1
to P1-D6 as written, prose as what you approve, and no review round over the spec?" the
owner answered "approved". That rules P1-D1 to P1-D6 as proposed, this prose as the
approval instrument (section 11), and no review round over the spec bytes; it is the
go-ahead for step 3. Earlier wording: "Awaiting owner review (`process-phase` step 2),
2026-12-04 ... No implementation file is written before that ruling." The plan gate
was ruled by the owner on 2026-12-04 (`001-plan.md`). Written
2026-12-04 with `start-milestone`, repaired the same day after plan review rounds 1 and
2, and completed by `process-phase` steps 0 and 1 the same day at `2832b2e` (h).

## 2. Provenance

- Derives from `notes/disk-cleanup-plan.md` as repaired on 2026-12-04: section 0 (S0.1
  to S0.8), section 2 (the commands and the four tier tables), section 4 (phase 1, P1.1
  to P1.9), section 5, section 9 and D3 to D14.
- **Review round 1 (r1)**, `notes/reviews/plan-r1`, read this spec at SHA-256
  `0d1ccb4d0a241534b511c71c9eef21ef38423099b59496d97fc88d82a9d6bd84`. The current bytes
  are not that artifact: every one of its 13 findings touched this spec, and each
  repair is marked `(r1 Fn)` at its site. **The repaired bytes carry no review
  opinion.**
- **Review round 2 (r2)**, `notes/reviews/plan-r2`, read this spec at SHA-256
  `a152928c668578d4...` (the full digest is in that round's `brief.json`). It returned
  15 findings; 14 are repaired here, marked `(r2 Fn)`, and one is answered in the
  plan's D6. **These bytes are again unreviewed**, and no third round is run: more than
  half of round 2's findings attacked text round 1's repairs had written (the plan's
  status line has the count), so the next instrument is the code and its tests.
- **The harvest and the implementability sweep (h)**, by `process-phase` on 2026-12-04
  at `2832b2e` (the plan-gate record's commit, with `main` merged; the merge changed no
  file). They added O18 to O23, the observation of `lsof` in 6.2, W9's rule for an
  ignored folder that holds a nested worktree, `measure`'s `skip`, T12's second scan,
  T56 and T57, the measured pin sites of 6.9 and 6.10, the risk coverage and the
  verification selection of section 8, and the argument of section 11. These additions
  carry no review opinion.
- No prior phase record exists. The plan-gate record `001-plan.md` carries Q1 to Q4;
  this phase owns Q1 (O15).
- The component searches were run on 2026-12-04 at `13c91ff` with the built
  `components_index.py search --record`; their receipts are named in section 6.
- Tags: `(o)` an owner ruling, `(r1 Fn)` and `(r2 Fn)` a repair after finding n of
  that round, `(h)` an addition at `process-phase`'s harvest and implementability
  sweep.

## 3. Obligations (the step 0 harvest)

| # | Obligation | Source | Discharged in this spec |
|---|---|---|---|
| O1 | Every row of the worktree table gets its tier; the main checkout is no row | Plan P1.1, section 2 | 6.4; tests T1 to T11, T56, T57 (h) |
| O2 | Every row of the scratch table; small entries are one row with members | Plan P1.2 | 6.5; T12 to T20, T57 (h) |
| O3 | A history row per agent and place counts sessions and older sessions, and nothing else | Plan P1.3, D10 | 6.6; T21 to T24 |
| O4 | Cache rows X1 to X3, with stub tools | Plan P1.4, D11 | 6.7; T25 to T29, T46, T50, T53, T54 |
| O5 | The real liveness probe sees a process; with no probe, or an incomplete one, nothing that needs it is `safe` | Plan P1.5, S0.4 | 6.2; T30 to T32, T47, T48 |
| O6 | The scan changes nothing and reads only the machine it was given | Plan P1.6, C1, C3, S0.1, S0.7 | 6.1, 6.8; T33, T34, T42, T52 |
| O17 | A git checkout is never unlinked as scratch or as part of a cache | Plan section 2 (scratch row S6, X1), K12 | 6.5, 6.7; T28, T51 |
| O7 | `--json` holds the rows the report prints; ids are unique; a row lists the identity of each path it would remove | Plan P1.7, S0.6 | 6.8; T35, T36, T43, T49, T55 |
| O8 | A settings file with an unknown key or a wrong type exits 2 | Plan P1.8 | 6.1; T37, T38 |
| O9 | Both plugins and both examples deliver the skill; it meets the skill rules | Plan P1.9, C5 | 6.9; T40, T41 |
| O10 | The hand-off script's kinds are used by running it, as a hint only | Plan D8, section 3 | 6.3; T9, T10, T28, T29, T45 |
| O11 | The lists of what ships name the skill | Plan section 5 | 6.10 |
| O12 | The component entry, and the index current | Plan C4; `.devtools/project.md`, "Gates" | 6.11 |
| O13 | The recorded searches and the reuse decision are staged with the new module | `.devtools/project.md` (`require_search`) | 6, the reuse table; 6.11 |
| O14 | By hand: the real scan on the owner's machine, its totals and time in the record | Plan section 9 | Section 8, "By hand" |
| O15 | Whether Claude Code removes old sessions itself (Q1) is read from its documentation | Plan Q1 | 6.6; recorded under "Implementation findings" |
| O16 | An action reaches what its row shows and no more | Plan S0.2, K12 | 6.4 (W1), 6.7, 6.8 (`action`); T2, T25, T36 |
| O18 | The commit checks over the branch: `check.py --range origin/main..HEAD` exits 0 | Plan section 9 | Section 8, "Verification selection", G6 (h) |
| O19 | The skill's description says what it covers, so an agent can tell it from a personal skill of the same name | Plan K9, Q4 | 6.9 (h) |
| O20 | The phase 1 text says plainly what it does not do yet | Plan K10 | 6.9; P1-D3 (h) |
| O21 | Each pin site of the plan's section 5 table, with its count measured at the harvest | Plan section 5 | 6.9, 6.10 (h) |
| O22 | Each risk K1 to K14 named, with its control or the phase that owns it | Plan section 6 | Section 8, "Risk coverage" (h) |
| O23 | A commit that changes a counted file names its coder | `.devtools/coders_tool.settings.json`; `process-phase` step 6 | Section 8, "Verification selection", G9 (h) |

## 4. The standing rules, bound to this phase

| Rule | Bound here |
|---|---|
| S0.1 The scan changes nothing | `scan` starts only the commands of the table in 6.1, each with the observation that it writes nothing. T33 compares the fixture's files, each repository's refs and each index's modification time before and after; T50 runs each real package tool that is present against an empty home (r1 F4) |
| S0.2 Removed by the owning tool, and no more than the row shows | Phase 1 removes nothing. Each row's `action` (6.8) names what phase 2 will do and reaches only the row's path or its members: `git worktree remove <path>` for W1 and W10, never `prune`; no `brew cleanup` (r1 F3, F8). T2, T25 and T36 check the action of each kind |
| S0.3 Judged again when acted on | No row is acted on in phase 1. Each row records what phase 2 compares: `facts`, `blocked`, and `members` with the device, file number, size and newest modification time of each path (6.8) (r1 F9) |
| S0.4 Unknown is never `safe` | The liveness probe without an answer or with an unreadable process (T31, T32, T48), `measure` cut short for a scratch entry (T16) and for a cache (T25), a git command that fails (T8) |
| S0.5 A name never decides a tier in a shared folder | `AGENT_PLACES` (6.1) is the one table of places. In the temp folder `scratch_rows` reads no entry's name except to find a table row's folder; T19 gives two entries that differ only in name the same tier. Session names are matched only inside an agent's own folder, by the table's patterns |
| S0.6 Rows before lines | `scan` returns the report; `render` prints it; T35 checks rows, T36 lines, T43 that one scan's two outputs agree |
| S0.7 A test brings its own machine | Every test builds a `Machine` under `tmp_path` (the fixture `machine`). T42 poisons the real home and temp lookups and scans a machine elsewhere. T34 and T41 run the command with its working directory, `HOME`, `TMPDIR` and `PATH` in the fixture. T30, T47 and T50 are the three tests that touch the real machine, and each says what it reads (section 8) (r1 F11) |
| S0.8 One file on the standard library | Imports: `argparse`, `dataclasses`, `errno`, `fnmatch`, `hashlib`, `json`, `os`, `shutil`, `stat`, `subprocess`, `sys`, `time`, `uuid`, `pathlib`. No other |
| A script change comes with a test | `disk_cleanup.py` is new; `tests/test_disk_cleanup.py` (section 8) |
| The plugins are rebuilt, and released under a new version | A skill is added. `release_plugins.py status` first; `build_plugins.py` when the tree's version is unreleased, else `bump`. Gate: `build_plugins.py --check` exits 0 |
| A wording change says what prompted it | The skill text is new. Each rule in it states a row of the plan's tier tables or a lesson in the plan's harvest table, and the record lists which |
| Shared skills stay general | The skill names no path of the owner's machine, no project and no host. The places of the three agents are in the script's table, each marked where it was observed |
| Both agents read the same file | The skill names `.claude/skills/disk-cleanup/scripts/disk_cleanup.py`; `build_plugins.py` gains `disk-cleanup` in the rewrite to `${CLAUDE_PLUGIN_ROOT}`; `agents/openai.yaml` for Codex. T40 reads the built text of both plugins |
| Captures on the site are real output | Not applicable: phase 1 adds no capture. The lists it edits hold no command output |
| The page that describes it is updated too | `README.md`, `docs/contribute.html`, `docs/adopt.html` (6.10) |

## 5. Goal

`python3 skills/disk-cleanup/scripts/disk_cleanup.py scan --json FILE`, run against a
fixture machine, exits 0, writes a version 1 report whose rows give each fixture
worktree, scratch entry, history place and cache the tier of the plan's tables, and
leaves the fixture unchanged. With a settings file it cannot use it exits 2. The gate
commands of the plan's section 9 for phase 1 exit 0.

## 6. Design

**Reuse table.**

| Capability | Searches run | Found | Decision |
|---|---|---|---|
| The kind of each file git ignores | `files git ignores by kind rebuild` (receipt `82fd215b7022445cbc1b8b4bced43aab`) | `handoff.notes`: `ignored_inventory`, printed by `handoff.py ignored --all --json` | **reuse**, by running the script (6.3), as a hint for the owner and as the list X3 reads. It answers "should a hand-off copy this" by name, so it never makes a row `safe` (r1 F1) |
| Reading a script's settings file | `settings file beside the script` (`50f89137d1674d9bab8e7bd4344f6c27`) | `load_settings`, `settings_error`, `plugin_root`, `checkout_root` in `handoff.py`, `review_tool.py` and `components_index.py`: each standalone script has its own copy | **adapt**: the same four functions, copied as the other scripts copy them. A synced script arrives alone and can import nothing |
| Listing a repository's worktrees and their state | `git worktree list` (`e6e29cbab12b4f53bc4b31e1be3204aa`); `git grep worktree -- skills devtools` | `handoff.py` names `.claude/worktrees/` only to skip it; `coder_pool.local_config_path` finds the main checkout of one worktree | **new**: nothing lists worktrees |
| Which folders running processes sit in | `process working directory live session` (`77b08bd901114acc889d28bce36df59f`); `git grep -e lsof -e /proc/` | Only `checkout_root`, which reads the script's own working directory | **new** |
| The size and age of a folder | `folder size bytes on disk` (`75ca2c73a1c84885bc89acbb9461efcf`) | `handoff._size`: private, sums apparent sizes for a copy and sets key files aside | **new**: a cleanup needs the blocks a removal frees, hard links counted once, sockets and pipes noticed, and a cap. `_size` gives none of the four |
| Removing a folder, with a dry run | `remove delete folder dry run` (`25dfc5761d064283a54b3ff199e06222`) | `sync.py` deletes its own managed files by receipt; `handoff.py carry` is a dry run until `--yes` | Phase 2. Nothing is removed in phase 1 |

### 6.1 `skills/disk-cleanup/scripts/disk_cleanup.py` (about 560 lines)

```python
REPORT_VERSION = 1
TIERS = ("safe", "review", "keep")
KINDS = ("worktree", "scratch", "history", "cache")
MAX_FILES = 2_000_000          # one walk stops here; the row is then review
ID_DIGITS = 12

DEFAULT_SETTINGS = {
    "repo_dirs": [],            # folders whose direct children are repositories to scan
    "scratch_dirs": [],         # more folders whose direct children are scratch entries
    "min_age_days": 7,
    "history_age_days": 30,
    "min_mb": 1,
}

@dataclass(frozen=True)
class Machine:
    home: Path                  # the user's home folder
    temp: Path                  # the shared temp folder, resolved
    uid: int
    now: float                  # seconds since the epoch
    cwds: "frozenset[str] | None"   # working directories of running processes; None: unknown
    liveness: str               # "lsof", "proc" or "unknown"; "unknown" exactly when cwds is None (r1 F6)
    path: str                   # the PATH git, lsof and package tools are found on
    env: "dict[str, str]"       # the environment package tools are asked in
    here: Path                  # the working directory of the script
    free_bytes: int             # of the volume that holds the home folder (r2 F15)
    total_bytes: int

def real_machine() -> Machine
def load_settings(path=SETTINGS_FILE) -> dict
def scan(machine: Machine, settings: dict, *, kinds=KINDS, repos=()) -> dict
def render(report: dict) -> "list[str]"
def main(argv=None) -> int
```

- `real_machine`: `Path.home()`, `Path("/tmp").resolve()`, `os.getuid()`, `time.time()`,
  `live_cwds(...)`, `os.environ`, `Path.cwd()`, `shutil.disk_usage` of the home. It is
  the only function that reads the real home, temp folder, user id, clock, environment
  or free space; `scan` and everything under it take them from the `Machine` (S0.7).
- **A folder is read only through real folders** (r2 F10). A place of `AGENT_PLACES`, a
  `scratch_dirs` or `repo_dirs` folder is scanned only when it is a folder, not a link,
  and its resolved path is itself (the home and the temp folder are resolved once, in
  the `Machine`). Below it the scan never goes through a link: a linked project folder
  under a history place gives no session. Phase 2 has to keep the same containment
  between its last look and the unlink (plan P2.5).
- Settings: `disk_cleanup.settings.json` beside the script, or
  `<checkout>/.devtools/disk_cleanup.settings.json` when the script is in a plugin. An
  unknown key, a value of another type than its default, or text that is not a JSON
  object: a message on standard error and exit 2.
- **The commands `scan` starts** (S0.1). Every git command goes through one function
  that puts `--no-optional-locks -c core.fsmonitor=false` first (r1 F4): the first keeps
  git from refreshing the index, the second from starting its file-system monitor where
  a repository turned it on (r2 F7). The table writes "git" for that.

  | Command | Seen to write nothing |
  |---|---|
  | `git --no-optional-locks worktree list --porcelain -z` | A listing |
  | `git --no-optional-locks status --porcelain=v1 -z --untracked-files=normal --ignored` | Observed 2026-12-04: with `--no-optional-locks` a stale index kept its modification time; without it the index was rewritten |
  | `git --no-optional-locks rev-list --count ...`, `rev-parse ...`, `remote`, `ls-files -v`, `reflog show --format=%H ...` | Listings |
  | `lsof -a -d cwd -Fn` | Reads the process table |
  | `handoff.py ignored --all --json --repo <checkout>` | The script states "Nothing is committed, pushed or deleted"; `ignored` writes no file |
  | `uv cache dir`, `brew --cache` | Observed 2026-12-04 with an empty home: a path printed, nothing created |
  | `pip cache dir` | Not observed (`pip` is not on the plan's machine). T50 decides: if it creates anything, pip's folder is found as npm's is. A package tool the user configured to log (`PIP_LOG`, say) writes its log when asked: a stated boundary, in the skill's text (r2 F7) |

  Not started: plain `git status` (rewrote an index), `git worktree prune`, `git fetch`,
  `npm` in any form (`npm config get cache` wrote a log file, and created its folder
  even with logging off), any cleaning command.

- **`AGENT_PLACES`**, the one table of where agents keep things (S0.5). `~` is
  `machine.home`, `<temp>` is `machine.temp`, `<uid>` is `machine.uid`, `<repo>` is each
  scanned repository's main checkout.

  | agent | what | where | a session is | seen |
  |---|---|---|---|---|
  | `claude` | `scratch` | `<temp>/claude-<uid>` | | macOS, 2026-12-04 |
  | `claude` | `worktrees` | `<repo>/.claude/worktrees` | | macOS, 2026-12-04 |
  | `codex` | `worktrees` | `~/.codex/worktrees` | | macOS, 2026-12-04 |
  | `claude` | `history` | `~/.claude/projects` | `*/<uuid>.jsonl`, with the folder `<uuid>` beside it when there is one | macOS, 2026-12-04: 2,352 such files, 249 such folders; `memory/` and other `.json` files beside them |
  | `codex` | `history` | `~/.codex/sessions` | `*/*/*/rollout-*.jsonl`, `*/*/*/rollout-*.jsonl.zst` | macOS, 2026-12-04: every file at that depth has one of the two forms |
  | `codex` | `history` | `~/.codex/archived_sessions` | `rollout-*.jsonl`, `rollout-*.jsonl.zst` | macOS, 2026-12-04 |
  | `gemini` | `history` | `~/.gemini/tmp` | `*/chats/session-*.json`, `*/chats/session-*.jsonl` | macOS, 2026-12-04: 508 such files, and 8 folders beside them that are not counted |

  A session is a regular file (`lstat`, `S_ISREG`) at exactly that depth whose name
  matches; `<uuid>` is a name `uuid.UUID` reads. A folder, a link or a file of another
  name at that depth is not a session (r1 F7). A place that does not exist gives no row
  and no error. Linux is in no row's `seen` column (plan Q2).

### 6.2 Liveness

```python
def live_cwds(*, uid: int, path: str, proc: Path = Path("/proc")) -> "tuple[frozenset[str] | None, str]"
def is_live(path: Path, cwds: "frozenset[str]") -> bool
```

- `live_cwds` returns the working directories and where they came from.
  - Where `shutil.which("lsof", path=path)` finds it: the `n` fields of `lsof -a -d cwd
    -Fn`, read as `lsof`'s field output (one field per line, the first character its
    letter); source `"lsof"`. An exit other than 0, or no `n` field at all: `(None,
    "unknown")`.
  - Else, where `proc` is a folder: for each entry whose name is all digits and whose
    owner (`lstat`) is `uid`, `os.readlink` of its `cwd`. A process that is gone
    (`FileNotFoundError`, `ProcessLookupError`) is skipped. Any other error for one of
    the user's own processes makes the answer `(None, "unknown")`: a set with a hole
    in it is not a set of the live folders (r1 F6). Source `"proc"`.
  - Else `(None, "unknown")`.
  - A process of another user is read by neither source: the plan's boundary K4. An
    `lsof` that exits 0 is taken whole; it does not say which of the user's processes
    it could not read, so that case cannot be told apart and is part of the same
    boundary (r2 F8).
- `is_live`: some working directory is the resolved path or under it. Compared as path
  parts, so `/tmp/ab` is not under `/tmp/a`.
- `machine.here` counts as a working directory even when `cwds` is `None`: the script
  itself is running there.
- Observed 2026-12-04 on the plan's machine (h): `lsof -a -d cwd -Fn`, run as the user,
  exited 0 and gave a working directory for each of the user's 560 processes, one of
  them a process started in a scratch folder for the check; other users' processes were
  not listed. T30 keeps this true where the tests run.

### 6.3 The kinds of ignored files, from `handoff.py`

```python
def ignored_kinds(checkout: Path, machine: Machine) -> "dict[str, str] | None"
```

Runs `<python> <skills>/dev-handoff/scripts/handoff.py ignored --all --json --repo
<checkout>` with the working directory at the checkout, where `<skills>` is the folder
that holds this skill (`SCRIPT.parents[2]`), which is the layout of a synced project
and of both plugins (round 1 found the helper there in both built plugins and both
examples). Returns each path's kind, or `None` when the script is not there, exits
other than 0, or prints what is not a JSON list of objects with a string `path` and
`kind`.

What a kind is used for, and not (r1 F1):

- **A hint.** W9 shows it beside each ignored path. It never changes a tier.
- **The list X3 reads**: the paths of kind `rebuild`.
- **Never evidence that a path can be rebuilt.** Observed: `.claude/worktrees/` and
  `build/only-copy.txt` are both `rebuild`.

The ignored paths themselves come from git (6.4), not from the helper, so W9 does not
depend on it.

### 6.4 Worktrees

```python
def repositories(machine, settings, extra=()) -> "list[Path]"     # main checkouts, each once
def worktree_rows(machine, settings, repos) -> "list[dict]"
def registered(repos) -> "frozenset[Path]"                        # every worktree path git lists, main checkouts included
```

- `repositories`: the main checkout of the repository that holds `machine.here` (none
  when it is in no repository); of each checkout found one or two levels under a
  `worktrees` place of `AGENT_PLACES`; and of each direct child of a folder in `extra`
  or `repo_dirs` that is a repository. The main checkout is asked of git: the first
  entry of `git worktree list --porcelain -z`. A folder git does not answer for is
  skipped. A folder directly under a `worktrees` place that holds no checkout is a
  scratch entry (6.5).
- Each linked worktree is read from `git worktree list --porcelain -z` (the `worktree`,
  `HEAD`, `branch`, `detached`, `locked` and `prunable` fields). `status` below is one
  run of the status command of 6.1 in the worktree, read as porcelain v1 with `-z`:
  two status letters, a space, a path, and for a rename or a copy one more field. The
  first matching row of the plan's table gives the tier:

  | # | Test | Command or probe |
  |---|---|---|
  | W1 | `prunable` is present | the listing. Tier `review`; `action.argv` is `git -C <main> worktree remove <path>` (r1 F3) |
  | W2 | `is_live`, or the worktree holds `machine.here` | 6.2 |
  | W3 | `locked` is present | the listing |
  | W4 | `machine.cwds is None` | 6.2 |
  | W5 | modified or untracked files, or files git was told not to check | `status` has an entry that is not `!!`. `--untracked-files=normal` on the command line overrides a `status.showUntrackedFiles=no` setting (r1 F5). Or `git ls-files -v` tags a file with a lower-case letter or `S` (assume-unchanged, skip-worktree): `status` says nothing of an edit to such a file, and `git worktree remove` removed one unasked (observed 2026-12-04) (r2 F5) |
  | W6 | commits no ref reaches, at `HEAD` or in the worktree's own `HEAD` reflog | The count of commits reachable from `HEAD` and from each commit `git reflog show --format=%H HEAD` lists, `--not --branches --tags --remotes`, is above 0. The reflog goes with the worktree, and a commit left behind by a reset is reachable from nothing else (observed 2026-12-04: `HEAD` alone counted 0, the reflog 1) (r2 F6) |
  | W7 | commits no remote-tracking ref holds, or no remote | `git rev-list --count <HEAD> --not --remotes` is above 0, or `git remote` prints nothing |
  | W8 | recent git activity | the newest modification time of the worktree's own `HEAD`, `index` and `logs/HEAD` under `git rev-parse --git-dir` is within `min_age_days`. The scan's own commands do not touch them (6.1) |
  | W9 | any ignored file | `status` has a `!!` entry that is not another registered worktree and does not hold one. "Another" is any registered path but the worktree being read: its own ignored files all count (r2 F1). An entry that holds another registered worktree still counts when anything under it lies outside every registered worktree: git prints an ignored folder as one entry, and a nested worktree must not hide a file beside it. Its size is measured with the nested worktrees skipped (h) |
  | W10 | otherwise | Tier `safe`; `action.argv` is `git -C <main> worktree remove <path>` |

- **`blocked`** (r1 F9). For every worktree whose folder exists, W5 and W6 are tested
  whatever row gave the tier. Each that holds is a string in the row's `blocked` list
  (`"modified or untracked files"`, `"files git was told not to check"`, `"commits no
  ref reaches"`). Phase 2 refuses a row whose `blocked` is not empty, whatever is
  passed.
- **W1's registration** (r2 F6). The folder is gone, and what git keeps for it is still
  there: its `HEAD`, its reflog and its index. W6's test is put to the registration's
  `HEAD` and reflog, read through git from the main checkout. If either cannot be read,
  `blocked` holds `"its registration could not be read"` (S0.4). The row's evidence
  says that removal discards the registration's index, which the scan cannot inspect
  without the folder.
  - Observed 2026-12-04 with git 2.53 (h): from the main checkout,
    `worktrees/<name>/HEAD` names the registration's `HEAD` for `rev-parse`, `rev-list`
    and `reflog show` after the folder is gone. A detached worktree's two commits, lost
    to a reset, counted 2. `<name>` is the folder under the common git folder's
    `worktrees/` whose `gitdir` file names the worktree's path; it is not always the
    path's last part.
- A git command that fails for a worktree that exists makes its row `review`, with the
  failure as evidence (S0.4).
- Evidence lines are built from the facts, one per test that was run: `"clean"`,
  `"3 commits on no remote-tracking ref"`, `"every commit is on a remote-tracking ref,
  as of the last fetch"` (never "is on a remote": the scan does not fetch) (r1 F5),
  `"last git activity 12 days ago"`, `"ignored: .venv/ 310 MB (rebuild), out/ 2 MB
  (carry)"`.
- `facts` holds `repository`, `head`, `branch`, `device`, `inode`, `newest`, and
  `ignored`, the list of the ignored paths, each with its size and its `digest` from
  `measure` (r1 F9, r2 F9).

### 6.5 Scratch

```python
def measure(path: Path, *, max_files=MAX_FILES, skip: "frozenset[Path]" = frozenset()) -> dict
    # {"bytes": int, "files": int, "newest": float, "special": bool, "partial": bool,
    #  "repository": bool, "digest": str}
def scratch_rows(machine, settings, taken: "frozenset[Path]") -> "list[dict]"
```

- `measure` walks with `os.scandir` and `lstat`, follows no link, opens no file, counts
  a file with several hard links once (by device and file number), and adds `st_blocks
  * 512`. `special` is true when it met a socket or a pipe. After `max_files` files it
  stops and sets `partial`; a folder it may not read sets `partial` too (r2 F12). A
  file that vanishes during the walk is skipped. `repository` is true when the path, or
  anything under it, has an entry named `.git` (r2 F2). `digest` is the SHA-256 over
  every entry walked, in sorted order: its path below the root, its kind, file number,
  size and modification time. Replacing any file under the path changes it (r2 F9). A
  folder in `skip` is not walked (W9) (h).
- Entries: the direct children of `machine.temp`; of each `scratch` place of
  `AGENT_PLACES` (the place itself is then not an entry); of each folder in
  `scratch_dirs`; and the folders under a `worktrees` place that hold no checkout.
  `taken` is `registered(repos)`: a folder that is a registered worktree is not a
  scratch entry, since it has its worktree row (r1 F1). One that holds a worktree or
  any other repository is an entry, under S6 (r2 F2).
- Tiers by the plan's table: S1 by `lstat` (`S_ISLNK`, `S_ISSOCK`, `S_ISFIFO`,
  `S_ISCHR`, `S_ISBLK`, or `st_uid != machine.uid`); S2 `is_live`; S3 `special`; S4
  `cwds is None`; S5 `partial`; S6 `repository`; S7 `now - newest < min_age_days *
  86400`; S8 when the entry's folder is a `scratch` place of `AGENT_PLACES`; S9
  otherwise, tier `review` with the evidence `"old and unused; nothing shows it can be
  thrown away"` (r1 F2).
- S6 (r2 F2): an entry that is or holds a git repository is `review`, never `safe`,
  wherever it is. When the entry itself is a checkout (`.git` is directly in it), its
  `blocked` holds `"a git checkout: remove it with git"`: it may be a worktree of a
  repository the scan did not find, and unlinking it would skip git's refusals.
- Entries whose size is under `min_mb` are gathered: one row per folder scanned and
  tier, whose `members` are those entries.
- Every scratch row has `members`: one object per entry, `{"path", "device", "inode",
  "bytes", "files", "newest", "digest"}`. A row for one entry has one member, itself
  (r1 F9, r2 F9).

### 6.6 History

```python
def sessions(place: dict, machine: Machine) -> "list[dict]"       # each session of one history place
def history_rows(machine, settings) -> "list[dict]"
```

One row per `history` place that exists, tier `review`. Its facts: `sessions`,
`bytes`, `older_sessions`, `older_bytes`, `cut_days`. A session's age is its newest
modification time, over the file and, for Claude Code, the folder beside it. The row's
`members` are the older sessions, each `{"path", "device", "inode", "bytes",
"newest"}`, with `"beside"` (the folder's path, device, file number and `digest`) where
there is one (r1 F9, r2 F9). Paths in the place that are not sessions (6.1) are not counted and are in
no member (r1 F7). Q1 is settled during implementation by reading Claude Code's
documentation: if it names a setting that removes old sessions, the `claude` row's
evidence names the setting, and the finding is recorded.

### 6.7 Caches

```python
PACKAGE_TOOLS = (
    # tool, how its cache folder is found, the part under it, how phase 2 removes it
    ("uv",   ("ask", ("uv", "cache", "dir")),      "",         ("tool", ("uv", "cache", "clean"))),
    ("pip",  ("ask", ("pip", "cache", "dir")),     "",         ("tool", ("pip", "cache", "purge"))),
    ("npm",  ("place", "npm_config_cache", ".npm"), "_cacache", ("unlink",)),
    ("brew", ("ask", ("brew", "--cache")),         "",         ("unlink",)),
)
def cache_rows(machine, settings, checkouts, taken, *, ask_seconds=30) -> "list[dict]"
```

- X1: for each tool that `shutil.which(tool, path=machine.path)` finds, the folder is
  found one of two ways. `ask`: run the command in `machine.env` with a time limit; the
  folder it prints. `place`: the value of the named variable in `machine.env`, else the
  named folder under `machine.home`; no command is run (r1 F4, P1-D6). The folder (with
  the part under it) that exists is a row, measured with `measure`. Its tier, first
  match: `keep` when a process sits in it; `review` when liveness is unknown, when the
  walk was cut short, or when it holds a git repository; else `safe` (S0.4) (r1 F8, r2
  F2, F4). `facts` holds its `device` and `inode`.
- The row's action is what removes the folder the row shows and nothing else (r1 F8):
  `("tool", argv)` gives `action.by` the tool's name and `action.argv`; `("unlink",)`
  gives `action.by` `"unlink"` and one member, the folder. Homebrew is `unlink`:
  `brew cleanup` "remove[s] old versions of installed formulae" (its own help, observed
  2026-12-04), which no cache row shows (P1-D5). npm is `unlink` too: `npm cache clean`
  cleans the cache npm is configured for, which an `.npmrc` file can make another
  folder than the one the row shows (r2 F3, P1-D6).
- X2: the tool is absent, its command fails or outlives the limit, or the folder does
  not exist: no row.
- X3: for each scanned checkout (main checkouts and worktrees that exist), the paths
  `ignored_kinds` calls `rebuild`, each measured, minus `.git` and minus any path that
  is another registered worktree or holds one, by W9's rule (r1 F1, r2 F1). One row per checkout with `members`,
  tier `keep` when the checkout is live, else `review`. No such path, or
  `ignored_kinds` is `None`: no row.
- The cleaning commands of uv and pip are the personal skill's, an inherited claim;
  phase 1 prints them and runs none. Phase 2's spec shows what each removes.

### 6.8 The report

`scan` returns, and `--json FILE` writes:

```json
{
  "version": 1,
  "taken_at": "2026-12-04T21:30:00+00:00",
  "volume": {"path": "/home/u", "free_bytes": 0, "total_bytes": 0},
  "liveness": "lsof",
  "settings": {"min_age_days": 7, "history_age_days": 30, "min_mb": 1},
  "rows": [
    {
      "id": "worktree-3f2a9c1e04b7",
      "kind": "worktree",
      "tier": "safe",
      "agent": "claude",
      "path": "/home/u/repo/.claude/worktrees/x",
      "bytes": 1048576,
      "evidence": ["clean", "every commit is on a remote-tracking ref, as of the last fetch",
                   "last git activity 12 days ago", "no ignored file"],
      "blocked": [],
      "facts": {"repository": "/home/u/repo", "head": "<sha>", "branch": "refs/heads/x",
                "device": 1, "inode": 2, "newest": 1764800000.0, "ignored": []},
      "action": {"by": "git", "argv": ["git", "-C", "/home/u/repo", "worktree", "remove", "/home/u/repo/.claude/worktrees/x"]}
    },
    {
      "id": "scratch-9b1d55c2a870",
      "kind": "scratch",
      "tier": "review",
      "agent": "",
      "path": "/tmp",
      "bytes": 40960,
      "evidence": ["12 entries under 1 MB", "old and unused; nothing shows it can be thrown away"],
      "blocked": [],
      "facts": {},
      "members": [{"path": "/tmp/a", "device": 1, "inode": 7, "bytes": 4096, "files": 1,
                   "newest": 1764000000.0, "digest": "<sha256>"}],
      "action": {"by": "unlink"}
    }
  ]
}
```

- `id`: the kind, a hyphen, and the first `ID_DIGITS` hex digits of the SHA-256 of the
  row's key: the path's bytes (`os.fsencode`) with the machine's home written `~` and
  its temp folder `<temp>`, and for a gathered row the folder and the tier. Two
  machines of the same shape under different roots give the same ids (r2 F15). `row_ids(rows, digits=ID_DIGITS)` assigns them, and while two rows of the
  report would share an id it takes four more digits for both. A report never holds one
  id twice (r1 F10; reproduced: `/tmp/run-3792` and `/tmp/run-68287` share their first
  eight digits).
- `liveness`: `machine.liveness`.
- `agent`: from the `AGENT_PLACES` row the path lies under, else `""`.
- `action.by`: `"git"` (worktree rows), a tool's name (uv and pip rows), or `"unlink"`
  (scratch, history, X3, npm and Homebrew rows). `argv` is present for
  `git` and tool rows; an `unlink` row has `members`, and phase 2 unlinks those and
  nothing else.
- `blocked`: present on every row; empty except as 6.4 says.
- `volume`: `machine.home`, `machine.free_bytes`, `machine.total_bytes` (r2 F15).
- Rows are ordered by tier (`safe`, `review`, `keep`), then size, largest first.
- `render` prints the free space and the liveness source, then per tier a heading with
  the tier's total and a table of id, size, kind, path, evidence: one line per row, so
  the printed table and `rows` have the same count. A row with members prints how many.
  Paths under the home folder print with `~`. A path is printed as one line: a control
  character in it is written escaped.
- `scan` exits 0. `--kinds` naming a kind not in `KINDS`, a `--repos` folder that does
  not exist, or a `--json` file that cannot be written: exit 2.

### 6.9 Delivery

- `skills/disk-cleanup/SKILL.md` (about 110 lines): front matter (`name: disk-cleanup`,
  a description that says what it covers and when to use it), then: scan; read the
  rows; show the owner one table per tier; ask per group; what removal does for each
  kind; what the skill does not remove yet (P1-D3).
  - The description names what it covers, on any machine: what coding agents leave
    (worktrees, scratch folders, session history, package caches and build output). An
    agent that also has a personal skill of the same name can tell the two apart by it
    (O19, K9, Q4) (h).
  - The text says, before the first command, that the script removes nothing yet, and
    states the boundaries of plan K4 and K14 (O20, K10) (h).
- `skills/disk-cleanup/agents/openai.yaml`: `display_name`, `short_description`,
  `default_prompt: "Use $disk-cleanup to see what can be removed from this disk."`.
- `devtools/build_plugins.py`: `"disk-cleanup": "skills/disk-cleanup"` in both entries
  of `PLUGINS`; `disk-cleanup` in the alternation of the `.claude/skills/<name>`
  rewrite; both plugin descriptions name it.
- `examples/milestone-project.devtools.toml` and `examples/phase-project.devtools.toml`:
  one `[[sync]]` entry (`source = "skills/disk-cleanup"`, `dest =
  ".claude/skills/disk-cleanup"`) with a commented
  `[sync.settings."scripts/disk_cleanup.settings.json"]` table of the five defaults.
- `plugins/`: rebuilt.
- Pin sites, measured at `2832b2e` by counting `handle-issue`, a skill shipped the same
  way (O21) (h): `build_plugins.py` 5 (two descriptions, two `PLUGINS` entries, the
  rewrite); each example 1 `[[sync]]` entry; `tests/test_sync.py`, the case at line 588
  that T41 sits beside; `.claude-plugin/marketplace.json` is generated by the build.
  `tests/test_plugins.py` names no skill: it reads `PLUGINS`.

### 6.10 The lists of what ships

- `README.md`: one row in the table of skills, and the sentence that lists the shared
  skills.
- `docs/contribute.html`: one row in its table of folders.
- `docs/adopt.html`: the two comment lines that list what each plugin holds.
- Measured at `2832b2e` (h): `README.md` names `handle-issue` twice (the sentence and
  the row), `docs/contribute.html` once (the row), `docs/adopt.html` three times. Two of
  the three are the comment lines above; the third is a capture of `sync`'s output,
  which this phase leaves as it is (Captures on the site are real output).

### 6.11 The component index

- `.devtools/components/COMPONENTS.md`: a new area, "Cleaning up after agents", with
  one component `cleanup.scan` (`modules: skills/disk-cleanup/scripts/disk_cleanup.py`,
  `tests: tests/test_disk_cleanup.py`, `also_runs: handoff.notes`).
- `components_index.py decision --file skills/disk-cleanup/scripts/disk_cleanup.py
  --receipt <each receipt of the reuse table> --action new --reason <the table's
  reasons>`, staged with the module and the six receipts.
- `components_index.py write`, and the generated pages committed.

## 7. Decisions

Every row is ruled as proposed by the owner, 2026-12-04 (o) (earlier: "Every row is
open."). D3 to D14 of the plan were ruled at the plan gate, 2026-12-04; these are this
spec's own.

| # | Question | Readings and their cost | Proposed | Ruling |
|---|---|---|---|---|
| P1-D1 | W7 as written is two tests in one row: commits no remote-tracking ref holds, and no remote at all | **One row, `review`:** a repository with no remote can never have a `safe` worktree. **Split, with a local-only repository judged on the other rows:** its worktrees can be `safe`; the commits stay on the local branch, which removal keeps | One row, `review` | Ruled as proposed, 2026-12-04 (o) |
| P1-D2 | A worktree on a branch whose commits are on no remote: removal keeps the branch and its commits | **`review` (the owner's wording: "pushed"):** nothing unpushed is ever `safe`. **`safe`, since nothing is lost:** more is `safe`, and a later `git branch -D` is where the loss would be. Either way (h): a branch squash-merged and then deleted on the remote is in this case, since after a pruning fetch its commits are on no remote-tracking ref; under `review` such a finished worktree is never `safe` | `review` | Ruled as proposed, 2026-12-04 (o) |
| P1-D3 | What the phase 1 skill says about removing | **Names `git worktree remove <path>` for a `safe` worktree row and the tool's command for a uv or pip row, and says every other row waits for `remove`:** useful after phase 1; a worktree removed by hand skips the second look. **Reports only, for every kind:** nothing is removed on the skill's word until phase 2 | Names the command for those two | Ruled as proposed, 2026-12-04 (o) |
| P1-D4 | Entries under `min_mb` | **Gathered into one row with members (1,734 small files in one folder were observed):** a readable report; one approval covers many paths, each listed with its identity. **One row each:** thousands of rows | Gathered | Ruled as proposed, 2026-12-04 (o) |
| P1-D5 | Homebrew's cache (proposal changed by r1 F8; the first was `brew cleanup -s`) | **Unlink the folder `brew --cache` reports:** the action reaches exactly what the row shows; it is the one cache the script unlinks itself. **`brew cleanup -s`:** Homebrew's own command, which also removes old versions of installed formulae that no row shows. **Leave Homebrew out:** nothing of it is reported | Unlink the folder | Ruled as proposed, 2026-12-04 (o) |
| P1-D6 | npm's cache (new, from r1 F4; removal changed by r2 F3) | **Found at its documented place (`npm_config_cache`, else `~/.npm`) without running npm, and removed by unlinking the folder the row shows:** the scan writes nothing and the removal reaches that folder only; a cache moved by an `.npmrc` file is not found. **`npm config get cache` and `npm cache clean --force`:** finds and cleans the cache npm is configured for; writes a log file on every scan, and can clean another folder than the one shown. **Leave npm out** | The documented place, unlinked | Ruled as proposed, 2026-12-04 (o) |

## 8. Tests

`tests/test_disk_cleanup.py`. One fixture, `machine`, builds under `tmp_path`: a home,
a temp folder, `cwds=frozenset()` with liveness `"lsof"`, a `PATH` folder of stub tools
(and the folder that holds `git`), an environment of its own, a clock, and repositories
made with `git init` and a bare repository as their remote. Each case runs `scan` on it
unless it says otherwise. "Exit" is the command's when the case runs the command.

| # | Case | Expected |
|---|---|---|
| T1 | The main checkout of a repository with one linked worktree | No row for the main checkout |
| T2 | W1: two worktrees whose folders were deleted, one of them detached with a commit no ref reaches | Two rows, each `review`; each `action.argv` is `git -C <main> worktree remove <its own path>`; no `argv` holds `prune`; the detached one's `blocked` names the commits; each evidence says the registration's index goes with it (r1 F3, F9, r2 F6) |
| T3 | W2: a worktree in `cwds` | `keep` |
| T4 | W2: `machine.here` inside a worktree, `cwds` empty | `keep` |
| T5 | W3: a locked worktree, otherwise W10 | `keep` |
| T6 | W5: a modified file; an untracked file; an untracked file in a repository whose config sets `status.showUntrackedFiles=no`; an edited file marked assume-unchanged; an edited file marked skip-worktree | `review` each, with its entry in `blocked` (r1 F5, r2 F5) |
| T7 | W6: detached, with a commit no ref reaches; the same worktree live (W2 gives the tier); and a detached worktree that made a commit and reset to a pushed one | `review` with `blocked`; `keep`, with the same `blocked`; `review` with `blocked` (r1 F9, r2 F6) |
| T8 | W7: a commit not pushed; a repository with no remote; and a worktree whose `.git` file points nowhere | `review` each; the last with the failure as evidence |
| T9 | W9: an ignored file the hand-off script calls `carry`; a worktree whose only ignored path is a `.venv/` it calls `rebuild`; and a worktree whose only ignored path is another registered worktree nested in it | `review`; `review`; `safe`. The first two name the path, its size, its digest and its kind (r1 F1, r2 F1) |
| T10 | W9 without `handoff.py`: an ignored file present; and none (W10) | `review`, the path listed without a kind; `safe` |
| T11 | W8: clean and pushed, with the worktree's `index` modified now; and W10, the same aged past the cut and scanned twice | `review`; `safe` both times (the first scan did not make it recent) (r1 F4) |
| T12 | S1: directly in the temp folder a link, a pipe and a socket; then, in a second scan with the machine's `uid` set to another number, an old ordinary folder (h: in one scan the changed `uid` would decide every entry) | No rows, each (r2 F12) |
| T13 | S2: an entry in `cwds` | `keep` |
| T14 | S3: an old entry that holds a pipe | `keep` |
| T15 | S4: `cwds=None`, an old entry in Claude's scratch folder | `review`, evidence says liveness is unknown |
| T16 | S5: `measure` with `max_files=3` over five files; and over an entry with a folder of mode 0 in it (skipped when the test runs as root) | `partial` is true and the row is `review`, each; the scan exits 0 (r2 F12) |
| T17 | S7, S8, S9: in Claude's scratch folder one entry modified now and one aged past the cut; directly in the temp folder one aged past the cut, a regular file | `review`; `safe`; `review` (r1 F2) |
| T18 | `measure`: a file with two hard links, a link to a large file outside, a sparse file | Counted once; the link's target is not counted; blocks, not apparent size |
| T19 | Two old entries directly in the temp folder, alike but for their names, one named as an agent's | The same tier (S0.5) |
| T20 | In Claude's scratch folder: twelve entries under `min_mb`, old, and three recent; then one file inside a member folder replaced by another of the same size and time | Two rows; the `safe` one has twelve members, each with path, device, file number, size, file count, newest time and digest; no row per entry. After the replacement that member's digest differs (r2 F9) |
| T21 | Claude history: two project folders; sessions old and new named as UUIDs, one with its folder beside it; a `memory/` folder; an old `notes.jsonl`; an old folder named as a UUID with no file | `sessions` and `older_sessions` are the exact counts of the UUID files; the bytes and the members leave out `memory/`, `notes.jsonl` and the lone folder (r1 F7) |
| T22 | Codex history, both places: old and new `rollout-` files of both forms; and at the same depth an old `notes.txt` and an old folder | Two rows, tier `review`; `sessions`, `older_sessions` and the member paths are exactly the `rollout-` files (r1 F7, F12) |
| T23 | Gemini history: old and new `session-` files of both forms under `chats/`, an old folder beside them, a `logs` file | One row; the exact counts; the folder and `logs` in no member (r1 F12) |
| T24 | A home with none of the places | No history row, exit 0 |
| T25 | X1: a stub `uv` that prints a folder that exists; and the same with `max_files` under the folder's file count | `safe`, `action.by` is `uv`, `argv` is its cleaning command, `facts` has the folder's device and file number; `review` (r1 F8) |
| T26 | X2: no tool on `PATH`; a stub that exits 1; a stub that prints a folder that does not exist | No row each |
| T27 | X1: a stub `npm` that writes a marker file whenever it is run, with `~/.npm/_cacache` present; then with `npm_config_cache` naming another folder | A row whose path ends in `_cacache`, under the home, then under the other folder; `action.by` is `unlink` with that folder as its one member and no `argv`; the marker file does not exist (r1 F4, r2 F3) |
| T28 | X3: a main checkout with ignored `.venv/` and `node_modules/`, and a linked worktree with a modified file under its ignored `.claude/worktrees/`; then the checkout live | `review` with exactly two members, `.venv/` and `node_modules/`, neither `.claude/worktrees/` nor a path under it; `keep` (r1 F1, r2 F1) |
| T29 | X3: `handoff.py` absent | No build row |
| T30 | `live_cwds` with the real `PATH` and `/proc`, and a child process started in a folder of `tmp_path` | Holds that folder. Reads the test machine's process table, and no file |
| T31 | `live_cwds` with a `PATH` that has no `lsof` and a `proc` that does not exist; with a stub `lsof` that exits 1; and with one that exits 0 and prints no `n` field | `(None, "unknown")` each (r2 F12) |
| T32 | A fixture where every worktree and scratch entry would be `safe`, scanned with `cwds=None` | No `safe` row of kind `worktree` or `scratch` |
| T33 | Before and after `scan`: every path in the fixture with its kind, size and modification time from `lstat`, the bytes of each regular file, each repository's refs. A pipe and a socket are in the fixture and are never opened (the socket is bound by a short relative name: a full `tmp_path` can be longer than a socket's path may be) (h); one repository's config sets `core.fsmonitor=true` | Equal, the inside of every `.git` folder included (r1 F4, F12, r2 F7) |
| T34 | The command run as a process whose working directory is a fixture checkout, with `HOME`, `TMPDIR`, `PATH` and `DISK_CLEANUP_TEMP` of the fixture. The `PATH` is one folder of the fixture: links to `git` and the Python that runs the test, and the stubs. Each stub of a package tool writes a marker when run, and a second folder of "host" stubs named `uv`, `brew` and `npm`, not on that `PATH`, would write another | Exit 0; every row's path is under `tmp_path`; no host marker exists (r1 F11, r2 F11) |
| T35 | `--json` | Exit 0; the file parses, `version` is 1, each row has the fields of 6.8, ids are unique, order is tier then size |
| T36 | `render` over a fixed report, with a path that holds a line break | One line per row; the break is escaped |
| T37 | A settings file with an unknown key | Exit 2, the key named on standard error |
| T38 | A settings file with `min_age_days: "7"`; one that is a JSON list; one that is not JSON | Exit 2 each |
| T39 | `--kinds worktree` on the full fixture; `--kinds nothing`; `--repos` a folder that does not exist | Only worktree rows, exit 0; exit 2; exit 2 |
| T40 | The built skill of both plugins | `SKILL.md` names `${CLAUDE_PLUGIN_ROOT}/skills/disk-cleanup/scripts/disk_cleanup.py` and no `.claude/skills/` path; `check_skill` on each built folder returns no finding (r1 F12) |
| T41 | Both examples applied to a fresh project (in `tests/test_sync.py`, beside the `handle-issue` case) | `check_skill` returns no finding; the settings table's keys are ones the script knows; `disk_cleanup.py scan --kinds worktree`, run in that project with the working directory, environment and one-folder `PATH` of T34, exits 0 (r1 F11, r2 F11) |
| T42 | `Path.home`, `os.path.expanduser`, `os.getuid` and `time.time` patched to raise, `HOME` and `TMPDIR` pointing at a folder of decoy entries, and `scan` run on a `Machine` elsewhere under `tmp_path` | No error; no row's path, member or evidence names the decoy folder (r1 F11) |
| T43 | One scan of the full fixture, its `--json` file and its printed report | Each row's id is on exactly one printed line, and the count of table lines is the count of rows (r1 F12) |
| T44 | `--json` naming a file in a folder that does not exist | Exit 2 (r1 F12) |
| T45 | A stub `handoff.py` that prints `{"not": "a list"}`; one that prints a list with an entry lacking `kind`; one that exits 1 | `ignored_kinds` is `None` each; W9 lists the ignored path without a kind; no X3 row (r1 F12) |
| T46 | A stub `uv` that sleeps past `ask_seconds=1` | No row; the scan exits 0 (r1 F12) |
| T47 | `live_cwds` with a stub `lsof` on `PATH` and a fixture `proc` folder; then the same `proc` with no `lsof` on `PATH` | Source `"lsof"`, the stub's folders; source `"proc"`, the fixture's (r1 F12) |
| T48 | A fixture `proc` with one of the user's processes whose `cwd` cannot be read (its folder has mode 0; skipped when the test runs as root), and one whose `cwd` entry is gone | `(None, "unknown")` for the first alone; for the second alone, a set without it and source `"proc"` (r1 F6) |
| T49 | `row_ids` with `digits=1` over forty rows of distinct paths; and two rows with one path | Forty distinct ids; an error for the two (r1 F10) |
| T50 | For each of `uv`, `pip` and `brew` that the test machine has (skipped where it has none): its `ask` command with `HOME` an empty folder of `tmp_path` and its cache variables unset | Exits 0, prints a path, and the folder is still empty (r1 F4). Runs the real tool's lookup, and nothing else |
| T51 | A linked worktree of a repository outside every discovery root, old, with a modified file, directly in Claude's scratch folder; and an old scratch entry that holds a clone two levels down | `review` with `blocked` naming a git checkout, never `safe`, no `git` action that removes it; `review` with an empty `blocked` (r2 F2) |
| T52 | Claude's scratch place a link to a folder of old files outside the temp folder; and a history place whose one project folder is a link to a folder with an old session file | No scratch row from the linked place; a history row with 0 sessions (r2 F10) |
| T53 | X1: the stub `uv`'s folder with a process in `cwds` sitting in it; with `cwds=None`; holding a clone | `keep`; `review`; `review` (r2 F2, F4) |
| T54 | X1 through `cache_rows`: a stub `brew` that prints a folder that exists | `action.by` is `unlink`, one member, that folder; no `argv` (r1 F8, r2 F12) |
| T55 | The same fixture built under two different roots, with the same clock and free space | The two reports have the same ids, and `render` gives the same lines (r2 F15) |
| T56 | W9: a worktree, old, clean and pushed, whose ignored `.claude/` folder holds a nested registered worktree and, beside it, one file | `review`; its `ignored` facts name `.claude/`, with a size that leaves out the nested worktree (h) |
| T57 | Settings: `scratch_dirs` naming a fixture folder with one old entry, and `repo_dirs` naming a folder whose child is a repository with one old, clean, pushed worktree outside every agent place | A `review` row for the entry (S9); a `safe` row for the worktree (h: neither setting had a case) |

`DISK_CLEANUP_TEMP` is the one way the command's machine differs from `real_machine`:
it names the temp folder, is documented in the script as for tests, and is read only by
`real_machine`.

These tests read the real machine, and only this of it: T30, T34 and T41 the process
table (the command builds its machine with the real probe; on Linux that is the real
`/proc`, of which only working directories are read) (r2 F11); T50 the lookup command
of a real package tool with a home of its own. T47 and T48 read nothing real: their
`PATH` and `proc` are fixtures. No test passes a real folder to `scan`, and no test's
`PATH` holds a folder of the host.

Branch coverage, counted per branch: W1 to W10 (T2 to T11), W5's three ways (T6), W6's
two (T7), the `blocked` tests under another row's tier (T2, T7), the failing-git branch
(T8), S1 to S9 (T12 to T17, T51), gathering and members (T20), linked places (T52), the
session forms and the non-sessions of each place (T21 to T23), X1 by `ask`, by `place`,
by tool and by `unlink` through the producer (T25, T27, T54), X1's four tiers (T25,
T53), X2's three causes and the time limit (T26, T46), X3 and its exclusions (T28,
T29), the helper's three bad answers (T45), each result of `live_cwds` (T30, T31, T47,
T48; the real `/proc` runs on Linux at the close, the real `lsof` on macOS), id
lengthening and stability (T49, T55), and every exit 2 of 6.1 and 6.8 (T37 to T39,
T44). Added at the harvest (h): W9's nested worktree (T56), and the two folder settings
(T57).

**By hand, on the owner's machine** (O14), with `$SCRATCH` a folder of the session:

```bash
time python3 skills/disk-cleanup/scripts/disk_cleanup.py scan --json "$SCRATCH/scan.json"
du -sk /private/tmp
```

Expected: exit 0. The record holds the totals per tier and kind, the time, and the sum
of the scratch rows for the temp folder against `du`'s figure. No path is pasted.

### Risk coverage (h)

Each risk of the plan's section 6, and where this phase meets it (O22).

| Risk | In this phase |
|---|---|
| K1 `safe` on unique work | Only W10, S8 and X1 give `safe`. The rows before them have cases: W5 to W9 (T6 to T11, T56), S6 and S7 (T17, T51), X1's `review` and `keep` (T25, T53), and unknown liveness (T15, T32). The diff review's brief asks for inputs the fixtures lack |
| K2 a test deletes the developer's files | Phase 1 deletes nothing. S0.7: T34, T41, T42 |
| K3 a path changes between scan and removal | Phase 2 (S0.3). Phase 1 records what phase 2 compares: identities and digests (T2, T20) |
| K4 a process uses an entry without sitting in it | S3 (T14), S7 (T17), an unreadable process of the user's (T48). The rest is a boundary the skill's text states (6.9) |
| K5 liveness cannot be read | S0.4: T15, T31, T32, T48 |
| K6 a long walk | `MAX_FILES` and S5 (T16); the by-hand run records the time |
| K7 the places change | `AGENT_PLACES` with its `seen` column; an absent place gives no row (T24); `scratch_dirs` and `repo_dirs` (T57) |
| K8 a capture shows the owner's disk | Phase 2 (D13). Phase 1 adds no capture |
| K9 two skills answer one request | The description (6.9, O19) |
| K10 a release with `scan` and no `remove` | The skill's text (6.9, O20). No release is made in this phase: a tag is the owner's |
| K11 `handoff.py` missing | T10, T29, T45 |
| K12 an action reaches more than its row | 6.8 `action`; T2 (no `prune`), T25, T27, T54 |
| K13 a checkout unlinked past git | S6 (T51), X1 holding a clone (T53), links not followed (T52) |
| K14 the scan makes a tool write | T33 (`core.fsmonitor=true`), T27 (the npm marker), T50. A tool configured to log: a boundary in the skill's text |

### Verification selection (h)

The base of the phase is `2832b2e`. Every gate runs from the repository root.

| G | Obligation | Disposition | Command, and expected exit | Input boundary | Justification | Invalidation |
|---|---|---|---|---|---|---|
| G1 | P1.1 to P1.8; O1 to O8, O10, O15 to O17; plan section 9, row 1 | run | `uv run --no-project --with pytest python -m pytest tests/test_disk_cleanup.py -q`, exits 0 | `skills/disk-cleanup/`, `tests/test_disk_cleanup.py`, `skills/dev-handoff/scripts/handoff.py` (run as a helper), the machine's `git` and Python | The direct tests: every branch counted above | A change to those files, or to what `handoff.py ignored --json` prints |
| G2 | P1.9, C5, O9; row 2 | run | `uv run --no-project --with pytest python -m pytest tests/test_plugins.py tests/test_sync.py -q`, exits 0 | `devtools/build_plugins.py`, `plugins/`, `.claude-plugin/`, both examples, `devtools/sync.py` | The plan's row: the two files that hold the plugins and the examples to their lists | A change to the build, an example or the sync |
| G3 | The impact closure of the examples, the build script and the index | run | `uv run --no-project --with pytest python -m pytest tests/test_from_gsd.py tests/test_tools.py tests/test_review_tool.py tests/test_release_plugins.py tests/test_own_index.py -q`, exits 0 | As G2, and `.devtools/components/` | These five read an example config, run the build script in a copy, or check the project's index (found with `grep` at `2832b2e`). A new `[[sync]]` entry, a changed build and a new module reach them and no other test | A new reader of those files |
| G4 | Row 3 | run | `python3 devtools/build_plugins.py --check`, exits 0 | `skills/`, `agents/`, `devtools/build_plugins.py`, `plugins/` | The plan's row | A change to a skill or the build |
| G5 | Row 4; O12 | run | `python3 plugins/dvt-milestone/skills/components/scripts/components_index.py --check --strict`, and the same script's `changed --base 2832b2e --strict`, each exits 0 | `.devtools/components/`, the modules it maps | The plan's row, and `process-phase` step 6 | A module added, moved or changed |
| G6 | Row 5; O18 | run | `python3 skills/commit-checks/scripts/check.py --range origin/main..HEAD`, exits 0, after the phase's last commit | The branch's commits; `.devtools/components/receipts/` | The plan's row; the pull request runs the same | A new commit |
| G7 | O13 | run, by the commit hook | `check.py --staged`, exits 0 at each commit | The staged tree | Installed in this clone; it ran at the planning commits | None: it runs at every commit |
| G8 | O14; row 6 | run, by hand | The two commands of "By hand", exit 0 | The owner's machine | The plan's row | A change to `disk_cleanup.py` after the run |
| G9 | O23 | run | `python3 plugins/dvt-milestone/skills/coders/scripts/coders_tool.py check --base 2832b2e`, exits 0, on the phase's last commit | The commits since the base | `process-phase` step 6 | A new commit |
| G10 | The whole suite, and the real `/proc` branch of T30 | cadence: milestone close | `uv run --no-project --with pytest python -m pytest tests -q`, on the close's CI (Linux 3.11, Linux 3.14, macOS 3.14) | All | `.devtools/project.md`: the full suite runs once, at the close. It is not part of this phase's acceptance | None |
| G11 | The `rules_check.py test` example gates of `.devtools/project.md` | cadence: milestone close | The four commands, as `.devtools/project.md` gives them | `skills/components/` rules and their examples | This phase changes none of their inputs | A change to a rule or its examples |

## 9. Out of scope for this phase

- `remove`, and anything that deletes.
- `docs/cleanup.html`, its capture test and the navigation of the site.
- The rehearsal of the plan's C7.
- Linux and other places for the three agents beyond the table (plan Q2).
- A cache that an `.npmrc` file moved (P1-D6).
- Advice about branches: the scan names a worktree's branch and prints no `git branch`
  command (r2 F13).
- The capture test of the site's page (phase 2); T55 gives it stable ids and lines.
- Deleting or listing branches beyond naming a worktree's own.
- The plan's out-of-scope list (its section 7).

## 10. Size

Estimate at write time, after round 2: `disk_cleanup.py` about 620 lines;
`tests/test_disk_cleanup.py` about 820 (after round 1: 560 and 720); `SKILL.md` about 110; `build_plugins.py`, the
examples, `tests/test_sync.py` and the three pages about 60 changed lines; the generated
plugin and index files apart. Before round 1 the estimates were 480 and 560.

## 11. Approval instrument

This prose, proposed (h). For a phase whose deliverables include a serialized format
(the version 1 report), an exit-code contract (exit 2) and validation predicates (the
tier tables), the default is a corpus first (`review-convergence.md`). The owner chooses
at the gate, and choosing prose needs its reason:

- The fixtures are machines, not bytes: repositories with a bare remote, worktrees, a
  pipe, a socket, a second user id, a process table and a clock. They cannot be
  committed as files, and each test builds its own (S0.7). The corpus would be the test
  file itself.
- Section 8 narrates each case with its expected tier, field or exit, which is what an
  owner reading a corpus would read.
- What a corpus forces, every value written, is taken by T35, T49 and T55 (fields, ids,
  lines) and by landing the tests first: the first commit of step 3 is
  `tests/test_disk_cleanup.py` with every case red, and each later commit names the
  cases it turns green.

Ruled by the owner, 2026-12-04 (o): this prose, with the tests landing red first, and no
review round over the spec bytes.

The other reading: the test file, written and committed red first, is what the owner
approves, before any code. It costs an authoring session and a second stop, and the
owner reads about 820 lines of test code in place of section 8.

## Implementation findings, recorded as they were found

Step 3, 2026-12-04, at the branch's commits after `88f3516` (the red tests).

- **I1. The hand-off helper's git started the file-system monitor.** T33 was red on the first
  implementation: with `core.fsmonitor=true` in a repository, a new entry appeared in a
  worktree's folder under `.git/worktrees/`. The scan's own git commands turned the monitor
  off (6.1); the git commands `handoff.py ignored` runs did not. 6.1's claim that every git
  command goes through one function was true of the script and not of what it starts. Repair:
  every command the scan starts gets the setting in its environment, as one more
  `GIT_CONFIG_KEY_n` (git 2.31 or later reads it; an older git is a boundary). T33 exits 0
  after it, and was red before it: it is its own negative control. A refuted premise for the
  record: "`handoff.py ignored` writes no file" (6.1's table) holds only where no repository
  turns the monitor on.
- **I2. Stubs that could not run what they named.** The tests' `PATH` is one folder, so a stub's
  `touch` or `sleep` was not found. T27's check that npm is never run could not fail (its stub
  could not write its marker), T34's marker was never written, and T46's stub printed at once.
  The stubs now name `/usr/bin/touch` and `/bin/sleep`; T34 and T46 then exited 0, and T27's
  marker check can fail.
- **I3. Fixture times at the boundary.** "Old" in the fixture was exactly the 30-day history
  cut, which is not older than the cut: T21 to T23 counted no old session. The fixture's old
  time is now 60 days before its clock, which is in 2096 so that a file a test makes without
  setting its time is old.
- **I4. What git prints for an ignored folder.** T56 expected `.claude/worktrees/`; git printed
  `.claude/`, the folder it collapses because it holds only ignored paths. The rule held (the
  row is `review`, the size leaves out the nested worktree); the test now accepts either name.
- **I5. The tool table's rows have three shapes.** npm's lookup is `("place", variable,
  folder)`, three fields; the script and T50 unpacked two. Both now read the first field as the
  way.
- **I6. Surface changes from 6.1 to 6.8**, each smaller than a decision: `registered(repos,
  machine)` and `scratch_rows(..., repos)` take what they need to run git and to find
  `<repo>/.claude/worktrees`; `measure(..., max_files=None)` reads `MAX_FILES` when called, so
  a test can lower it; `main(argv, *, machine=None)` lets a test run the command on its own
  machine; `row_ids(rows, machine, digits)` needs the machine to write `~` and `<temp>`;
  `HANDOFF` is a module constant a test can point elsewhere. Imports: `signal` is added (a
  lookup that outlives its limit is stopped with its whole process group) and `errno` is not
  used.
- **I7. Q1, read from Claude Code's documentation** (the settings reference and the page on
  the `.claude` folder, code.claude.com, 2026-12-04): Claude Code deletes session transcripts
  older than its `cleanupPeriodDays` setting, 30 days by default; no value turns it off. The
  `claude` history row's evidence names the setting.
- **I8. Size.** `disk_cleanup.py` is about 1,090 lines against an estimate of 620;
  `tests/test_disk_cleanup.py` about 960 against 820.
- **I9. The component index after delivery.** `changed --base 2832b2e --strict` exited 1 after
  the build script gained the skill: `modules/_root.md` was stale (regenerated with `write`),
  and `plugins.build` and `subsystem.release` asked to be reread. Both entries now carry a
  `reread:` line dated 2026-12-04: what the build does is unchanged, it lists one more skill.
- **I10. Delivery.** `SKILL.md` is 121 lines against about 110. The examples' settings table is
  written, not commented out: T41 reads the settings file the sync writes, and a commented
  table writes none. Each key carries a comment, as the hand-off script's table does. The
  plugins were raised from 0.1.33, the released version, to 0.1.34.
- **I11. Review round phase-1-r1** (Codex, read-only): 14 findings, all reproduced, classed 3
  blocking (F1, F4, F14), 11 hardening, none completeness, and all fixed in this phase with one
  regression test each, red against `c2aa3cc`. The ledger is
  `notes/reviews/phase-1-r1/FINDINGS.md`.
- **I12. A refuted premise of W9 and T9, and the owner's ruling (o).** The spec said a worktree
  whose only ignored path is another registered worktree nested in it is `safe` (T9, third
  case). `git worktree remove` on it exited 0 and deleted the nested worktree with its modified
  and untracked files (F1). Ruled by the owner, 2026-12-04, "review + blocked": such a worktree
  is `review`, and its `blocked` says it holds another worktree. T9's third case now expects
  `review`; the W9 row above is left as approved and this item amends it.
- **I13. Surface added by the round:** `bare_shape`, `is_repository` and `split_index`; a
  scratch entry's blocker is set before its tier (a bare repository's reads "a bare git
  repository: remove it with git"); `main_checkout` returns a bare repository; `--repos`
  refuses a folder reached through a link (exit 2) and is no longer resolved.
