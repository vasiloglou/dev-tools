---
name: disk-cleanup
description: Finds what coding agents (Claude Code, Codex, Gemini) leave on any machine's disk -- git worktrees, scratch folders in the temp directory, session history, package caches and build output -- and reports each in a tier, safe, review or keep, with the evidence for it. The scan reads and changes nothing. Use when the disk is full or nearly full, or when asked to free space, clean up after agents, or find stale worktrees, temp folders or caches. Removes only the rows the user approves, each judged again first, by the tool that owns it.
---

> **Installed from the `dvtm` plugin.** This copy is shared by every project, so the project's own files live in the project: its rules for these skills in `.devtools/project.md`, and each script's settings in `.devtools/<script>.settings.json` (the same keys a synced copy keeps beside the script; a missing file means the defaults). The scripts are under `${CLAUDE_PLUGIN_ROOT}/skills/` and are run from the project root. `${CLAUDE_PLUGIN_ROOT}` is the plugin's folder, two levels above this file (`<plugin>/skills/<skill>/SKILL.md`): Claude Code fills it in, Codex leaves it empty, so under Codex write that folder's path in its place. The planning folder is `.planning`.

# Clean up what coding agents leave on the disk

Agents leave worktrees, scratch folders, session history and caches behind, and
some of it is the only copy of work. This skill finds all of it, says what each
item is and why it is or is not safe to remove, and leaves the choice to the user.

The script has two commands. `disk_cleanup.py scan` only reads.
`disk_cleanup.py remove` removes the rows the user names, and only after it has
looked at each one again: a row whose tier or facts changed since the scan is
refused.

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

## After close

For a standalone cleanup request, start at [What was asked](#what-was-asked).
This section applies only to successful closes. The phase driver handles
each phase, including nested phases. The coordinator handles the milestone.
Skip blocked work and replays of earlier completions.

Before launching a scan in `auto=true` or unattended runs, use the current
client's effective permissions. Proceed only if the exact command is already
authorized without a prompt. A close grant alone does not cover the scanner.
If permission is missing or unknown, skip the scan, report why and continue.
Do not probe by running it, request approval or change permissions.

For manual runs or an authorized automatic scan, warn that a large temp
folder can take minutes. Run this read-only command once from the project root.

```bash
"${CLAUDE_PLUGIN_ROOT}/bin/dvt-python" "${CLAUDE_PLUGIN_ROOT}/skills/disk-cleanup/scripts/disk_cleanup.py" scan --kinds worktree,scratch
```

The scan can see other projects. In the private completion report, summarize
only rows you can tie to this run by their paths, with sizes and tiers.
Exclude mixed groups. If none qualify, say so. Keep paths and scan output
out of Git and public reports. If the scan fails, report the reason and
continue without changing the close result.

In `auto=true` or unattended runs, return to the workflow without a
cleanup prompt. A close never authorizes deletion. In manual mode, offer
cleanup only for eligible rows from this run. Exclude `keep` and blocked
rows, active or pending work, evidence and recovery files.

Never remove the development checkout or its recovery state. A local scan
cannot authorize cleanup on another host. For a remote runner, first verify
that required results are available on the development machine. Leave the
runner copy intact if it holds unique work or evidence. Apply the same
approval procedure on that host within the authorized run directory.

If the user requests removal, follow the procedure below. Include
`--kinds worktree,scratch` in the fresh scan with a private JSON plan.
Apply the same scope to the new rows before showing tables or forming
groups. Get approval per group and confirmation after the dry run.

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
   ${CLAUDE_PLUGIN_ROOT}/bin/dvt-python <tool> scan --json "$SCRATCH/disk-scan.json"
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
   | `cache` | the cache of `uv`, `pip`, `npm` or Homebrew, or build output git ignores in a checkout | a package cache not in use; build output never: it is `review`, or `keep` while a process works in the checkout |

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
   is asked about on its own, with its evidence. Never offer a `keep` row, or a row
   whose evidence says `blocked`: `remove` refuses both whatever is passed.

5. **Remove the group the user approved**, first as a dry run:

   ```bash
   ${CLAUDE_PLUGIN_ROOT}/bin/dvt-python <tool> remove --plan "$SCRATCH/disk-scan.json" --ids <the group's ids> --reviewed <its review ids>
   ```

   Leave `--reviewed` off when the group has no `review` row. Show the user what it
   prints: each row it would remove, and each it refuses with the reason. Then, only
   on the user's yes to that, run the same command with `--yes`. Approval of one
   group does not carry to the next.

   What `remove` does with each row it accepts:

   | Row | Removed by |
   |---|---|
   | `worktree` | `git worktree remove <path>`, never `--force` or `prune`. git refuses a modified or untracked file itself, and deletes its ignored files without asking. The branch and its commits stay |
   | `cache` of `uv`, of `pip` | `uv cache clean`, `pip cache purge`, stopped after ten minutes. pip removes only the files it knows as its own |
   | anything else | unlinked by the script: only the paths the row lists, inside the folder the scan found them in, reached through no link, and the same files the scan saw |

   A refused row: say why, from its line. Never remove by hand what `remove`
   refused, with `rm` or any other command. A row "changed since the scan" needs a
   new scan and a new approval.

6. **Report** from the command's own lines: each row removed, by id and size, and
   the free space before and after. Exit 1 means at least one row was refused;
   the others were still handled.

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

- Remove a row the user did not name, or one `remove` refused.
- Run `git worktree prune`, `brew cleanup` or `npm cache clean`, or delete a
  branch: each reaches beyond the rows the user approved.
- Change an agent's own retention settings. Claude Code deletes its own sessions
  older than its `cleanupPeriodDays` setting (30 days by default); the history
  row says so.
- Read beyond the home folder, the temp folder, the repositories it scans, the
  folders `--repos` and the settings name, and the caches the tools report.
