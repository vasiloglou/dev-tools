# Plan review: `codex-usage-compatibility`, round plan-r1

The plan's SHA-256 matches the brief (`e04655a5…27f8`) at `16da7f998303`. I read sources only and ran `shasum`, `git` and one hash recomputation; no tests, gates, probes or helpers.

**Answer.** Partly. Executable and session agreement is preserved and fits the controller. "Checking capabilities" is narrower than the plan implies, though: the schema probe cannot see three things that decide a real qualification. The close gates also cannot tell whether O2–O4 were delivered.

## 1. Findings

**F1. Inspection exit 0 cannot mean "compatible", and the plan keeps 0.177.4-specific tables without saying so.** Plan lines 47 and 49.
- **What is wrong:** line 49 keeps the "feature lifecycle" checks, but `LOCAL_FEATURES` and `PINNED_STAGES` (`usage_controller.py:30-36`, enforced at `:452-453` and `:538-540`) are data observed on 0.177.4. `skills/coders/SKILL.md:172` calls them "the pinned feature allowlist". The native header and the `token_usage_record` rows (`usage_accounting.py:288-289`, `:338-339`) are also outside any App Server schema.
- **History:** the first live 0.177.4 pilot was refused for exactly these reasons, an absent rollout and eight enabled feature names (`unattended-phase-progress/evidence/phase-2/pilot.md:9-11`).
- **Consequence:** an owner inspects 0.179.0, gets exit 0, then qualification refuses with "Unconfirmed feature lifecycle." or leaves a charged gap. The refusal names no protocol requirement, and on a grant without `max_startups` it costs a turn (`:819-823`, `:251-255`).
- **Fixture blind spot:** the synthetic server emits the 0.177.4 inventory for every version (`tests/test_usage_controller.py:170-182`), so a "compatible 0.179.0 fixture" cannot show this.
- **Reproduce:** read the cited lines; no plan criterion varies the inventory by version.
- **Ask:** state what exit 0 did not check, decide whether the tables stay global, and put a no-turn real inventory observation to the owner at line 103.

**F2. The new mandatory drive check is never run against the real 0.177.4 export.** Plan lines 49, 69 and 95.
- **What is wrong:** line 49 makes the schema check a precondition of every `drive`. Line 69 tests real bytes only for 0.179.0 and keeps 0.177.4 as "historical evidence only".
- **Consequence:** if the checker demands a shape the real 0.177.4 export lacks, or that export fails under the isolated home, every drive on the only live-qualified version refuses after release. No listed gate would catch it.
- **Reproduce:** search the plan for a criterion naming a real 0.177.4 binary; there is none.

**F3. The close contract does not gate O2, O3 or O4.** Plan line 10.
- **What is wrong:** `dvt-close.requirements` selects new tests only for O1 (`-k inspect_codex_protocol`). The `controller` and `consumers` commands run whole files and select nothing new.
- **Consequence:** the close can exit 0 with no test for version mismatch, late header, schema-valid-but-unusable usage, or drift.
- **Reproduce:** by reading, those commands cannot fail for a missing test; I did not run them.
- **Ask:** add one named selector per decision.

**F4. The unattended consumer hides the reason.** Plan lines 49 and 98; `usage_controller.py:1198-1204`, `:1051-1054`.
- **What is wrong:** `advance` passes only `ConfigurationDrift` through. Every other `Blocked` becomes "Progress pending at <stage>. Reconcile the checkpoint and current authority."
- **Consequence:** after a CLI update mid-milestone, the #256 scenario, the walk points the owner at the checkpoint rather than the executable. The plan's close question on telling drift from a protocol mismatch has no answer in this path.
- **Reproduce:** read `advance` and `runway`; `tests/test_usage_progress.py` is in the gates but no criterion covers it.

**F5. The reported command still exits 0.** Plan line 39; `usage_controller.py:1213-1221`.
- **What is wrong:** the reproduction in line 23 keeps its exit code on an incompatible CLI; only the wording changes. Refusal needs `--executable`.
- **Tension with the pinned baseline:** the prior spec says a "command switch" grants nothing and "Never start the client during inspect" (`phase-2-spec.md:52`). The MVP's "Neither starts a turn" (line 7) is weaker than casebook T01's "No state, launch".
- **Consequence:** an owner who reruns the issue's command sees exit 0. Line 103 raises the opt-in probe; it should also name this.

**F6. "Permit unrelated additions" is undefined where it matters.** Plan line 47; `usage_controller.py:604-613`, `:621-627`.
- **What is wrong:** the plan does not say whether a new `TurnStatus` value or a new server request counts as unrelated.
- **Consequence:** either one reaches the controller after `turn/start` and leaves an `uncertain` row that blocks dispatch until a trusted settlement.
- **Ask:** say which consumed enums and request sets are closed.

**F7. The probe is not named.** Plan lines 27 and 45.
- **What is wrong:** no argv, host, duration or size is recorded, and the one observed export was not run under the proposed isolation.
- **Consequence:** the 60-minute checkpoint and the "bounded output" control rest on an untested premise.

**F8. Style.** Plan lines 9 and 85. The declaration names one consumer, `usage_controller.main`, while line 85 names three. This only matters if `--rule` bindings are used (`phase_tool.py:2300-2302`); earlier plans follow the same convention.

## 2. Checked and found true

- The pin sits in exactly three places, as line 27 says: `_route_fields` (`:114`), `drive` (`:761`) and `trace_ready` (`:492`). The capture and accounting readers accept any well-formed version.
- The route fingerprint covers version, path, inode and mtime (`:647-654`), so a changed binary invalidates qualification today.
- Snapshot-only and missing counters are already distinct reader issues.
- The casebook digest in `dvt-prerequisites` recomputes to `0592a542…f508` at `e8515f66`, which is an ancestor of HEAD.
- `dvt-mvp` and `dvt-close` satisfy the field rules in `milestone_state.py:217-232` and `phase_verification.py:44-49`, by reading.
- The paired-install test pattern exists (`test_t01_passive_inspect`).
- The pinned sentence is in `SKILL.md`, the four docs pages and `tests/test_usage_journey.py:21`, all of which line 73 names.

## 3. Could not check

- The text of #256, which needs the network.
- Anything about a real Codex binary: the export command, its shapes, the 0.179.0 feature inventory, and whether its rollouts carry `token_usage_record`.
- The beast-3 reproduction in line 23.
- Released dvtm 0.2.104; I read the tree at 0.2.107.
- Every gate's exit code.

VERDICT: CHANGES_REQUESTED
