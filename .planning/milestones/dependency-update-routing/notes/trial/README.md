# Phase 3 dependency routing trial

Run from the repository root with Python 3.11 or newer. The supervisor freezes
the commands, model, prompts, fixture bytes and driver hash, and authorizes the
live run under the phase 3 prelaunch gate after the supervisor's no-turn
handshake. Set `TRIAL_AUTH_JSON` to the path to the approved Codex ChatGPT login
file. Use the approved subscription with auto top-up off.

```sh
export TRIAL_JOURNAL="$(mktemp -d)"
uv run --offline --no-project --python 3.11 python tests/dependency_trial.py run --journal "$TRIAL_JOURNAL" --auth-file "$TRIAL_AUTH_JSON" --codex codex --timeout 180 2>> "$TRIAL_JOURNAL/protocol.stderr"
uv run --offline --no-project --python 3.11 python tests/dependency_trial.py packets --journal "$TRIAL_JOURNAL" > "$TRIAL_JOURNAL/packets.json"
uv run --offline --no-project --python 3.11 python tests/dependency_trial.py summary --journal "$TRIAL_JOURNAL" --verdicts "$TRIAL_JOURNAL/verdicts.json" > "$TRIAL_JOURNAL/summary.json"
```

Keep the same private journal if continuing after a stopped run. The driver
locks the journal, reserves a slot before opening its app-server and skips
every reservation on continuation. Add `--limit 1` to the `run` command for
one new slot per invocation. A billing, authentication, model or prelaunch
qualification failure halts the schedule. The run command exits 0 when all
18 slots have been attempted or the requested batch ends, provided the schedule
has no halt. Each slot's checks and recorded outcome determine the result.

Each slot gets its own Codex CLI 0.174.0 app-server process over stdio. In
paired slots, both initial turns are dispatched to separate ephemeral native
threads before reading either result. At the barrier the driver verifies and
publishes the proposed producer change. The next turn uses the same reader
thread. A single implementer receives both assignments in one thread. The
controller mediates producer steering in both paired arms. Its only added
routed input is the Pilot notice and verified current artifact for an affected
reader. The trial measures controller-mediated native delegation on this fixture.
Peers have no direct transport. The independent producer changes metadata,
leaving the reader output pinned to v1.

The launcher copies only the approved login into a disposable private home.
Before each slot it requires a ChatGPT Plus or Pro-family login, explicit
`ordinaryUsageAllowed: true`, and more than 20 percent headroom in every
reported usage window. Available credits can appear in a qualifying response.
The authorization covers included usage only. The driver halts on spend
controls, missing usage evidence or provider rejection. The launcher pins
`gpt-6.2-sol` at low effort with approval never, read-only sandbox and an
empty working directory. Hooks, apps, MCP, web search, agent spawning and
external worker tools are disabled. Configuration warnings and account updates
after the account response halt the schedule. Tool activity, unexpected
protocol identity or a model reroute refuses the slot. A failing event can
emit its method name alone on private stderr. The controller issues one
request per assigned turn and terminates the process on a reported retry or
provider error. The protocol only exposes retry behavior that the server
reports.

Only bounded JSON proposals are accepted. The driver writes the proposed
mapping before running the focused and integration checks. Saved evidence
includes the exact UTF-8 fixture and mapping bytes with SHA-256, observed
responses with unrecognized digests masked, and the status of every attempted
slot. Worker text outside the constrained fields and protocol, account and
thread identifiers are kept out of the results. Keep the journal and all
temporary login files outside Git.

Implementation time starts when the controller assigns work after
qualification and ends at the final reader reply or observed failure. A
failure before assignment has zero implementation time and an explicit
dispatch flag. Each clock value is a monotonic nanosecond offset. Publication
is the Pilot commit point, relay is the successful continuation write
containing the notice, and first verified use is the observed reader reply
reporting a current digest the driver supplied. Focused and integration checks
and independent review have separate time fields. A turn needs its own
`thread/tokenUsage/updated` observation. The controller counts the final
cumulative total once per thread and adds the threads within the slot.
Message count comes from worker input blocks, including any producer steering
and coordinator notice. A null means lost evidence, zero is an observed
count, `none` means an applicable event was observed not to occur, and
`inapplicable` identifies a measure outside the assignment. A blocked check
cannot count as success.

The packet export sorts by opaque per-slot key and omits arm, repeat, slot ID,
trace and costs. Freeze the exported batch before giving it to the independent
agy reviewer. Ask for a correctness verdict on each packet's mapping and
artifacts, including failed slots, with no other packets' verdicts in the
review input. Save the returned verdicts and separately measured review times
in `verdicts.json`. Its top-level object maps packet keys to objects of this
shape.

```json
{
  "<packet-key>": {"verdict": "pass", "elapsed_ns": 12000000}
}
```

Use `fail` for a negative verdict. Use null for unavailable review time.
An absent verdict or lost required observation makes adoption inconclusive.
The summary reports all six matched pairs, each independent overhead median,
all three dependent relay ratios and the selected baseline under plan §9.
Unattempted slots block completion. An unmeasurable relay ratio affects only
the direct-delivery proposal.
