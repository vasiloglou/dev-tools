# Repeating the [#158 qualification](README.md)

Use new disposable checkouts with the owner's permission. This run used the
released files at `3d14c43b23058db9e57412752838a85abf919006` on beast-3.
It left both development clients' settings alone. The run used no account,
paid model, or real consumer repository.

## What the observations establish

[Native observations](native.json) contain 12 combinations of client,
installation and condition. There are 18 observed hook invocations and 12
repeats with the interpreter called directly. Each observed launch had
exactly one fresh `SessionStart` event with source `startup`, a nonempty
session ID and the expected working directory. Each hook exited 0 with empty
stderr. Each repeat confirmed either the diagnostic count in the Codex
request or successful hook execution in Claude Code's startup log.

The observer was an external executable selected through `DVT_PYTHON`.
It forwarded the same arguments and stdin bytes to Python 3.11.18, returned
both output streams and propagated the exit code. It recorded the event
type, source, presence of a session ID, checkout match, client argument,
bootstrap digest, exit code, stderr length, known diagnostic or silence,
and presence of an effective handler map. Unexpected output was classified
without retaining its contents. The public evidence omits raw requests,
environment variables, identifiers, credentials, logs and private paths.

The command digest is SHA-256 of the UTF-8 `command` string in
[`startup_group(client)`](../../../../../skills/workflow-routing/scripts/hook_setup.py).
The bootstrap digest covers the Python source supplied to `-c`. Both
installed copies of `hook_setup.py` had SHA-256
`9d3236315bab16d0b1ce7058f25c9f45ad8ac9da4e22c565e481b2200793c013`.

## Fixtures

1. Create a Python 3.11 environment with pytest and pexpect outside the
   projects. Give each client and plugin pair a fresh home, client settings
   directory, temporary directory and Git repository on `main`. Ignore
   global Git configuration. Use an explicit environment with no inherited
   account credentials. Keep the selected plugin outside the project.
2. Install Codex plugins from the local release marketplace with
   `codex plugin marketplace add PATH` and `codex plugin add NAME@dvt`.
   For Claude Code use `--plugin-dir PATH` on a separate copy. Compare every
   installed file's relative path and SHA-256 to the packaged plugin, and
   read the version from the manifest. Select `dvtp` for phase and `dvtm`
   for milestone in both clients.
3. Follow [the ready fixture](../../../../../tests/test_consumer_startup.py#L263)
   with the installed root as `DVT_READINESS_ROOT`. Prepare the manual Git
   hook and demo catalog. Set the client provider, preview the readiness
   setup with `--target main`, apply the matching token and record the
   fixture's choices. Decline optional comparison in both workflows.
   Use [feature_handlers](../../../../../tests/test_commit_install.py) case
   33 with capture declined for phase, and case 1 with required capture
   configured for milestone. No trial or capture qualification was attempted.
4. Commit the disposable fixture, create a linked worktree from the healthy
   commit and grant each checkout local readiness permission for one day.
   First establish the expected outputs by offline replay. Then launch each
   real client separately in the healthy primary checkout, the primary
   checkout with the demo page removed, and the intact linked worktree.
   Never supply a reconstructed effective handler map to a native client.

## Client trust and observation

**Codex CLI 0.174.0.** In the isolated Codex home, trust the fixture project.
Use [the app-server client](../../../../../tests/workflow_routing/run_hook_smoke.py)
to compare `hooks/list` with the installed definitions. Only trust the
reviewed `sessionStart` hash through `config/batchWrite` on `hooks.state`.
List it again and require the same hash, source and command with
`trustStatus=trusted`. This follows [Codex hook trust](https://learn.chatgpt.com/docs/hooks).
The linked worktree listed the primary project's source. Verify the identical
hook files in both worktrees and separately check the event's actual cwd.

An initial app-server `thread/start` alone yielded no observed callback in
three seconds. The measured path was a fresh
`codex exec --sandbox read-only --ephemeral --json --enable hooks --disable apps`
with a fixed test input, web search disabled and a local-only Responses
provider. Configure the provider to require no account and make no retries.
Bind an HTTP listener to a temporary loopback port, count each exact
diagnostic in the request in memory and deliberately return HTTP 400.
The launcher exited 1 on that refusal in all 12 runs. The receiver saw one
request per run, with zero matching lines when healthy and exactly one
matching line for either warning. The check ends before model inference.
There is no evidence here for an idle Codex window or an assistant reply.

**Claude Code 2.1.337.** Use a separate `CLAUDE_CONFIG_DIR` with only
onboarding preferences initialized, nonessential traffic disabled, a local
unavailable provider and `--strict-mcp-config --setting-sources project,local`.
Start the interactive CLI in a terminal. Verify the path and the hook warning,
select the trust option for the disposable project, and confirm the client's
saved project trust. Close the terminal after the event, without submitting
a prompt. Start fresh for each remaining condition. The original project
trust persisted through the linked launch.

For each condition also run [Claude Code's startup-only mode](https://code.claude.com/docs/en/hooks#setup)
with `--init-only --debug-file FILE` and the same settings and plugin.
Require exactly one completed readiness command in the debug log. All 12
startup-only processes exited 0 and printed nothing. Hook stdout was observed
at the interpreter boundary. The CLI's quiet terminal alone cannot establish
a healthy result.

## Timing and focused checks

Run from the release root on beast-3 with the virtual environment active.
The following selects the same four pairs as the
[close supplement](../close/qualification.md). Use a new output file for
each run. The measurement uses the stock synthetic fixtures and interpreter,
without the native observer. In both runs a separate sampler called
`os.getloadavg()` every five seconds and immediately before and after each
`timed_path` call, outside the timed subprocess loop.

~~~sh
python -B - --output timing.json <<'PY'
import sys
sys.path.insert(0, "tests")
import test_consumer_startup as startup

startup.SCOPES = [
    (provider, workflow, client)
    for provider, workflow in [("dvtp", "phase"), ("dvtm", "milestone")]
    for client in ("codex", "claude")
]
# For run B, reverse this list before calling timing().
sys.exit(startup.timing())
PY
~~~

The original focused regression gate exited 0 with seven selected cases and
83 deselected. Its start and finish times were not retained. We repeated
the same command on beast-3 against the same release after both timing runs.
The [rerun log](focused-pytest.json) records the UTC interval, versions,
command, exit code and both output streams. It establishes the result of
the rerun only.

~~~sh
python -B -m pytest tests/test_consumer_startup.py -q -k 't3_delivered_startup or t6_effective_producers or t1_synced_setup or t4_disabled_client'
~~~

For each timing file, independently sort the 100 `samples` by `ms` for each
case and compare element 95 (one-based) to `p95_ms`. Check `status`, `lines`
and `valid` across cold, warmups and samples. Only drift and unresolved
inheritance should emit one line. Match each case to one start and end in
the corresponding load log. Keep the reference verdict separate from
the per-case comparison.
