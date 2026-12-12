# Phase 1 — Repository setup and instruction routing

**Status:** Awaiting owner review after the milestone plan gate.

## 2. Provenance

Drafted 2026-12-10 from [the milestone plan](automatic-workflow-routing-plan.md) §§1–5 and Gate A, [#117](https://github.com/vasiloglou/dev-tools/issues/117), and the fetched main at `476b7f007a13edaf61479b5036e59e8fa1189bc8`. [Claude Code round 1](reviews/plan-r1-authenticated/review.md) reviewed the previous plan. This draft incorporates the findings and accompanies the revised plan as context for round 2. All surfaces and fixture names below are proposed.

## 3. Obligations

| Source | Obligation | Discharge |
|---|---|---|
| Plan R1, §2 | Install routing guidance and enable explicit natural-language phase intent for the selected roadmap skill. | §6, tests A1, A6 and A9 |
| Plan R2 and #117 installation | Fresh and upgrade paths for independent per-harness delivery, safe preview and repeat application, preserve existing configuration. | §6 setup and file ownership, A1–A7 |
| Plan R7, §§4–5 | Initial delivery, installation docs and generation. | §4 and §6, A7 and A8 |
| Plan §6 | Refuse conflicts and protect adopter-owned content. | §6 input validation and recovery, A2–A5 |
| Plan Gate A0 and F3 | Establish skill-load and ordered-write evidence in both harnesses before delivery. | §8 feasibility check |
| Plan Gate A | Verify fresh, upgraded, mixed and single-harness cases, legacy diagnostics and both setup orders. | §8 acceptance matrix |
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
| Ship the same setup contract through both plugins | `select skill plugin build release`, `sync adopt deliver project files upgrade`. Inspected `plugins.build`, `plugins.release` and the examples. | Reuse generation and sync examples. A repo-specific setup command is new. |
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

Resolve the skill for each active harness using its selected namespace or synced destination. Mixed delivery must resolve to the same adopter policy. If both policy locations are used, require a supported shared reference to the same policy. Report conflicting policies, obsolete namespaces or duplicate discoverable copies that cannot be resolved. Preserve adopter configuration on conflict. Doctor distinguishes observed wiring from an installed or enabled state it cannot verify.

**Roadmap skill entry.** Phase 1 owns changing the manual-only frontmatter, description and invocation wording in `skills/phase/process-phase/SKILL.md` and delivering it through the generated plugin and sync. The model may enter on an explicit phase request in a repository that opted in and selected that skill for the current harness. Preserve slash invocation, ad-hoc fixes, read-only questions, ontology admission and owner gates. Test a wrong or absent opt-in, unrelated repo, both installed workflow namespaces, and the existing manual-only skill as a negative control. An unrelated repository must not start or advance a phase through implicit entry. (F1)

**Instructions and file ownership.** Use a single delimited section in root `AGENTS.md`. Preserve text outside that section byte for byte. Preserve existing `CLAUDE.md` instructions and reuse an existing import of `AGENTS.md`; add one import where absent. Refuse malformed or duplicate delimiters, an ambiguous import, or a path escaping the target repo. On repos with deeper instructions, report the need to read applicable subtree guidance and project policy. Scope the routing guidance to the selected repository. Keep hook and CI configuration outside the Phase 1 mutation set. Roadmap setup already creates a trial pointer if both instruction files are absent and phase validation checks either file for it. If routing setup runs first, carry the canonical pointer as part of its setup. If roadmap setup runs first, retain the existing pointer without adding a duplicate. Preserve pending ontology admission and existing instruction text in both orders. (F8)

**Ordering.** Resolve and validate the repository and every target. Read current state and compute the edit set. Preview returns the edit set and writes nothing. Apply rechecks inputs before replacing changed files and writes opt-in after the instruction files are in place. Use same-directory temporary files and atomic per-file replacement for changed files. Report partial completion on interruptions and make reapplication converge without duplication. A detected concurrent change is surfaced as a conflict and retained. No claim of filesystem-wide transactionality.

**Delivery and documentation.** Update `devtools/build_plugins.py` and both example sync configs to deliver the setup entry point. Publish commands, who owns each file and what a fresh clone needs in README and `docs/adopt.html`. Document Phase 1 activation as instruction routing. Document mixed delivery and both setup orders, plus diagnosis and migration of obsolete `dvt-phase` and `dvt-milestone` names. The roadmap skill change requires the plugin version bump and generated build check. Phase 2 owns live state and event registration. Phase 3 owns required PR check configuration.

## 7. Decisions

| ID | Open decision | Proposed ruling and consequence |
|---|---|---|
| D1 | Where does explicit opt-in live, and what happens on a conflicting setup selection? | Use the small versioned file in §6. A conflicting workflow exits 1 without writing. Mixed delivery is supported. A one-harness upgrade preserves the other selection and validates the newly selected skill and policy before writing. Reusing a verified existing repo-owned key is acceptable if both distribution paths can read it consistently. |
| D2 | Which files may setup update? | Limit Phase 1 to the settings document, one managed guidance section and a single Claude import. Existing handlers and policies remain byte-identical. Conflicting guidance that automation cannot merge gets a diagnostic for owner reconciliation. |
| D3 | Which instrument judges the contract? | Corpus-first, because settings, file bytes and exits are public surfaces. Approve the cases and expected outcomes before implementation. |

## 8. Tests

**A0 trace feasibility.** In disposable repositories, pin both harness versions and record their invocation commands. Use two harmless fixture skills and a controlled native file write. Capture independently observable skill identity and ordering through a harness event, file-read trace or equivalent recorded injection. A final assistant claim cannot satisfy the observation. Require a positive result and reject wrong-skill, self-report-only and write-before-load traces in each harness. Record the grader invocation and exit. If either harness lacks acceptable evidence, pause product delivery for the owner to rule on a demonstrated alternative or scope amendment. This is a phase 1 feasibility check before delivery.

**Gate A.** Proposed command from repository root: `uv run --no-project --with pytest python -m pytest tests/test_workflow_routing_setup.py -q`. The suite exits 0 when the commands and output below behave as specified.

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
| A9 | The amended roadmap skill loads for natural-language phase intent in both harnesses through the configured plugin or synced path and respects the pending gate. An unrelated repo and routine fix do not start a phase. The baseline manual-only skill and the wrong skill fail the implicit-route assertion. Slash invocation still works. |
| A10 | A one-harness mixed-delivery upgrade exits 0 and preserves the other route. Reapply is empty. Both paths resolve to the same adopter policy. An obsolete namespace receives an actionable diagnostic and unresolved conflicting routes fail without mutation. |

## 9. Out of scope

Production prompt events, write interception, the full installed-artifact replay, optional `go`, and PR branch-protection edits. Planning state and gate evidence are consumed by their existing workflows.

## 10. Size

Provisional estimate of 180–300 changed source and configuration lines, 180–280 test lines, plus installation documentation and generated plugin files. Re-estimate after the public fixture corpus is fixed.

## 11. Approval instrument

Proposed corpus-first. Put the public case entry point at `tests/fixtures/workflow_routing_setup/README.md`. Hold the expected results separately from the case entry point for an independent read, and bind the accepted cases and expected bytes to the owner ruling. The corpus is a Phase 1 planning deliverable. No phase gate is recorded here.
