# Native startup qualification for [#158](https://github.com/vasiloglou/dev-tools/issues/158)

**17 December 2026 (EST, UTC−05:00) · Consumer readiness T8.** Both clients ran the installed
`SessionStart` command for both plugins. The hook wrote nothing to stdout or
stderr on healthy checkouts. Removing one indexed page produced exactly one
line on stdout. The [native observations](native.json) distinguish a quiet
hook from a skipped hook.

## Owner ruling · 17 December 2026 (EST)

The [original close](../../008-close.md) left T8 with the owner. After
reviewing the results of the approved checks on beast-3, the owner ruled

> Accept the tested CLI paths and host-specific timing. Record the ruling and keep resolved linked-worktree inheritance unqualified.

**Accepted for `plugins-v0.2.85` ([3d14c43b](https://github.com/vasiloglou/dev-tools/tree/3d14c43b23058db9e57412752838a85abf919006)).**
The ruling covers the four CLI and plugin combinations below and the handler
timings observed on beast-3. It preserves the reference-machine verdict and
the 300 ms criterion. No general support or latency claim follows.

**Resolved linked-worktree inheritance remains unqualified.** Both clients
demonstrated the warning for unresolved inheritance. Only the synthetic
cases supplied a resolved handler map.

## What fired

| Client | Installation | Healthy | Missing page | Linked checkout |
|---|---|---|---|---|
| Codex CLI 0.174.0 | dvtp 0.2.85 · roadmap | Quiet | Index warning | Inspect handlers |
| Codex CLI 0.174.0 | dvtm 0.2.85 · milestone | Quiet | Index warning | Inspect handlers |
| Claude Code 2.1.337 | dvtp 0.2.85 · roadmap | Quiet | Index warning | Inspect handlers |
| Claude Code 2.1.337 | dvtm 0.2.85 · milestone | Quiet | Index warning | Inspect handlers |

Removing `docs/components/modules/demo.md` from the primary fixture produced

~~~text
Inspect index setup with feature doctor before starting work.
~~~

Each linked checkout had its own permission and an intact index. Neither
client supplied `DVT_EFFECTIVE_HANDLERS`. Both emitted

~~~text
Inspect effective session handlers before adding any capture producer.
~~~

Desktop startup, live sync and mixed installations, and user-visible
notification delivery remain outside the tested CLI paths.

## Handler timing

All 4,240 synthetic hook invocations exited 0 with the expected line counts. Across both
runs, the highest case p95 was **256.20 ms for Codex** and **274.08 ms for
Claude Code**. Both peaks occurred with the missing page on dvtm.

The [Phase 5 criterion](../../notes/phase-5-spec.md) is a nearest-rank p95
of at most **300 ms per case**, excluding client launch. Every cell gives
the p95 in milliseconds for run A followed by run B. Cold times, five warmups
and all 100 fresh process measurements per case are in the raw files. The
95th sorted measurement determines each p95.

| Client | Plugin | Healthy | Missing page | Local refusal | Linked, unresolved | Linked, resolved |
|---|---|---:|---:|---:|---:|---:|
| Codex | dvtp | 156.10 / 155.27 | 168.95 / 156.02 | 41.10 / 40.52 | 91.42 / 84.49 | 155.75 / 155.57 |
| Codex | dvtm | 180.76 / 247.23 | 188.86 / 256.20 | 44.50 / 60.45 | 84.41 / 105.01 | 166.83 / 201.32 |
| Claude Code | dvtp | 154.47 / 183.59 | 154.68 / 155.14 | 40.39 / 40.50 | 83.34 / 84.48 | 156.43 / 156.89 |
| Claude Code | dvtm | 190.33 / 187.30 | 274.08 / 250.20 | 56.08 / 51.53 | 135.03 / 116.37 | 242.00 / 242.87 |

**Host.** beast-3, Apple M5 Pro, 18 logical CPUs, arm64, macOS 27.0.1
(26A434), Python 3.11.18 and Git 2.54.0. Load logs record one-, five- and
fifteen-minute averages every five seconds and at case boundaries in UTC.
The machine was shared. No artificial load was applied.

The report and ruling use America/New_York. The load logs span 00:17–00:26
UTC on 18 December, or 19:17–19:26 EST on 17 December. The 18 native
observations and 12 direct repeats span 00:19:44–00:21:01 UTC, all within
run A.

| Run | Order | One-minute load range | Cases above 300 ms | Harness exit |
|---|---|---:|---:|---:|
| [A](timing.json) · [load](load.jsonl) | dvtp then dvtm, Codex first within each | 1.914–7.156 | 0 of 20 | 1 |
| [B](timing-repeat.json) · [load](load-repeat.jsonl) | dvtm then dvtp, Claude Code first within each | 3.241–9.196 | 0 of 20 | 1 |

The original focused pytest run has no recorded start or finish time, so
its overlap with either run is unknown. A [timestamped rerun](focused-pytest.json)
after both measurements exited 0 with seven selected tests and 83 deselected.

The [timing harness](../../../../../tests/test_consumer_startup.py#L1200)
recognizes only an Apple M5 Max on macOS 26.6.2 with Python 3.11 as its
reference. On this host it reports `model="other"`, `reference=false` and
`meets_budget=false`. We kept that verdict and the original threshold.
The [earlier timing runs](../close/qualification.md) remain separate.

[Procedure and verification](procedure.md) · [Phase 5 amendment](../../notes/phase-5-amendment.md)
