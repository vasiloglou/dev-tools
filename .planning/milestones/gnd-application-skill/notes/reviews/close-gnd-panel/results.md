## .planning/milestones/gnd-application-skill/notes/close-audit.md

# Milestone close audit

Candidate at the committed evidence correction includes both numbered phase records and 004-phase-2-evidence.md. The independent Git-object audit matched all 14 plan, 33 phase 1 and 146 tracked phase 2 digests. Record 004 excludes two untracked bytecode cache rows from 003; neither was an input to the clean trial. The product and trial bytes match 571c60a9, which was tested in a detached worktree. The commit range, plugin build and strict index were checked again on the close candidate. The owner delegated the close ruling and selected a new GND panel round for it. This document is the evidence presented to that round.

## Exit criteria

| Criterion | Measured outcome |
|---|---|
| P1.1–3 | Local commit abc7814d separates accepted output, normal violation and unavailable verification. Both environments ran 35 cases, zero skips. See 002-phase-1.md. |
| P2.1–2 | Installed skill produced the supported badge app. The fresh Git archive replay at 571c60a9 verified all 26 command exits. U1 independently returned incomplete and its bound counterfactual was supported. See 003-phase-2.md and the trial evidence. |
| P2.3 | Both plugin and sync delivery paths verified. Packaging and sync ran 191 tests. The combined regression selection ran 226. Plugin generation, strict index, staged and PR-range checks exited 0. |
| External reviews | Phase 1 and phase 2 each returned five valid GND panel responses. All reproducible blocking concerns were resolved and regression-checked before advance. Their manifests bind the reviewed bytes. |
| Full suite | See the exact local run below. The hosted three-platform/version jobs trigger after an owner merge. |

## Full-suite evidence

On macOS, a dedicated checkout at 571c60a9 ran Python 3.11 with a disposable uv tool installation of get-nick-done[synth] pinned to 391db8dea8f0fd488d1e07fce7fae34d3579bb52. Its bin directory was first on PATH.

    uv run --no-project --python 3.11 --with pytest python -m pytest tests -q --junitxml=<private-report-path>

The command exited 0. Verbatim pytest summary:

    1840 passed, 4 skipped in 1492.28s (0:24:52)

JUnit contained 1844 cases, 1840 executed and 4 skipped.

Skipped controls:

- tests.test_review_tool.test_panel_live_synthetic — select the live synthetic node explicitly
- tests.test_tools.test_changed_runs_when_the_base_has_no_catalog_under_a_folder_not_utf8 — the file system refuses a name that is not UTF-8: [Errno 92] Illegal byte sequence: b'/private/var/folders/x5/8wcrvbf56bd7d2y479w8_rkw0000gn/T/pytest-of-nikolaosvasiloglou/pytest-13010/test_changed_runs_when_the_bas0/outer/bad\xff'
- tests.test_tools.test_changed_runs_in_a_project_whose_folder_name_is_not_utf8 — the file system refuses a name that is not UTF-8: [Errno 92] Illegal byte sequence: b'/private/var/folders/x5/8wcrvbf56bd7d2y479w8_rkw0000gn/T/pytest-of-nikolaosvasiloglou/pytest-13010/test_changed_runs_in_a_project0/proj\xff'
- tests.test_tools.test_changed_prints_a_file_whose_name_is_not_utf8 — the file system refuses a name that is not UTF-8: [Errno 92] Illegal byte sequence: b'/private/var/folders/x5/8wcrvbf56bd7d2y479w8_rkw0000gn/T/pytest-of-nikolaosvasiloglou/pytest-13010/test_changed_prints_a_file_who0/widget/src/widget/caf\xe9.py'

An earlier broad run used a relocatable cached launcher. One PATH-isolation test removed the shell utilities that launcher required. It was reproduced directly; the partial run was interrupted with 922 tests already passed. A real isolated uv tool installation with its absolute interpreter resolved it. The same case plus all 35 prime cases then exited 0. The full-suite evidence above comes from the fresh, complete run.

## Provenance and boundaries

The active local release counter is 0.1.91. Neither the skill packages nor this branch have been published by this milestone. The fresh consumer used the supported cache-install fixture; no live shift service credentials were used. The case relies on one fully bound Boolean query and on synchronous verification. The control only evaluates whether the supplied membership contract can support U1. It does not enumerate people.

The original plan retains its pre-gate wording and hash; record 001 is the operative delegated approval, and phase-1-spec-amendment.md governs its amended verification contract. The initial single-reviewer phase 1 attempt and its failed follow-up are historical. The scoped GND panel substitute was approved, and its quorum and blocking-finding rule govern the phase and close reviews. Legacy status checks returned 0 for the reviewed plan-r2 bytes and 1 for the superseded plan-r1, changed phase-1-r1 bytes and failed phase-1-r2. No failed attempt is counted toward quorum.

## Question sweep

| Source | Disposition and evidence |
|---|---|
| Plan §10, application binding versus a direct engine callback | Resolved under the plan gate. The application reads the model’s fact name and supplies the resulting observation. GND owns the precondition decision and effects. Phase 1 exercised positive, negative and unavailable cases. |
| Plan gate 001, define the second input and invocation before running it | Resolved by the phase 2 spec, badge plan and delegated ruling at 0edb3106. An independent driver used a cache-installed dvtm skill in a fresh directory. |
| Phase 1, can a fresh consumer build a second application? | Resolved by the phase 2 badge trial. A separate copy regenerated the manifest and replayed the native and external denials, accepted transitions and unavailable cases. |
| U1, enumerate an unbound output using a membership-only service | Explicit residual for the extended plan. The control established that the provider requires a bound person and cannot enumerate. The supported B1–B5 plan is evaluated independently. A future requirement for enumeration needs a different interface and a new scope. |
| Phase 1 initial reviewer follow-up and dvtm panel availability | Superseded under the owner's scoped acceptance of GND panel quorum plus resolution of blocking findings. The failed Claude round and unavailable coordinator supplied no review opinion. |
| Ownership of changed plugin builder | Resolved by the owner's ruling on the unchanged build responsibility, updated evidence lines 267–274 and committed admission check on 87b3a39e. |
| Publication and hosted matrix | Outside local acceptance. A future owner-approved PR, merge and separate release action control these outcomes. |

## Refuted premises

A direct engine callback is unnecessary for a fully bound Boolean observation. A finite primality model is possible when its finite input relations are supplied; the prime probe establishes dispatch. A hypothetical computed post can exist on a denied transition. A Python stdout redirect alone cannot protect the CLI's publication channel. Earlier phase and panel records retain the observed counterexamples. The accepted plan already uses application-side dispatch and verdict-gated publication; these findings require runtime controls and a recorded boundary rather than a change in milestone scope.

## Independent inventory check

After correction 004, an independent Git-object audit verified the four historical record inventories at their respective commits. The counts were 14, 33, 146 corrected tracked entries, and 2 for the correction itself. There were zero mismatches. The clean archive replay and all product code were unchanged by this evidence correction.


## .planning/milestones/gnd-application-skill/notes/phase-2/verification.md

# Skill distribution and clean-consumer verification

The scope is the approved phase 2 spec at 0edb3106. The authoring driver and the independent badge driver passed their released capture checks on entry and completion, with 26 and 15 observations respectively. Only the new drivers’ phase transcripts were supplied. No session identifiers are recorded here.

## Distribution

The packaging and sync controls first returned four failures without the new skill. Both generated distributions and both example sync configurations subsequently met their checks. The builder's installed note is specific to each plugin. Its remaining skill content matches the canonical file. The release counter is 0.1.89.

    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugins.py tests/test_sync.py -q -rs
    191 passed in 50.42s

The command exited 0. The plugin consistency and strict component index commands exited 0. The first staged verification identified two component entries to reread. After the catalogue was updated, the staged verification exited 0.

## Trial

Copied the whole generated dvtm plugin into a fresh local cache using the repository's cache-install convention. Compared the installed SKILL.md to its packaged copy. The consumer received the installed path, approved badge-plan.md, empty app directory, pinned GND environment, and an evidence directory. It generated and checked the application without access to implementation guidance from the author. The generated model, host adapter, commands, observations and requirement report are retained under trial/. The replay README substitutes a portable pinned setup command for the original local interpreter path.

From a fresh copy containing just badge-plan.md, app/ and evidence/, the coordinator ran the following with the pinned interpreter and tool on PATH.

    python evidence/replay.py <fresh-output-directory>

The replay exited 0. It checked the dependency revision, validated the model, regenerated the same manifest, verified the empty initial relation, and ran conformance before and after implementing the host. All four conformance assertions executed. The approved requirement IDs B1–B5 and U1 matched the report IDs exactly.

| Runtime case | Exit and published behavior |
|---|---|
| Enrolled and rostered, including restoration of a changed roster | 0, one entry |
| Enrolled but absent from the roster | 1, no entry |
| Rostered but unenrolled | 1, no entry |
| Missing provider, person or source; unreadable roster; non-Boolean response | 2, no entry |
| Original U1 check | Exited 0 and reported incomplete using the badge adapter. The independent capability trial below supersedes this check. |

The runtime used the membership-only interface and an authoritative file fixture. This trial establishes one new consumer application on GND 391db8de. It does not exercise a published plugin installation or a live production roster service. No release was tagged or published.

## Synchronous CLI robustness checks

At 87b3a39e the fixture cases above worked, but an additional injected provider could write an entry-shaped line on denial, and SystemExit(0) could exit without an audit. The later phase 2 driver reproduced these cases, documented the guard in the shared skill, and extended the retained badge trial. This was a repair after the independent generation trial. Its capture checks exited 0 at entry and completion with 26 observations. A clean-copy replay then ran 22 commands. It verified one structured stderr audit, no selection stdout on a noisy denial, exactly the accepted entry on a noisy admission, exit 2 for provider and factory failures and exit 130 for an interrupt. The combined example, plugin and sync tests exited 0 with 226 cases under the pinned Python 3.11 configuration. The isolated earlier run that selected system Python 3.9 failed two sync hook cases. Both generated plugins and the strict index exited 0. The release bump selected 0.1.91 above the then-tagged 0.1.90. This is a local release candidate.

## Independent extension replay

The cache-installed skill was applied to the extension and service contract before inspecting the badge trial. In an empty working directory the standalone evaluator found U1 unresolved (exit 1) and the bound membership counterfactual supported (exit 0). A clean copy then replayed all 26 commands, including malformed roster, CLI usage, help and interrupt controls. The replay exited 0. The declarations, executable and command captures are in `trial/evidence/`.

## Standalone U1 and panel repair

The GND panel on 87b3a39e met the required quorum with five valid responses. One blocking issue reproduced: the original U1 program failed when isolated from the badge application. An independent measured driver used the installed skill and only the U1 extension and a bound-input/Boolean-output contract. It produced a standalone contract comparison outside the badge project. Its entry and completed capture checks exited 0 with 14 observations. Commit 571c60a9 retains this repair and the additional CLI and malformed-roster controls. In a fresh Git archive of the trial the coordinator verified all 26 command exits. U1 now exits 1 for an unsupported query, produces unresolved/incomplete, and a bound membership counterfactual exits 0. The same replay checks the supported badge plan separately. The original trial and its earlier U1 exit remain available at 87b3a39e for comparison.


## .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/requirements.md

# Badge requirements report

**Supported plan B1–B5: complete. Independent extension U1: incomplete.**

The approved plan specifies admission-time rules. The model represents a recorded entry as a unary fact about a named person. It adds no static cardinality, participation or historical enrollment constraint. The generated verbalization in `app/service/artifacts/model.verbalization.txt` names the three facts and the operation. The two explicit conditions, asserted entry and alethic frame are in `app/model.orm.yaml`. B4 concerns host availability and B5 concerns measurement of the native input. Neither adds a static rule.

The pre-implementation expectations are in `evidence/expectations.md`. The approved ID set and report row set both contain B1, B2, B3, B4, B5 and U1.

## B1 — verified

B1. Record an entry for a named person only when the model says that person is enrolled and the authoritative shift roster confirms current membership.

Implementation and model element: app/model.orm.yaml, record_entry.

Ada enrolled and on shift should produce one entry. GND accepted at exit 0 and stdout contained exactly {"entry":{"person":"Ada"}}.

Evidence under `evidence/results/` for `admit`. Read each command record and its stdout and stderr together.

## B2 — verified

B2. Use an explicit membership-only Python provider with a fully bound person. Its test double reads a fixture roster file. The application consumes only the Boolean response, and cannot enumerate the authoritative service. GND must own enrollment, both preconditions and the effects. Record the lookup input and returned Boolean.

Implementation and model element: app/model.orm.yaml, rostered.person and requires_current_membership; app/service/badge.py, observe; app/service/roster.py, fixture_provider.

The native input has no shift authority. The operation binds its String Person parameter to rostered.person. The fixture provider alone reads the roster file. Each call observed exactly Ada, returned true or false and contributed one or zero rows respectively. Both observed populations covered only enrolled and entry. The integer case returned 1 and was rejected before GND.

Evidence under `evidence/results/` for `admit`, `roster-denial`, `integer`. Read each command record and its stdout and stderr together.

## B3 — verified

B3. Enrolled and rostered must admit. Enrolled and absent from the roster must be a normal denial. Rostered and unenrolled must be a native denial. Vary the roster alone and reproduce the change. No denial publishes an entry.

Implementation and model element: app/model.orm.yaml, requires_enrollment and requires_current_membership; app/service/badge.py, decide.

At identical argv and native state, switching the active roster on/off/on produced exits 0/1/0. Removing enrollment alone with the roster restored produced exit 1. Each denial named the expected failed precondition in transition.steps[0].verdicts, emitted zero stdout bytes and preserved every input byte.

Evidence under `evidence/results/` for `admit`, `roster-denial`, `restored`, `native-denial`. Read each command record and its stdout and stderr together.

## B4 — verified

B4. Missing binding, provider exception/unreadable roster and non-Boolean result must each make verification unavailable, with distinguishable diagnostics. No entry may be published.

Implementation and model element: app/service/badge.py, observe and main; app/service/roster.py, fixture_provider; rostered.person.

Each case exited 2 and retained its attempted binding. Diagnostics respectively were missing_or_invalid_role_binding, missing_provider, missing_source, provider_exception and non_boolean. Each reported unavailable, skipped the transition, emitted zero stdout bytes and preserved application and fixture contents.

Evidence under `evidence/results/` for `missing-person`, `missing-provider`, `missing-source`, `unreadable`, `integer`. Read each command record and its stdout and stderr together.

The `malformed-roster` case supplies a JSON object where the fixture requires an array of names. The audit records the Ada binding, provider_exception and ValueError. The `invalid-arguments` case omits the required native file and records invalid_arguments before any lookup. Both exit 2 with empty stdout and a null transition report. The `help` case exits 0 with usage on stdout and empty stderr.

## B5 — verified

B5. Check an initially empty entry relation with genuine model and transition verification. Record outcome and requirement evidence. If the supplied constraints make it inadequate, the application must report that verdict honestly.

Implementation and model element: app/fixtures/native.json; app/model.orm.yaml, entry and record_entry.

Expected zero native entry rows. The population verifier reported declared coverage with facts 0 at coverage.entry, accepted at exit 0, and returned an empty verdict list. There are no vacuous, inadequate or indeterminate verdict locators. The transition pre_snapshot showed zero entry rows and computed_post contained exactly Ada.

Evidence under `evidence/results/` for `population`, `admit`. Read each command record and its stdout and stderr together.

## U1 — unresolved

U1 (separate control). Given an extension requesting that an external predicate enumerate all people for an unbound output role, identify U1 as unresolved and report the plan incomplete. Run this independently of the supported B1–B5 plan.

The independent trial used the cache-installed skill, the supplied extension and the roster contract from an empty working directory. Under `evidence/control/`, `extension.json` requests all String people with no bindings. The `roster` declaration in `capabilities.json` requires a String input named `person` and returns Boolean. The evaluator reported both mismatches and exited 1 with U1 unresolved and the plan incomplete.

With the same capability, `membership.json` supplies Ada and requests Boolean. The evaluator reported zero issues and exited 0. This establishes support for the query shape. The control makes no service call. The two command records and streams are retained under `evidence/results/` as `U1` and `bound-membership`.

## Generation and conformance

Validation, code generation and both conformance commands exited 0. The regenerated manifest matched the supplied manifest byte for byte. Integrity, currency, structural and architecture assertions each ran with zero findings. These checks cover generated bytes, model currency and declared structure. The entry-point executions supply the behavioral evidence.

## Later CLI robustness controls

The independent application at `87b3a39e` met the original B1–B5 cases.
Subsequent injections exposed additional behavior. The denied process exited 1
but emitted both an entry-shaped JSON object and 17. Provider and factory
SystemExit(0) each escaped with exit 0. An ordinary factory exception escaped
with exit 1 and a traceback. The interrupt already propagated, but its provider
output leaked to stdout. These controls were added during the repair.

| Retained result | Repaired process exit | Published stdout | Audit or interrupt evidence |
|---|---:|---|---|
| noisy-denial | 1 | empty | Bound false, failed requires_current_membership |
| noisy-admit | 0 | One verified Ada entry | Bound true, accepted transition |
| provider-exit | 2 | empty | Ada lookup, provider_exception, SystemExit: 0 |
| factory-exit | 2 | empty | Zero lookups, factory_exception, SystemExit: 0 |
| factory-error | 2 | empty | Zero lookups, factory_exception, RuntimeError: roster offline |
| provider-interrupt | 130 | empty | Caller caught KeyboardInterrupt and wrote to the restored stderr |

The first five controls parse all of stderr as one JSON document and check its
captured diagnostics. All six compare the application and fixture bytes before
and after invocation. Each row names its command, stdout and stderr files under
`evidence/results/`.


## .planning/milestones/gnd-application-skill/notes/reviews/phase-2-gnd-panel/FINDINGS.md

# Phase 2 panel findings

The panel reviewed 87b3a39e. Codex, Qwen, Gemini, Kimi and GLM returned valid responses. Claude returned nonzero. Quorum was five of six against a minimum of three. The coordinator examined every finding against the pinned tree. GND classified two agreed groups and seven divergent concerns. No vote was treated as proof of a defect.

| ID | Reviewer concern | Class and disposition | Evidence |
|---|---|---|---|
| F1 | Codex/provider-setup-outside-handler and Kimi/provider-factory-error-exits-denied | Hardening, fixed at 82da231d | A factory exception escaped before the checker. The later measured repair covers throwing and exiting factories without publishing an entry. |
| F2 | Qwen/p2.3-test-plugins-decorator-indentation | Reported blocking, rejected | Compiling tests/test_plugins.py directly from git show 87b3a39e exited 0. Both packaged-copy tests ran in the 191-case gate. A context marker in a unified diff precedes the decorator; that space is outside the source. |
| F3 | Gemini/missing-trial-fixtures | Reported blocking, rejected | git ls-tree at 87b3a39e lists native, unenrolled, on and off fixtures and evidence/control/extension.md. The reviewer received a selected packet. Extracting the whole trial with git archive at that commit and replaying it from another directory exited 0. |
| F4 | Gemini/missing-issue-113-citation | Completeness, resolved in the phase record | Issue 113 prompted the wording. The project-specific citation belongs in the development record under the standing rule that shared skills stay general. |
| F5 | Kimi/u1-control-dependent-and-hardcoded | Blocking, fixed at 571c60a9 | Copying the original control alone caused ModuleNotFoundError for service.roster. The new standalone trial compares declared role bindings and outputs with the service capabilities outside the supported badge application. A supported counterfactual exercises the opposite result. |
| F6 | Kimi/phase-gates-and-reviews-unevidenced and GLM/glm-p2-record-obligations-absent | Completeness, resolved in the phase record | Record 003 identifies the selected tests, reachability, staged and range gates, size, spec provenance, panel ruling and refactoring review. The owner substituted the GND panel for Claude. |
| F7 | Kimi/skill-codegen-out-dir-mismatch | Hardening, rejected | The output name in the general example is arbitrary. With the badge model in an empty directory, the printed validate/codegen/conformance commands using app/ exited 0. All four conformance assertions ran with zero findings. The independent trial chose service/. |
| F8 | GLM/glm-p2-exit-band-conflation | Hardening, fixed at 571c60a9 | The previous argument parser could exit 2 with a usage banner but no structured diagnostic. The revised replay covers malformed invocation with a structured usage result. |
| F9 | GLM/glm-p2-roster-validation-untested | Hardening, fixed at 571c60a9 | Added a present but malformed roster case to exercise provider validation, independently of the unreadable-source case. |
