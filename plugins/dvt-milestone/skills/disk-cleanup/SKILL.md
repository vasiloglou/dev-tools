---
name: disk-cleanup
description: Finds what coding agents (Claude Code, Codex, Gemini) leave on any machine's disk -- git worktrees, scratch folders in the temp directory, session history, package caches and build output -- and reports each in a tier, safe, review or keep, with the evidence for it. The scan reads and changes nothing. Use when the disk is full or nearly full, or when asked to free space, clean up after agents, or find stale worktrees, temp folders or caches. Removes nothing itself yet; it names the command for the rows a tool already removes safely.
---

> **Installed from the `dvt-milestone` plugin.** This copy is shared by every project, so the project's own files live in the project: its rules for these skills in `.devtools/project.md`, and each script's settings in `.devtools/<script>.settings.json` (the same keys a synced copy keeps beside the script; a missing file means the defaults). The scripts are under `${CLAUDE_PLUGIN_ROOT}/skills/` and are run from the project root. `${CLAUDE_PLUGIN_ROOT}` is the plugin's folder, two levels above this file (`<plugin>/skills/<skill>/SKILL.md`): Claude Code fills it in, Codex leaves it empty, so under Codex write that folder's path in its place. The planning folder is `.planning`.

# Clean up what coding agents leave on the disk

Agents leave worktrees, scratch folders, session history and caches behind, and
some of it is the only copy of work. This skill finds all of it, says what each
item is and why it is or is not safe to remove, and leaves the choice to the user.

**This version removes nothing.** The script has one command, `scan`, which only
reads. Removal comes in a later release. Until then a few rows name a command the
user can run (step 5); every other row waits.

What the scan cannot see, so a `safe` row is never a promise:

- A process that uses a temp entry without sitting in it -- an open regular file
  in an old entry -- or a process of another user. An entry that holds a socket
  or a pipe is `keep`, and a recent one is `review`.
- A tool configured to write a log: the scan asks `uv`, `pip` and `brew` where
  their caches are, and a tool set to log writes its log. Every git command the
  scan runs turns git's file-system monitor off for itself.

The script is `${CLAUDE_PLUGIN_ROOT}/skills/disk-cleanup/scripts/disk_cleanup.py`, run with
`python3` from the project root; below, `<tool>` is that script. It needs only
Python and git.

## What was asked

| Said | Flag | Default | Meaning |
|---|---|---|---|
| some kinds only | `--kinds` | `worktree,scratch,history,cache` | the kinds to scan, comma-separated |
| more repositories | `--repos DIR` | none | a folder whose direct children are repositories; repeatable |
| keep the report | `--json FILE` | none | also write the report, version 1, as JSON |

All of it can be said in plain words ("just the worktrees", "also look in
~/src"). With nothing said, scan every kind.

## Procedure

1. **Scan.**

   ```bash
   python3 <tool> scan --json "$SCRATCH/disk-scan.json"
   ```

   `$SCRATCH` is a temp folder of your own, not the project. The scan prints the
   free space, how it judged which folders are in use (`lsof`, `/proc`, or
   `unknown`), then one table per tier: id, size, kind, path, evidence. Exit 2 is
   a usage error or a settings file the script cannot use; it names the problem.
   A large temp folder can take minutes: say so before you start.

2. **Read the rows.** Each row has a kind and a tier.

   | Kind | What it is | `safe` only when |
   |---|---|---|
   | `worktree` | a git worktree of a scanned repository, the main checkout never | clean, every commit on a remote-tracking ref, not in use, no git activity for `min_age_days`, no ignored file, no other worktree inside it |
   | `scratch` | a direct child of the temp folder, of an agent's own scratch folder or of a `scratch_dirs` folder, or a folder in a worktree folder that is no checkout | in an agent's own scratch folder, old, not in use, no git repository, no socket or pipe |
   | `history` | one row per agent and place: its old sessions | never: always `review` |
   | `cache` | the cache of `uv`, `pip`, `npm` or Homebrew, or build output git ignores in a checkout | a package cache not in use; build output is always `review` |

   `review` means nothing shows it can go: the user decides from the evidence.
   `keep` means something shows it must stay: a process works in it, the worktree
   is locked, or it holds a socket or a pipe.
   When liveness is `unknown`, no worktree or scratch row is `safe`. Entries under
   `min_mb` are gathered into one row per folder and tier, with their paths as
   members.

3. **Show the user one table per tier**, as the script printed it, with the tier's
   total. Write paths under the home folder with `~`. Do not paste the evidence of
   a `review` row as advice: it is the reason the scan could not decide.

4. **Ask per group.** A group is one tier of one kind, or one row the user names.
   Ask "remove these?" once per group, never once for everything. A `review` row
   is asked about on its own, with its evidence. Never offer a `keep` row.

5. **Say what removal does for each kind** the user approved:

   | Row | What the user can run now |
   |---|---|
   | `worktree`, `safe` | `git -C <repository> worktree remove <path>`: git refuses only for a modified or untracked file, and deletes its ignored files without asking, so scan again just before; the branch and its commits stay |
   | `cache` of `uv` | `uv cache clean` |
   | `cache` of `pip` | `pip cache purge` |
   | anything else | nothing yet: it waits for the `remove` command of a later release |

   Run one only with the user's yes for that group, and run the command the row's
   `action.argv` shows, not one you build. Never remove a row's path with `rm`:
   the later `remove` checks each entry's identity before it unlinks, and a
   command by hand does not. A worktree removed by hand skips that second look.

6. **Report** what was removed, by row id and size, and the free space after.
   Scan again if the user wants the new totals.

## Settings

The project's settings are in
`.devtools/disk_cleanup.settings.json`. Every key is
optional; a key the script does not know, or a value of the wrong type, exits 2.

| Key | Default | Meaning |
|---|---|---|
| `repo_dirs` | `[]` | folders whose direct children are repositories to scan |
| `scratch_dirs` | `[]` | more folders whose direct children are scratch entries |
| `min_age_days` | `7` | a worktree or scratch entry changed more recently is `review` |
| `history_age_days` | `30` | a session older than this counts as old |
| `min_mb` | `1` | entries smaller than this are gathered into one row per folder |

The scan always reads the repository it runs in and those that own a checkout in
an agent's worktree folder (`.claude/worktrees`, `~/.codex/worktrees`).

## What this skill does not do

- Remove anything itself, in this version.
- Run `git worktree prune`, `brew cleanup` or `npm cache clean`: each reaches
  beyond the rows the user approved.
- Change an agent's own retention settings. Claude Code deletes its own sessions
  older than its `cleanupPeriodDays` setting (30 days by default); the history
  row says so.
- Read beyond the home folder, the temp folder, the repositories it scans, the
  folders `--repos` and the settings name, and the caches the tools report.
