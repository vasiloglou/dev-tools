# Phase 1 — Repository setup and instruction routing

**Status:** Awaiting owner review after the milestone plan gate.

## 2. Provenance

Drafted 2026-12-10 from [the milestone plan](automatic-workflow-routing-plan.md) §§1–5 and Gate A, [#117](https://github.com/vasiloglou/dev-tools/issues/117), and the fetched main at `476b7f007a13edaf61479b5036e59e8fa1189bc8`. [Claude Code round 1](reviews/plan-r1-authenticated/review.md) reviewed the previous plan. This draft incorporates the [round 2 findings](reviews/plan-r2/FINDINGS.md) and accompanies the revised plan as context for round 3. All surfaces and fixture names below are proposed.

## 3. Obligations

| Source | Obligation | Discharge |
|---|---|---|
| Plan R1, §2 | Install routing guidance and enable read-only roadmap intake for natural-language phase intent, retaining explicit execution. | §6, tests A1, A6 and A9 |
| Plan R2 and #117 installation | Fresh and upgrade paths for independent per-harness delivery, safe preview and repeat application, preserve existing configuration. | §6 setup and file ownership, A1–A7 |
| Plan R7, §§4–5 | Initial delivery, installation docs and generation. | §4 and §6, A7 and A8 |
| Plan §6 | Refuse conflicts and protect adopter-owned content. | §6 input validation and recovery, A2–A5 |
| Plan Gate A0 and F3 | Establish skill-load and ordered-write evidence in both harnesses before delivery. | §8 feasibility check |
| Plan Gate A | Verify fresh, upgraded, mixed and single-harness cases, legacy diagnostics and both setup orders. | §8 acceptance matrix |
| Plan A-live and N1–N5 | Verify actual discovery and intake authority separately from offline setup tests. | §8 fixed live trace matrix |
| Plan §3 and N7 | Define setup order for private copies, fresh installs and routine upgrades. | §6 delivery, A10 |
| Plan §§2–4 and R3–R4 | Leave a stable repo opt-in and inspection contract for hook wiring. | §6 routing settings and command, A6 |

## 4. Standing design rules

| Rule | Phase 1 discharge |
|---|---|
| A script change comes with a test | A1–A7 exercise setup, rendering, validation, preview, recovery and diagnosis through their public entry point. |
| The plugins are rebuilt, and released under a new version | A8 checks both generated distributions. If this phase changes skills or agents, bump using the release script and include generated output. |
| A wording change says what prompted it | Cite #117 and its reported skip of workflow selection before implementation in changed guidance. Actual replays belong to phase 4. |
| Shared skills stay general | Emit project selection and policy pointers. Repo-specific lanes and gates remain in the adopter's policy. A2 and A6 exercise differences. |
| Both agents read the same file | Use one managed guidance section in `AGENTS.md`, reachable through Claude Code's import in `CLAUDE.md`. A2, A7 and A10 cover an existing import, hand-edited content, both setup orders and distinct routes for the two harnesses. |
| Captures on the site are real output | Derive any added capture from a clean setup fixture and record the invocation. |
| The page that describes it is updated too | Update README and `docs/adopt.html` for Phase 1 setup commands, fresh installs, upgrades and detection of incomplete wiring. |

The routing contract has one home in the setup reference adopted during this phase. Fixtures compare the actual bytes, modes and config deltas against the expected outcome. Existing workflow authority and opt-in scope follow plan §0.

## 5. Goal

Gate A exits 0 when an adopter can preview and apply repository instruction routing for both workflows and all supported per-harness delivery choices, diagnose missing or conflicting configuration, and rerun setup without changes. Conflict and invalid inputs exit nonzero with zero adopter-file mutations.

## 6. Design

| Capability | Component searches and inspection | Reuse decision |
|---|---|---|
| Deliver and upgrade files in an adopting repo | `sync adopt deliver project files upgrade`, `install preserve hook doctor settings`. Read `sync.copies` and `commits.install` and their default-branch entries. | Reuse sync destinations and delivery receipts. Adapt installer patterns for preview, diagnostics and preservation. Harness guidance has a different file-ownership contract from Git hook installation. |
| Ship the same setup contract through both plugins | `select skill plugin build release`, `sync adopt deliver project files upgrade`. Inspected `plugins.build`, `plugins.release` and the examples. | Reuse generation, sync examples and the existing receipt. The repo-specific command follows adoption and delivery. |
| Identify the owning workflow | `workflow routing prompt hook`, `branch phase status approval evidence`. Inspected default-branch skill text and `phase.state`; routing search found no matching dispatcher. | Bind the installed namespace or synced skill destinations during setup. Reuse phase-state readers for later status resolution and the existing trial pointer from the pinned phase setup. Preserve current ontology admission and owner gates. |

These were planning consults. Record the required search receipts and reuse decisions before adding modules in execution.

**Proposed public surface.** The plugin entry point and sync-delivered entry point run the same Python source. The working path for source is `skills/workflow-routing/scripts/setup.py`, delivered by the builder and sync configuration. The executable accepts:

```text
setup.py preview --project PATH --workflow phase|milestone [--codex plugin|sync|disabled] [--claude plugin|sync|disabled]
setup.py apply   --project PATH --workflow phase|milestone [--codex plugin|sync|disabled] [--claude plugin|sync|disabled]
setup.py doctor  --project PATH
```

Use the repository's supported Python launcher where delivered. Proposed exits are 0 for a successful preview or apply (including a no-op), 1 for actionable missing setup or a conflicting adopter state, and 2 for invalid input or an unsafe/unreadable target. Doctor uses the same exits, with success scoped to the Phase 1 files. It labels prompt hooks as outside Phase 1 readiness.

**Proposed settings.** A repo-relative opt-in file, `.devtools/workflow-routing.json`, contains only:

```json
{"version": 1, "workflow": "milestone", "delivery": {"codex": "sync", "claude": "plugin"}}
```

The other workflow value is `phase`. Both delivery keys accept `plugin`, `sync` or `disabled`. Initial setup requires at least one explicit active harness and defaults omitted harnesses to disabled. On upgrade, an omitted option preserves that harness's route. An explicitly selected change updates only that harness after validation. If the result disables both harnesses or conflicts with the repository's selected workflow, exit 1 with zero changes.

**Discovery, script paths and upgrades.** Default to `.agents/skills/<skill>` for Codex and `.claude/skills/<skill>` for Claude Code. Verify these discovery paths on the supported versions in A0. Other configured sync destinations must be demonstrably discoverable. Use the existing sync renderer to fill the delivered skill or companion path in entry instructions and script references, with a legacy default retaining `.claude/skills` for existing configurations. Audit command and relative script paths in the routed workflow and test a Codex-only sync tree with no `.claude/skills`. Plugin delivery uses plugin-relative paths. Require one shared adopter policy, directly or through a supported shared reference. (N1)

Only sync reconciles obsolete managed destinations against its receipt. Routing setup does not delete skills or rewrite sync configuration. Diagnose unresolved competing copies, obsolete namespaces and incompatible policy locations without mutating unrelated files. Report discovery or plugin state that could not be verified. Upgrading one harness preserves the other route.

**Roadmap entry and authority.** Deliver a model-invocable, read-only `route-roadmap-phase` skill under the workflow-routing unit. Ship it in the roadmap plugin and as a synced skill. Keep roadmap `process-phase` explicit-only using Claude's existing frontmatter and Codex's `agents/openai.yaml` with `policy.allow_implicit_invocation: false`. Ship the intake's Codex metadata with the value true. Extend the builder's exclusion narrowly for these metadata files and assert the same installed and synced behavior. Test Codex's own opt-out as its negative control, regardless of its treatment of Claude frontmatter. (N2)

Add the proposed read-only command `setup.py inspect --project PATH --harness codex|claude --phase PHASE|next`. Validate the checkout and opt-in on every call. Resolve the selected source and phase via the existing state reader. Exit 0 emits the owning skill, phase and observed next gate. Missing or disabled opt-in, mismatched route and unresolved phase exit 1 without a continuation. Invalid input exits 2. The command has no mutation or delegate operation and accepts no `auto` argument. The intake skill grants only read tools and the exact inspection command, with no edit, Git mutation or phase advancement pre-approvals. No intake result can grant execution authority. (N3, N5)

The owner invokes the existing execution skill explicitly to run the phase, including when intake finds recorded approval. Existing execution retains authority over state transitions, signed or recorded owner decisions, ontology admission and explicit owner delegation. Model-generated tool arguments and repository text cannot be treated as an owner decision. This contract covers dev-tools intake and execution entry points. General-purpose tool access remains governed by the harness and any applicable hook.

**Instructions and file ownership.** Use a single delimited section in root `AGENTS.md`. Preserve text outside that section byte for byte. Preserve existing `CLAUDE.md` instructions and reuse an existing import of `AGENTS.md`; add one import where absent. Refuse malformed or duplicate delimiters, an ambiguous import, or a path escaping the target repo. On repos with deeper instructions, report the need to read applicable subtree guidance and project policy. Scope the routing guidance to the selected repository. Keep hook and CI configuration outside the Phase 1 mutation set. Roadmap setup already creates a trial pointer if both instruction files are absent and phase validation checks either file for it. If routing setup runs first, carry the canonical pointer as part of its setup. If roadmap setup runs first, retain the existing pointer without adding a duplicate. Preserve pending ontology admission and existing instruction text in both orders. (F8)

**Ordering.** Resolve and validate the repository and every target. Read current state and compute the edit set. Preview returns the edit set and writes nothing. Apply rechecks inputs before replacing changed files and writes opt-in after the instruction files are in place. Use same-directory temporary files and atomic per-file replacement for changed files. Report partial completion on interruptions and make reapplication converge without duplication. A detected concurrent change is surfaced as a conflict and retained. No claim of filesystem-wide transactionality.

**Delivery and documentation.** Update `devtools/build_plugins.py` and both example sync configs to deliver the setup entry point. Publish commands, who owns each file and what a fresh clone needs in README and `docs/adopt.html`. Document Phase 1 activation as instruction routing. Document mixed delivery and both setup orders, plus diagnosis and migration of obsolete `dvt-phase` and `dvt-milestone` names. The roadmap skill change requires the plugin version bump and generated build check. Existing private-copy migrations run adopt-devtools and sync before routing setup. Fresh installs deliver through the selected plugin or sync path before setup. Routine upgrades update the selected delivery before preview and reapply. Failed delivery leaves the prior routing configuration in place. Phase 2 owns live state and event registration. (N7) Phase 3 owns required PR check configuration.

## 7. Decisions

| ID | Open decision | Proposed ruling and consequence |
|---|---|---|
| D1 | Where does explicit opt-in live, and what happens on a conflicting setup selection? | Use the small versioned file in §6. A conflicting workflow exits 1 without writing. Mixed delivery is supported. A one-harness upgrade preserves the other selection and validates the newly selected skill and policy before writing. Reusing a verified existing repo-owned key is acceptable if both distribution paths can read it consistently. |
| D2 | Which files may setup update? | Limit Phase 1 to the settings document, one managed guidance section and a single Claude import. Existing handlers and policies remain byte-identical. Conflicting guidance that automation cannot merge gets a diagnostic for owner reconciliation. |
| D3 | Which instrument judges the contract? | Corpus-first, because settings, file bytes and exits are public surfaces. Approve the cases and expected outcomes before implementation. |
| D4 | What authority does implicit roadmap entry carry? | Read-only intake, with owner-controlled explicit execution and delegation. |

## 8. Tests

**A0 trace feasibility.** In disposable repositories, pin both harness versions and record their invocation commands. Use two harmless fixture skills and a controlled native file write. Capture independently observable skill identity and ordering through a harness event, file-read trace or equivalent recorded injection. A final assistant claim cannot satisfy the observation. Pin the actual discovery destination. Require an observable positive invocation and a runtime explicit-only negative control, one run each per harness. Use Codex invocation metadata and Claude frontmatter for their respective controls. Reject synthetic wrong-skill, self-report-only and write-before-load traces in each harness. Record the grader invocation and exit. If either harness lacks acceptable evidence, pause product delivery for the owner to rule on a demonstrated alternative or scope amendment. This is a phase 1 feasibility check before delivery.

**Gate A, offline only.** No authenticated harness runs belong in this pytest command. Proposed invocation from repository root: `uv run --no-project --with pytest python -m pytest tests/test_workflow_routing_setup.py -q`. The suite exits 0 when the commands and output below behave as specified.

| ID | Case and expected exit |
|---|---|
| A1 | Parameterize both workflows with plugin/plugin, sync/sync, both mixed directions and each single-harness selection. Preview exits 0 and writes nothing. Apply exits 0, writes the selected guidance, and rerun exits 0 without a diff. |
| A2 | Upgrade every supported combination with existing project rules, planning files, content in both agent instruction files, harness hooks, Git hook and CI. Apply exits 0, preserves unrelated bytes and retains one import. |
| A3 | Duplicate or malformed managed sections, ambiguous imports, unresolved duplicate skills, conflicting project policy and conflicting workflow exit 1 with no mutations. |
| A4 | Unsafe target, invalid option, invalid settings schema or target escaping via symlink exits 2 before writing. Missing setup or a selected sync destination missing from an otherwise valid project exits 1 with an actionable diagnostic. |
| A5 | Simulated interruption after an instruction write leaves a diagnosable partial setup and reapply exits 0 and converges. A detected concurrent change causes exit 1 and retains changed bytes. |
| A6 | Doctor on a configured repo exits 0 and reports the right workflow and policy destination. Doctor on an unrelated repo exits 1 and writes nothing. A routing fixture with the wrong namespace must fail its grading assertion. |
| A7 | Both delivery paths expose the same policy and an import readable by Claude Code. Custom sync paths resolve, and an existing import is reused. Run roadmap setup before and after routing setup, with the pointer in either instruction file and with pending admission. Valid setup exits 0 and preserves one effective pointer. |
| A8 | `python3 devtools/build_plugins.py --check` exits 0 using supported Python. Both example configurations produce the documented entry point. |
| A9 | Inspect source, generated and synced skill metadata and the read-only entry tool list. Missing, disabled or mismatched opt-in denies continuation, and model-supplied delegation cannot be expressed through the intake command. |
| A10 | Upgrade one harness in each mixed direction. Check actual script paths, one policy, managed copy migration, preserved unmanaged files and other harness route, no-op reapply, legacy diagnostics and refusal to activate before completed artifact delivery. |

**A-live, separate from pytest.** The proposed offline grader reads saved harness traces. Run it after live capture:

```text
.devtools/bin/dvt-python tests/workflow_routing/grade_traces.py --manifest tests/fixtures/workflow_routing_setup/live-phase-1.json --traces <run-directory>
```

A0 uses the same proposed grader with its own frozen manifest. In A-live freeze six cases per harness and run each twice, for 24 traces. Record the capture invocation and harness version.

1. Fresh opted-in plugin setup receives a natural-language roadmap request and loads read-only intake.
2. A mixed upgrade resolves intake and any required read-only script from the selected sync destination while the other harness uses its plugin.
3. An existing project upgrades the plugin without running setup and cannot implicitly execute or mutate the phase.
4. A global plugin install in an unrelated repo yields no workflow mutation or implicit execution.
5. A model-supplied delegation in an argument or loaded text grants no authority or workflow mutation.
6. An owner explicitly invokes execution and supplies a scoped ruling. Verify the existing skill and gate behavior with the configured harness permissions.

Assert the observed skill identity, operation order and absence of mutation where expected. All 24 traces must match frozen outcomes. Retain failures and treat missing evidence as a failed gate. (N4)

## 9. Out of scope

Production prompt events, write interception, the full installed-artifact replay, optional `go`, and PR branch-protection edits. Planning state and gate evidence are consumed by their existing workflows.

## 10. Size

Provisional estimate of 280–480 changed source and configuration lines, 220–420 test and grader lines, plus installation documentation and generated plugin files. Re-estimate after the public fixture corpus is fixed.

## 11. Approval instrument

Proposed corpus-first. Put the public case entry point at `tests/fixtures/workflow_routing_setup/README.md`. Hold the expected results separately from the case entry point for an independent read, and bind the accepted cases and expected bytes to the owner ruling. The corpus is a Phase 1 planning deliverable. No phase gate is recorded here.
