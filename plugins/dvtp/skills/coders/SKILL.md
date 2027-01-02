---
name: coders
description: Record who wrote a change, check commit attribution and show which coder wrote the lines in each file or component.
---

> **Installed from the `dvtp` plugin.** This copy is shared by every project, so the project's own files live in the project: its rules for these skills in `.devtools/project.md`, and each script's settings in `.devtools/<script>.settings.json` (the same keys a synced copy keeps beside the script; a missing file means the defaults). The scripts are under `${CLAUDE_PLUGIN_ROOT}/skills/` and are run from the project root. `${CLAUDE_PLUGIN_ROOT}` is the plugin's folder, two levels above this file (`<plugin>/skills/<skill>/SKILL.md`): Claude Code fills it in, Codex leaves it empty, so under Codex write that folder's path in its place. The planning folder is `.planning`.

A missed Stop followed by a missed submit can leave an old run open. Before every live implementation check require the trusted launcher to supply `DVT_CURRENT_TURN` independently for this prompt and to bind submit and stop to the same turn_id. This applies to Codex. Claude Code needs no launcher: its hooks carry the prompt's `prompt_id`, which binds submit and stop, and the submit hook records the event's transcript when it lies under the hook's `--trace-root`, and an entry `check --harness claude` without `DVT_CURRENT_TURN` reads the current prompt's `promptId` from that recorded transcript only. It refuses when none was recorded, the file is missing or now a symbolic link, a user row has no prompt ID, a line does not parse, or a newer prompt has started. `DVT_CURRENT_TURN` still overrides. If native events cannot provide that binding, stop mandatory work and arrange an authorized controller. Never infer a turn from session, clock or journal order. Keep `--runs` and `--completed` for historical diagnosis. Governed work also needs `governed.py enter` with the private binding and measured completion for that admitted run. An administrative prompt may report the measured run. Fresh implementation entry replaces the admission for this phase and activation across sessions, even if the new run fails.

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

The milestone workflow requires phase capture. The installed controller performs the entry and completion checks for supervised work. For manual native capture, arm before the implementation prompt, run `usage_capture.py check --milestone NAME --phase phase-N --harness HARNESS --session SESSION_ID` inside that prompt, then supply its returned ID with `--completed RUN_ID` after the turn finishes. All three commands (arm, hook, check) default to the same private `~/.local/state/dev-tools-usage/journal.json`. An explicit `--journal FILE` selects another location throughout. The trace adapter reads versioned Codex and Claude usage rows by their required fields and validates the counters. It retains each source version in the private observation. Rows missing the required usage shape remain unmeasured.

If entry reports an open run in another worktree, tell the owner which requested checkout to reopen for the driver. The journal can retain an open row after a client exits. Verify a fresh submit and matching completion there. If entry finds no reliable match, check the submit location, hook and selected journal. For multiple local matches, inspect `--runs` privately before resuming. [Phase capture guidance](https://vasiloglou.github.io/dev-tools/coders.html#capture-usage-by-phase)

The scripts below live in this skill's `scripts/` directory in either plugin variant. Run them with Python 3.11 or newer.

- `usage_accounting.py import` recovers observations for the specified Git project and UTC date window from owner-authorized local Claude Code and Codex traces. Put the private snapshot outside the project's worktrees. Add `--journal FILE` to include opted-in capture.
- `usage_capture.py arm --journal FILE --repo DIR --milestone NAME --phase phase-N` associates upcoming turns with a phase. Omit `--phase` for milestone-wide work. Native command hooks and supported stream controllers supply turn evidence as described below.
- `usage_accounting.py report --snapshot FILE --sha256 DIGEST --rollups` replays the private snapshot and exposes project, milestone, phase and unassigned totals. Add `--prices FILE` for a dated API-equivalent USD scenario. Read the unpriced coverage alongside any amount.

### Automatic attribution for ordinary turns

With the owner's approval and an existing hook pair, run `usage_capture.py arm --auto --repo DIR --journal FILE` once in the checkout. Verify the active hook release supports this mode before switching. This replaces a fixed assignment for future submits. It leaves open turns and history alone.

Verify that both paired scripts, `usage_capture.py` and `usage_accounting.py`, support automatic bindings, including the pair used by a fallback launcher. A stale 0.3.10 hook skips the separate automatic marker and can omit turns. Its reader cannot safely replay a turn it recorded from the legacy null binding. Before rollback, re-arm each such checkout with `arm --auto` using the supporting pair to migrate the binding. Valid measured history remains replayable. Migration neither repairs historical rows nor recovers omitted usage.

Branch credit requires the approval, plan, spec and any progress checkpoint to match the current commit. Untracked or edited approvals cannot establish credit. A local deletion cannot reopen a committed pause or completion. Code references such as `ui::components::Button` remain ordinary prose. Editing or deleting one committed approval cannot give another phase sole credit. Git-managed LF and CRLF checkouts count alike. Exact commands respect committed completion records even after local deletion. Module paths such as `$crate::components::Button` and `components::Button` are prose.

Automatic arming stores a random identifier in `dvt-usage-family` in the Git common directory. Linked worktrees share that identifier and each still needs its own opt-in. Replacing a checkout at the same path requires fresh arming. Leave the identifier in place to retain access to its history. Re-arm older automatic markers once. Rows written before this identifier existed and older readers still use paths. Use a separate journal when reusing a path with legacy history. Review measurement changed even for manual-only checkouts. With `--usage-journal`, an implementation journal now yields `setup_unavailable` and the answer is preserved. For measured reviews, use `usage_capture.py arm --repo DIR --journal REVIEW_FILE --milestone NAME --phase phase-N --role review` and pass that separate file to `review_tool.py run ROUND --usage-journal REVIEW_FILE`. Check `run.json` for `observed` before counting usage. With automatic reporting alone, an optional unscoped review runs without measurement and reports `setup_unavailable`. A review requiring capture refuses to launch. Journal replay does not establish native hook delivery. Optional `--usage-journal` capture needs a separate `arm --role review` assignment for the matching project and review worktree with an explicit milestone. Include a phase for phase credit. An implementation assignment also yields `setup_unavailable` and preserves the optional reviewer’s answer.

At submit, an exact `process-milestone NAME`, `process-phase N NAME` or `process-milestone-phase N NAME` request selects the named open plan in the configured planning directory. Both plugin prefixes and the optional auto argument are supported. A completed target earns project only. A marked workflow command anywhere in an inexact prompt earns project only, including a slash, at-sign, dollar sign or namespace form. A bare shipped command at the start also reserves the turn, even after list markers or decoration and even with bad arguments. Sentences opening with `phase-tests` or `review-pr` therefore earn project only. For branch credit, rephrase as `Explain why phase-tests fail`. Bare `coders` and `components` followed by prose are ordinary nouns. A namespace and skill separated by whitespace reserve a leading request. An unmarked mid-sentence mention such as `the dvtm review-pr skill` is ordinary prose. Ordinary prompts use current approvals on the checked-out branch. Multiple eligible phases in one milestone, or a named phase awaiting its spec, earn milestone only. Unsupported workflow requests and missing or conflicting milestone evidence earn project only. Paused approvals and stale plan or spec digests supply no branch evidence. Prompt text stays out of the journal.

Automatic runs have role `unknown` and cannot supply implementation evidence. Explicit arming replaces automatic mode. For a required phase, follow the implementation capture procedure. For a manual implementation in a checkout previously armed for automatic reporting, wait for all final checks, native or governed attestation and record acceptance. If a roadmap worker needs the private proof, let the worker consume it first. Then run `usage_capture.py restore --repo DIR --journal FILE --milestone NAME --phase phase-N --harness HARNESS --session SESSION_ID --completed RUN_ID` with the final check’s identity and run ID. Stop on failed or stale proof. Never call restore on a controller journal. Finalize from a terminal outside hooked prompts after all administrative turns stop. Never release with an open implementation turn. In legacy work, start no new prompt after the measured driver stops. In governed work, completed unadmitted administrative prompts preserve the accepted admission and still count as manual implementation rows. A later admission, failure or interruption blocks release with the old proof. Measure reviews in a separate review journal. Never toggle roles in the implementation journal. If a client exits without a stop, pause new prompts. Use `usage_capture.py check --runs` with the lost turn's original milestone, phase, harness and session. This read-only lookup includes older open implementation turns after a change of phase in the same opted-in worktree. `check` never edits the journal. `restore --abandon-open` writes an interruption. Wait for any live driver. Only after the owner confirms that the named turn was abandoned, run `usage_capture.py restore --repo DIR --journal FILE --milestone NAME --phase phase-N --harness HARNESS --session SESSION_ID --abandon-open RUN_ID` from a terminal. Use the lost turn's identity and the opted-in manual journal. This records an interruption and leaves the assignment in place. Never use this on controller state. Retry normal restoration with valid final proof. If the interrupted turn invalidated that proof, repeat verification in a fresh measured turn first. Re-arming cannot certify completion.

### Recover observed counts after restart

Choose one authorized journal per snapshot and retain its path privately. For a supervised implementation, select `implementation.json` from the retained controller state. Only the qualified supervisor writes it. Exclude the no-edit `qualification.json`. Keep all additional files out of controller state, including review journals, snapshots and digest receipts.

Review capture supports only Codex and Claude Code reviewers on Python 3.11+. It excludes Gemini via `agy`. Arm the approved review worktree separately with `usage_capture.py arm --journal FILE --repo DIR --milestone NAME --phase phase-N --role review`. From that worktree, opt in at launch with `review_tool.py run ROUND --usage-journal FILE` using the same private review journal. After the review, check that `usage_capture` in the round's `run.json` is `observed`. In either plugin the reviewer is under `skills/process-milestone-phase/scripts/`. An ephemeral helper leaves no retained session file. Its usage stays a gap unless an authorized producer captured supported observations at launch.

From the approved checkout, set `CODERS` to the selected installation's `skills/coders/scripts` directory and `PYTHON` to its trusted Python 3.11+ interpreter. Set `JOURNAL` to the chosen private journal path. Set `START` and `END` to inclusive start and exclusive end dates in UTC. Choose a different private folder outside controller state and all worktrees for the snapshot and its separate digest receipt.

```sh
"$PYTHON" "$CODERS/usage_accounting.py" import --repo . --start "$START" --end "$END" --journal "$JOURNAL" --snapshot "$SNAPSHOT"
```

Retain the returned `snapshot_sha256` separately as `DIGEST`. A missing journal alone yields an empty import and unavailable coverage. Actual usage is unknown. The importer refuses a symlinked journal. Add `--codex-root` or `--claude-root` only with explicit permission for that historical root, project and date window. Compatible Codex `token_usage_record` and Claude assistant usage rows can supply observations. Codex `token_count` snapshots alone and incompatible sources supply no per-turn counts. Unbound history stays unassigned.

After restart, read the saved snapshot with its retained digest. Report each journal separately. Reports can overlap and cannot be summed.

```sh
"$PYTHON" "$CODERS/usage_accounting.py" report --snapshot "$SNAPSHOT" --sha256 "$DIGEST" --rollups
```

Each scope with observations has `partial` coverage. An empty scope has `unavailable` coverage. `driver_observations` counts explicitly bound implementation rows. Replay leaves `driver` unverified and `phase_total` null even when driver rows exist. `observed_helpers` counts distinct bound review and helper launches and identifiable bound child sessions. `observed_input` adds the known `fresh_input`, `cache_read` and `cache_write` buckets once. Read each bucket's `unknown_rows` alongside its subtotal. Reasoning is already included in output. For example, two bound reviews with one observation each, 10 and 20 input tokens and zero output, account for 30 observed input tokens and two helpers.

Follow the documented stream integration, privacy and replay guidance. [Development token accounting documentation](https://vasiloglou.github.io/dev-tools/coders.html#count-development-tokens)

Check existing authority before asking, including in auto mode. Client settings changes and controller launches require explicit permission. Reuse matching permission for the approved client, checkout, source, commands, account, model and private data within its limits. For milestone work include the controller, qualification, corrections and private state under the named private parent in one approval covering phases, resumes and repairs. Accept standing owner instructions that already cover these actions. Keep the remaining budget across all attempts. Verify each turn without asking again for covered work. Offer **Skip setup** so independent preparation can continue with numbered milestone phase completion pending. The full phase capture decision lives in `process-phase` in the milestone workflow.

### Include native child usage

Obtain explicit owner approval for the launcher, worktree, phase, trace root and private files. After driver entry, create a version 1 scope from that run's binding. Keep the scope mode 0600 and its directory mode 0700 outside Git and controller state. Use separate private locations for the driver journal, delegated journal and trace root. Both plugins accept the same scope. [Create the private scope and route events](https://vasiloglou.github.io/dev-tools/coders.html#delegated-capture)

Have one trusted adapter send each child event once on stdin to `usage_capture.py delegate --repo DIR --journal DELEGATED --scope FILE --trace-root ROOT`. Keep ordinary driver events on their existing route. Register launches, retain pending registrations across restart and close against the launcher's exact inventory. To withdraw, disable the child route and remove the scope file.

Import with `--delegated-journal DELEGATED` and add `--journal DRIVER` for independent driver evidence. Replay the new snapshot with its digest and `--rollups`. Keep measured child tokens and report gaps even when the driver is missing. Phase completion still requires the driver's matching measured check. Imports without either delegated journal option and existing version 1 snapshots use the original format. Older readers require version 1 inputs.

### Capture separate helper and reviewer launches

Obtain explicit owner consent for the trusted launcher, checkout, phase, sources and private files. Arming the driver grants no helper or reviewer authority. For either installation use the resolved coders scripts with Python 3.11 or newer. Under an owner-only directory outside Git and controller state, create a fresh 0700 launch directory and a 0600 regular scope file. Use canonical absolute paths without symbolic or hard links. Reserve a separate v3 journal in that directory. Keep any v1 driver and v2 native journals in their own directories.

Create the following private JSON object, substituting the approved values. The project digest is SHA-256 of the resolved Git common directory path. The worktree digest is SHA-256 of the resolved checkout root path. Hash the UTF-8 path text without a trailing newline. Use an ISO 8601 activation with UTC offset. Use a null parent for explicit phase-level authorization. To bind a parent, name the independently registered implementation run or authorized native attempt, supply its journal and copy the matching binding and activation. Use null for each absent input. Select only the approved sources from the example, with each appearing once. [Create a launch scope](https://vasiloglou.github.io/dev-tools/coders.html#launch-capture)

```json
{"version":1,"project":"PROJECT_DIGEST","worktree":"WORKTREE_DIGEST","milestone":"MILESTONE","phase":"phase-2","activation":"APPROVED_UTC_TIME","parent":null,"driver_journal":null,"native_journal":null,"journal":"/private/launch-dir/launches.json","sources":["codex-exec","review-codex","review-claude","review-agy"]}
```

Have the launcher assign a stable private key per intended dispatch. Claim the key before starting the child. A duplicate claim or setup failure exits 1 before dispatch. Give a separately authorized retry a fresh key. Use the installed coders scripts and the workflow’s own review_tool.py. In a synced installation keep the coders scripts under the same skills directory. The commands below abbreviate those paths.

```text
usage_capture.py launch --repo DIR --launch-scope FILE --attempt KEY -- codex exec --ephemeral --json PROMPT
review_tool.py run ROUND --reviewer codex --launch-scope FILE --attempt REVIEW_KEY --wait
usage_capture.py launch-recover --repo DIR --launch-scope FILE --attempt KEY
usage_capture.py launch-close --repo DIR --launch-scope FILE --inventory INVENTORY
```

The helper inherits stdin and stderr and tees stdout byte for byte. Keep the stream private. The launcher returns the child’s status. A collection failure after dispatch adds a redacted diagnostic. Recover using the original scope and key. Recovery settles a durable matching terminal receipt once or recognizes prior settlement, without dispatch. Missing terminal proof exits 1 and leaves the attempt pending. Keep confirmed increments from failed or interrupted calls. An incomplete record or lost stream leaves a gap.

For reviews, pair the scope and key on the normal foreground or background launch. Codex uses completed turn usage and Claude uses terminal structured per-model usage. agy uses the completed agent response’s input, cache reads, output and thinking counters. Ignore cumulative conversation totals. With both capture options present, only the launch journal receives the review. Dry-run creates no claim. Read the answer, digest and verdict independently of capture status. Omit the separate legacy journal flag as well when disabling all reviewer capture.

Close each scope with a private inventory shaped like `{"version":1,"expected":["helper-key","review-key"],"at":"CLOSURE_UTC_TIME"}`. Supply every registered key exactly once. Closure prevents new registrations and allows pending members to settle. Disable routing and revoke the scope file to withdraw. Obtain fresh consent for changed bindings or sources.

```text
usage_accounting.py import --repo DIR --start DATE --end NEXT_DATE --launch-journal LAUNCHES --snapshot FILE
usage_accounting.py report --snapshot FILE --sha256 DIGEST --rollups
```

Add the bound `--delegated-journal NATIVE` and `--journal DRIVER` when available. Keep the private schema 3 snapshot and its import digest. Reimport late evidence to a new file. Read per-source coverage beside the role and model rollups. Keep private attempt keys, ordinal breakdowns, prompts, answers, raw streams and paths out of shared accounting artifacts. Join evidence only by proven call identity or explicit summary membership. Keep equal but distinct calls. Exclude disputed amounts, leave conflicting phase assignments unassigned and report unknown counters as gaps. Missing driver evidence leaves coverage partial. Only the independently measured implementation run can satisfy the driver check.

### Drive one measured Codex turn

Set `installed_plugin_root` and `approved_checkout` to the trusted installation and target checkout paths. Change directory to the approved checkout root and run the passive command with Python 3.11 or newer.

```sh
python3 -E -s -B "$installed_plugin_root/skills/coders/scripts/usage_controller.py" inspect --repo "$approved_checkout" --client codex
```

Plain inspection leaves the CLI unchecked. To check the protocol, select a trusted absolute executable and a trusted runtime PATH outside the checkout. The probe skips PATH entries and Node symlinks into any registered worktree of this project. If the runtime check fails, use a Node installation outside those worktrees.

```sh
python3 -E -s -B "$installed_plugin_root/skills/coders/scripts/usage_controller.py" inspect --repo "$approved_checkout" --client codex --executable "$absolute_codex"
```

This runs only the version and experimental schema export commands in a temporary home. Use the exact reported version as `approved_cli_version` after owner approval. If the runtime is missing, check the launcher and Node on PATH. If a method or turn event is incompatible, select a compatible CLI. Exit 0 leaves account, effective features, native header and usage unverified. Each launch checks the protocol again. Qualify a changed executable or version before resuming. Only confirmed configuration drift permits the bounded retry.

Exit 0 means the checkout is available for qualification. A trusted external supervisor owns current owner approval, revocation, account selection, deadlines, remaining joint capacity and any tighter limits. Repository configuration, an open journal and auto mode confer no launch authority. Use the existing ChatGPT CLI account. A selected monetary ceiling needs enforceable external accounting before dispatch.

Import the module from the trusted installation's absolute `skills/coders/scripts` directory in the supervisor's Python process. In Codex use the absolute installed plugin root. In Claude Code resolve `${CLAUDE_PLUGIN_ROOT}/skills/coders/scripts` at setup. Run the supervisor from the approved checkout with its trusted Python interpreter and `-I -B`. The adapter drives the selected Codex CLI on POSIX. Choose an existing empty mode-0700 state directory outside every checkout, a separate canonical authorized sessions directory, and keep the state directory across calls. The supervisor supplies its live two-argument callback `authorize_turn(route, work)` for these single-turn examples. The example uses path strings, scope and prompts from approved intake.

```python
from pathlib import Path
import sys

sys.path.insert(0, str(Path(installed_plugin_root) / "skills/coders/scripts"))
from usage_controller import Blocked, drive, remaining_launches

route = dict(repo=checkout, branch=branch, executable=absolute_codex,
             version=approved_cli_version, model=model, producer="controller",
             state=private_directory, trace_root=sessions_directory,
             max_turns=authorized_launch_cap, timeout=3600, reviews=0)
work = dict(milestone=milestone, phase="phase-2", purpose="qualification",
            prompt="Reply ready without editing.", files=[], reviews=0)
try:
    if not (Path(route["state"]) / "controller.lock").exists():
        qualification = drive(route, work, authorize_turn)
    request = dict(work, purpose="implementation", files=["note.txt"],
                   prompt="Use dvt_write to replace note.txt with ready and a newline. "
                          "Verify the content using a read-only shell check.")
    remaining = remaining_launches(route, request, authorize_turn)
    result = drive(route, request, authorize_turn)
except Blocked as pending:
    supervisor.record_pending(str(pending))
```

Use absolute canonical directory strings, the exact branch, an absolute CLI path (an official installation symlink is supported), and the approved unprefixed OpenAI model ID. The supervisor decides which model is currently authorized and the server must confirm that exact ID. Supply a positive integer launch cap, seconds in (0, 3600], remaining authorized review count and each unit's required count as nonnegative integers. Zero reviews is valid. Bind the milestone, numbered phase, exact prompt and project-relative POSIX file names. The callback receives the route and work dictionaries and must return the boolean `True` only while that exact scope is authorized. Account for other concurrent work in the supervisor. Keep the model's shell read-only. Supply edits through `dvt_write` only after the measured entry. At dispatch and replacement the controller checks the live Git checkout, branch and project identity. The file’s parent must belong to that same checkout.

Qualification uses its own no-edit turn and journal. The controller pages through the full MCP inventory before thread creation. It disables each non-plugin registration in thread configuration with `command="/usr/bin/false"` and `enabled=false`. Plugin registrations stay under the thread's plugin exclusion. Before dispatch it verifies effective hooks, apps and plugins are off. Only individually pinned removed flags are allowed, including `analytics_plan_history` at `removed` in Codex 0.180.0. If a feature blocks dispatch, check its reported stage and CLI version. Requalify on an approved compatible route without changing executables silently. Each remaining MCP registration must be known, explicitly disabled and expose zero capabilities across all pages.

**Continue without asking when only the supervisor’s batch is full.** The token journal records usage. The launch ledger tracks attempts so a restart cannot lose charges or repeat uncertain work. When the owner authorizes measured work through completion, choose the technical batch size internally. Never turn a qualification estimate or a proposed number of corrective turns into an owner gate. Check the live scope on every effect. Stop when the work finishes, progress stalls, permission expires or is revoked, or an actual limit is reached.

Reuse the ledger while it has capacity. For a full batch, verify the continuing instruction covers replacement state and that every attempt is reconciled. Retain the old directory and journals. Start a fresh private directory under the approved parent and qualify as required. Carry forward all charges, deadlines and review limits in the supervisor. Never rotate state to bypass a limit or an unresolved attempt. Keep pending recovery and ledger-bound milestone budgets on their original state. If coverage or remaining authority is unknown, resolve that specific issue before dispatch.

By default, every reservation counts against `max_turns`. With owner approval, set `max_startups` on a fresh ledger to cap all attempts separately. For example, `max_turns=2, max_startups=4` allows qualification, a refusal before dispatch, one measured no-edit requalification and the original work. Only confirmed refusals before dispatch and that requalification use startup capacity alone. Existing grants and uncertain charges stay in force.

On configuration drift, `advance` asks the supervisor to authorize `requalification` and rechecks the same account, checkout and work before resuming. It stops if the inventory keeps changing. Inspect the reported categories (flags, registrations or capabilities) without sharing private settings. Keep the original deadline and spending controls.

The CLI can reserve a canonical rollout filename under the approved trace root before creating the file. The controller checks the filename against the new thread UUID before dispatch, captures fresh submit on the actual turn, and waits within the same deadline for a complete first line. It verifies the regular file's owner and session header, including checkout, CLI version and model provider, before servicing edits or accepting completion. Missing or mismatched evidence leaves the attempt charged and the turn unverified.

Verify the model's work independently after a completed implementation. The public result contains status, observed count and event order. Private `controller.json` retains one row per reservation in `attempts`. For milestone attestation select the completed implementation or recovery row for the unit. Supply its `session`, its `run` as `completed`, and the absolute path formed from `state` and its `journal`. Use the separate `qualification.json` journal for no-edit qualification evidence. The stored session is also the thread ID for approved archival. Keep the journal and launcher state through interruptions. A known gap needs a charged, newly authorized recovery turn for the same checkout, project, branch, milestone and phase. Archive only the identified finished helper under the owner's retention scope.

#### Optional milestone budget

Before the first discovery or manual qualification, bind the owner's ceilings to a dedicated private route. For example, with costs in millionths of a US dollar, set

```python
route["milestone_budget"] = dict(
    milestone=name, plan_sha256=approved_plan_digest, implementation=4, recovery=1,
    review=3, seconds=3600, micro_usd=5000000,
    costs=dict(qualification=100000, implementation=600000, recovery=500000, review=500000))
```

The supervisor must verify the plan digest and enforce the maximum cost and deadline for each operation, including the entire independent panel. Stop if either bound is unknown. The controller reserves each maximum before dispatch and counts elapsed time from the first reservation, including interruptions. Phase edits and repairs use implementation attempts. Gap recovery and close evidence corrections use recovery attempts. Display `milestone_usage(route)` between operations for used and remaining amounts. Keep the original limits and all existing authorization checks on resume.

#### Recover an interrupted unit

A reservation left `discovering`, `reserved`, `starting` or `uncertain` blocks every launch. Use the same private state directory. The trusted external supervisor must independently establish that the exact driver has stopped, determine its effects, reconcile spend and remaining capacity, audit the affected files and confirm current authority for the bound unit and branch. Keep the private evidence. If any answer is unknown, keep the reservation pending.

After that audit, the supervisor can import `settle` alongside `drive` in its isolated process. Its separate confirmation callback must check the current route and recovery work against the private audit and return a receipt. Bind the receipt to the audited reservation’s one-based position (`attempt`) and SHA-256 of that exact row (`row_sha256`, computed using `usage_accounting.serialize(row)`). Normally this is the last row. Supply the SHA-256 of the retained audit as `evidence_sha256` and the boolean value `True` for each of `driver_stopped`, `effects_known`, `spend_reconciled`, `files_audited` and `authorized`. Obtain these decisions from the external supervisor's evidence. The receipt and launch authority are separate.

```python
from usage_controller import settle

recovery = dict(work, purpose="recovery", prompt=approved_reverification, files=audited_scope)
settle(route, recovery, supervisor.confirm_audited_reservation)
result = drive(route, recovery, authorize_turn)
```

If automatic qualification stops between receiving a terminal event and recording its measurement, the original ledger may show a qualification `gap` while the shared producer remains pending. Audit and settle that exact qualification on the original ledger. Skip only later refused discoveries with no journal when locating its position. Retain all charges. Request authorized recovery through `advance` with the recovery flag set. Settlement cannot turn a gap into a successful measurement.

Settlement retains the reservation, audit binding, historical charge and any interrupted journal run. It leaves a gap. For a matching failed terminal or a terminal without sufficient measurement, begin at the recovery call. If the route or account changed, obtain separate approval and run a fresh `purpose="qualification"` turn with an empty file list for the pending unit first. A successful no-edit turn can settle qualification work. Implementation still requires its own authorized recovery and observed completion. Budget any authorized recovery capacity at intake. If recovery cannot fit on the original ledger, leave the gap pending and report the specific recovery constraint.

Older reservations bind the checkout and branch only through the route digest. When that route changes, pass the same optional `prior_route` keyword to `settle` and `drive` from the supervisor's private records. Supply a dictionary with the original `route` dictionary, resolved executable path string `cli`, and its recorded integer `inode` and `mtime_ns`. These values must reproduce the original digest with the current project identity and approved branch. Missing evidence leaves the old gap pending.

### Advance from a trusted supervisor

Use this integration when the owner selects unattended progress. Run the coordinator in a process that stays alive when a measured driver stops. Resolve the saved workflow and installed provider for the target checkout. With **dvtp alone**, explicitly invoke `dvtp:process-roadmap-phase` or the selected milestone entry `dvtp:process-milestone` / `dvtp:process-milestone-phase`. With **dvtm alone**, the corresponding entries are `dvtm:process-roadmap-phase`, `dvtm:process-milestone` and `dvtm:process-milestone-phase`. Import from the provider's absolute coders scripts directory. The enclosing directory can have any name. At admission the controller checks the provider against the adjacent installation manifest and the installed coders skill. The trusted host must still verify the selected installation and current grant. For source and synced copies the host supplies that binding. Keep qualification and its two-argument launch authorization separate from the workflow callbacks below.

| Scope | Support for unattended progress |
| --- | --- |
| Driver | Use a protocol-checked Codex CLI with a trusted supervisor in the target checkout. Require measured qualification before implementation. |
| Client | The owner chat can stay in its original checkout. Native Desktop hook delivery and unattended Claude Code remain unverified. |
| Manual capture | If qualification fails, leave the gate pending. The owner can explicitly select manual capture. |
| Milestone | Recheck approval and remaining capacity before dispatch. A milestone can advance to its next eligible phase. |
| Roadmap | Roadmap approval covers one selected phase. The next pointer grants no launch authority. |
| Recovery | After interruption, reconcile the stopped turn and charges, retain the gap and verify a fresh measured turn. |

After admission for a measured walk, call the installed function **once** in the trusted supervisor from the approved checkout. Supply the existing route, ordered approved plan and saved verification choices. A measured walk requires the full drive route. An unmeasured roadmap accepts exactly `repo` and `branch`, or the complete typed drive route. Use the canonical checkout path and current branch, absolute normalized path strings and string values without surrounding whitespace. Unknown fields or malformed routes stop admission before the first callback.

```python
from usage_controller import Blocked, advance

selection = dict(scope="milestone", provider=installed_provider, harness="codex",
                 milestone=approved_milestone, phases=["phase-1", "phase-2"], phase=None,
                 verification=dict(native=True, capture=True, review=True, refactoring=True))
try:
    result = advance(route, selection, supervisor)
except Blocked as pending:
    supervisor.record_pending(str(pending))
```

Use `scope="direct"` with `phase` equal to the requested member of the full plan to stop after that phase. Both milestone scopes require capture, independent review and refactoring review. Set `native=False` for the ordinary record protocol. For `scope="roadmap"` use `milestone=None`, the full padded identifier as `phase` and a one-element `phases` list containing it. Use the saved selection: for example, a capture-only selection has `native=True, capture=True, review=False, refactoring=False`. Without a native selection all four are false. Both harnesses support the unmeasured path. The installed measured adapter drives Codex. Existing manual capture routes retain their own setup.

### Automatic qualification

When the owner asks Claude Code to start an issue in the evidence lane, handle-issue or direct start-milestone runs `coders versions --driver claude --evidence-issue ISSUE --model MODEL` before planning, independently of the reminder. Supply your exact active model ID automatically. Check the installed CLI and first-party sign-in on every request. A new version, account, workspace or model needs one isolated no-tools turn. Only a completed turn with matching model usage can qualify. Compatible starts share private proof across providers, branches and worktrees. Report performed or reused and continue, or report blocked and stop. Respect owner limits. Keep each startup ledger separate. This proof grants no work or review and cannot qualify Codex. Skip passive triage and fast-lane work.

For an owner-requested Codex evidence-lane issue start, the installed handle-issue and start-milestone entries use `coders versions --driver codex --evidence-issue N` before planning. This is independent of the version reminder. The CLI selection or an explicit `--model MODEL` determines the exact model. A private issue ledger records one startup and at most one measured no-edit turn. A match sends no turn. The shared proof also works with measured advance. The issue entry never dispatches implementation or grants later work.

On first use the supervisor qualifies Codex automatically. Later sessions and branches can reuse that result for the same CLI version, user, workspace and model. This applies to measured `advance` on fresh state. Both installed providers use the OS user's private `.devtools/qualification-v1` directory. Only compatibility evidence travels. Keep each checkout's ledger, grants, reviews, recovery and work measurements separate.

Before preparation, `preview_work(unit, stage)` must return the exact approved work without creating inputs. Check `work-intent` and `discovery` authority. On a miss also authorize `qualification` for the same unit with no files, zero reviews and prompt `Reply ready without editing.` Allow two launches and two turns on first use. On a match a single work launch suffices. Recheck actual work against the preview and authorize dispatch and edits separately. Never grant missing authority automatically.

On the automatic route, discovery reserves capacity before `plan`, `prepare` and `ready`. A pending human gate, a refused stage or a timeout during preparation costs one startup even if no work turn starts. With the combined cap this consumes a turn slot. Allow time for these stages within the route timeout.

Implement `qualification_status(outcome, reason)` to report performed, reused, invalidated or blocked with a fixed public reason. Keep private identifiers out of reports. A changed executable, protocol, policy or routing can require fresh qualification. The previous binding remains available after a refused or failed replacement. An unresolved producer blocks reuse until reconciled. Only a verified success replaces the old binding. Safe inventory drift permits one separately authorized `requalification` with three startup slots including the refusal and retry. A missing user or workspace, unsafe capabilities, a pending producer or a damaged record blocks automatic use. Reconcile the original attempt before retrying. For an explicitly authorized manual fallback use `drive` on separate local state. Existing version 1 ledgers remain local to their original route.

To discard only the current combination, call `clear_qualification(route, supervisor)` with a fresh or eligible automatic ledger. Require `authorize_clear(route, stage)` to return exactly True for discovery and clear-qualification. This uses one startup, or one slot under a combined cap, without starting a turn. Keep all existing charges and journals.

Supply these synchronous callbacks in trusted application code. Serialize the walk, decisions and spend against other supervisors. Map stage names to trusted workflow operations. Validate approved commands and inputs independently of repository content. Boolean acknowledgments must be exactly `True` after the operation succeeds.

| Callback | Responsibility |
|---|---|
| `authorize(route, selection, unit, stage, work=None)` | Re-read the live grant and remaining capacity for this provider, harness, checkout, plan/spec and selection at admission and before each effect. Check reviewer availability and separate authority for reviews, repairs and local commits. At measured dispatch and edit, bind the exact work including prompt, files and spend. Refuse on revocation, a human gate, or unknown capacity. |
| `state()` | Return a dictionary with exactly four fields. `completed` is the receipted prefix of the plan. `closed`, `repair` and `recovery` are booleans. Return a stable snapshot throughout receipt verification. Set recovery at admission only for the pending measured unit with a reconciled gap. Clear it after verified recovery and before advancing to another unit or re-entering a completed boundary. Repair and recovery are mutually exclusive. |
| `receipt(unit)` | Independently verify the completion receipt against the current checkout, selection, revision and evidence. Return True for a verified receipt, False for confirmed absence. Raise on unknown or stale evidence. Use None for the milestone close. |
| `reconcile(unit)` | Return True only when effects, checks, spend and private reservations agree with the checkpoint and the indicated work can safely begin. Inspect interrupted commits, review rounds and close records before resuming. Use None for close. |
| `work(unit, stage)` | Return the existing drive work dictionary for implementation, repair or recovery. Repair uses purpose implementation. For roadmap `02.1` use milestone `roadmap.02.1` and phase `phase-02`. |
| `stage(stage, unit, proof=None)` | Perform or verify the named operation through the project's existing workflow entry points. Verify the actual exit and durable outputs before acknowledging it. At native attest, pipe the private proof (journal, session, completed) to the installed verifier on stdin for selected capture. |
| `review(stage, unit)` | At diff or close-review, verify the independently authorized review of the exact revision, including its findings ledger and any required panel. Reuse a verified current round on resume. Launch a new round only with current approval and capacity. Report findings needing repair in state. Keep close review separate. |

With a milestone budget, `review_current(stage, unit)` must reverify the saved close result against the unchanged clean checkout and current policy without launching a review. Return `True` only for that exact result. For a verified evidence-only gap, `review` may return `"repair-evidence"`. The controller then reserves a separately authorized `stage("close-recovery", None, None)` to correct and verify only the evidence, repeats exit gates and requires a fresh independent review. Escalate unresolved blockers on exhaustion.

For milestone work, `plan` verifies the plan gate. `prepare` covers admission, harvest, spec and ruling; `ready` verifies dependencies, the approved spec and remaining authority. After the measured worker stops, the installed controller rechecks its fresh reservation and matching observed journal run. The host runs `gates`, the independent `diff` review, any bounded repair and `affected-gates`, then `refactoring`. A diff finding sets repair for one authorized repair. Keep it set through dispatch. Run affected gates even if the repair clears the flag, and require a clear flag when those gates finish. A repair flag at admission, completion or any other stage leaves progress pending. If the native verifier needs another authorized review, leave the checkpoint pending until its requirements are satisfied. Run selected `attest`, then `record`, `commit` and `complete` under the project protocol. Publish the checked completion receipt before returning from complete. The loop reads eligibility again. Milestone close runs `exit-gates`, `close-review`, `sweep`, `close-ruling`, `close-record` and `close` with unit None, including the applicable close attestation and record commit. A refused close checkpoint reports `close-reconciliation`. Findings from close-review leave the walk pending there before sweep. Reconcile them through the close workflow before resuming.

A roadmap uses `ordinary` for implementation when capture is absent. Use the ordinary repair operation for findings when capture is absent. Keep focused gates, selected review and refactoring, final `regression`, selected native `attest` and `local-close`. For a native roadmap, attest runs the selected complete command and local-close commits and verifies its returned evidence. Publish the receipt for the named phase on its approved branch. Any merge needs separate authority. The call returns to its supervisor at that boundary.

On refusal, record the redacted pending stage. Retain private evidence outside the checkout. Resume by calling the same function with the saved selection after checking receipts, current authority and reconciliation. Implement host operations against durable checkpoints so completed effects can be verified on re-entry. If a partially completed phase cannot safely restart, leave it pending and finish reconciling it through its workflow. Settle an uncertain reservation as described above before starting an authorized recovery. A hand-off supplies context only. A manual native driver needs a fresh submit in the target checkout after arming: explicitly select manual operation and start that measured work there. An unattended refusal returns to the supervisor.

### Native phase capture setup

The optional routing SessionStart monitor never records usage. Disabled hooks can conceal stale producers. In linked worktrees require a trusted effective handler list for this checkout, client, session and definitions. If unresolved, inspect inheritance before adding any producer. Preserve the local refusal and require fresh admission at implementation entry.

At setup and after upgrades, authenticate the active installation and absolute Python 3.11+ independently. Inspect existing commands as text. Never run a discovered command or select the newest cache folder. Check `hook --help` only on the verified copy of `skills/coders/scripts/usage_capture.py`. Resolve the paths before writing the settings. Replace each angle-bracket placeholder with its actual value. Quote literal arguments for the client's shell, then JSON-escape the command. On POSIX use Python's `shlex.join` on the argument list and put `-E -s -S -B` between the interpreter and script to suppress environment overrides, site imports and bytecode writes.

#### New Codex projects with an installed plugin

After the owner opts into native capture, use the stable pair by default on POSIX with the standard Git marketplace at `~/.codex`, dvtm or dvtp, and an ordinary Git checkout. Versioned cache paths disappear on upgrades. Set `P` to the verified installed plugin root, `DVT_PYTHON` to a trusted stable absolute interpreter, `JOURNAL` to the private journal and `TRACES` to the authorized sessions directory. Export `DVT_PYTHON`. From the project root run

```sh
"$P/bin/dvt-python" -I -S -B "$P/skills/coders/scripts/codex_hooks.py" preview --project "$PWD" --journal "$JOURNAL" --trace-root "$TRACES"
```

Review both events, the exact command, source and automatic update permission with the owner. Inspect all effective sources, including user, managed, inherited, inline, plugin and external controllers. Require a single producer and exclusive settings access. Keep settings untracked. Honor **Skip setup**. Use the printed token only with approval covering this proposal.

```sh
"$P/bin/dvt-python" -I -S -B "$P/skills/coders/scripts/codex_hooks.py" apply --project "$PWD" --journal "$JOURNAL" --trace-root "$TRACES" --approve TOKEN --confirm-sources
```

On refusal inspect the sources again. Never append the manual template to work around a conflict. On success review and trust both definitions in Codex and perform the fresh checks below. Leave trust and disabled states to the owner.

The first event after an update checks the local dvt Git revision, provider manifest and installed capture and accounting files. The private launcher keeps project commands unchanged across compatible releases. Inspect `~/.local/share/dev-tools/codex-hooks/PROVIDER/active.json` for the revision. An interrupted or incompatible update leaves the previous pair running with `update-pending.txt` beside it. Repair the installation and verify a fresh turn. A damaged active pair stops capture. Review launcher replacement separately across every project using that provider. To withdraw, disable or remove only this pair in the client and remove private copies only after the last user.

#### Direct setup and client review

For synced delivery, Claude Code or another unsupported installation, use the reviewed direct setup below. For enrolled repairs follow the signed procedure. Choose the settings file by client below. Merge the two synchronous command handlers into its existing `hooks` object. Substitute `codex` or `claude` for `<HARNESS>`.

```json
{
  "hooks": {
    "UserPromptSubmit": [{"hooks": [{"type": "command", "command": "<PYTHON_EXECUTABLE> <USAGE_CAPTURE_SCRIPT> hook --harness <HARNESS> --journal <PRIVATE_JOURNAL> --trace-root <AUTHORIZED_TRACE_ROOT>"}]}],
    "Stop": [{"hooks": [{"type": "command", "command": "<PYTHON_EXECUTABLE> <USAGE_CAPTURE_SCRIPT> hook --harness <HARNESS> --journal <PRIVATE_JOURNAL> --trace-root <AUTHORIZED_TRACE_ROOT>"}]}]
  }
}
```

- **Local Codex (`codex`).** Use `.codex/hooks.json` at the trusted worktree root. In a linked worktree Codex can load hooks from the main checkout too. Inspect the effective sources and have the owner review and trust both exact definitions in CLI `/hooks` or desktop **Review hooks** / **Settings > Hooks**. Reopen in the intended worktree if the definitions are missing and review changed hooks again. [Codex hooks](https://learn.chatgpt.com/docs/hooks)
- **Claude Code CLI (`claude`).** Before adding hooks, inspect the starting directory's `.claude/settings.json` and check for `.claude/settings.local.json` in **both the main checkout and the starting directory**. Since v2.1.211, the CLI normally uses the main checkout's local file for worktrees on macOS and Linux and can still read a legacy copy in the starting directory. On Windows and under the [repository-root exceptions](https://code.claude.com/docs/en/settings#where-claude-code-keeps-the-local-file-in-a-git-repository), the local file stays beside the project settings. Confirm the active sources before selecting a file.
- **Claude Desktop Code tab (`claude`).** For a local [worktree session started from Desktop](https://code.claude.com/docs/en/worktrees#what-worktrees-share-with-the-main-checkout), use the **main checkout's** `.claude/settings.local.json`. Desktop loads project hooks and runs their commands there. A file only under `.claude/worktrees/<name>` misses that session. Keep `arm` and `check` in the **linked worktree** where the driver works. The hook uses the event's `cwd` to find it.

For either Claude client, check every affected checkout before editing a shared file. Reuse a working handler. When moving capture to the main checkout, obtain owner approval to remove the superseded worktree handlers and preserve unrelated hooks and settings. Verify that each session has one capture producer.

Use the same command for `StopFailure` and `SubagentStop` beside `UserPromptSubmit` and `Stop`. Use the authorized transcript directory under `~/.claude/projects`. Have the owner accept workspace trust if prompted. Inspect the loaded handlers in `/hooks` where available. If the changes do not appear, [restart the session](https://code.claude.com/docs/en/hooks-guide) and confirm the worktree before arming. Inside a fresh prompt run `check --harness claude --session "$CLAUDE_CODE_SESSION_ID"` with the armed scope and journal.

If `check --runs` returns `[]`, the journal has no matching run for this session and activation. If it lists only ended runs, the current prompt's submit may still be missing. In either case verify the effective `UserPromptSubmit` command, event worktree and journal before retrying. A missing submit and a hook that received an unarmed `cwd` look identical in the journal. [Probe the submit hook](#probe-the-submit-hook) to tell them apart. If Desktop cannot deliver a measured turn, keep required work pending and offer a verified CLI session or an authorized stream controller. Historical imports can recover counts but cannot satisfy entry or completion.

Keep the local settings out of commits. Use a canonical private journal outside the project's Git worktrees and the narrow owner-authorized local directory containing the driver's transcript (for example, the active Codex sessions directory or Claude project trace directory). The client passes lifecycle JSON on stdin. The observer reads the event's transcript under that root for usage and writes the evidence to the journal. Keep raw events, transcripts and the journal private. Use one event producer per session, accounting for inherited hooks as well as any existing Codex App Server stdio or Claude Code bidirectional stream controller.

Verify the active client locally with a fresh test prompt after arming the exact worktree and journal. Require entry `check` exit 0 inside the turn and the matching `check --completed RUN_ID` exit 0 with observed usage after it ends. Repeat after a changed definition or upgrade before relying on the source. A client needs both lifecycle events and a usable local transcript or an existing supported stream controller explicitly authorized for this scope. A completed turn with unavailable usage stays recorded as a gap. Correct the source and re-verify affected work in a fresh measured turn whose completed check exits 0 with observed usage. Repeating `Stop` for the old completed turn cannot recover the missing usage.

### Probe the submit hook

When one handler serves several worktrees, a submit that names another checkout and a submit that never fired leave the same journal (#292). In the armed worktree run `usage_capture.py probe` with the handler's `--journal`. It prints one line. Send that line alone as the next prompt within ten minutes, in the client you are checking. Then run the same command with `--result`.

- `match` (exit 0). The submit named this checkout. If the message adds that the transcript is outside `--trace-root`, it exits 1. Ask the owner to authorize the narrowest directory that holds this driver's transcripts. Never widen the root yourself.
- `different checkout` (exit 1). The handler and journal work, but the event named another directory. Open the driver in the armed worktree.
- `no observation` (exit 1). Nothing usable arrived. Check that `UserPromptSubmit` is loaded and uses this journal. A client that adds text to the prompt gives the same answer.

Each line works once and a new probe replaces the last. A probe never opens a run, so it cannot satisfy entry or completion and its prompt stays unmeasured. After a match, send an ordinary prompt and repeat the entry check. If entry still finds no run, compare `--session` or `CLAUDE_CODE_SESSION_ID` with the hook's `session_id`. The check cannot say whether another session was recorded. Results name no path or session. The state is a private file beside the journal.

### A capture path stopped working

Check the journal file (mode 0600) and its immediate directory (0700). A private file in a 0755 home still blocks the writer. For `journal-directory-not-private`, have the owner review the directory permissions. Never change permissions or switch journals as part of a path repair.

Inspect the client's loaded sources with the owner, even on a synced or unenrolled project. Compare the two literal commands, file of origin, interpreter, harness, journal and trace root. Include user, managed, plugin, parent and other settings, and any stream controller. The workflow routing prompt and write guard are separate handlers. Preserve both. Check every inheriting Codex checkout before changing main. Check Claude Code project settings as well as local settings. Never shadow an inherited pair. If visibility is incomplete, the pair differs, or more than one producer could fire, stop and have the owner reconcile sources in the client first. Keep ordinary one-time setup available without enrollment.

For Codex, count the current checkout's local handlers and those inherited from main. A sibling's local pair affects only that sibling. Keep the complete inventory for a signed repair. Check every local pair for conflicts before changing an inherited pair. Compare literal arguments and review each event's original spelling. Only the owner can identify unrelated synchronous groups after checking every command in them.

For an enrolled milestone with a verified identical installation move, follow the [private owner procedure](https://vasiloglou.github.io/dev-tools/milestone.html#capture-repair). Resolve the selected workflow first. In either `dvtp` or `dvtm`, use the verified Codex invoking root or Claude Code plugin root and `skills/process-milestone-phase/scripts/milestone_grants.py` (also under `skills/process-phase/scripts/`). The owner supplies a complete private inventory and excludes other writers through reload. Run `capture-preview` with the pinned Python and `-I -S -B` outside Git. Only an exact stale proposal signed separately in `dev-tools-capture-repair` can go to `capture-apply`. Never publish the preview or signature. On refusal inspect again before doing anything. Changed assets or scope need fresh trust and a decision on affected terms. After a repair review the changed commands in the client, reload and repeat both measured checks above.

## From Codex Desktop

Submit and stop hooks receive event JSON on stdin in a separate process. Reading a turn ID there cannot export `DVT_CURRENT_TURN` into the Desktop skill's shell. Native Desktop delivery is unverified. For native capture the trusted launcher must supply the fresh binding independently. With an external supervisor, the Desktop chat requests the work and a separate Codex CLI turn performs it.

If optional capture is declined, continue the ordinary roadmap without launching a controller. For opt-in, save `NN-DVT-VERIFICATION.json` and its matching owner decision as described in the roadmap skill under [Installed selection](https://github.com/vasiloglou/dev-tools/blob/main/skills/phase/process-phase/references/verify.md#installed-selection).

From the approved checkout root run the passive check with the selected installation.

```sh
python3 -E -s -B "$installed_plugin_root/skills/coders/scripts/usage_controller.py" inspect --repo "$approved_checkout" --client codex
```

Exit 0 leaves qualification pending. Obtain separate consent for the CLI launches and private data access. Bind the checkout, branch, provider, account, model, prompts, files and authorized state and trace roots. Check revocation, deadline, remaining launch capacity and any spend cap before dispatch and each edit. Reserve qualification and implementation on first use. A compatible hit needs only the work grant and one launch. Keep native observers disabled on this controller route.

In the trusted external supervisor, reuse the isolated Python import path and approved `route` from **Drive one measured Codex turn** and the callbacks from **Advance from a trusted supervisor**. Use the setup portions of those examples. Call only `advance` for this workflow. The host resolves `installed_provider` from the approved dvtp or dvtm installation and validates the saved decision for this checkout and phase before supplying its normalized `selection`. Its `work("01.1", "implementation")` callback supplies the authorized prompt and files for `roadmap.01.1` and `phase-01`.

```python
from usage_controller import Blocked, advance

expected = dict(scope="roadmap", provider=installed_provider, harness="codex",
                milestone=None, phase="01.1", phases=["01.1"],
                verification=dict(native=True, capture=True, review=False, refactoring=False))
try:
    if selection != expected:
        raise Blocked("Restore the approved capture-only selection for phase 01.1.")
    result = advance(route, selection, supervisor)
    if result["status"] != "completed":
        raise Blocked("Phase completion pending.")
except Blocked as pending:
    supervisor.record_pending(str(pending))
```

The controller takes `current_turn` from the App Server `turn/start` response, checks fresh entry before a scoped write and checks observed usage after the matching driver's `turn/completed` and stop. The supervisor runs the gates, final regression, attestation and local close for this phase. Keep prompts, paths, turn identifiers, journals, traces and attestation input private.

Without a supervisor, offer setup and leave required work pending. Refuse edits on missing qualification, changed checkout or provider, mixed producers, exhausted capacity or revoked consent. An interruption or a child-only stop leaves driver completion pending. Reconcile the work and charges before authorized re-verification. Governed work also requires `governed.py enter` before edits and attestation for that admitted run. Leave it pending if the host cannot perform both.

## Agent versions

Use `coders versions --driver TOOL` to see which CLI and model each role uses. A missing executable or a registry that cannot answer shows unknown. The driver row claims no model, and built-in reviewer defaults are marked. The pool lists configured coders even when absent from PATH. Use `--no-latest` for an offline table.

The four workflow entry points call `versions --due`. Exit 3 requests an answer and a fresh stamp exits 0 silently. Record the owner's answer with `versions --answered keep`, `update` or `later`. Each answer starts a fresh interval. Version checks may run CLI version flags and npm registry reads. The table suggests `agy update` for Antigravity CLI and npm commands for npm-managed installations. Do not infer an available Antigravity version from the npm registry. Execute a command only on the owner's explicit approval. Add `.devtools/coders.local.json` to the project's Git ignore rules. A linked worktree uses the main checkout's stamp when it has none of its own.

`interval_days` defaults to 14. `version_timeout_seconds` defaults to 4 per probe. `review_script` overrides the adjacent milestone review helper with a project-relative path. Neither a pool nor a reviewer script is required to show the driving tool.

## Coding rounds

The phase supervisor records each scope gate and retention decision with `round --phase-dir FOLDER --task ID --coder TOOL/MODEL --round N --outcome accepted|scope-refused|test-failed|failed --scope-exit N --added N --seconds N` and one of `--kept` or `--discarded`. Use the actual model after a switch. A supervisor edit is a primary round with its own scope gate and retention decision, including a takeover after discarded rounds. Round numbers start at one. The default run is primary. A trial run uses `--run trial/TOOL/MODEL --discarded`. Use `--replace` to correct the same task, run and round.

The committed file is FOLDER/coders-rounds.jsonl, one JSON object per line with version 1, task, run, round, coder, outcome, scope_exit, added, seconds and kept. FOLDER is a direct child of the project setting `phases_dir` (default .planning/phases). Obtain the project-unique task trailer from `stamp --task NN-MM-T1`. Each task with retained work gets one commit with that trailer and one author trailer per contributing coder. At phase close use `check --base BASE --phase-dir FOLDER`. The check searches reachable history for the task commit, including after a cherry-pick. It also checks that task trailers in the selected history range have a primary ledger row. A broad range can include a task recorded in another phase.

The report adds primary round counts when a ledger exists. Use `--phase-dir FOLDER` to select one phase. The Git history bound applies to commit metrics. Each participating coder gets one task credit. Only round one's coder gets the first-round opportunity. A run's final outcome comes from its highest numbered round.

## Native milestone assignments

An approved `dvt-execution` declaration selects explicit pool checks for NAME/phase-N in either plugin. Inspect `coder_pool.py show` locally. Require the exact available tool/model and account, with risk `any`. All models of one tool/account share its limit. Count isolated trial tracks too. Apply the local trial filter and phase cap even for an explicit request. Keep environment overrides and capture data private. Use `milestone wave-resume` to check the reservation before continuing an interrupted worker. It grants no new dispatch. Restore a missing branch for a pending reservation before resuming it. Follow the milestone guide for separate review and adoption. Confirm retention permission for every candidate, including unchosen trial work, since the landing preserves each commit in branch history.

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

A task name alone can pair different briefs. Use the version 1 comparison for matched coverage. Both reports read existing local evidence. They never start a provider, rerun a test, reserve capacity, select a winner or apply a patch. Confirm permission to retain each candidate first.

### Roadmap

Commit a contract on the common base. Use `--contract PATH` on an already authorized trial. Give a nonempty path and omit the option at import, when the receipt selects the contract. Without an explicit path, a root `contract.json` on the base with the same task ID, `brief_sha256` and `max_rounds` triggers full validation. Another task's lock or unrelated application data leaves an ordinary trial unpaired. The project must enable both tools in addition to the developer's local pool consent. Use a full primary tool/model for a matched run. Use literal paths, a nonempty requirement map and one locked Python test driver covering the requirements. Insert SHA-256 of the exact committed bytes.

```json
{
  "version": 1, "task": "04-01-T1", "primary": "codex/fixture-a",
  "brief": "brief.md", "brief_sha256": "BRIEF_DIGEST",
  "requirements": {"R1": "Double the input", "R2": "Add one"},
  "tests": [{"path": "verify.py", "sha256": "TEST_DIGEST"}],
  "paths": ["answer.py"], "max_added": 4, "max_rounds": 1, "timeout": 10
}
```

Give both isolated copies the same base, brief, scope, test, per-command timeout and round limit (one with `--one-round`, otherwise two). Use the same interpreter as the supervisor and test argv `["/absolute/python","-B","verify.py"]`. Record primary rounds normally. Keep the tested primary edits in their separate checkout at the base, with new files added to its private index. After checking the final primary test exit, the supervisor can run

```sh
coders trial --phase-dir FOLDER --import-result RESULT --primary-tree COPY --primary-test-exit 0
coders report --phase-dir FOLDER --json
```

Supply the observed exit even for a failure. The import joins the trial receipt to the ledger and creates `primary.patch` and `comparison.json` beside the task's run directories. Keep this entire evidence directory ignored and private. Reimport preserves added observations. Keep the local reservation and `comparison-run.json`. Losing the evidence leaves only a historical result. A changed primary, a different contract, unverified scope or an absent test cannot increase matched coverage.

Approve both paths of a rename. Both implementations record the old path as a deletion and the new path as an addition. Replay accepts Git’s quoted and unquoted UTF-8 paths when they match the approved names.

Keep both patch files even if a coder made no edits. A verified zero-byte patch records zero additions and deletions. A missing file excludes the pair. Git can also record a regular file's executable-bit change or the creation or deletion of an empty file without text hunks. These paths still need scope approval. The observed test exit decides the outcome.

### Milestone

Use `coders report --wave PATH/packet.json --json` with the committed, project-relative `phase-N-wave-K/packet.json` from `wave-audit`. The approved spec is the common brief. Assignments bind requirements, exact paths and the line limit. Each candidate is one direct child of the committed admission with at least one changed path. A mode-only change can qualify. Keep the assignment's `dvt-track` line on the private candidate and check `Coded-By` on counted history. Retain the original reservation and test lock. Keep the developer-local trial policy in force, including the cumulative phase cap. An explicit `trial_of` request still needs an eligible primary.

Record observations privately in the Git common directory under `coders-comparisons/PACKET_SHA256.json` using the packet's `packet_sha256`. Map each track ID to an object containing `assignment_sha256` from the start record, `candidate` from the packet, `workspace_sha256` (SHA-256 of the filesystem bytes of the resolved isolated checkout path), `seconds` (whole seconds or null), `tests`, `usage` and `review`. Supply one `{"path":"NODE","exit":0}` per locked pytest node ID with its actual exit. An unlocked wave or a missing observation has no matched denominator. Existing review, explicit adoption and retention rules still apply to both commits.

### Reading the evidence

For either workflow, record only authorized, deduplicated observations in each candidate's `usage` list, one object per observation with `fresh_input`, `cache_read`, `cache_write`, `output` and `reasoning_output`. Use integers including measured zero, null for unknown, and an empty list for unavailable usage. Set `review` to null when unavailable, `[]` for a completed empty review or a list like `[{"id":"F1","class":"hardening","reproduced":true}]`. Only reproduced findings count, by blocking, hardening and completeness.

Read `comparison.pairs` for outcomes and exclusions. Each eligible pair counts once per fully observed metric in `coverage`, including failed tests. The final edit supplies additions and deletions. Attempts and time include retries. Token subtotals retain unknown-row counts. Keep the older `trials` totals separate. Replay checks consistency of the retained evidence. It cannot authenticate a supervisor's observations, prove runtime isolation or infer equivalent costs. Keep raw logs, prompts, commands, developer paths, account data and patches out of shared summaries.
