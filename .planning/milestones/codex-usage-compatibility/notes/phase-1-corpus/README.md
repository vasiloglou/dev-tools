# Phase 1 casebook for #256

Read this page before the separate answer key. Record the exit, public streams,
furthest permitted effect and journal outcome for each case. Use both dvtp
and dvtm in isolated copies. No account, real server or turn is needed.

## Inputs

Use the linked checkout B in [the controller fixture](../../../../../tests/test_usage_controller.py).
A is its parent checkout. The route selects an absolute executable in a
separate trusted directory. The synthetic process records every invocation.
Its banner is the ASCII string `codex-cli 0.179.0` followed by LF. Its
protocol is the 0.179.0 export, with one mutation per row. Keep everything
else fixed, including the banner. Apply shape changes to every corresponding
reference unless testing disagreement. Never use an answer as an input.

[Export metadata](export-metadata.json) records the two real, no-turn exports
on beast-3. Resolve the cached Darwin arm64 0.177.4 binary and the installed
0.179.0 launcher. For each use a separate temporary directory for HOME and
cwd, only a trusted PATH with Node, and no account inputs. Run `--version`
and `app-server generate-json-schema --experimental --out schema` under
that directory. Hash the compact JSON array of sorted pairs of POSIX paths
relative to schema and lowercase SHA-256 of the file bytes. Compare the
manifest, [projection](export-summary.txt) and raw definitions before freezing
test inputs. The [old inspection](baseline-inspect.txt) is historical.

## Inspection inputs

Use `inspect --repo B --client codex` from B. Supply `--executable` except
in P0. For P2 change cwd to A. For P3 use a relative executable.

| ID | Single variation |
|---|---|
| P0 | Plain command with an incompatible client first on PATH |
| P1 | Original 0.179.0 |
| P2 | Wrong cwd |
| P3 | Relative path |
| P4 | Original 0.177.4 with matching banner |
| P5 | Reordered definitions, extra description and unused client method with banner 0.180.1 |
| P6 | Version subprocess exits 127 and writes a private canary |
| P7 | Banner has a second line with a canary |
| P8 | Export process stalls |
| P9 | Export writes a symlink instead of a schema |
| P10 | Leave threadId in properties but remove it from required in turn/completed |
| P11 | Add paused to TurnStatus |
| P12 | Add item/tool/other to ServerRequest |
| P13 | Remove experimentalFeature/list |
| P14 | Refuse schema generation after reporting a valid banner |
| P15 | JSON contains conflicting duplicate method keys |

## Runtime inputs

Use the synthetic supervisor, real reader and real journal in disposable
directories. Change one fact per run. For a mediated edit first qualify
the same unchanged route. Use the existing late-header and drift fixtures.

| ID | Scenario |
|---|---|
| R1 | Qualify then edit with each original export and matching versions |
| R2 | Skip inspect and drive with P10 |
| R3 | Approve 0.177.4 but select the 0.179.0 executable |
| R4 | Replace the executable after the probe, again after qualification in a separate run |
| R5 | Native header reports 0.177.4 for 0.179.0, once immediately and once after a queued edit |
| R6 | Replace token_usage_record with token_count, then independently omit a required counter |
| R7 | Terminal belongs to another turn, lacks identity, or reports paused |
| R8 | Send a valid late header and a matching edit request |
| R9 | Exchange catalog page order without changing any effective values |
| R10 | Change a flag, a registration or a capability independently. Repeat drift after a bounded retry |
| R11 | Unknown enabled effective feature or incorrect lifecycle for a pinned feature |
| R12 | Advance after a replaced route, with P10 on an unchanged identity, or with an unrelated host error carrying a canary |
| R13 | Revoke permission before probe, launch, dispatch or replacement in separate runs |

Measure at the public surface and record the event order. Compare the private
journal locally. Keep raw streams, private paths and identifiers out of reports.
