# Phase 1 · Observe a Python console invocation

## 1. Status

**Delegated approval (auto=true), December 7, 2026.** [Owner gate](phase-1-owner-ruling.md).

## 2. Provenance

Derived from the [milestone plan](python-command-reachability-plan.md), §§0–4 and 9–10, at the planning baseline `97e0c432212761fceab2da9710ee21a4b27e9ca8`. The [predecessor Phase 5 record](https://github.com/vasiloglou/dev-tools/blob/97e0c432212761fceab2da9710ee21a4b27e9ca8/.planning/milestones/reliable-phase-checks/006-phase-5.md) establishes the static dispatch baseline. The [evidence verifier](../../../../skills/commit-checks/scripts/reach_evidence.py) already creates a revision copy and calls a trusted [probe](../../../../skills/commit-checks/scripts/reach_probe.py) under a timeout. Drafted from source inspection. The initial plan review considered the prior draft as context. The current draft addresses that review’s launcher, identity and measurement findings.

## 3. Obligations

| Source | Discharge |
|---|---|
| Plan P1 and §9. “A single scenario runs once, matches its control command’s exit and stdout, and correctly classifies every requested body. A denied scenario executes zero project code. A broken or timed-out run cannot yield a completed observation. Compare both routes and the renamed fixture.” | Design below and cases T1–T8 |
| Plan §0, §2 and §6. Bind evidence, isolate the selected revision, keep static queries source-only and preserve existing gates. | Execution order, report fields, T3–T8 |
| Plan §§3, 5 and 8. Integrate the predecessor, deliver through supported installation layouts and document the user-visible command. | Phase-entry baseline comparison, T8, standing rules and packaging gates |
| Plan §10. Runtime boundary, command outcome and trusted policy. | D1–D3 before implementation |
| Predecessor Phase 5 boundary and v1 declaration support | Existing public dispatch and evidence suites in T8 |

## 4. Standing rules

| Rule | Application |
|---|---|
| A script change comes with a test | Exercise the CLI, snapshot, probe and resolver using T1–T8. |
| The plugins are rebuilt, and released under a new version | Bump using the project command, regenerate both deliveries and index, then run generated-plugin and strict-index gates. The owner controls release publication. |
| A wording change says what prompted it | Explain the distinction between separately replaying a function and observing its entry under a console invocation. |
| Shared skills stay general | Use `[project.scripts]`, a scenario and a generic fixture. Repeat with different names in T2. |
| Both agents read the same file | Verify the reach reference and companions through dvtp, dvtm and the supported sync layout in T8. |
| Captures on the site are real output | Capture the selected and unselected function rows from the executable fixture. |
| The page that describes it is updated too | Add the observation flow to the adoption guide and link the reach reference. |
| Evidence has a scope | Bind revision, inputs, arguments, environment identity and exact target identities. T1, T3, T5–T7. |
| The default query reads source | Invoke runtime work only on the explicit observation path after policy authorization. T4 and T8. |
| The product is project-independent | Derive entry and target bindings from the snapshot. T1 and T2. |

## 5. Goal

A project can run a single authorized console scenario and receive one exact function-entry verdict per requested body. A matching completed scenario exits 0, including an expected application refusal. A completed scenario with an unexpected application outcome exits 1. Policy, input or instrumentation failures exit 2.

## 6. Design

| Capability searched | Observed component and decision |
|---|---|
| “console entry”, “import binding” | Adapt `components.reach`. Its `report` parses `pyproject.toml` and uses `importlib.metadata.EntryPoint`. Reuse that resolver across callers, preserving the quiet static path. |
| “runtime evidence”, “replay scenario”, “behavioral probe” | Adapt `commits.check`, specifically `Snapshot.runtime_copy`, `execute`, and `reach_probe.run`. Preserve existing verifier modes and result schemas. |
| “call graph”, “python reachability” | Reuse `components.index` and existing adoption/distribution wiring. Static inference is a later phase. |

These were read-only planning searches. The predecessor's [Phase 5 spec](https://github.com/vasiloglou/dev-tools/blob/97e0c432212761fceab2da9710ee21a4b27e9ca8/.planning/milestones/reliable-phase-checks/notes/phase-5-spec.md) records receipts for the worker and snapshot. Phase-entry receipts are `d459c37396d543739a435c3e6530f6ad` and `7e5a721d2dcf4bc3945a3b82ce30d666` for the worker and `e435353d9dd24c4d81b343106abb8f12` and `4cceacc3739b45deb9449b475c651faf` for the observation. The adapt decisions are `b16a67c841b744d8a9c6813f9d0ab00b` and `2a3bd2dac67b498a9978184ebe2d97e8`.

**Proposed public interface.** Add a distinct mode to `skills/commit-checks/scripts/reach_evidence.py`. Run from the adopter’s Git root with its configured Python 3.11+ interpreter. The tool launches the probe with the interpreter used to invoke it; a project can invoke the tool with its virtual environment’s Python executable. Existing positional base/head invocations keep their grammar. Example proposed command:

```sh
python reach_evidence.py --observe-console --trusted-base BASE --revision REV --scenario scenario.json
```

Here `BASE` is the operator-selected policy revision and `REV` the subject. Pin both independently. The operator supplies the scenario file. Phase 1 accepts committed runtime inputs selected by base policy. A minimal scenario is:

```json
{
  "version": 1,
  "console": "paper",
  "argv": ["render", "inputs/sample.txt"],
  "targets": ["demo.render:run", "demo.scan:run"],
  "expect_exit": 0,
  "expect_stdout": "rendered\n"
}
```

Require a nonempty command, a list of strings for argv (including an empty list), unique indexed targets, and an integer expected process exit in 0–255. Exact stdout is optional. Reject unknown keys, unresolved roots or targets, and unsupported versions before running project code. The canonical behavior belongs in the [reach reference](../../../../skills/components/references/reach.md).

**Order and ownership.**

1. The trusted coordinator resolves both revisions once. Read runtime permission, source directories, configured roots and runtime inputs from the trusted base. Require `runtime: true`. Resolve the named console through both revisions’ packaging metadata and require its entry to match the same authorized path and function in the base policy. A candidate-only policy or redirected console entry cannot widen authority. Use the probe shipped with the tool and the selected project interpreter.
2. Reuse the snapshot and input selection machinery. Resolve each target to its snapshot-relative defining file, qualified name and definition location. Refuse ambiguous identities. Calculate the scenario digest from validated canonical JSON. Bind the selected sources, metadata, input names and bytes using the snapshot digest. Record resolved commit IDs, policy digest, and Python implementation, version and executable. Record the static worker’s source-content digest over the pinned source files, normalized source directories, console name and ordered arguments for the later static join. These fields identify what was measured, including when the working tree differs.
3. Run one isolated probe subprocess in a disposable revision copy with tracing active before project import. Simulate the packaging launcher’s argument and exit behavior for a synchronous module-level entry: `sys.argv = [console, *argv]`, import the entry and call it with zero Python arguments under console-style `SystemExit` semantics. The normative `argv[0]` here is the command name. Independently launch a small checked-in reference script that imports the fixture entry and calls `sys.exit(main())`, using the same normalized program name. Pin the control’s expected results for integer and None returns and for integer and string-valued SystemExit. Use the process’s actual exit and stdout in the observation. Send probe completion data through a separate channel so stdout can include Python buffered writes, writes to descriptor 1 and inherited child output.
4. Under each tracked call event, match the executing code to the exact snapshot definition. Imported modules, same-named functions elsewhere, wrappers and nested helpers each get their own identity. An unentered target in a completed observation is `unseen` within the traced main process and thread. A probe exception, timeout, invalid target identity or missing root entry yields an incomplete report with an actionable reason. Distinguish control-channel failure from valid application output.
5. Emit an opt-in v1 JSON report. Its required fields include `status` (`complete` or `incomplete`), `scope` (`main-process-main-thread`), the bindings above, and the observed application exit and stdout when available. Each target row carries its identifier and `observation` (`entered`, `unseen` or `unknown`). Incomplete runs cannot produce an `unseen` verdict. A completed run with unexpected output retains its actual observations and exits 1. A matched expected refusal exits 0. The diagnostic report is separate from gate-verifier evidence.

Proposed internal surfaces are `observe_console(repo, *, trusted_base, revision, scenario)` in the verifier and a distinct request mode in `reach_probe.run(request)`. Preserve worker discovery across distribution layouts if extracting console resolution for reuse. Document the isolated probe’s timeout, same-process/thread coverage, argument-zero convention and dependency assumptions.

## 7. Decisions

| ID | Owner question | Proposed ruling and cost |
|---|---|---|
| D1 | What authorizes execution? | The explicit command plus an enabled trusted base and matching configured root. Missing permission or redirected entry exits 2. An adopter must configure a root before observing it. |
| D2 | What counts as an observation? | Exact body entry in the traced main process and thread. Other processes or threads may run targets outside that scope. Expanding instrumentation would need distinct completeness controls. |
| D3 | How does an expected refusal affect the command exit? | Treat the application exit as data. Matching expected exit/output yields 0, mismatch yields 1, and a failed measurement yields 2. |

D1–D3 are approved under the delegated owner gate on December 7, 2026. The project interpreter must be Python 3.11 or newer. The normalized argv zero is the bare command name.

## 8. Tests

Use a temporary Git adopter with a two-subcommand console script, two distinct handlers named `run`, a third module whose body is imported and whose handler is never called, and a committed input. Store the fixture, independent wrapper and separate answer key in `notes/command-corpus/`. Pin its command answers before implementation. A single invocation marker distinguishes a single multi-target execution from rerunning once per target.

| Case | Test and expected result |
|---|---|
| T1 · Console parity and body entry | In `tests/test_reach_evidence.py`, launch the reference wrapper and the public observation command independently for each route. Same exit/stdout, selected handler entered, all other requested bodies unseen, one invocation per run. Include printed, buffered, descriptor and inherited child output in the comparison. Tool exits 0. |
| T2 · Arguments and names | Rename the package, functions and console, reorder target requests, exercise empty argv and a token containing spaces. Compare exact argv and per-target results to the control. Exit 0. |
| T3 · Expected outcomes | Exercise both return-code and explicit SystemExit paths. Matching a nonzero refusal exits 0. Also compare None and string-valued SystemExit to the independent launcher. A wrong expected exit or stdout exits 1 with the measured result. |
| T4 · Pre-execution refusal | Disabled or missing base policy, candidate-only opt-in, redirected root, unsupported command/target, ambiguous definition, duplicate target or malformed scenario each exit 2. A marker written at package import remains absent. |
| T5 · Source and input binding | Dirty the checkout after fixing the revision, shadow a target with an installed module, and replay. Run once under a temporary project interpreter that can import a fixture-only dependency unavailable from the coordinator’s normal environment. A valid hit must cite the pinned origin. An origin conflict cannot give a hit. Alter one committed input in a new revision and require a different binding. |
| T6 · Identity and scope | Include an imported-only target, a same-named helper, a never-called nested function and a child-only call. Check exact body identities and the reported scope. A completed scenario exits 0. |
| T7 · Failed or interrupted observation | Force a root import error, an unsupported abrupt exit, a timeout, and invalid probe output. Each exits 2 and returns a reason. Zero complete negative observations. |
| T8 · Compatibility and delivery | Run existing function/script evidence, gate, and static dispatch tests, including v1 declarations, through their old interfaces. Smoke the new public mode in both plugins and a supported sync installation. Static queries leave the import-side-effect marker absent. Focused suites and delivery checks exit 0. |

The phase’s focused gate is `uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_reach_evidence.py tests/test_reach_gate.py tests/test_reachability.py tests/test_plugins.py -q`. Record the shipped-command invocations and actual exits, plus the applicable project gates, in the phase record. For T5, a clean replay exits 0 and an incompatible origin that prevents attributing the entry exits 2.

## 9. Scope boundary

Phase 1 delivers observation. Argument-sensitive static analysis belongs to Phase 2, forwarding semantics to Phase 3 and combined reports and limit diagnostics to Phase 4. External datasets and downstream-specific acceptance runs are optional.

## 10. Size

Planning estimate: 170–290 production lines across coordination, probe and shared resolution, plus 150–250 test/fixture lines and a short reference update. Measure actual source and test changes in the record. Keep the 120-second probe timeout as the default and exercise timeout handling with a bounded test control.

## 11. Approval instrument

Use the corpus-first owner gate. The [fixture entry point](command-corpus/README.md) and [answer key](command-corpus/answers.json) are separate. The focused predecessor run exited 1 because the observation command was absent. Each independent wrapper check completed as specified before its observation assertion failed.


## 12. Interface and verification pins

The [plan record](../001-plan.md) and [verification selections](plan-gate-checks.md) bind the phase. Review round plan-r3 read the prior draft as plan context. The corpus, exact result keys and phase decisions below were prepared after that review.

- `python_reach.py` adapts the existing metadata parser with `console_entries(root)` and `console_target(name, entries)` for the static query and the coordinator. The coordinator uses `sources` and `snapshot` to obtain the public source digest.
- `reach_evidence.py` provides `observe_console(repo, *, trusted_base, revision, scenario)` and returns `(report, exit_code)`. It executes the existing probe with the invocation interpreter and a dedicated console mode. The trusted policy blob is read at the pinned base. The snapshot includes the existing policy-selected paths.
- `reach_probe.py` adds `run_console(request, result_path)`. A successful probe writes completion metadata to a separate file and exits using application semantics. The coordinator reads the process stdout and actual exit. An incomplete run reports unknown target rows and exit 2.
- Required result fields are `version`, `status`, `scope`, `targets` and `reason` on incomplete runs. Completed reports include `trusted_base`, `revision`, `policy_digest`, `snapshot` (source-content digest), `runtime_snapshot`, `scenario_digest`, `source_dirs`, `console`, `argv`, `interpreter`, `exit`, and `stdout`. Rows use `target`, `path`, `line` and `observation`. Valid observations are `entered`, `unseen` and `unknown`. The complete outcome’s application exit remains distinct from the observer exit.
- T1 and the acceptance corpus pin the two routes and expected refusal. T2–T7 extend that fixture through the same public command or the scenario API for a bounded timeout simulation. The adopted controls include the pinned-source differential, winning preload, no-GND interpreter, launcher edge cases, and stdout via the descriptor. T8 runs the four named tests files, three delivery layouts, the generated-plugin and strict index gates, and the phase reachability gate. Use the repository-pinned GND for every applicable static compatibility control. Full repository regression belongs at close.
- Changed product paths are the worker and evidence and probe scripts, reach reference, adoption guide and its captured output, tests, generated plugin and component deliveries, any necessary reach evidence and the milestone records. The canonical user contract lives in the reach reference.

The implementability sweep verified that the closed child process has an unambiguous exit, a separate completion channel and a usable pinned file identity. An independent wrapper can run the same checked-in fixture under the selected environment. The source worker can compute the same snapshot directly from the pinned copy without running project code. Each unresolved or mismatched outcome has a distinct expected observer exit.

## Implementation findings

- The pinned corpus exited 1 at the missing mode on the predecessor and exited 0 once the public observer was wired.
- A byte-level stdout control exposed newline translation in text-mode process capture. The observation now decodes captured bytes after process completion. The comparison covers descriptor output, Python’s buffered stream, and an inherited child stream.
- An interruption control disables and restores the trace during the same call. An audit event records the interruption and the observer exits 2 with unknown target rows.
- The staged reachability gate requested a replay for the worker’s relocated metadata branch. The first gate exited 1 with that obligation missing. The committed-evidence candidate specifies the policy root’s check on both sides, and the rerun exited 0 with one obligation covered in each comparison.

## Delegated repair decisions · December 7, 2026

The plan’s runtime evidence scope includes main-thread callbacks registered by the observed project. Treat hooks that were in place before the invocation as part of the trusted interpreter environment. Preserve standard-library priority and refuse a tracked project module from a foreign origin. If process stdout is not UTF-8, retain it as `stdout_base64` and use null for `stdout`. An explicit text expectation cannot match binary output. The source binding, report version, observer exit meanings and policy gate are unchanged.

The six negative controls for phase-1-r1 exited 1 before repair. Both NUL cases and the shutdown, origin, standard-library, and binary stdout cases failed at their observation assertions. The repaired console selection exited 0 with 32 tests. The repaired reachability evidence ID replaces the staged pre-review ID, and both policy-root replays exited 0.

The repair-round counterexample distinguishes interpreter teardown from the project’s registered callbacks. The delegated scope amendment publishes the trace window in the report. Stdout covers the whole process. Function-entry verdicts cover project import, the command and its registered shutdown callbacks. The teardown control records the difference without changing the meaning of the existing scope or exit fields.
