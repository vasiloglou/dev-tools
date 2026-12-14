# Record bodies for close review

These are the complete bodies at the introducing commits. Record headers are omitted here. The verification table retains the full record hashes and historical evidence counts.

## 001-plan.md


# Claim

Delegated approval (auto=true) covers the amended six-phase consumer-readiness plan for issue #142.

## Gate output (verbatim)

    ruling: delegated (auto=true) approved .planning/milestones/consumer-readiness/notes/consumer-readiness-plan.md sha256 c5986fa6389c8b32bf0274d3bcc4d4d175edf617ca10a3ddb10f99607d2a0a99
    n/a -- ruling

2026-12-13. The owner invoked @dvtm:process-milestone **consumer-readiness** auto=true and separately authorized local milestone commits and two Claude Code calls per required gate, sixteen total. This is a delegated decision.

## Review and decisions

Claude Code claude-fable-5-2 at high effort requested changes on 99a04ced499f8209724ee11cfc0c714dd05e62b19606415bcae5d4960e132b33 and ec87d6435aea572c5c0b2f717498fb9bce5f32b6cfe379e8d3929377bce15c94. Round 1 returned sixteen findings. Round 2 confirmed the nine blocking repairs and returned nine further findings, none blocking. See the two cited ledgers for reproduction and disposition. The completeness majority and budget stop review. The final repairs at 75950e11 carry no reviewer opinion.

Adopt the six sequential phases and their G0–G7 controls. Keep existing mandatory gates and scoped exceptions. Use the tested candidate for the audit. Require an owner-confirmed roster before phase 3, scoped recovery verdicts and reconciliation at close. Keep linked evidence and local monitoring consent separate from mandatory workflow entry. Retain historical protocols, controlled comparisons, the 300 ms startup target and focused verification cadence. Phase 1 must settle the deferred corpus cases before implementation.

## Boundary -- what this result did NOT establish

No phase is complete. No private audit access, trial launch, publication, merge, broad suite or new project policy follows from this ruling. Each phase requires its own spec, measured driver, independent review and record.

## Open questions

None.

## 002-phase-1.md


# Claim

At 175b8a44 the passive checkout report met the Phase 1 G1 selection on the amended corpus and the additional regression cases. Each selected command below exited 0.

## What shipped

The owner delegated the gate under auto=true. The ruling, amended spec at 0263af10 and capture authorization in auto-intake bind this evidence-lane phase. The driver ran the released dvtm 0.2.14 workflow. The tested candidate is 0.2.17. Neither version identity nor a structural observation proves that a client fired an event.

- install.py reports nine ordered observations for one checkout, target and harness. Text and JSON share a report. Exit 0 denotes resolved structural setup, 1 a gap and 2 invalid or unsafe input. Every passive verification stays unverified.
- check.py resolves delivery, settings and policy paths. The project path reader admits validated shared skill links while the external delivery path stays strict. The older modes keep their separate contracts.
- plugin_parity.py exercises the installed clients, text, JSON, missing consent and refusal paths. The catalog and two callers bind the reviewed pins. Both plugin trees were regenerated. The adoption and coder guides distinguish configuration from live evidence.

## Measurements and changes

Before the feature existed, c52dcb83 exposed 106 failing variants across 38 cases. The override to the original 33-case gate is documented in the phase ruling. All variants now run in V1. Their assertions include unchanged state and specific refusal diagnostics. A Git packfile race affected a first V1 run at 158/159. Fixture creation now suppresses automatic maintenance. Fifteen repetitions exited 0 before the wider repeats. The baseline comparison used a clone for the four tests requiring Git metadata after an archive excluded it.

Against bb213bef the installer, checker and parity runner add 1,227 lines and remove 49. The estimate was 350–530 additions. The increase covers explicit path isolation, generator scope, consent handling and independent installed probes. Tests and fixtures add 1,515 and remove 11 against a 500–750 test estimate, including both independent regression rounds. Skill and guide text add 171 against 70–120 estimated. Generated plugin changes add 2,236 and remove 96. Component changes add 4,649 and remove 81 including search evidence. Separate reach evidence adds 4,071 lines. Thresholds and the 38-case key stayed fixed.

V9 initially exited 1 after the last pin change. The release component and subsystem needed a fresh reread. Reviewing both callers confirmed matching digests and unchanged workflow checks. The corrected entries are in COMPONENTS.md. The staged repeat exited 0. The 17 phase-local base branches have explicit dispositions. A build replay does not prove those branches ran.

## Gate output (verbatim)

Selected commands in spec order, followed by the strict phase comparison, the phase reach report and the pending attribution check. Output excerpts retain the final lines. P is the released dvtm root, X its bin/dvt-python, S its skills directory and COD its coders/scripts/coders_tool.py. M is this milestone folder. C holds private run evidence outside history. The uv warning on commands with no other output is reproduced as emitted.

    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_commit_install.py tests/test_commit_checks.py -q
    260 passed in 884.29s (0:14:44)
    exit 0

    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_sync.py tests/test_handoff.py tests/test_reach_upgrade.py tests/test_tools.py -k 'phase_entry_uses_custom_commit_checks_destination or example_hook or example_sync or commit_doctor or synced_takeover or sync_noop or synced_mapped or paired_mode_reach' -q
    17 passed, 981 deselected in 195.84s (0:03:15)
    exit 0

    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py tests/test_plugins.py tests/test_release_plugins.py tests/test_ci_local.py -k 'test_plugin_parity or feature_instructions or scripts_are_copied or no_text_points or paired_mode or paired_catalog or parity_behavior or parity_wiring or parity_job or parity_release_refusal' -q
    168 passed, 195 deselected in 1873.11s (0:31:13)
    exit 0

    uv run --no-project --python 3.11 python devtools/build_plugins.py --check
    WARN `--no-project` was provided, but no project was found
    exit 0

    uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base "$(git merge-base origin/main HEAD)"
    WARN `--no-project` was provided, but no project was found
    exit 0

    bash devtools/ci_local.sh parity
    plugin parity: 8 solo, 12 dual, 176 paths, 42 executable pairs, 0 skipped, sha256=54794c1c52380a96bf88a5ae6cb85df6a1d72756325a9f15a893863f1704c324
    exit 0

    uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict
    WARN `--no-project` was provided, but no project was found
    exit 0

    uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base origin/main --strict
    changed against origin/main (f1b498d): 126 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
    exit 0

    uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged
    search rules: no new findings
    component search exited 0
    skip: project rules are not configured (project_rules is unset or false)
    skip: phase branch checker not installed
    exit 0

    uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --range origin/main..HEAD
    search rules: no new findings
    component search exited 0
    skip: project rules are not configured (project_rules is unset or false)
    skip: phase branch checker not installed
    exit 0

    uv run --no-project --python 3.11 python plugins/dvtm/skills/coders/scripts/coders_tool.py check --base origin/main
    check: 6 commit(s) checked after origin/main, 0 refused
    exit 0

    $P/bin/dvt-python $P/skills/components/scripts/components_index.py changed --base bb213befe8ee20de4ba8c75b064a5c4ac4ad2a67 --strict
    changed against bb213befe8ee20de4ba8c75b064a5c4ac4ad2a67 (bb213be): 113 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
    exit 0

    $X "$S/commit-checks/scripts/reach_gate.py" phase --target origin/main --state "$M/notes/phase-1/reach-start.json" --summary --output "$C/reach-final.json"
    enforced cumulative: 140 obligations, 0 missing
    enforced local: 17 obligations, 0 missing
    exit 0

    $X "$COD" check --base bb213befe8ee20de4ba8c75b064a5c4ac4ad2a67 --pending "$C/record-msg"
    check: 6 commit(s) checked after bb213befe8ee20de4ba8c75b064a5c4ac4ad2a67, 0 refused
    exit 0

## Implementation coverage

Authorized supervised Codex session, native hooks disabled, private journal. The initial entry without a producer exited 1 before implementation. After authorization, usage_capture.py arm exited 0. Private session and run values are omitted. For each row the entry command was usage_capture.py check --repo "$PWD" --milestone consumer-readiness --phase phase-1 --journal "$J" --harness codex --session "$SESSION". The completed command appended --completed "$RUN" using the entry result. Each completed ID matched its corresponding entry. Counts describe observed driver turns only. Reviewer and coordinator usage are outside this coverage.

| Turn | Entry exit | Completed exit | Observations | Trace issues |
|---|---|---|---|---|
| 1 | 0 | 0 | 1 | None |
| 2 | 0 | 0 | 63 | None |
| 3 | 0 | 0 | 53 | None |
| 4 | 0 | 0 | 93 | None |
| 5 | 0 | 0 | 29 | None |
| 6 | 0 | 0 | 38 | None |
| 7 | 0 | 0 | 73 | None |
| 8 | 0 | 0 | 28 | None |
| 9 | 0 | 0 | 66 | None |
| 10 | 0 | 0 | 78 | None |
| 11 | 0 | 0 | 38 | None |

## Review and disposition

One reviewer is one reviewer. Both Claude Code rounds requested changes. Round 1 led to regression commit e122db2a and repairs in 43ccc302. Round 2 led to 926620bf and repairs in 175b8a44. See both findings ledgers for reproduction and convergence. The owner authorized two calls per gate. Final changes received executable verification only. The reviewer did not run the full selection, inspect real settings, verify Codex client enablement or exercise real hooks.

## Refactoring review

None needed beyond the changes already tested. The report has one row builder for both renderers. The installed parity checks intentionally construct independent expectations. Sharing their answer with the producer would hide mirrored failures. Module grouping adapts module_inventory using filenames only, avoiding imports of consumer code. The other search leads concern unrelated planning, cleanup, adoption and indexing readers. The checkout and routing helpers preserve the separate trust boundaries of legacy inspection, private reads and delivery selection. No new shared dependency is required.

## Boundary

No claim that an observed handler fired, that PR enforcement ran, or that project history is complete. A local manual hook without an explicit binding remains unknown because the doctor excludes global and system configuration. Private client settings require permission. No real consumer changes, live trials, release, PR, push or hosted matrix. The range checker skipped unconfigured project rules and the absent branch checker. The approved checkout inventory belongs to Phase 2.

## Refuted premises

The first parity check could accept identical incorrect results in both providers. The two review ledgers and mutation tests cited above show the counterexamples. The capture baseline also refutes the assumption that a matching open run establishes a fresh prompt. The approved Phase 4 regression note retains that case.

## Open questions

- Consumer-readiness Phase 2 must audit the two owner-selected repositories in disposable checkouts, preserve an unassessed private entry and keep private recovery unassessed without access.
- Consumer-readiness Phase 4 must bind the current turn independently and reject a stale open run after missed Stop and submit events. Phase 5 must distinguish actual client enablement from visible declarations.


## 003-phase-2.md


# Claim

G2 reconciled three repositories, two public checkouts, four admitted client pairs and one excluded private repository. The runner at c49ca267 reproduced all four individual reports. All selected gates below exited 0.

## What shipped

The delegated approval at dce821f6 binds T1–T7 and the owner-confirmed roster. The shipped audit.py validates explicit roots and separates passive setup from bounded probes. It evaluates manifest and receipt evidence without importing history. The shared skill and both guides cover the private and public views. Both rebuilt plugins carry candidate 0.2.19. The inspector remains the Phase 1 dvtm archive at 175b8a44, version 0.2.17. The ruling records its paired package digest. No consumer version was inferred from either candidate.

The new source file has 770 lines against 450–800 estimated. Tests and fixtures added 1,193 lines against 350–650 estimated. This includes independent subprocess controls and linked-worktree, replay and parity cases from the review. Generated copies add 1,730 lines. The public export is in evidence/phase-2/public.json. The issue attachment stays local.

## Measurements

With the approved T1–T5 and T7 controls in 3aed44f9 the absent runner produced 59 failures and four successful controls. Before the catalog update V3 exited 1 on two installed assets. Setting the shared file mode to 0644, rebuilding and adding the 177th expected file restored exact comparisons. The extra boundary selection covers worker isolation, public code near sensitive directory names, redirected metadata and substituted readers.

The two public clones were depth two, target origin/main at HEAD, on 2026-12-14 UTC. With the approved inspector each roster invocation and each of four individual invocations exited 0. Commands used the installed dvtm launcher with -I -B and audit.py --inspector PACKAGE --target origin/main, selecting --roster FILE or --root DIR --harness CLIENT. Redacted invocations appended --public. Single-checkout rows equaled the roster rows after positional renumbering. The public output of 0.2.18 and 0.2.19 was byte-identical. Checkout 1's doctor exited 1 twice. Checkout 2's doctor exited 2 twice on the internal planning alias. The independent index and graph probes reported working on all four rows. No consent for history means unassessed. The private roster, revision identities, original doctor observations and raw rows remain outside Git. Only the holder of those files can replay their identity checks.

## Gate output (verbatim)

The summaries below follow V1–V11, the additional boundary selection, the phase-base comparison, reach and pending attribution. V6, V10 and the final reach command ran on beast-3 against the identical Git tree with an isolated Python environment and the project's pinned GND revision. The phase anchor was restored from the originating checkout and the gate script matched the released SHA-256. B denotes that temporary workspace. P is released dvtm 0.2.14, S its skills root, X its launcher, COD the coders tool and M this milestone. C denotes the private evidence directory.

    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_consumer_audit.py -q
    63 passed in 67.93s (0:01:07)
    exit 0

    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_sync.py tests/test_usage_accounting.py -k 'survey or replay' -q
    12 passed, 176 deselected in 6.30s
    exit 0

    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py tests/test_plugins.py tests/test_release_plugins.py tests/test_ci_local.py -k 'audit or feature_mutations or scripts_are_copied or paired_catalog or parity_behavior or parity_wiring or parity_job or parity_release_refusal' -q
    74 passed, 296 deselected in 1561.52s (0:26:01)
    exit 0

    uv run --no-project --python 3.11 python devtools/build_plugins.py --check
    WARN `--no-project` was provided, but no project was found
    exit 0

    uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base "$(git merge-base origin/main HEAD)"
    WARN `--no-project` was provided, but no project was found
    exit 0

    bash devtools/ci_local.sh parity
    plugin parity: 8 solo, 12 dual, 177 paths, 43 executable pairs, 0 skipped, sha256=2c9240423adc2cb208ad69d9830c8a498a459425a67c04aa8586731fdb5749d1
    exit 0

    uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict
    WARN `--no-project` was provided, but no project was found
    exit 0

    uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base origin/main --strict
    changed against origin/main (f1b498d): 184 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
    exit 0

    uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged
    search rules: no new findings
    component search exited 0
    skip: project rules are not configured (project_rules is unset or false)
    skip: phase branch checker not installed
    exit 0

    uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --range origin/main..HEAD
    search rules: no new findings
    component search exited 0
    skip: project rules are not configured (project_rules is unset or false)
    skip: phase branch checker not installed
    exit 0

    uv run --no-project --python 3.11 python plugins/dvtm/skills/coders/scripts/coders_tool.py check --base origin/main
    check: 10 commit(s) checked after origin/main, 0 refused
    exit 0

    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_consumer_audit_bounds.py -q
    61 passed in 100.93s (0:01:40)
    exit 0

    $P/bin/dvt-python $P/skills/components/scripts/components_index.py changed --base 49d7b0c83acd7823e8b00eb91fbbe8a586968ba6 --strict
    changed against 49d7b0c83acd7823e8b00eb91fbbe8a586968ba6 (49d7b0c): 74 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
    exit 0

    python plugins/dvtm/skills/commit-checks/scripts/reach_gate.py phase --target origin/main --state "$M/notes/phase-2/reach-start.json" --summary --output "$B/p2reach-final.json"
    enforced cumulative: 143 obligations, 0 missing
    enforced local: 3 obligations, 0 missing
    exit 0

    $X "$COD" check --base 49d7b0c83acd7823e8b00eb91fbbe8a586968ba6 --pending "$C/record-msg"
    check: 4 commit(s) checked after 49d7b0c83acd7823e8b00eb91fbbe8a586968ba6, 0 refused
    exit 0

## Implementation coverage

The supervised Codex session resumed with its original identity and native hooks off. The arm command exited 0. Each usage_capture.py check --repo "$PWD" --milestone consumer-readiness --phase phase-2 --journal "$J" --harness codex --session "$SESSION" matched a completed check with --completed "$RUN". Identifiers remain private. The table covers implementation turns only.

| Turn | Entry exit | Completed exit | Observations | Trace issues |
|---|---|---|---|---|
| 12 | 0 | 0 | 41 | None |
| 13 | 0 | 0 | 74 | None |
| 14 | 0 | 0 | 36 | None |
| 15 | 0 | 0 | 8 | None |
| 16 | 0 | 0 | 51 | None |
| 17 | 0 | 0 | 70 | None |
| 18 | 0 | 0 | 58 | None |

## Review and disposition

One reviewer is one reviewer. The owner switched providers during r1. Claude exited 143 with no response. The first Gemini response identified packet truncation and could not assess the implementation. The owner authorized a replacement within the sixteen-call ceiling. The released helper's spec transport carried the authored phase diff from 49d7b0c8 to e4bb9dd0 as a named patch, alongside the spec and public evidence. Gemini 4 Neon High confirmed the last changed test and found the attachment consistent with the redacted rows. Static review requested changes. The regression set in 74d95444 produced 27 failures and 20 successful controls. See the third ledger for all six dispositions. The later repair and attachment wording clarifications carry no independent review. Seven total calls used, including the interrupted and truncated attempts.

## Refactoring review

None needed beyond the changes tested here. Both interfaces share the same checkout probes. The static workflow parser and the public projection have distinct jobs. Isolating the worker retains the read boundary across trusted readers. General discovery, raw usage import and cleanup helpers would broaden the permissions and do not replace this explicit roster contract.

## Refuted premises

A parent process guard alone did not cover a reader in a child process. The worker positive control in tests/test_consumer_audit_bounds.py observed the caught read at exit 0 with the original trap and 97 with the independent child trap. A PR trigger and unrelated range text also did not establish a range check. The F1 cases in that same file disproved both directions.

## Boundary

Public clone observations cannot establish user installations, live hook execution or required PR enforcement. Static wiring stays bounded to recognized forms. Reread leads are shallow-history observations. The empty attribution range, external inventories, unsupported layouts and unavailable inputs cannot prove completeness. No private consumer was accessed. No posting, payment for trials, publication or hosted matrix. The developer repository's project rules and branch checker were skipped by the range checker.

## Open questions

- Phase 3 must distinguish safe internal planning aliases from unsupported paths while preserving the frozen refusal. Do not rewrite a consumer.
- Phase 4 owns fresh-turn proof and bypass tests. Phase 5 owns live setup. G7 must compare the same four keys and preserve the exclusion and recovery scope.

## 004-phase-3.md


# Claim

G3 exited 0 on the controlled choices, omission, stale approval and idempotence cases at ec53df1d. Decisions describe authority. They do not attest to live implementation.

## What shipped

Under the 3b45ec0f delegated ruling, feature_choices.py resolves dated per-client, per-workflow decisions using the shared inventory. Explicit application binds a proposal to the preview. Existing scoped authority survives reconciliation. A changed working policy, requirement or release invalidates stale approval. The new inspection path distinguishes an internal planning alias from an escape. The frozen Phase 2 inspector remains unchanged.

Sync reports omitted dependencies even on a keep-only update. Strict checking refuses unresolved required omissions. reach_upgrade.py exposes the selected client view. Shared guidance, examples and both plugin installations cover preview and application. Version 0.2.21 is a local candidate. No feature choices were activated for this repository.

## Measurements

In 0cb2f68b the absent interface exposed 70 failures alongside nine successful controls. Legacy keep-only runs reported zero receipt problems despite both omissions. In 57fa4500 the first review's tests exposed 20 failures with 28 controls. A changed reason also invalidates an earlier preview. V1 exercised 128 cases in the final selection. The 692-line resolver is within the estimate. Tests and fixtures added 1,482 lines against 450–850 estimated, primarily for the independent two-client matrix and 48 review cases. The packages added 1,640 lines. The reach ledger added 3,638.

The outer parity test wrapper now allows 240 seconds. A local 146-second complete gate exceeded its former 120-second ceiling. The wrapper exited 0 in 176 seconds with unchanged assertions and worker limits. The remote extra selection first exited 1 on ten historic cases because the disposable clone lacked plugins-v0.1.9. Copying the existing tag object e6c3336176601f3508dd10e89c9b3049b4aa81bb into that clone restored reproducibility. The 61-case repeat exited 0.

## Gate output (verbatim)

The first eleven gates and extra caller selection ran in an isolated environment on beast-3, with matching tree IDs before and after commit. No output is indicated for silent commands. The strict phase-base comparison used released dvtm locally. The phase gate used the same reach script on beast-3 after restoring the original phase anchor. P is the release root, X its launcher, COD its coders tool, M this milestone, B the private remote workspace and C the local private evidence directory.

    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_feature_choices.py -q
    128 passed in 60.75s (0:01:00)
    exit 0

    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_sync.py tests/test_reach_upgrade.py tests/test_workflow_routing_setup.py tests/test_commit_install.py -k 'sync_noop or survey or unit_report or declined or disabled or moved or upgrade_inspect or feature_corpus or r2_skill_links or planning_alias' -q
    163 passed, 666 deselected in 85.49s (0:01:25)
    exit 0

    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py tests/test_plugins.py tests/test_release_plugins.py tests/test_ci_local.py -k 'choice or feature_inventory or audit or scripts_are_copied or paired_catalog or parity_behavior or parity_wiring or parity_job or parity_release_refusal' -q
    71 passed, 312 deselected in 229.71s (0:03:49)
    exit 0

    uv run --no-project --python 3.11 python devtools/build_plugins.py --check
    (no output)
    exit 0

    uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base "$(git merge-base origin/main HEAD)"
    (no output)
    exit 0

    bash devtools/ci_local.sh parity
    plugin parity: 8 solo, 12 dual, 179 paths, 44 executable pairs, 0 skipped, sha256=884cdc9f81f6702445b4d146f59b623a84ad1f271b32f3ed0a853cdb6f2fd1e2
    exit 0

    uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict
    (no output)
    exit 0

    uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base origin/main --strict
    changed against origin/main (f1b498d): 232 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
    exit 0

    uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged
    search rules: no new findings
    component search exited 0
    skip: project rules are not configured (project_rules is unset or false)
    skip: phase branch checker not installed
    exit 0

    uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --range origin/main..HEAD
    search rules: no new findings
    component search exited 0
    skip: project rules are not configured (project_rules is unset or false)
    skip: phase branch checker not installed
    exit 0

    uv run --no-project --python 3.11 python plugins/dvtm/skills/coders/scripts/coders_tool.py check --base origin/main
    check: 14 commit(s) checked after origin/main, 0 refused
    exit 0

    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_tools.py tests/test_sync.py tests/test_plugins.py tests/test_from_gsd.py -k 'adopt or example or choice or upgrade or sync_noop' -q
    61 passed, 990 deselected in 176.70s (0:02:56)
    exit 0

    $P/bin/dvt-python $P/skills/components/scripts/components_index.py changed --base 715b1423fc7cc63835808caca13b2201a5a6494d --strict
    changed against 715b1423fc7cc63835808caca13b2201a5a6494d (715b142): 78 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
    exit 0

    python plugins/dvtm/skills/commit-checks/scripts/reach_gate.py phase --target origin/main --state "$M/notes/phase-3/reach-start.json" --summary --output "$B/p3reach-final.json"
    enforced cumulative: 145 obligations, 0 missing
    enforced local: 5 obligations, 0 missing
    exit 0

    $X "$COD" check --base 715b1423fc7cc63835808caca13b2201a5a6494d --pending "$C/record-msg"
    check: 4 commit(s) checked after 715b1423fc7cc63835808caca13b2201a5a6494d, 0 refused
    exit 0

## Implementation coverage

The existing supervised session resumed with hooks off. Phase arming exited 0. The command usage_capture.py check --repo "$PWD" --milestone consumer-readiness --phase phase-3 --journal "$J" --harness codex --session "$SESSION" returned each live ID. The corresponding command with --completed "$RUN" matched each entry. Identifiers are private. Reviewer and coordinator usage are excluded.

| Turn | Entry exit | Completed exit | Observations | Trace issues |
|---|---|---|---|---|
| 19 | 0 | 0 | 71 | None |
| 20 | 0 | 0 | 100 | None |
| 21 | 0 | 0 | 41 | None |
| 22 | 0 | 0 | 51 | None |
| 23 | 0 | 0 | 73 | None |
| 24 | 0 | 0 | 13 | None |

## Review and disposition

One reviewer is one reviewer. The first Gemini 4 Neon High response requested changes on 0c52a9fb. It covered the authored patch and approved spec in the helper's named-file spec transport. No generated copies or unchanged dependencies were supplied. See the first ledger for fourteen dispositions. Repairs in ec53df1d were verified by tests. The second invocation exited 1 with no usable stream. No finding count, model observation, trend or endorsement is inferred from that attempt. Nine calls used across the milestone. Seven remain at the existing ceilings.

## Refactoring review

None needed beyond the changes tested here. The reusable resolver owns the effective decision and freshness checks. Sync's advisory path reports omissions without applying a proposal or importing a checkout's code. The upgrade reader delegates inspection. The inventory and independent parity expectations deliberately serve different purposes. Component suggestions about route and preview helpers do not supply equivalent scoped decisions.

## Boundary

No real consumer writes, automatic adoption, live capture proof or startup qualification. Inspection via HEAD alone cannot establish enforcement on an integration target. The schema refuses unknown feature identifiers. Existing disabled clients cannot acknowledge a release. Full hosted CI stays on close cadence. The local range checker skipped unconfigured rules and the absent phase branch checker.

## Refuted premises

An empty file-action list does not establish dependency coverage. A saved positive hook choice did not necessarily preserve an explicit scoped exception. The test_feature_choices.py controls and the phase-3-r1 ledger cited in the header demonstrate both errors.

## Open questions

Phase 4 must enforce these decisions and independently bind the current turn in both workflows. Phase 5 owns activation, scoped permission and latency. G7 must reconcile the unchanged Phase 2 roster.

## 005-phase-4.md


# Claim

G4 exited 0 on the governed fixtures at e040e293. Both Git views now reject a handwritten phase claim missing its proof under an established policy. The current turn must match an independently supplied launcher identity before mandatory implementation. Neither a recent timestamp nor an earlier open prompt proves freshness.

## What shipped

Under delegated ruling 101c8219, the paired 0.2.23 candidate enforces opt-in governance at entry, takeover and completion. The shared governed.py reader binds decisions, scope, review revision, phase base, recorded checks, component comparison and measured usage. Each Git view uses committed or staged objects. The delivered PR example selects a protected reader. Native and procedural projects retain distinct approval formats. Historical records remain readable.

The mandatory usage check now requires DVT_CURRENT_TURN for a live entry. An unnumbered stop cannot close a numbered run. A later administrative prompt can report an already measured admission. A replacement implementation admission invalidates it across sessions. Both harnesses need an authorized launcher that supplies matching independent evidence. The controller for this milestone still uses released 0.2.14 with its own independent stream binding. The candidate was neither installed here nor published.

## Measurements

Test commit 087641b1 reproduced return of turn A for B and both Git views accepting a record without the required attestation. Native completion refused that record. The initial product at 916c1ae8 corrected those three failures. Its staged gate initially exited 1 for unanswered component descriptions in plugins.release, commits.choices and commits.install. The descriptions were refreshed before commit. A phase-local comparison caught what the cumulative comparison missed.

Review controls at 5c9dc0d2 produced 27 failures and 26 successes. The first repaired merge fixtures introduced unindexed Python modules. Counting fixture files outside that indexed package isolated attribution without weakening the strict check. Final V1 includes 68 cases. A restored session-only predicate fails the missed-boundary case. Fresh replay needed no journal. Local comparison now checks the actual reviewed tree. Repaired commits cannot hide a bad intermediate completion.

The 903 added shared Python lines reuse verification and capture helpers, below the 1000–1800 estimate. Tests and fixtures added 1367 lines. Other skill text, devtools, guidance and examples added 201 lines. Generated packages added 2224 lines. Two reach updates retain 5454 rows, including the 5118 earlier rows.

## Gate output (verbatim)

The first eleven gates and extra caller selection ran in an isolated environment on beast-3, with matching tree IDs before and after commit. No output is indicated for silent commands. The strict phase-base comparison used released dvtm locally. The phase gate used the same reach script on beast-3 after restoring the original phase anchor. P is the release root, X its launcher, COD its coders tool, M this milestone, B the private remote workspace and C the local private evidence directory.

    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_governed_completion.py -q
    68 passed in 307.66s (0:05:07)
    exit 0

    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_usage_capture.py tests/test_commit_checks.py tests/test_feature_choices.py -q
    186 passed in 244.34s (0:04:04)
    exit 0

    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py tests/test_plugins.py tests/test_release_plugins.py tests/test_ci_local.py -k 'govern or capture or completion or choice or feature_inventory or audit or scripts_are_copied or paired_catalog or parity_behavior or parity_wiring or parity_job or parity_release_refusal' -q
    80 passed, 311 deselected in 316.38s (0:05:16)
    exit 0

    uv run --no-project --python 3.11 python devtools/build_plugins.py --check
    (no output)
    exit 0

    uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base "$(git merge-base origin/main HEAD)"
    (no output)
    exit 0

    bash devtools/ci_local.sh parity
    plugin parity: 8 solo, 12 dual, 180 paths, 45 executable pairs, 0 skipped, sha256=c73888071991c7bdf18f66419229b0ab1f6928dcdd2893321e2be3ed4827e472
    exit 0

    uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict
    (no output)
    exit 0

    uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base origin/main --strict
    changed against origin/main (f1b498d): 338 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
    exit 0

    uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged
    lead: skills/commit-checks/scripts/governed.py adds phase_id; see phase.test_selection
    component search exited 0
    skip: project rules are not configured (project_rules is unset or false)
    skip: phase branch checker not installed
    exit 0

    uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --range origin/main..HEAD
    search rules: no new findings
    component search exited 0
    skip: project rules are not configured (project_rules is unset or false)
    skip: phase branch checker not installed
    exit 0

    uv run --no-project --python 3.11 python plugins/dvtm/skills/coders/scripts/coders_tool.py check --base origin/main
    check: 18 commit(s) checked after origin/main, 0 refused
    exit 0

    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_tools.py tests/test_sync.py tests/test_commit_install.py tests/test_usage_accounting.py -k 'verified_native or progress_record or progress_roadmap or sync_noop or feature_corpus or capture' -q
    164 passed, 877 deselected in 459.61s (0:07:39)
    exit 0

    $P/bin/dvt-python $P/skills/components/scripts/components_index.py changed --base b4525c700071d98301effa10d2aa586f8a92d8fa --strict
    changed against b4525c700071d98301effa10d2aa586f8a92d8fa (b4525c7): 131 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
    exit 0

    python plugins/dvtm/skills/commit-checks/scripts/reach_gate.py phase --target origin/main --state "$M/notes/phase-4/reach-start.json" --summary --output "$B/p4reach-final.json"
    enforced cumulative: 155 obligations, 0 missing
    enforced local: 13 obligations, 0 missing
    exit 0

    $X "$COD" check --base b4525c700071d98301effa10d2aa586f8a92d8fa --pending "$C/record-msg"
    check: 4 commit(s) checked after b4525c700071d98301effa10d2aa586f8a92d8fa, 0 refused
    exit 0

## Implementation coverage

The existing supervised session resumed with hooks off. Phase arming exited 0. The command usage_capture.py check --repo "$PWD" --milestone consumer-readiness --phase phase-4 --journal "$J" --harness codex --session "$SESSION" returned each live ID. The corresponding command with --completed "$RUN" matched each entry. Identifiers are private. Reviewer and coordinator usage are excluded.

| Turn | Entry exit | Completed exit | Observations | Trace issues |
|---|---|---|---|---|
| 25 | 0 | 0 | 34 | None |
| 26 | 0 | 0 | 159 | None |
| 27 | 0 | 0 | 28 | None |
| 28 | 0 | 0 | 12 | None |
| 29 | 0 | 0 | 75 | None |
| 30 | 0 | 0 | 89 | None |
| 31 | 0 | 0 | 24 | None |

## Review and disposition

One reviewer is one reviewer. The Gemini 4 Neon high review requested changes on 916c1ae8 and confirmed visibility through the final test file. Named-file spec transport carried the approved spec and authored diff. The review excluded generated copies, component metadata, reach data and unchanged dependencies. The ledger maps ten findings and six potential gaps. Eight blocking and three hardening rows have tested repairs at e040e293. Five were rejected on controls. The repaired bytes have no independent opinion. Ten review calls used overall, six remain within the existing ceilings.

## Refactoring review

None needed beyond the repairs. Combining the live reader with the public verifier would put private state into fresh replay. The shared unit and tree readers already let staged and committed paths use the same proof checks. Existing capture accounting retains its historical interface. The component leads for similar Git and digest helpers span separate installed libraries and do not provide the same tree and scope checks.

## Boundary

The new policy remains off in dev-tools. Replay can establish internal consistency only. A fabricated but consistent report can replay. No repository-wide assurance follows without trusted PR enforcement. No live startup or new client trust was tested. The project gate still reports unconfigured project rules and no phase branch checker. The hosted matrix remains on its close cadence.

## Refuted premises

A unique open run can be stale. A latest prompt can be administrative. An inherited completion can be valid even when its original parent differs from a merge's first parent. A local component correction can hide a defect in committed bytes. The capture baseline, first review and replay tests distinguish each case.

## Open questions

Phase 5 owns startup permission and live qualification under Q4. The owner disabled native hooks. No authorization to change them follows from this record. Phase 6 owns Q5. G7 still requires reconciliation of the unchanged Phase 2 roster.

## 006-phase-5.md


# Claim

G5 as amended by the owner on 2026-12-14 is satisfied by the isolated cases at d11ed8d2. The owner explicitly carried live qualification as a residual in notes/phase-5-amendment.md. No live support claim follows.

## What shipped

The 0.2.26 local candidates provide one opt-in workflow readiness preview, apply with a bounded approval, local permission, startup inspection and explicit entry and upgrade advice. Custom ownership, linked producers, interrupted writes, provider conflicts and disabled clients have refusal or recovery controls. See notes/phase-5-checkpoint.md for the progression from e4ff2e26 through c5e964a7, 677ca27b and d11ed8d2. No client setup changed here.

## Measurements

On the Apple M5 Max with macOS 26.6.2 and Python 3.11.15 the command below exited 0. The driver used disposable projects and synthetic events. The ten scenarios each have a cold process, five warmups and 100 separate measurements. Cold and warmup samples are excluded from the nearest-rank p95. All 1060 processes met output and exit expectations. The maximum p95 improved from 303.82 ms on the intermediate 0.2.25 candidate to 162.91 ms. The threshold is 300 ms. See evidence/phase-5/timing.json for each observation.

    uv run --no-project --python 3.11 --with pytest python tests/test_consumer_startup.py --output "$file"
    exit 0

The final implementation added 656 shared Python and sync lines. Tests and fixtures grew by 1406 lines beyond the 1100 estimate because of the review, timing and historical compatibility controls. Current and historical reader paths now have separate fixtures. Parity and the reach checker covered the revised deliveries.

## Gate output (verbatim)

The focused suite ran on beast-3 with the reviewed product tree. The local strict phase-base check used the released plugin. The checkpoint only added planning evidence. The hosted matrix remains due when the numbered close reaches main.

    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_consumer_startup.py -q
    90 passed in 181.88s (0:03:01)
    exit 0

    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_workflow_routing_setup.py tests/test_workflow_routing_hooks.py tests/test_feature_choices.py -q
    550 passed in 342.46s (0:05:42)
    exit 0

    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py tests/test_plugins.py tests/test_release_plugins.py tests/test_ci_local.py -k 'startup or routing or setup or govern or capture or completion or choice or feature_inventory or audit or scripts_are_copied or paired_catalog or parity_behavior or parity_wiring or parity_job or parity_release_refusal' -q
    92 passed, 309 deselected in 301.17s (0:05:01)
    exit 0

    uv run --no-project --python 3.11 python devtools/build_plugins.py --check
    (no output)
    exit 0

    uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base "$(git merge-base origin/main HEAD)"
    (no output)
    exit 0

    bash devtools/ci_local.sh parity
    plugin parity: 8 solo, 12 dual, 180 paths, 45 executable pairs, 0 skipped, sha256=60a48f83388deb8fda0dc6cfe53dc7cea09923f2de8a7990f6574b39c3f24521
    exit 0

    uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict
    (no output)
    exit 0

    uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base origin/main --strict
    changed against origin/main (f1b498d): 406 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
    exit 0

    uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged
    search rules: no new findings
    component search exited 0
    skip: project rules are not configured (project_rules is unset or false)
    skip: phase branch checker not installed
    exit 0

    uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --range origin/main..HEAD
    search rules: no new findings
    component search exited 0
    skip: project rules are not configured (project_rules is unset or false)
    skip: phase branch checker not installed
    exit 0

    uv run --no-project --python 3.11 python plugins/dvtm/skills/coders/scripts/coders_tool.py check --base origin/main
    check: 22 commit(s) checked after origin/main, 0 refused
    exit 0

    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_workflow_routing_guard.py tests/test_sync.py tests/test_commit_install.py tests/test_tools.py -k 'sync_noop or unit_report or doctor or prompt_hook or workflow_routing or feature_corpus or adopt' -q
    220 passed, 896 deselected in 243.02s (0:04:03)
    exit 0

    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_consumer_audit.py tests/test_consumer_audit_bounds.py -q
    126 passed in 51.83s
    exit 0

    $P/bin/dvt-python $P/skills/components/scripts/components_index.py changed --base 2e8174a5aebf755ffb250347977b7bdbe743646b --strict
    changed against 2e8174a5aebf755ffb250347977b7bdbe743646b (2e8174a): 116 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
    exit 0

    python plugins/dvtm/skills/commit-checks/scripts/reach_gate.py phase --target origin/main --state "$M/notes/phase-5/reach-start.json" --summary --output "$B/p5reach-final.json"
    enforced cumulative: 169 obligations, 0 missing
    enforced local: 23 obligations, 0 missing
    exit 0

    $X "$COD" check --base 2e8174a5aebf755ffb250347977b7bdbe743646b --pending "$C/record-msg"
    check: 4 commit(s) checked after 2e8174a5aebf755ffb250347977b7bdbe743646b, 0 refused
    exit 0

## Implementation coverage

The authorized supervised session used the released 0.2.14 observer with native hooks off. Arming exited 0. usage_capture.py check --repo "$PWD" --milestone consumer-readiness --phase phase-5 --journal "$J" --harness codex --session "$SESSION" returned the live ID. The same check with --completed "$RUN" matched each entry. Private IDs and reviewer and coordinator use are excluded.

| Turn | Entry exit | Completed exit | Observations | Trace issues |
|---|---|---|---|---|
| 32 | 0 | 0 | 21 | None |
| 33 | 0 | 0 | 111 | None |
| 34 | 0 | 0 | 24 | None |
| 35 | 0 | 0 | 18 | None |
| 36 | 0 | 0 | 8 | None |
| 37 | 0 | 0 | 64 | None |
| 38 | 0 | 0 | 60 | None |
| 39 | 0 | 0 | 66 | None |
| 40 | 0 | 0 | 31 | None |
| 41 | 0 | 0 | 30 | None |

## Review and disposition

One reviewer is one reviewer. The independent Gemini 4 Neon high round requested changes on c5e964a7. The helper transported the authored diff and spec as named files. It excluded generated copies, reach data, component metadata and unchanged dependencies. The ten-row ledger records six blocking and one hardening repair and three rejected findings. Regression controls exposed 17 failures and 28 successes before repair. The repaired bytes have executable evidence only. Eleven review calls used overall.

## Refactoring review

Refactors EXECUTED. Combined compatible Git queries within a single invocation, reusing trusted code only when its bytes matched. The startup tests cover fresh policy and settings reads. The full focused selection and repeat timing gate exited 0.

## Boundary

The isolated timing excludes client startup. Hooks remain disabled. Client activation and inheritance in real sessions remain unverified. No publishing or live trials.

## Refuted premises

An approval bound only to planned files can stay valid after observed catalog coverage disappears. A list of known handler names can hide duplicates. The review regressions exercise both failures. A silent synthetic event cannot establish a working native installation.

## Open questions

T8 remains with the owner for separately authorized trusted client qualification before a live support claim. Phase 6 owns Q5. Close owns the frozen audit reconciliation.

## 007-phase-6.md


# Claim

G6 exited 0 on the isolated roadmap and milestone cases at 482f65ce. Two implementations of a locked brief have explicit outcome, size, elapsed time, reproduced findings and observed token coverage. A comparison cannot authorize spending, selection or patch adoption.

## What shipped

The delegated ruling at 3eae3f67 approved T1–T7 before implementation. trial_comparison.py binds the existing trial and import path to committed inputs and private run evidence. Milestone replay follows approved trial_of assignments through the original wave admission and candidate commits. Both use the same matched-pair summary. The command preserves older unmeasured evidence, checks local consent and reservations and reports exclusions. The ledger, private evidence directory and commit attribution retain separate authority. See examples/trial-comparison.md and the coders and milestone guides. Both local plugin candidates are 0.2.28.

## Measurements

At 9ec13717 the old CLI counted a task match without the locked result. The legacy control exited 0 and three comparison assertions failed. The 97719e2f implementation also ran a 170-case additional execution, usage and sync selection on beast-3, exit 0. After review, V1–V11, the applicable caller selection and the public example ran again on the repaired product. The example in evidence/phase-6/example.json preserves two synthetic reports. Git independently counted +2/-1 and +1/-2. Both test exits were 0 in the first pair. In the second the trial exited 1. Both pairs have outcome coverage one. A missing review and unknown cache writes reduce only those denominators to zero for the second pair. Zero seconds is the observed integer duration of the local double. No speed or cost conclusion follows.

The implementation added 628 Python lines and tests and fixtures added 967. Documentation, example, inventory and parity changes added 297, above the 250 estimate because the installed checks now distinguish measured zero from missing evidence. The reach ledger retained 6173 rows.

## Gate output (verbatim)

The selected tests, package checks, staged and committed views and reach replay used the isolated beast-3 checkout. The product tree matched locally. The integration target advanced to 43e824be with merge base f1b498de unchanged. The released strict comparison against phase start ran locally.

    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_trial_comparison.py -q
    66 passed in 110.26s (0:01:50)
    exit 0

    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_coders.py tests/test_phase_trials.py tests/test_phase_trial_rules.py tests/test_usage_reporting.py -q
    143 passed in 94.47s (0:01:34)
    exit 0

    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py tests/test_plugins.py tests/test_release_plugins.py tests/test_ci_local.py -k 'trial or comparison or coder or usage or scripts_are_copied or paired_catalog or parity_behavior or parity_wiring or parity_job or parity_release_refusal' -q
    81 passed, 333 deselected in 236.97s (0:03:56)
    exit 0

    uv run --no-project --python 3.11 python devtools/build_plugins.py --check
    (no output)
    exit 0

    uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base "$(git merge-base origin/main HEAD)"
    (no output)
    exit 0

    bash devtools/ci_local.sh parity
    plugin parity: 8 solo, 12 dual, 181 paths, 46 executable pairs, 0 skipped, sha256=eefa77e9afd95566f327b335940953412c7f7fa48bd24dc7c0f1f88312229002
    exit 0

    uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict
    (no output)
    exit 0

    uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base origin/main --strict
    changed against origin/main (f1b498d): 467 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
    exit 0

    uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged
    search rules: no new findings
    component search exited 0
    skip: project rules are not configured (project_rules is unset or false)
    skip: phase branch checker not installed
    exit 0

    uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --range origin/main..HEAD
    search rules: no new findings
    component search exited 0
    skip: project rules are not configured (project_rules is unset or false)
    skip: phase branch checker not installed
    exit 0

    uv run --no-project --python 3.11 python plugins/dvtm/skills/coders/scripts/coders_tool.py check --base origin/main
    check: 26 commit(s) checked after origin/main, 0 refused
    exit 0

    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_tools.py tests/test_usage_accounting.py tests/test_sync.py -k 'execution_trial_and_rehearsal or execution_same_number_and_shared_pool or coder_pool or sync_noop or summarize' -q
    16 passed, 806 deselected in 113.33s (0:01:53)
    exit 0

    python -B -m pytest -q -s -p no:cacheprovider tests/test_trial_comparison.py -k 'matched_implementations or failed_trial_and_partial_coverage or trial_import_comparison'
    4 passed, 62 deselected in 19.45s
    exit 0

    $P/bin/dvt-python $P/skills/components/scripts/components_index.py changed --base 6abb8daab3e3cfd5f371a7c174f76dd53ed98cb8 --strict
    changed against 6abb8daab3e3cfd5f371a7c174f76dd53ed98cb8 (6abb8da): 78 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
    exit 0

    python plugins/dvtm/skills/commit-checks/scripts/reach_gate.py phase --target origin/main --state "$M/notes/phase-6/reach-start.json" --summary --output "$B/p6reach-final.json"
    enforced cumulative: 170 obligations, 0 missing
    enforced local: 4 obligations, 0 missing
    exit 0

    $X "$COD" check --base 6abb8daab3e3cfd5f371a7c174f76dd53ed98cb8 --pending "$C/record-msg"
    check: 4 commit(s) checked after 6abb8daab3e3cfd5f371a7c174f76dd53ed98cb8, 0 refused
    exit 0

## Implementation coverage

The authorized supervised session used the released 0.2.14 observer with native hooks off. Arming exited 0. usage_capture.py check --repo "$PWD" --milestone consumer-readiness --phase phase-6 --journal "$J" --harness codex --session "$SESSION" returned the live ID. The same check with --completed "$RUN" matched each entry. Private IDs and reviewer and coordinator use are excluded.

| Turn | Entry exit | Completed exit | Observations | Trace issues |
|---|---|---|---|---|
| 42 | 0 | 0 | 26 | None |
| 43 | 0 | 0 | 146 | None |
| 44 | 0 | 0 | 28 | None |
| 45 | 0 | 0 | 82 | None |
| 46 | 0 | 0 | 65 | None |
| 47 | 0 | 0 | 28 | None |

## Review and disposition

One reviewer is one reviewer. Gemini 4 Neon high requested changes on the authored diff at 97719e2f in the named-file spec transport. The static review excluded generated copies, component metadata, reach evidence and unchanged dependencies. The seven-row ledger covers two findings and five uncertainties. At 1991726e, eleven failures with 55 controls and one separate failure showed the zero-line, contract and tool-policy defects. Six further mirrored mutations exposed parity gaps. The repaired bytes at 482f65ce have executable evidence only. Twelve calls used through Phase 6, with a separate close review still due.

## Refactoring review

Refactors EXECUTED. One file reader returns mode and bytes for full-index replay, and the existing blob reader delegates to it. Both workflows share scoring and coverage while preserving different admission and ownership checks. The focused suite and paired probes exercise the resulting behavior.

## Boundary

The roadmap comparison requires a committed contract with a single locked Python test driver. A verified zero-byte roadmap patch can describe measured work. The native wave gate requires an actual changed path. Private assignment evidence cannot replace attribution on counted history. Retained observations cannot prove supervisor authenticity. No paid trials, consumer writes, live activation, publishing or automatic adoption. The range checker skipped unconfigured project rules and an absent phase branch checker.

## Refuted premises

A common task identifier cannot prove matching inputs. Zero lines can be a measured failure. Unrelated application JSON could previously trigger comparison admission. The pool alone did not enforce the effective set of project tools. Regression cases and the first review ledger show the counterexamples.

## Open questions

Close owns reconciliation of the four frozen keys and the one exclusion. The owner retains native client qualification as the explicit Phase 5 residual. No comparison result authorizes a winner or a cost claim.
