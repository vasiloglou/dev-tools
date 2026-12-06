# Milestone plan: disk-cleanup

**Goal.** A project's agent can say what coding agents have left on the disk (git
worktrees, scratch folders, session history, package caches and build output), rank
each item by what removing it would lose, and remove only what the owner approved, with
each removal re-checked at the moment it happens. It ships as one shared skill,
`disk-cleanup`, with one script, in both plugins and for a synced project.

**Status.** Approved by the owner at the plan gate, 2026-12-04, with D3 to D14 as
proposed (o): `001-plan.md`. Written 2026-12-04 with `start-milestone` (the installed
dvt-milestone 0.1.33). The approved bytes carry no review opinion where rounds 1 and 2
were repaired (below). The phase 1 spec is not approved: its owner gate is next.

- **Two owner rulings before the gate (o).** 2026-12-04, in this session. The lane:
  "Milestone (Recommended)" (D1). The scope: all four of "Git worktrees", "Agent scratch
  folders", "Agent session history" and "Package and build caches" (D2).
- **Plan gate ruled (o).** 2026-12-04, to "Do you approve the plan with D3 to D14 as
  proposed, or do you want a different reading of D6 first?": "Approve as proposed". It
  approves the plan and rules D3 to D14 as the table of section 10 proposes, D6 in its
  first reading and D14 as `auto=false`. It does not rule the phase 1 spec's own
  decisions (P1-D1 to P1-D6), start a phase, or cover a commit, a push, a pull request,
  a merge, a tag or anything posted to GitHub.
- **Plan review, round 1 (r1).** `notes/reviews/plan-r1`, run 2026-12-04 on the owner's
  word ("Yes, run review"), with the review helper and `--subject plan`; reviewer Codex,
  read-only, its default model at effort `high`; brief SHA-256
  `bbc531d62d158d223c7420ade90603f26f4cb71f2fb40e11f052cfdd9f3e782d`, over this plan at
  `88d62f70...` and the phase 1 spec at `0d1ccb4d...`. `VERDICT: CHANGES_REQUESTED`,
  with 13 findings. Each was reproduced (by a command for F1, F3, F4, F5, F7, F8 and
  F10; by walking the plan and spec for the rest) and repaired, marked `(r1 Fn)` at
  each site. Three repairs change a proposal the owner had been shown: D6, D8 and D11.
- **Plan review, round 2 (r2).** `notes/reviews/plan-r2`, run 2026-12-04 on the owner's
  word ("Yes, run round 2"), same instrument and reviewer; brief SHA-256
  `e78a0a83729558218455e40904eaa630835cda72ab8117b7affc39176fae7c19`, over this plan at
  `5c79ffd0...` and the phase 1 spec at `a152928c...`. `VERDICT: CHANGES_REQUESTED`,
  with 15 findings. The reviewer called 11 of them blocking; the ledger classes 4 as
  blocking (F1, F2, F3, F5), 6 as hardening and 5 as completeness. F5, F6, F7 and F11
  were reproduced by a command, the rest by walking the text. 14 are repaired, marked
  `(r2 Fn)`; F4 is answered in D6 and repaired only where it named a missing check;
  F8 is a stated boundary. **The repaired bytes carry no review opinion.**
- **Amended at the close, 2026-12-05.** The phase records name four plan repairs, made
  here at the sites they change, each marked `(close An)` with the raising record and
  the prior wording kept: A1, W9 and a nested worktree (`002-phase-1.md`, refuted
  premises; phase 1 spec I12); A2, what `remove` takes from the report (`003-phase-2.md`,
  refuted premises; phase 2 spec I5, round `phase-2-r1` F1 and F2); A3, more blocked
  reasons (`003-phase-2.md`; spec I5, F5 to F7); A4, Q1 answered (`002-phase-1.md`,
  open questions; phase 1 spec I7); A5, two flags the synopsis offers and the script
  lacks (close review `close-r1` F9). Round `close-r1` read A1 to A4 and found their
  text wrong in places (F4, F5), and round `close-r2` read the repair and found more
  (F8); the text here is the repair of both, and carries no review opinion. These
  amendments fall under the close ruling.
- **Review budget** (section 8): at most two rounds, r1 and r2, declared before either
  ran. Both are spent.

  | Round | Seats | Per-seat counts | Self-inflicted / total | Blocking / total | Severity ceiling | Verdicts |
  |---|---|---|---|---|---|---|
  | r1 | 1 (Codex) | 13 | 0 / 13 (first round) | 8 / 13 | blocking | CHANGES_REQUESTED |
  | r2 | 1 (Codex) | 15 | 8 / 15 | 4 / 15 | blocking | CHANGES_REQUESTED |

  The eight self-inflicted findings of r2 attack text r1's repairs wrote: F1 (the
  worktree exclusion), F3 (npm's place), F4 (S7 narrowed to a folder), F7 (the table of
  commands), F9 (the member identities), F11 (the repaired T34 and T41), F14 (the
  rehearsal commands) and F15 (the capture test). 8 of 15 is more than one half, which
  is the stop rule of `review-convergence.md`: the review is now measuring the repairs.
  **No third round is run.** The four blocking findings were real and are repaired; the
  next instrument is phase 1's code, its tests and the review of its diff.

**Done when** (each is a gate with an exit code, or a ruling):

- C1. On a fixture machine built under a temporary folder (a home, a temp folder, a
  process list and repositories of its own), `disk_cleanup.py scan --json FILE` exits 0
  and reports every branch of the four tier tables of section 2 with the tier the table
  gives, and the fixture's files are byte for byte what they were before the run.
- C2. On the same kind of fixture, `disk_cleanup.py remove` removes a row only when it
  is named, `--yes` is passed and a fresh look gives it the tier and the facts the scan
  recorded. A row that changed since the scan is refused and the command exits 1. A
  `keep` row and a worktree with modified or untracked files are refused whatever is
  passed.
- C3. No test reads the real home folder or the real temp folder, and no test deletes
  anything outside its own temporary folder.
- C4. `uv run --no-project --with pytest python -m pytest tests -q` exits 0,
  `python3 devtools/build_plugins.py --check` exits 0, and
  `python3 plugins/dvt-milestone/skills/components/scripts/components_index.py --check --strict`
  exits 0.
- C5. Both plugins and both example configs deliver the skill, and the delivered copy
  meets the phase tool's skill rules (`check_skill` returns no finding).
- C6. `README.md` and the site describe the skill, and every capture on the site is the
  output of a real run against a fixture machine, not the owner's: a test builds that
  machine, runs the command and fails when the page's capture differs (r1 F13).
- C7. One rehearsal on the owner's machine: a real scan, and one group the owner
  approves removed with `remove`, with the free space measured before and after.
- C8. A close record, after the close review.

## 0. Binding design rules

Every spec discharges each rule below by name, or argues in one sentence that it does
not apply. The rules are the project's seven standing design rules
(`.devtools/project.md`, "Standing design rules") and the eight that follow.

- **S0.1 The scan changes nothing.** `scan` deletes nothing, moves nothing and runs no
  command that writes. The one file it writes is the one `--json` names.
  - *Prevents:* a report that has already cost the owner something.
  - *Discharged by:* naming every command `scan` starts and the observation that it
    writes nothing, and the test that compares the fixture's files before and after. A
    command seen to write is not started: plain `git status` rewrote a stale index, and
    `npm config get cache` wrote a log file (section 3) (r1 F4).
- **S0.2 A thing is removed by the tool that owns it, and no more than the row shows.**
  A worktree by `git worktree remove`, never with `--force`; a package cache by its
  tool's own command, where that command removes the cache and nothing else (r1 F8).
  The script unlinks files itself only for the paths a row lists: scratch entries,
  history sessions, rebuildable paths in a checkout, and a cache whose tool has no
  such command.
  - *Prevents:* a deletion that skips the refusals the owning tool already has (git
    refuses a worktree with modified or untracked files).
  - *Discharged by:* naming each command `remove` starts for each kind, what it removes
    beyond the row's path (nothing), and the test in which the owning tool refuses.
- **S0.3 A row is judged again when it is acted on.** `remove` does not trust the scan
  file. It looks at each named row again and acts only when the tier and the recorded
  facts are the same, for the row and for each path it lists. The folders it may
  unlink in come from the machine and the settings, never from the scan file (r1 F9).
  - *Prevents:* removing what became live, dirty or recent, or was replaced, between
    the report and the approval.
  - *Discharged by:* naming the function that re-judges, and a test per fact that can
    change.
- **S0.4 Unknown is never `safe`.** When the script cannot tell whether a path is live,
  how old it is or how large it is, the row is `review` and says what is unknown.
  - *Prevents:* a missing probe (no `lsof`, no `/proc`, a walk cut short) reading as
    "nothing is using it".
  - *Discharged by:* naming each probe, and the test where it cannot answer.
- **S0.5 A name never decides a tier in a shared folder.** In the temp folder a row's
  tier comes from who owns the entry, whether a process sits in it, what kind of files
  it holds and when it last changed. Where an agent's own folder is read, its place is
  one row of one table in the script, and each table row says where it was observed.
  - *Prevents:* code fitted to its examples (`standing-rules.md`): section 3 shows that
    the folders agents leave in the temp folder are named after the task.
  - *Discharged by:* naming the table, and showing that no other code matches a name.
- **S0.6 A report is rows before it is lines.** The code that decides returns rows; one
  function prints them. `remove` reads the JSON rows, never the printed report.
  - *Prevents:* code that reads back its own output.
  - *Discharged by:* naming the function that returns the rows and the one that prints.
- **S0.7 A test brings its own machine.** The home folder, the temp folders, the user
  id, the clock, the process list and the commands of package tools are parameters of
  the scan. A test builds them under `tmp_path`.
  - *Prevents:* a test that reads or deletes the developer's own files, and a suite
    whose result depends on the machine.
  - *Discharged by:* naming where each test's machine comes from.
- **S0.8 One file on the standard library.** `disk_cleanup.py` is one script that runs
  on the system `python3` (3.9, as `handoff.py` states for itself) with `git`.
  - *Prevents:* a cleanup that needs an install on a disk that is full.
  - *Discharged by:* naming every import.

## 1. Scope, sources and authority

**Scope:**

- one new shared skill, `skills/disk-cleanup/`, with `SKILL.md`, `agents/openai.yaml`
  and `scripts/disk_cleanup.py` (`scan` in phase 1, `remove` in phase 2);
- its settings file, `disk_cleanup.settings.json` (beside the script in a synced copy,
  in `.devtools/` with a plugin);
- its delivery: both plugins, both example configs;
- its tests, `tests/test_disk_cleanup.py`, and its component entry;
- the pages that say what the project ships: `README.md`, `docs/contribute.html`,
  `docs/adopt.html`, and a new page `docs/cleanup.html` (D13).

**Sources** (read for this plan):

| Source | What it gives |
|---|---|
| Owner, 2026-12-04, this session | "we need a new skill to help us cleanup the disk, like worktrees, temp agent files, etc"; then the lane and the scope (D1, D2) |
| The owner's personal skill, `~/.claude/skills/disk-cleanup/` (`SKILL.md`, `scripts/scan.py`, 254 lines; not in this repository) | A working scan for one Mac: tiers, live-process check, worktree checks, and lessons written after real cleanups. Its general parts are harvested below; its Mac-only parts (Google Drive, conference data, Colima, model caches, one host's ssh rule) stay there |
| `.devtools/project.md` | A new skill takes the evidence lane as a milestone; the gates; the standing design rules; what needs the owner each time |
| `CONTRIBUTING.md`, "What makes a change easy to accept" | The standing design rules |
| `.planning/PROJECT.md` | Shared skills stay general; a script a project runs is tested here |
| `devtools/build_plugins.py`, `examples/*.devtools.toml`, `tests/test_plugins.py`, `tests/test_sync.py` at main `f945318` | What a new shared skill has to be added to, and the tests that hold it (section 3) |
| `.devtools/components/`, searched with the built `components_index.py` (six recorded searches, receipts named in the phase 1 spec) | What exists: `handoff.notes` sorts the files git ignores into kinds (section 3) |
| This machine, 2026-12-04 | The baseline of section 3: what agents had left, and how it is named |

**Harvested from the personal skill** (each is an inherited claim until a test here
shows it):

| Lesson | Where it goes |
|---|---|
| Scan first, rank by tier, act on approval for one group at a time | Section 2; the skill text |
| A folder is in use while a running process has its working directory inside | Section 2, liveness |
| Remove a worktree with `git worktree remove`, never by deleting the folder | S0.2 |
| "Merged" shows the commits are kept. It shows nothing about the ignored files in the worktree, which removal deletes | Section 2, worktree table, row W9 |
| Measure free space before and after each group, and report the real numbers | Phase 2, P2.6 |
| A package cache is cleaned with its tool's own command, and `uv cache clean` waits while a `uv run` process is alive | S0.2; phase 2, P2.5 |
| `df /` on a Mac shows the sealed system volume | Phase 1 measures the volume that holds the home folder |
| Never print or copy key files | The scan reports sizes and paths, never file contents |

**Authority.** This plan was written by the agent and approved by the owner at the plan
gate on 2026-12-04 (`001-plan.md`), after the owner had ruled the lane and the scope.
The approval covers the plan and D3 to D14, and nothing else. No code is written before
the phase 1 spec's owner gate. A merge, a release tag and anything posted to GitHub need
the owner each time. The rehearsal of C7 deletes files on the owner's machine: it needs
the owner's approval for the named group at that moment, and no `auto=true` covers it.

## 2. Contract proposal and product behaviour

**Words.** A **row** is one thing the scan found: a path, or a group of small paths,
with its size, its tier and the evidence for the tier. A row's **kind** is `worktree`,
`scratch`, `history` or `cache`. Its **tier** is one of three:

| Tier | Meaning | What `remove` does with it (phase 2) |
|---|---|---|
| `safe` | It is of a kind made to be thrown away (a package cache, an entry in an agent's own scratch folder, a worktree whose commits and files are all elsewhere), and nothing is using it. Age and disuse alone never make a thing `safe` (r1 F2) | Removes it when named with `--yes` |
| `review` | It may hold something unique, or something about it is unknown | Removes it only when also named with `--reviewed`, and never against the owning tool's refusal |
| `keep` | Something is using it | Refuses |

**The commands.**

```
disk_cleanup.py scan   [--kinds worktree,scratch,history,cache] [--repos DIR ...]
                       [--min-age-days N] [--min-mb N] [--json FILE]
disk_cleanup.py remove --plan FILE --ids ID[,ID ...] [--reviewed ID[,ID ...]] [--yes]
```

`scan` prints free space, then one table per tier, largest first, and exits 0 whatever
it finds. `remove` is a dry run without `--yes`.

| Command | Exit | Meaning |
|---|---|---|
| `scan` | 0 | The report was made |
| `scan`, `remove` | 2 | A usage error, or a settings file the script cannot use |
| `remove` | 0 | Every named row was removed (or, in a dry run, would be) |
| `remove` | 1 | At least one named row was refused. The others were still handled |

*Amended at the close (close A2).* The plan said `remove` "reads the JSON rows" (S0.6)
and acts when the tier and the recorded facts are the same (S0.3). Phase 2 found that a
report edited between the scan and the approval could then choose the command and the
row (`003-phase-2.md`, refuted premises; round `phase-2-r1` F1, F2). `remove` takes from
the report only a row's kind, its path and, for a worktree whose folder is gone, its
repository; for a gathered scratch row, a history row and build output, also the
members it lists: removal reaches only those, and each must be one the fresh row lists
too, unchanged, so a session or path that appeared after the scan is not removed
(close-r1 F4, close-r2 F8). The tier, the facts and the action come from
the row the scan's own code builds again at that moment, a cache's tool included
(close-r1 F1, close-r2 F2), and the report's row must agree with it. A build-output
row whose checkout a package tool now names as its cache is refused, since the scan
would give that folder a cache row instead (close-r2 F3). An id is accepted only when the
scan's key for the row's path gives that id; a gathered row's key is its folder and
tier, so the id does not name its members, and the dry run shows how many paths it
reaches. A row whose fresh look leaves nothing to remove (a history row with no session
older than the cut) is refused.

*Amended at the close (close A5).* The synopsis above offers `--min-age-days` and
`--min-mb`; the script was built without them, and `scan` exits 2 on either. The
settings `min_age_days` and `min_mb` give both values (close-r1 F9).

**Liveness.** A path is live when a running process has its working directory at the
path or under it. The script reads working directories with `lsof -a -d cwd -Fn` where
`lsof` exists, else from `/proc/<pid>/cwd`. When neither answers, or when the working
directory of one of the user's own processes cannot be read, liveness is unknown (S0.4)
(r1 F6). A process of another user is not seen by either probe: a stated boundary (K4).

**What is scanned** (D5, D6):

- *Repositories:* the repository that holds the working directory; each repository that
  owns a checkout found in a known worktree folder (`.claude/worktrees/` under a
  scanned repository, `~/.codex/worktrees/`), asked of git itself; and each repository
  directly under a folder named by `--repos` or the setting `repo_dirs`.
- *Scratch:* each entry directly in the shared temp folder (`/tmp`) that the user owns;
  each entry directly in an agent's own scratch folder inside it (Claude Code's
  `/tmp/claude-<uid>/`); and each entry directly in a folder the setting `scratch_dirs`
  names. The per-user temp folder (`$TMPDIR` where it differs) holds other
  applications' state and is not scanned.
- *History:* each agent's session files, by the table in the script (Claude Code under
  `~/.claude/projects/`, Codex under `~/.codex/sessions/` and
  `~/.codex/archived_sessions/`, Gemini under `~/.gemini/tmp/`).
- *Caches:* the cache folder of each package tool on `PATH` (table below); and in each
  scanned checkout, the ignored paths the hand-off script calls `rebuild`.

**Worktrees** (the first row that matches gives the tier; a repository's main checkout
is never a row):

| # | The worktree | Tier |
|---|---|---|
| W1 | Its folder is gone (git lists it as prunable) | `review`, by `git worktree remove <path>`, which drops that one registration (section 3). `git worktree prune` is never run: it takes no path and would drop every such registration of the repository. A folder can be gone because its volume is not mounted (r1 F3) |
| W2 | Holds the working directory of the script or of a running process | `keep` |
| W3 | Is locked (`git worktree lock`) | `keep` |
| W4 | Liveness is unknown | `review` |
| W5 | Has modified or untracked files, read with git's own setting for hiding untracked files overridden (r1 F5), or has files git was told not to check (assume-unchanged, skip-worktree), whose edits `git status` does not show (r2 F5) | `review`; `remove` always refuses it. Git refuses the first two itself; it removed a worktree with an edited assume-unchanged file unasked (section 3), so the script's own refusal is the only one there |
| W6 | Has commits that no branch, tag or remote-tracking ref reaches, at its `HEAD` or in its own `HEAD` reflog, which is removed with it (r2 F6) | `review`; `remove` always refuses it |
| W7 | Has commits that no remote-tracking ref holds, or the repository has no remote. The scan does not fetch, so this is what the last fetch saw, and the evidence says so (r1 F5) | `review` |
| W8 | Its last git activity is newer than `min_age_days` | `review` |
| W9 | Holds any file git ignores (D8) | `review`, with the paths, their sizes, and the kind the hand-off script gives each where it is installed. A kind is a hint for the owner, never a reason for `safe`: the hand-off script calls a path `rebuild` by its name alone (r1 F1) |
| W10 | None of the above | `safe` |

W5 and W6 are looked at for every worktree that exists, whatever row gave its tier,
and for W1 the registration's `HEAD` and reflog are put to W6's test: they are what
`remove` refuses outright (r1 F9). W1's row also says that the registration's index
goes with it, which cannot be inspected without the folder (r2 F6).

*Amended at the close (close A1, A3).* Under W9 as approved, a registered worktree is
not counted as an ignored file of the worktree it sits in (r1 F1), so a worktree whose
only ignored path was another registered worktree reached W10, and phase 1's spec made
it `safe`. `git worktree remove` on such a worktree exited 0 and deleted the nested one
with its modified and untracked files (`002-phase-1.md`, refuted premises; round
`phase-1-r1` F1). Ruled by the owner, 2026-12-04, "review + blocked". A worktree row is
**blocked**, so `remove` refuses it whatever is passed and whatever its tier, when any
of these holds: it holds another registered worktree; an ignored folder in it holds a
git repository (round `phase-2-r1` F6) or could not be walked to the end; its own walk
was stopped by the file limit (close-r1 F2); git could not answer `status`, `ls-files`
or the reflog for it (F7); its registration could not be read (W1); its index is split
and was not read; and W5 and W6 as above. The tier is still the table's: a live or
locked worktree stays `keep` (W2, W3), and one with a split index is `review` before
W2 is read. A worktree whose walk did not reach the end is `review` (as S5) when no
earlier row, W2 to W4, gives its tier. A failed
`git remote` or `rev-list --not --remotes` leaves W7's `review` without a block: W6 has
already shown every commit on some ref (close-r1 F5). The table's rows are kept as
approved; this paragraph governs where they differ.

The scan never deletes a branch and gives no advice about one: a worktree row names
its branch, and what becomes of the branch is the owner's (r2 F13; the first draft
promised a printed `git branch -d` command, which no part of the spec produced).

**Scratch** (one row per entry; entries under `min_mb` are gathered into one row per
folder and tier, which lists its members):

| # | The entry | Tier |
|---|---|---|
| S1 | Is itself a link, a socket, a pipe or a device, or another user owns it | Not a row |
| S2 | Holds the working directory of a running process | `keep` |
| S3 | Holds a socket or a pipe (a running service's endpoint) | `keep` |
| S4 | Liveness is unknown | `review` |
| S5 | The walk was cut short, so its size and age are lower bounds | `review` |
| S6 | Is or holds a git repository | `review`. When the entry itself is a checkout, `remove` always refuses it: it may be a worktree of a repository the scan did not find (r2 F2) |
| S7 | Its newest file is newer than `min_age_days` (default 7, D7) | `review` |
| S8 | None of the above, and it is directly in an agent's own scratch folder | `safe` (D6) |
| S9 | None of the above, anywhere else in the temp folder or in a `scratch_dirs` folder | `review`: old and unused, and nothing shows it can be thrown away (D6) (r1 F2) |

A scanned folder that is a link, or is reached through one, is not read (r2 F10).

*Amended at the close (close A3).* S5's `review` is also **blocked** when the walk was
stopped by the file limit: what lies beyond was never measured, and an unlink of the
entry would reach it (round `phase-2-r1` F5). The same holds for an X3 path, which is
left out of the build-output row. S6's checkout case was already blocked. An X1 folder
that is, or holds, a git repository is blocked too: git, not a cache tool or an unlink,
removes a checkout (close-r1 F8). So is an X1 folder whose walk did not reach the end,
whichever tool or unlink would clean it, since what the walk never reached could be a
repository (close-r2 F1).

**History** (D10). One row per agent and place, always `review`. The row says how many
sessions there are and how large, and how many of them were last written more than
`history_age_days` ago (default 30) and how large those are. A session is a regular
file whose name has the form the script's table gives for that agent, at the depth the
table gives, with the folder of the same name beside it where the agent keeps one.
Anything else in the folder (Claude Code's `memory/`, a note, a folder of other
material) is not a session, is not counted and is never removed (r1 F7). The row lists
each older session, so that `remove` can tell the same file from another (r1 F9).

**Caches** (D11).

| # | The thing | Tier |
|---|---|---|
| X1 | A package tool's cache, at the path the tool reports where asking writes nothing (`uv cache dir`, `pip cache dir`, `brew --cache`); npm's at its documented place, since asking npm writes (r1 F4) | `safe`, by the tool's own command where that removes the cache and nothing else (`uv cache clean`, `pip cache purge`). Homebrew's and npm's caches are removed by unlinking the folder the row shows: `brew cleanup` also removes old versions of installed formulae (r1 F8), and `npm cache clean` cleans whichever folder npm is configured for (r2 F3). `keep` while a process sits in the folder; `review` when liveness is unknown, when the folder could not be measured whole, or when it holds a git repository (r2 F2, F4) |
| X2 | The tool is not on `PATH`, or reports no folder that exists | Not a row |
| X3 | In a scanned checkout, the ignored paths the hand-off script calls `rebuild` (environments, dependency folders, build output), as one row per checkout. A path that is another registered worktree or holds one is left out, and so is `.git` (r1 F1, r2 F1) | `review`, with the paths and their sizes; `keep` while the checkout is live. Without the hand-off script: no row |

**What the skill tells the agent** (the text is written in the phases; this is its
contract):

1. Run `scan` and read the rows, not only the totals.
2. Show the owner one table per tier: size, path, evidence, what removal does.
3. Ask for approval one group at a time: `safe` first, then `review` rows one by one.
   Approval for one group does not carry to the next.
4. Remove with `remove`, passing the ids the owner approved. Report the free space
   before and after from the command's own output.
5. Never remove by hand what `remove` refused. Say why it refused.

## 3. Dependencies and artifact homes

### Baseline, observed on 2026-12-04

Observed on the owner's Mac (macOS, Darwin 25.6.0, git 2.53.0, `/usr/sbin/lsof`
present), with `du`, `ls`, `find` and `git worktree list`. Nothing was changed.

| What | Observed |
|---|---|
| The data volume | 93 GiB free of 1.8 TiB, 95% used |
| The shared temp folder (`/private/tmp`) | 71 GB in 1,642 entries |
| Claude Code's scratch folder in it (`claude-501/`) | 18 GB in 3,590 entries, 1,734 of them single small `.json` files |
| How entries in the temp folder are named | By the task. None of the 40 most common name patterns names a coding agent (S0.5) |
| Claude Code's session history (`~/.claude/projects/`) | 9.9 GB in 1,977 project folders; 2,352 session files, 126 of them last written more than 30 days ago; a project folder also holds a `memory/` folder |
| Codex worktrees (`~/.codex/worktrees/`) | 7.9 GB in 32 entries; some entries hold only a marker file and no checkout |
| Codex session history (`~/.codex/sessions/`, `archived_sessions/`) | 2.9 GB and 458 MB |
| Gemini (`~/.gemini/tmp/`) | 161 MB in 151 project folders, each with `chats/` and `logs` |
| dev-tools' own worktrees | 5: the main checkout and 4 under `.claude/worktrees/`, one of them detached |
| The per-user temp folder (`$TMPDIR`) | Holds other applications' state; the Codex entries seen there hold a socket |

Observed on the same machine while reproducing the round 1 findings, in a scratch
folder with a home of its own (r1):

| What | Observed |
|---|---|
| `git status --porcelain` on a checkout whose index is stale | Rewrote `.git/index` (its modification time changed). `git --no-optional-locks status --porcelain` did not |
| `git -c status.showUntrackedFiles=no status --porcelain` with an untracked file | Printed nothing. With `--untracked-files=normal` added it printed the file |
| `git worktree prune -h` | Options `-n`, `-v`, `--expire`; no path |
| `git worktree remove <path>` for a worktree whose folder was deleted, with a second such worktree in the repository | Exited 0, dropped that registration, left the other |
| `npm config get cache` with an empty home | Printed `<home>/.npm` and created `.npm/_logs/<a log file>`. With `--logs-max=0` it still created `.npm` |
| `uv cache dir`, `brew --cache` with an empty home | Printed a path and created nothing |
| `brew cleanup --help` | "remove old versions of installed formulae" |
| The files in the session folders | Claude Code: `<uuid>.jsonl`, with `<uuid>/`, `memory/` and other `.json` files beside them. Codex: `rollout-<time>-<uuid>.jsonl` and `.jsonl.zst`. Gemini: `chats/session-<time>-<id>.json` and `.jsonl` |
| The main checkout's ignored paths | `.claude/worktrees/` is one ignored path, and the hand-off script calls it `rebuild` |
| A file marked `git update-index --assume-unchanged`, then edited (r2) | `git status --porcelain` printed nothing; `git ls-files -v` tagged it `h` (`s` once also skip-worktree); `git worktree remove` exited 0 and the edit was gone |
| A detached worktree that committed, then reset to a pushed commit (r2) | `git rev-list --count HEAD --not --branches --tags --remotes` printed 0; the same over the commits of `git reflog show --format=%H HEAD` printed 1 |
| Where `git` is on this machine (r2) | In one folder with `uv`, `brew` and `npm` |

Not observed, and so inherited claims: where the same agents keep these folders on
Linux; whether Claude Code removes old sessions by itself (Q1); whether `pip cache dir`
writes (`pip` is not on this machine's `PATH`). The cleaning commands for package
caches were not run for this plan.

### What exists already

- **`handoff.notes`** (`skills/dev-handoff/scripts/handoff.py`): `ignored_inventory`
  sorts the files git ignores in a checkout into kinds (`carry`, `rebuild`, `key`,
  `old`, `large`), from `git ls-files --others --ignored`, a table of rebuildable names
  and the project's `rebuild_paths` setting. `handoff.py ignored --all --json` prints
  it. Rows W9 and X3 use it by running it, not by a second table (D8). It reports a
  `rebuild` path without a size, so the scan measures sizes itself. Its kinds answer
  "should a hand-off copy this", by name: `.claude/worktrees/` and any `build/` folder
  are `rebuild` whatever they hold. So a kind is shown to the owner and never makes a
  row `safe` (r1 F1).
- **Each script's settings loader** (`load_settings` in `handoff.py`, `review_tool.py`,
  `components_index.py`): the same shape in each standalone script. `disk_cleanup.py`
  follows it: unknown keys and wrong types exit 2.
- **Nothing** lists worktrees, reads process working directories, measures a folder or
  removes one: six recorded searches and a `git grep` for `worktree`, `lsof`, `/proc/`
  and `rmtree` found only `sync.py`'s removal of its own temporary folder.

### What the code depends on

The standard library, `git`, and `lsof` or `/proc` for liveness. `handoff.py` when it
is installed beside the skill, for the kinds of ignored files; without it W9 lists the
ignored files without a kind and there is no X3 row. A package tool only for its own
cache row.

### Artifact homes

| Artifact | Home |
|---|---|
| Plan, specs, review rounds | `.planning/milestones/disk-cleanup/notes/` |
| Records | `.planning/milestones/disk-cleanup/NNN-<scope>.md` |
| The skill | `skills/disk-cleanup/SKILL.md`, `skills/disk-cleanup/agents/openai.yaml` |
| The script | `skills/disk-cleanup/scripts/disk_cleanup.py` |
| Its tests | `tests/test_disk_cleanup.py`, every fixture under `tmp_path` |
| The component entry | `.devtools/components/`, a new area "Cleaning up after agents" |
| Delivery | `devtools/build_plugins.py` (both plugins, and the path rewrite), `examples/*.devtools.toml`, `plugins/` (generated) |
| Pages | `README.md`, `docs/contribute.html`, `docs/adopt.html`, `docs/cleanup.html` |

### Phase dependencies

| Phase | Depends on |
|---|---|
| 1 (the scan, and the skill that reports) | the plan gate |
| 2 (the removal, the page, the rehearsal) | phase 1's rows: `remove` re-judges with phase 1's functions |
| Close | phase 2 |

## 4. Phases, deliverables, named criteria and inherited residuals

### Phase 1: the scan, and a skill that reports

*Outcome:* in a project that takes the skill, an agent can say what is on the disk, in
tiers, with the evidence for each row. Nothing is removed by the script.

*Deliverables:*

- `skills/disk-cleanup/scripts/disk_cleanup.py` with `scan`: the rows, the report, the
  JSON file, the settings;
- `skills/disk-cleanup/SKILL.md` and `agents/openai.yaml`: scan, read, recommend. For
  removal it names `git worktree remove <path>` for a `safe` worktree row and the
  tool's command for a uv or pip row, and says that every other row is reported only
  until `remove` exists (P1-D3 of the spec) (r2 F13);
- `tests/test_disk_cleanup.py`;
- `devtools/build_plugins.py`, both example configs, `plugins/` rebuilt;
- the component entry, and `.devtools/components/` regenerated;
- `README.md`, `docs/contribute.html` and `docs/adopt.html`: the skill is named where
  the shipped skills are listed.

*Criteria:*

- P1.1. Every row of the worktree table, W1 to W10, has a fixture worktree that gets
  the tier the table gives, and the main checkout is no row.
- P1.2. Every row of the scratch table, S1 to S9, has a fixture entry that gets the
  tier the table gives; entries under `min_mb` are one row that lists its members.
- P1.3. A history row counts the sessions and the older sessions of a fixture home for
  each of the three agents, and counts nothing else in those folders.
- P1.4. Cache rows X1 to X3, with stub tools on a `PATH` of the test's own that holds
  no folder of the host (r2 F11).
- P1.5. Liveness: the real probe reports the working directory of a process the test
  starts; with no probe, or one that could not read one of the user's processes, no row
  that needs liveness is `safe` (S0.4).
- P1.6. The scan changes nothing (C1, S0.1), and reads nothing outside the machine it
  was given (C3).
- P1.7. `--json` holds the rows the report prints, with the fields of the phase 1 spec;
  ids are unique in a report, and a row lists the identity of each path it would remove
  (r1 F9, F10).
- P1.8. A settings file with an unknown key or a wrong type exits 2.
- P1.9. Both plugins and both examples deliver the skill, and it meets the skill rules
  (C5).

*Spec:* `notes/phase-1-spec.md` (draft). (At the close: approved 2026-12-04; record
`002-phase-1.md`.)

### Phase 2: the removal, the page and the rehearsal

*Outcome:* an approved row is removed by the tool that owns it, after being judged
again, and the owner sees what was freed.

*Deliverables (an outline until phase 1 is recorded):*

- `remove` in `disk_cleanup.py`: reads the plan file, re-judges each named row, acts by
  kind (S0.2), reports per row and the free space before and after;
- the skill's section on acting, and the approval rule;
- `docs/cleanup.html`, with captures from a fixture machine (D13) that a test builds
  and compares with the page (r1 F13), and the page's link in each page's navigation;
- the rehearsal on the owner's machine (C7), in the phase record.

*Criteria:*

- P2.1. Without `--yes` nothing is removed and the command says what would be.
- P2.2. A `safe` row is removed when named. A `review` row is removed only when it is
  also in `--reviewed`. A `keep` row is refused.
- P2.3. A row whose tier or facts changed since the scan is refused, with a test for
  each fact that can change: a process moved in, a file was modified, a commit was
  made, an ignored file appeared or was replaced, the entry or one listed member or
  session was replaced by another at the same path, a file under a member was replaced
  by one of the same size (the member's digest) (S0.3) (r2 F9). A uv or pip row is
  cleaned by its tool whatever the cache holds by then: its contents change with every
  use, so the row is held to its folder's identity and its tier only. A plan file with a version it does not
  know, or with one id on two rows, is refused whole with exit 2 (r1 F9, F10).
- P2.4. A worktree is removed by `git worktree remove <path>` with no `--force`, a
  missing one included; `git worktree prune` is never run; W5 and W6 are refused
  whatever is passed, also when another row gave the tier; no branch is deleted
  (r1 F3, F9).
- P2.5. A cache is cleaned by its tool's command, with a time limit, or for Homebrew by
  unlinking the folder the row shows; a path is unlinked only when it is inside a
  folder the machine and the settings give (not one the plan file names), is no link,
  is reached through no link, also between the last look and the unlink (r2 F10), and
  the user owns it; a history row removes only the sessions it listed that are
  still the same files and still older than the cut (r1 F8, F9).
- P2.6. The command prints the free space before and after, and the exit is 1 when any
  named row was refused.
- P2.7. The rehearsal (C7).

*Spec:* written when phase 1 is recorded. (At the close: `notes/phase-2-spec.md`,
approved 2026-12-04; record `003-phase-2.md`.)

### Close

The close review (the review helper with `--subject close`), the question sweep, plan
repairs and the close record (C8).

**Inherited residuals:** none. No earlier milestone assigns this one anything.
`duplication-audit` (closed) makes a second implementation of an existing capability a
review finding, which D8 answers.

## 5. Documentation, skill and compatibility surfaces

| Surface | Phase | Note |
|---|---|---|
| A new unit, `skills/disk-cleanup` | 1 | A project that syncs and does not take it is told once that the unit is new (`sync-reports`), and can add it to `declined` |
| Both plugins | 1 | `PLUGINS` in `build_plugins.py` gains the skill twice, and the rewrite that turns `.claude/skills/<name>` into `${CLAUDE_PLUGIN_ROOT}/skills/<name>` gains the name. Both plugin descriptions name the skill |
| The plugin version | 1, 2 | `release_plugins.py status` first. If the version in the tree is already unreleased (it is today: 0.1.33 in the tree, 0.1.25 released), `build_plugins.py` rebuilds and the version stays; otherwise `release_plugins.py bump`. The owner tags |
| Both example configs | 1 | One `[[sync]]` entry each, with the settings table. `tests/test_plugins.py` holds the examples and the plugins to the same list |
| `disk_cleanup.settings.json` | 1 | New. Keys: `repo_dirs`, `scratch_dirs`, `min_age_days`, `history_age_days`, `min_mb`. Every key optional |
| The JSON report | 1 | New, with `"version": 1`. `remove` refuses a version it does not know |
| Both agents | 1, 2 | The skill names its script by the synced path; the build rewrites it for a plugin, and the plugin header says what Codex puts in place of `${CLAUDE_PLUGIN_ROOT}`. `agents/openai.yaml` gives Codex its display name and prompt |
| `README.md`, `docs/contribute.html`, `docs/adopt.html` | 1 | The lists of what ships |
| `docs/cleanup.html` and the navigation of the ten pages | 2 | New page (D13) |
| The owner's personal `disk-cleanup` skill | none | Outside this repository. With the plugin installed, two skills answer "free space" on the owner's machine (Q4) |

## 6. Risks and required controls

| Risk | Control |
|---|---|
| K1. The scan calls something `safe` that held unique work | Only three kinds of thing can be `safe`: a package cache, an entry in an agent's own scratch folder, and a worktree that is clean, on a remote-tracking ref, not live, not recent and without one ignored file. Everything else that is old and unused is `review` (r1 F1, F2); S0.4; the phase review's standing check tries inputs the fixtures lack |
| K2. A test, or a bug under test, deletes the developer's files | S0.7 and C3: the machine is a parameter; phase 2's unlink refuses a path outside the scanned folders it was given, and a test hands it one |
| K3. A path changes between the scan and the removal | S0.3, P2.3; an entry is identified by its device and file number as well as its path |
| K4. A process uses a temp entry without sitting in it (open files, a socket), or another user's process sits in it | S3 keeps any entry that holds a socket or a pipe; S6 keeps recent entries in `review`. An old entry with only an open regular file, and a process of another user, are not detected: stated boundaries. One of the user's own processes that cannot be read makes liveness unknown where the probe can tell (`/proc`); `lsof` that exits 0 is taken whole (r1 F6, r2 F8) |
| K5. Liveness cannot be read on some machine | S0.4 and P1.5 |
| K6. The walk of a very large temp folder takes minutes | One walk gives size, age and file kinds; a cap per entry makes the row `review` (S5); the record states the time the real scan took |
| K7. Where agents keep things changes with their versions, and differs on Linux | The places are one table (S0.5), each row marked observed or inherited; a place that is absent gives no row; `scratch_dirs` lets a project add one. Q2 |
| K8. A capture on the public site shows the owner's paths and project names | D13: captures come from a fixture machine |
| K9. The owner's personal skill and the shared one both answer the same request | The shared description says what it covers; Q4 |
| K10. The skill is released with `scan` and no `remove` | A release is the owner's tag. The phase 1 text says plainly what it does not do yet |
| K11. `handoff.py` is not installed beside the skill | W9 does not depend on it: any ignored file makes the row `review`, with or without a kind. X3 has no row |
| K13. A git checkout is unlinked as scratch or inside a cache, past git's refusals | Scratch row S6 and the same test for a cache folder; a folder reached through a link is not read (r2 F2, F10) |
| K14. The scan makes a tool write: a file-system monitor, a log the user configured | Every git command turns the monitor off for itself; a tool configured to log writes its log, a stated boundary (r2 F7) |
| K12. Approving one row removes more than the row shows | S0.2: each action's reach is the row's path or the paths it lists. `git worktree prune` and `brew cleanup` are not run (r1 F3, F8) |

## 7. Out of scope

- Anything the personal skill does for one machine: Google Drive, conference data,
  Colima and Docker disks, model caches.
- `git gc`, and anything inside `.git/objects`.
- Deleting branches, forcing a worktree's removal, and removing a main checkout.
- The per-user temp folder, `~/Downloads`, application caches, the trash.
- Windows.
- Changing an agent's own retention settings.
- Editing the owner's personal skill.
- A scheduled or unattended cleanup: every removal follows an approval in the session.

## 8. Execution, approval and review protocol

- **Workflow.** `process-milestone disk-cleanup`, phase by phase with `process-phase`.
  `auto=false` (D14): the plan gate, each spec's owner gate and the close stop for the
  owner.
- **Branches** (D12). Phase 1 on `claude/disk-cleanup-skill-f083a2`, where this plan
  is, after taking `main` (the branch is one merge commit behind `f945318`). Phase 2 on
  a branch cut from phase 1's tip. One pull request per phase. The plan and the
  planning files go in with phase 1's.
- **Reviews.** The review helper (`review_tool.py`) with Codex as reviewer: `--subject
  plan` before the plan gate, `--subject phase` over each phase's diff, `--subject
  close` at the close. Rounds follow `review-convergence.md`. Repaired bytes are
  unreviewed until a later round reads them.
- **Review budget for this plan.** At most two rounds.
- **Records.** `001-plan.md` at the plan gate, one per phase, and the close record.
- **Owner actions no delegation covers.** Merging each pull request; a release tag;
  anything posted to GitHub; approving the group removed in the rehearsal.

## 9. Per-phase verification story, expected results and affected consumers

Commands run from the repository root.

| Phase | Gate command | Expected | Affected consumers |
|---|---|---|---|
| 1 | `uv run --no-project --with pytest python -m pytest tests/test_disk_cleanup.py -q` | exits 0 | Projects that take the new skill |
| 1 | `uv run --no-project --with pytest python -m pytest tests/test_plugins.py tests/test_sync.py -q` | exits 0 | Every plugin user and every project that syncs: a new unit is listed |
| 1 | `python3 devtools/build_plugins.py --check` | exits 0 | Plugin users |
| 1 | `python3 plugins/dvt-milestone/skills/components/scripts/components_index.py --check --strict` | exits 0 | dev-tools' own sessions |
| 1 | `python3 skills/commit-checks/scripts/check.py --range origin/main..HEAD` | exits 0 | The pull request's check |
| 1 | By hand, on the owner's machine: `python3 skills/disk-cleanup/scripts/disk_cleanup.py scan --json "$SCRATCH/scan.json"`, with `du -sk /private/tmp` beside it | Exits 0. The record holds the totals per tier and kind (no paths), the time the scan took, and the scratch rows' sum against `du`'s figure | The owner, who reads them |
| 2 | The first five commands of phase 1 | exit 0 each | Same |
| 2 | By hand, on the owner's machine, with `$IDS` the ids of the one group the owner approved from that report and `$REVIEWED` those of them that are `review` rows (r1 F13): `python3 skills/disk-cleanup/scripts/disk_cleanup.py scan --json "$SCRATCH/rehearsal.json"`, then `python3 skills/disk-cleanup/scripts/disk_cleanup.py remove --plan "$SCRATCH/rehearsal.json" --ids "$IDS" --reviewed "$REVIEWED"`, then the same with `--yes` | The scan exits 0 and writes a new report. The dry run names what would go and removes nothing. The real run exits 0, reports each named row removed and prints the free space before and after. A run that refuses a row exits 1 and is not the rehearsal: C7 needs the approved group removed (r2 F14). `--reviewed` is left off when the group holds no `review` row | The owner |
| 2 | `uv run --no-project --with pytest python -m pytest tests/test_disk_cleanup.py -q -k capture` | exits 0: the page's captures are what the command prints on the fixture machine, whose clock and free space are fixed and whose ids do not depend on where it is built (spec T55) (r2 F15) | Readers of the site |

The fixture machines of the tests are the falsifiable end-to-end result for each tier
table; the by-hand runs show the same code on a real disk.

## 10. Owner decisions and open questions

### Decisions for the plan gate

All ruled. D1 and D2 by the owner before the gate; D3 to D14 by the owner at the plan
gate, 2026-12-04, each as proposed (`001-plan.md`).

| # | Question | Readings and their cost | Ruling |
|---|---|---|---|
| D1 | The lane | Ruled by the owner, 2026-12-04: "Milestone (Recommended)" (o) | Ruled |
| D2 | The scope | Ruled by the owner, 2026-12-04: worktrees, scratch folders, session history, package and build caches (o) | Ruled |
| D3 | The skill's name | **`disk-cleanup`:** the owner's word; on the owner's machine it is also the personal skill's name, so a synced copy in a project would stand in for the personal one there (Q4). **`dev-cleanup`:** beside `dev-handoff` and `dev-takeover`, and no clash; a name nobody asked for | Ruled: `disk-cleanup` (o) |
| D4 | Who gets it | **Both plugins and both examples,** as `handle-issue` and the hand-off skills: it serves either workflow. **The milestone plugin only:** a phase project never hears of it | Ruled: both (o) |
| D5 | Which repositories a scan reads | **The current repository, those that own a checkout in a known worktree folder, and those under `--repos` or `repo_dirs`:** finds an agent's worktrees for any project, through git. **The current repository only:** a scan per project, and Codex's worktrees for other projects are never seen | Ruled: the wider reading (o) |
| D6 | Scratch in the shared temp folder (proposal changed by r1 F2; the first proposal was "every entry the user owns, `safe` when old and unused") | **Every entry the user owns is listed; an old, unused one is `safe` only in an agent's own scratch folder, and `review` anywhere else:** the 53 GB that carry no agent's name are reported and can be removed, each row named with `--reviewed` after the owner has looked; nothing is `safe` on age alone. Round 2 (F4) says a folder proves nothing either: a file someone saved only in Claude's scratch folder eight days ago is `safe` under this reading and is lost. This reading takes that folder at its purpose. **Nothing in any scratch folder is ever `safe`:** no file is lost unseen; the 18 GB there take a `--reviewed` id per row, small entries gathered. **`safe` when old and unused, anywhere in the temp folder:** one approval frees the most; the only copy of a patch saved in `/tmp` eight days ago goes with it. **Only the agents' own folders are listed:** most of the space is never reported | Ruled: listed everywhere, `safe` only in an agent's own scratch folder (o) |
| D7 | How old a scratch entry or a worktree must be before it can be `safe` | **7 days:** work left over a weekend or a short absence stays in `review`; space comes back later. **3 days:** the personal skill's figure; more is `safe` sooner, and a Friday's scratch is `safe` on Monday. The setting `min_age_days` changes it either way | Ruled: 7 (o) |
| D8 | Ignored files in a worktree (proposal changed by r1 F1; the first proposal let a worktree be `safe` when the hand-off script called all its ignored files `rebuild`) | **Any ignored file makes the worktree `review`; `handoff.py ignored --json` supplies a kind for each as a hint:** a file kept in an ignored `build/` folder is seen before it is lost; a worktree in which tests ran (`__pycache__/`) is `review`, removable with `--reviewed`. **`rebuild` is enough for `safe`:** more worktrees are `safe`; the kind is given by name alone. **A table of its own:** no dependency, and a second implementation of the same knowledge | Ruled: any ignored file is `review`; the kind is a hint (o) |
| D9 | What `remove` does with a `review` row | **Removes it only with `--reviewed`, and never against the owning tool:** a worktree with modified or untracked files cannot be removed by the script at all. **Never removes a `review` row:** the owner does those by hand, with no second look | Ruled: with `--reviewed` (o) |
| D10 | Session history | **One `review` row per agent and place, with an age cut; only sessions are counted or removed:** the owner sees how much is old. **Per session rows:** thousands of rows. **Report only, never removed:** the script cannot free that space | Ruled: one row, with a cut of 30 days (o) |
| D11 | Caches (proposal changed by r1 F4 and F8 for npm and Homebrew) | **A tool's cache at the path the tool reports, cleaned by the tool, with the exceptions the observations force: npm's folder is taken from its documented place because asking npm writes, and npm's and Homebrew's folders are unlinked because their own commands can reach beyond the folder shown (r2 F3). Build output in a checkout is always `review`:** an environment in use is not removed unseen. **Known paths, removed by the script, for every tool:** works without the tool, and skips its locks | Ruled: by the tool, with the exceptions (o) |
| D12 | Pull requests | **One per phase:** the scan is reviewed and merged before anything can delete. **One for both:** one merge, and a larger diff | Ruled: one per phase (o) |
| D13 | The site | **A new page, `docs/cleanup.html`, in phase 2, with captures from a fixture machine:** the page shows scan and removal together, and no capture shows the owner's disk. **A section of an existing page:** no navigation change, and no page fits it | Ruled: a new page in phase 2 (o) |
| D14 | `auto` | **`auto=false`:** the owner rules the plan, each spec and the close. **`auto=true`:** those three are delegated; the rehearsal's removal still is not | Ruled: `auto=false` (o) |

### Open questions (carried to the close sweep)

- Q1. Does Claude Code remove old sessions by itself, and by which setting? 126 of
  2,352 session files here are older than 30 days, which suggests it does. If so, the
  history row should name that setting before any removal. To be read from the tool's
  documentation in phase 1. *Answered (close A4):* Claude Code deletes transcripts older
  than its `cleanupPeriodDays` setting, 30 days by default, and the `claude` history
  row's evidence names it (phase 1 spec I7, `002-phase-1.md`).
- Q2. Where the three agents keep scratch, history and worktrees on Linux. Only a Mac
  was observed. The fixtures do not depend on it; the table rows for Linux are marked
  inherited until someone runs the scan there.
- Q3. An old temp entry that a process holds open without sitting in it, and without a
  socket (K4). Is the age rule enough?
- Q4. The owner's personal skill has the same name and answers the same request.
  Should it become the Mac-only additions, run after the shared scan? It is the
  owner's file, outside this repository.

### Obligation-to-phase map

| Obligation (source) | Phase and gate |
|---|---|
| A skill that helps clean the disk: worktrees, temp agent files (owner) | 1 and 2 |
| Worktrees, removable only when clean, pushed and not live (owner, D2) | 1: P1.1, W2 to W7; 2: P2.4 |
| Agent scratch folders (owner, D2) | 1: P1.2; 2: P2.5 |
| Session history, always a review item (owner, D2) | 1: P1.3; 2: P2.2, P2.5 |
| Package and build caches (owner, D2) | 1: P1.4; 2: P2.5 |
| Scan first; act on approval per group (personal skill) | 1: P1.6; 2: P2.1, P2.2; the skill text |
| Ignored files in a worktree are lost with it (personal skill) | 1: W9 |
| An approval reaches what the row shows and no more (r1 F3, F8) | 1: the row's `action`; 2: P2.4, P2.5 |
| Old and unused is not disposable (r1 F2) | 1: S7, S8 |
| Measure before and after (personal skill) | 2: P2.6, C7 |
| A script change comes with a test (standing rule) | 1, 2: `tests/test_disk_cleanup.py` |
| The plugins are rebuilt, and released under a new version (standing rule) | 1, 2: section 5, `build_plugins.py --check` |
| A wording change says what prompted it (standing rule) | 1, 2: new text; each rule in it cites the table row or the harvested lesson it states |
| Shared skills stay general (standing rule) | 1, 2: section 7; no path of the owner's machine in the skill |
| Both agents read the same file (standing rule) | 1: section 5, "Both agents" |
| Captures on the site are real output (standing rule) | 2: D13, C6 |
| The page that describes it is updated too (standing rule) | 1: the lists; 2: `docs/cleanup.html` |
| Search before a new module, and record the decision (`.devtools/project.md`, `require_search`) | 1: the spec's reuse table and its receipts |
| The component index stays current (`.devtools/project.md`, "Gates") | 1, 2: C4 |
