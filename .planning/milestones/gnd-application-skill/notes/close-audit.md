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
