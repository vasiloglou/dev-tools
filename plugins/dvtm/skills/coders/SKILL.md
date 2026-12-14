---
name: coders
description: Record who wrote a change, check commit attribution and show which coder wrote the lines in each file or component.
---

> **Installed from the `dvtm` plugin.** This copy is shared by every project, so the project's own files live in the project: its rules for these skills in `.devtools/project.md`, and each script's settings in `.devtools/<script>.settings.json` (the same keys a synced copy keeps beside the script; a missing file means the defaults). The scripts are under `${CLAUDE_PLUGIN_ROOT}/skills/` and are run from the project root. `${CLAUDE_PLUGIN_ROOT}` is the plugin's folder, two levels above this file (`<plugin>/skills/<skill>/SKILL.md`): Claude Code fills it in, Codex leaves it empty, so under Codex write that folder's path in its place. The planning folder is `.planning`.

A missed Stop followed by a missed submit can leave an old run open. Before every live implementation check require the trusted launcher to supply `DVT_CURRENT_TURN` independently for this prompt and to bind submit and stop to the same turn_id. This applies to Codex and Claude. If native events cannot provide that binding, stop mandatory work and arrange an authorized controller. Never infer a turn from session, clock or journal order. Keep `--runs` and `--completed` for historical diagnosis. Governed work also needs `governed.py enter` with the private binding and measured completion for that admitted run. An administrative prompt may report the measured run. Fresh implementation entry replaces the admission for this phase and activation across sessions, even if the new run fails.

# Name the coder

Use `${CLAUDE_PLUGIN_ROOT}/bin/dvt-python ${CLAUDE_PLUGIN_ROOT}/skills/coders/scripts/coders_tool.py` from the project root. The examples below abbreviate that command as `coders`.

Before committing counted files, take the trailer from `coders stamp`. The driving agent names the tool and model of its own session. Read the session model identifier in either harness. Ask the owner if it is unavailable. For acceptance tests from a delegated writer, name that writer's model. For work from the coder pool the supervisor uses the entry that wrote it.

```
coders stamp --tool TOOL --model MODEL
coders stamp --from-pool TOOL/ACCOUNT --model MODEL
coders stamp --from-pool TOOL/ACCOUNT --pool-model CONFIGURED_MODEL --model ACTUAL_MODEL
coders stamp --human
```

The tool/account and optional `--pool-model` select one pool entry locally. Set the selector when several models share one account. Antigravity CLI (`agy`), Qwen and Kimi are accepted tool names by default. Only the tool, model and optional effort and CLI version appear in the trailer. An explicit model or effort overrides the entry, including a switch to a stuck-task model. When the entry has no model, pass the one in the transcript or the literal `default` when the transcript gives none. Reports group all such defaults for a tool together. For a joint change, take one trailer per coder.

## Check a commit

`check --base BASE` checks counted changes reachable from HEAD after the base. `check --all` includes root commits. A conflict resolution or extra counted edit in a merge needs a trailer. Git 2.36 or later is required for two-parent merges. Reconstruction of an octopus merge uses a temporary clone. Exit 0 accepts the range, exit 1 identifies refused commits, and exit 2 reports a check that could not run.

For an ordinary task, run the stamp first. On success, commit the staged files with the printed line as the argument to `git commit --trailer`. Immediately run `check --base HEAD~1`. Repair a refused attribution while the commit is still HEAD.

For a record commit:

1. Stage the intended files by path. Write the complete commit message to a file, with the printed coder trailer and the closing `Record: PATH` line together in its last paragraph.
2. Run `coders check --base BASE --pending MESSAGE_FILE`. Quote the command and exit in the record. Stage the record last.
3. Commit using `git commit -F MESSAGE_FILE`. Run `coders check --base BASE` against the new HEAD before reporting completion. Repair a local refusal and repeat the check.

The gate verifies what the committer declares. Authorship remains the committer's statement.

## Count lines at HEAD

`coders who [PATH ...] [--by component|file|folder] [--json]` counts lines in regular text files. Git blame follows moves and whitespace changes where it can. The component map comes from the current working tree. Without an index the default grouping is by file. The same line can belong to a group of joint coders or joint components. It contributes one line to that group. An unmapped line is `unknown`. An opted-in historical co-author mapping is marked inferred. JSON output is an array. Diagnostics go to standard error.

## Project settings

Use `.devtools/coders_tool.settings.json` in the project. Each key is optional.

- `exclude` lists exact paths and directory prefixes ending in a slash. The defaults exclude .planning/, .devtools/components/ and docs/components/. Supply the full list when overriding it.
- `tools` lists tool names accepted in addition to the special trailer `human`.
- `coauthor_map` maps the display name of a historical Git co-author to a tool/model. The default map is empty.
- `index_script` and `pool_script` are project-relative paths. The default index lives in the sibling components skill. Both plugins support explicit `stamp --from-pool`. Roadmap projects discover the bundled pool automatically. In milestone projects the bundled pool stays out of automatic version checks and trials unless you configure `pool_script`. A trial still requires the developer's local consent and a scope check. An explicit component grouping needs the index script.

## Count repairs and rewrites

Run `coders report [--since COMMIT|YYYY-MM-DD] [--by coder|component] [--json]`. The bound limits commit events. Standing lines always describe HEAD. A date starts at midnight UTC. A component group comes from the current index.

A lowercase fix subject with an ASCII space after the colon, or a valid `Repairs` trailer identifies a repair. For a reproduced finding, obtain the trailer with `coders stamp --repairs ROUND/FN` and put it in the same final paragraph as the author trailer. Repeat the option for multiple findings. The report counts each distinct finding id once overall and once in each affected actor group. A malformed Repairs reference in the selected history exits 2. A single repair can affect several coders. Removed lines are charged to their previous writers, and a repair that only adds lines has no charged writer. Other removed lines are rewrites, split by whether the complete author identity stayed the same. The repair share is the fraction of all removed lines classified as repaired. A zero denominator is undefined.

Git supplies renamed paths, edit ranges and prior line ownership. A merge contributes an integration event only on its resolution paths, measured against the first parent. Counts measure commit events; a line can change more than once. Unmarked defect corrections are counted under the commit classification their author supplied.

## Count development tokens

The milestone workflow requires phase capture. Arm before the implementation prompt, run `usage_capture.py check --milestone NAME --phase phase-N --harness HARNESS --session SESSION_ID` inside that prompt, then supply its returned ID with `--completed RUN_ID` after the turn finishes. All three commands (arm, hook, check) default to the same private `~/.local/state/dev-tools-usage/journal.json`. An explicit `--journal FILE` selects another location throughout. The trace adapter reads versioned Codex and Claude usage rows by their required fields and validates the counters. It retains each source version in the private observation. Rows missing the required usage shape remain unmeasured.


The scripts below live in this skill's `scripts/` directory in either plugin variant. Run them with Python 3.11 or newer.

- `usage_accounting.py import` recovers observations for the specified Git project and UTC date window from owner-authorized local Claude Code and Codex traces. Put the private snapshot outside the project's worktrees. Add `--journal FILE` to include opted-in capture.
- `usage_capture.py arm --journal FILE --repo DIR --milestone NAME --phase phase-N` associates upcoming turns with a phase. Omit `--phase` for milestone-wide work. Native command hooks and supported stream controllers supply turn evidence as described below.
- `usage_accounting.py report --snapshot FILE --sha256 DIGEST --rollups` replays the private snapshot and exposes project, milestone, phase and unassigned totals. Add `--prices FILE` for a dated API-equivalent USD scenario. Read the unpriced coverage alongside any amount.

Follow the documented stream integration, privacy and replay guidance. [Development token accounting documentation](https://vasiloglou.github.io/dev-tools/coders.html#count-development-tokens)

Ask the owner before changing client settings or launching a stream controller, including in auto mode. Honor matching prior explicit approval for this client, checkout, source, commands and private data scope. Offer **Skip setup** so independent preparation can continue with numbered milestone phase completion pending. The full phase capture decision lives in `process-phase` in the milestone workflow.

### Native phase capture setup

The optional routing SessionStart monitor never records usage. Disabled
hooks can conceal stale producers. In linked worktrees require a trusted
effective handler list for this checkout, client, session and definitions.
If unresolved, inspect inheritance before adding any producer. Preserve
the local refusal and require fresh admission at implementation entry.

At setup and after plugin upgrades, verify that the absolute Python executable exists and runs Python 3.11 or newer, and that the resolved `skills/coders/scripts/usage_capture.py` exists and its `hook --help` runs with that interpreter. Resolve the paths before writing the settings. Replace each angle-bracket placeholder with its actual value. Write the exact command for the active client's operating system and shell, quoting paths as that shell requires, then JSON-escape the command. Project-local hook commands need literal executable and script paths independent of plugin environment variables.

Merge the two synchronous command handlers into the existing `hooks` object in the active worktree's settings file. Substitute `codex` or `claude` for `<HARNESS>`.

```json
{
  "hooks": {
    "UserPromptSubmit": [{"hooks": [{"type": "command", "command": "<PYTHON_EXECUTABLE> <USAGE_CAPTURE_SCRIPT> hook --harness <HARNESS> --journal <PRIVATE_JOURNAL> --trace-root <AUTHORIZED_TRACE_ROOT>"}]}],
    "Stop": [{"hooks": [{"type": "command", "command": "<PYTHON_EXECUTABLE> <USAGE_CAPTURE_SCRIPT> hook --harness <HARNESS> --journal <PRIVATE_JOURNAL> --trace-root <AUTHORIZED_TRACE_ROOT>"}]}]
  }
}
```

- **Local Codex (`codex`).** Use `.codex/hooks.json` at the trusted worktree root. In a linked worktree Codex can load hooks from the main checkout too. Inspect the effective sources and have the owner review and trust both exact definitions in CLI `/hooks` or desktop **Review hooks** / **Settings > Hooks**. Reopen in the intended worktree if the definitions are missing and review changed hooks again. [Codex hooks](https://learn.chatgpt.com/docs/hooks)
- **Interactive Claude Code (`claude`).** Use `.claude/settings.local.json` at the worktree root. Have the owner accept workspace trust if prompted. Inspect the loaded local handlers in the read-only `/hooks` browser. Reopen in the intended worktree if the settings did not reload. [Claude Code hooks](https://code.claude.com/docs/en/hooks)

Keep the local settings out of commits. Use a canonical private journal outside the project's Git worktrees and the narrow owner-authorized local directory containing the driver's transcript (for example, the active Codex sessions directory or Claude project trace directory). The client passes lifecycle JSON on stdin. The observer reads the event's transcript under that root for usage and writes the evidence to the journal. Keep raw events, transcripts and the journal private. Use one event producer per session, accounting for inherited hooks as well as any existing Codex App Server stdio or Claude Code bidirectional stream controller.

Verify the active client locally with a fresh test prompt after arming the exact worktree and journal. Require entry `check` exit 0 inside the turn and the matching `check --completed RUN_ID` exit 0 with observed usage after it ends. Repeat after a changed definition or upgrade before relying on the source. A client needs both lifecycle events and a usable local transcript or an existing supported stream controller explicitly authorized for this scope. A completed turn with unavailable usage stays recorded as a gap. Correct the source and re-verify affected work in a fresh measured turn whose completed check exits 0 with observed usage. Repeating `Stop` for the old completed turn cannot recover the missing usage.

## Agent versions

Use `coders versions --driver TOOL` to see which CLI and model each role uses. A missing executable or a registry that cannot answer shows unknown. The driver row claims no model, and built-in reviewer defaults are marked. The pool lists configured coders even when absent from PATH. Use `--no-latest` for an offline table.

The four workflow entry points call `versions --due`. Exit 3 requests an answer and a fresh stamp exits 0 silently. Record the owner's answer with `versions --answered keep`, `update` or `later`. Each answer starts a fresh interval. Version checks may run CLI version flags and npm registry reads. The table suggests `agy update` for Antigravity CLI and npm commands for npm-managed installations. Do not infer an available Antigravity version from the npm registry. Execute a command only on the owner's explicit approval. Add `.devtools/coders.local.json` to the project's Git ignore rules. A linked worktree uses the main checkout's stamp when it has none of its own.

`interval_days` defaults to 14. `version_timeout_seconds` defaults to 4 per probe. `review_script` overrides the adjacent milestone review helper with a project-relative path. Neither a pool nor a reviewer script is required to show the driving tool.

## Coding rounds

The phase supervisor records each scope gate and retention decision with `round --phase-dir FOLDER --task ID --coder TOOL/MODEL --round N --outcome accepted|scope-refused|test-failed|failed --scope-exit N --added N --seconds N` and one of `--kept` or `--discarded`. Use the actual model after a switch. A supervisor edit is a primary round with its own scope gate and retention decision, including a takeover after discarded rounds. Round numbers start at one. The default run is primary. A trial run uses `--run trial/TOOL/MODEL --discarded`. Use `--replace` to correct the same task, run and round.

The committed file is FOLDER/coders-rounds.jsonl, one JSON object per line with version 1, task, run, round, coder, outcome, scope_exit, added, seconds and kept. FOLDER is a direct child of the project setting `phases_dir` (default .planning/phases). Obtain the project-unique task trailer from `stamp --task NN-MM-T1`. Each task with retained work gets one commit with that trailer and one author trailer per contributing coder. At phase close use `check --base BASE --phase-dir FOLDER`. The check searches reachable history for the task commit, including after a cherry-pick. It also checks that task trailers in the selected history range have a primary ledger row. A broad range can include a task recorded in another phase.

The report adds primary round counts when a ledger exists. Use `--phase-dir FOLDER` to select one phase. The Git history bound applies to commit metrics. Each participating coder gets one task credit. Only round one's coder gets the first-round opportunity. A run's final outcome comes from its highest numbered round.

## Native milestone assignments

An approved `dvt-execution` declaration selects explicit pool checks for
NAME/phase-N in either plugin. Inspect `coder_pool.py show` locally. Require
the exact available tool/model and account, with risk `any`. All models of
one tool/account share its limit. Count isolated trial tracks too. Apply
the local trial filter and phase cap even for an explicit request. Keep
environment overrides and capture data private. Use `milestone wave-resume`
to check the reservation before continuing an interrupted worker. It grants
no new dispatch. Restore a missing branch for a pending reservation before
resuming it. Follow the milestone guide for separate review and adoption.
Confirm retention permission for every candidate, including unchosen trial
work, since the landing preserves each commit in branch history.

## Isolated trials in the phase workflow

The developer opts in with an untracked local `.devtools/coders.local.toml`:

```toml
[trials]
coders = ["qwen/qwen4-max"]
primaries = ["codex"]
every = 5
max_runs_per_phase = 3
```

The team file cannot enable trials. Without a local table Implement starts none. A bare coder name selects its CLI default. The first slash separates a tool and a named model. A primary tool matches its models, or list the exact primary tool/model. A task is sampled when its SHA-256 as an integer is divisible by `every`. Zero selects on request only. `--request` bypasses sampling; the primary filter and cap still apply.

Preview with `coders trial --phase-dir FOLDER --task ID --primary TOOL/MODEL`. Its JSON lists the eligible coders and planned directories within the remaining capacity. The phase supervisor launches each selected coder using the same flags, plus `--coder TOOL/MODEL --base SHA --brief FILE --command JSON_ARGV --test JSON_ARGV --allow PATH --max-added N`. Repeat `--allow` for other permitted paths. Use the exact base of the primary task. Supply trusted command arguments following Implement's proven coder recipes. The executable must name the selected tool. Use a separate `-m` or `--model` and `{model}` argument for its named model. Use `{brief}` as a complete argument for a CLI that takes the brief in argv. Otherwise the tool receives the brief bytes on standard input. Set the required provider environment before launching. The scope and test commands run with the local process environment for paths, locale and Python settings.

The runner announces the evidence location, reserves one task/coder slot across linked tracks and runs in a private, detached Git working tree fetched from the specified commit. The working tree is removed afterward. A working directory isolates ordinary project edits; the CLI still has its normal host permissions. A coder failure, timeout, scope refusal or scope-gate error ends the run. The task test uses a copy of the scored tree so its outputs cannot enter the next round. On this POSIX path a supervisor interrupt or termination also stops its active child process group. A completed failed test permits one follow-up using the same model, brief and test output. Use `--one-round` to disallow it. The per-process `--timeout` defaults to 300 seconds. A reservation survives an interrupted run so retrying cannot silently spend twice. A slot is local to this Git checkout family; imported historical runs also count in a new checkout.

The result JSON and binary-capable patch appear together under the phase's evidence folder. Before committing, keep this trial evidence gitignored, as with other raw coder evidence. Per-round transcripts are private files under `coders-trial-logs` in the Git common directory, followed by the printed project-relative evidence path and `round-N.log`. Their digests are in the result. Archive them with the phase's other ignored transcripts between tasks as needed. Only the primary supervisor writes the phase ledger, using `coders trial --phase-dir FOLDER --import-result PATH`. Reimporting identical rows is safe. It verifies the patch digest and imports all rounds atomically. Commit the ledger and any project-required manifest by path.

Version 2 trial rows include the CLI, scope and test exits and `trial: true`. A test that never ran is recorded as `not run`. The comparison uses the last round, reports the runs that ended with both gates exiting 0, and sums line additions over tasks with both a primary and a trial. The success denominator counts measured runs. Version 1 trial rows lack a test exit and are counted separately as unmeasured. The `scope_script` setting can point to a project-relative copy of codex_gate.py.

## Matched comparisons

A task name alone can pair different briefs. Use the version 1 comparison
for matched coverage. Both reports read existing local evidence. They never
start a provider, rerun a test, reserve capacity, select a winner or apply a
patch. Confirm permission to retain each candidate first.

### Roadmap

Commit a contract on the common base. Use `--contract PATH` on an already
authorized trial. Give a nonempty path and omit the option at import, when
the receipt selects the contract. Without an explicit path, a root
`contract.json` on the base with the same task ID, `brief_sha256` and
`max_rounds` triggers full validation. Another task's lock or unrelated
application data leaves an ordinary trial unpaired. The project must
enable both tools in addition to the developer's local pool consent.
Use a full primary tool/model for a matched run.
Use literal paths, a nonempty requirement map and one locked Python test
driver covering the requirements. Insert SHA-256 of the exact committed bytes.

```json
{
  "version": 1, "task": "04-01-T1", "primary": "codex/fixture-a",
  "brief": "brief.md", "brief_sha256": "BRIEF_DIGEST",
  "requirements": {"R1": "Double the input", "R2": "Add one"},
  "tests": [{"path": "verify.py", "sha256": "TEST_DIGEST"}],
  "paths": ["answer.py"], "max_added": 4, "max_rounds": 1, "timeout": 10
}
```

Give both isolated copies the same base, brief, scope, test, per-command
timeout and round limit (one with `--one-round`, otherwise two). Use the
same interpreter as the supervisor and test argv `["/absolute/python","-B","verify.py"]`.
Record primary rounds normally. Keep the tested primary edits in their
separate checkout at the base, with new files added to its private index.
After checking the final primary test exit, the supervisor can run

```sh
coders trial --phase-dir FOLDER --import-result RESULT --primary-tree COPY --primary-test-exit 0
coders report --phase-dir FOLDER --json
```

Supply the observed exit even for a failure. The import joins the trial
receipt to the ledger and creates `primary.patch` and `comparison.json`
beside the task's run directories. Keep this entire evidence directory
ignored and private. Reimport preserves added observations. Keep the local
reservation and `comparison-run.json`. Losing the evidence leaves only a
historical result. A changed primary, a different contract, unverified
scope or an absent test cannot increase matched coverage.

Keep both patch files even if a coder made no edits. A verified zero-byte
patch records zero additions and deletions. A missing file excludes the
pair. Git can also record a regular file's executable-bit change or the
creation or deletion of an empty file without text hunks. These paths
still need scope approval. The observed test exit decides the outcome.

### Milestone

Use `coders report --wave PATH/packet.json --json` with the committed,
project-relative `phase-N-wave-K/packet.json` from `wave-audit`. The approved
spec is the common brief. Assignments bind requirements, exact paths and
the line limit. Each candidate is one direct child of the committed
admission with at least one changed path. A mode-only change can qualify.
Keep the assignment's `dvt-track` line on the private candidate and check
`Coded-By` on counted history. Retain the original reservation and test lock. Keep the
developer-local trial policy in force, including the cumulative phase cap.
An explicit `trial_of` request still needs an eligible primary.

Record observations privately in the Git common directory under
`coders-comparisons/PACKET_SHA256.json` using the packet's `packet_sha256`.
Map each track ID to an object containing `assignment_sha256` from the start
record, `candidate` from the packet, `workspace_sha256` (SHA-256 of the
filesystem bytes of the resolved isolated checkout path), `seconds` (whole
seconds or null), `tests`, `usage` and `review`. Supply one `{"path":"NODE","exit":0}`
per locked pytest node ID with its actual exit. An unlocked wave or a
missing observation has no matched denominator. Existing review, explicit
adoption and retention rules still apply to both commits.

### Reading the evidence

For either workflow, record only authorized, deduplicated observations in
each candidate's `usage` list, one object per observation with `fresh_input`,
`cache_read`, `cache_write`, `output` and `reasoning_output`. Use integers
including measured zero, null for unknown, and an empty list for unavailable
usage. Set `review` to null when unavailable, `[]` for a completed empty
review or a list like `[{"id":"F1","class":"hardening","reproduced":true}]`.
Only reproduced findings count, by blocking, hardening and completeness.

Read `comparison.pairs` for outcomes and exclusions. Each eligible pair
counts once per fully observed metric in `coverage`, including failed tests.
The final edit supplies additions and deletions. Attempts and time include
retries. Token subtotals retain unknown-row counts. Keep the older `trials`
totals separate. Replay checks consistency of the retained evidence. It
cannot authenticate a supervisor's observations, prove runtime isolation
or infer equivalent costs. Keep raw logs, prompts, commands, developer
paths, account data and patches out of shared summaries.
