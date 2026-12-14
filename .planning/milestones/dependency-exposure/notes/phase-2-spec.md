# Phase 2 · Preview shared dependencies before a roadmap wave

## 1. Status

Delegated approval under auto=true on 2026-12-13. [Phase ruling](phase-2-ruling.md). Implementation requires measured entry.

## 2. Provenance

Owner request and [anonymous plan](dependency-exposure-plan.md) §§0–10, SHA-256 `c816323acef77976bf0adc5189303a024f1119fb02e6dcf2b6553a78c2cf7773`. Plan gate [001](../001-plan.md) and [plan reviews](../README.md#independent-plan-review). The phase starts from `4fd34f6df0a09e9e152bbf049ab2b550dead7cc2`. No separate external spec review. Append reproduced findings with their source.

## 3. Obligations

[Plan](dependency-exposure-plan.md) §4 assigns these criteria.

- **E2a** Ship the preview and explicit skill from §2. A user can run it against the example from a disposable checkout. Compare each signal, union, direction, line and control against the independent key. Extend the corpus at the phase 2 spec gate with a separately approved key. Include a declared symbol named in another plan with no read or import evidence, a similar but distinct identifier, renamed modules and alternate paths.
- **E2b** Prove read-only operation and stable evidence for the same commit with a dirty checkout. Test invalid roots, scope ambiguity, missing inputs, syntax failures, unsupported imports and a solo wave. No implicit gating, suppression or configuration migration.
- **E2c** Integrate the skill and optional roadmap prompt, document the unchanged milestone workflow and verify §5 distribution and Pages gates.

Plan §9 verification and impact

| Phase | Required proof | Consumers |
|---|---|---|
| 2 | T plus P and focused plan-order and admission cases in test_tools.py. Compare independent rows and hashes, refuse unsafe paths and show unchanged refs, plans and receipts. | Supervisors, sync and both clients |

[Phase 1](../002-phase-1.md) leaves the preview here. Use its original manifest and [new cases](../../../../tests/fixtures/dependency-exposure-phase-2/README.md). Preserve its accessible explanations, correct links, refusal semantics and control mutations. Harvest of the wave layout shows writes and a requirement for prior approvals. A draft preview must avoid both. Plan D3 asks how to present broad imports. Routing in milestone_state.route checks the provider before any workflow action. Use equivalent checks for the saved roadmap route without requiring a fabricated milestone.

Plan §§0–3 and 5–10 bind the remaining decisions, opt-in boundary, risks R1–R6, gates and exclusions below. Earlier routing and context close decisions still apply. No retired pilot is reopened.

## 4. Standing rules

| Rule | Binding |
|---|---|
| Advice only | No admission, edit, scheduling, consent or spend follows from the report. Verify opt-out and refusals. |
| Freeze before observation | Independent answers and snapshot boundaries under tests/fixtures/dependency-exposure-phase-2. Bind each revision. Preserve earlier fixtures. |
| Show the witness | Separate directions, evidence and limitations. A pair does not prove a reader failure. |
| One contract across clients | One implementation and one optional skill. Compare installations and relocated sync. |
| A script change comes with a test | §6 surfaces have §8 behavioral controls in test_dependency_exposure.py and test_plugin_parity.py.  |
| The plugins are rebuilt, and released under a new version | Run release_plugins.py bump for the changed skill, then G3 and G5. No tag. |
| A wording change says what prompted it | [Replay](replay.md) documents the missed directory and the consumer absent at the first attempt. Explain when the current evidence can mislead. |
| Shared skills stay general | Ownership, revision and observation rules apply to any roadmap project. Keep story data outside delivered skills. |
| Both agents read the same file | Verify dependency-exposure and process-roadmap-phase links and invocation controls in Claude Code and Codex, under both namespaces and sync. |
| Captures on the site are real output | Reproduce displayed examples in tests with the documented commands. Mark any projections. |
| The page that describes it is updated too | Update docs/dependency-exposure.html and the example README. Check phase.html and milestone.html for accurate workflow and limits. |
| Every feature ships in both plugins | Check the inventory, required cases, invocation, sync, pins and guarded baseline. Keep both transitional maps empty. |

## 5. Goal

A supervisor can point at a committed plan set, see which two plans should discuss a specific interface and leave the scheduling decision unchanged. A solo wave remains valid.

## 6. Design

| Capability | Searches, receipts and use |
|---|---|
| Frozen plan inventory | wave_layout 16b6416b855e4fdab893a3a6fcb68e4b, parse_plan 4477cd8452664d7897efe93d398c3aac. Adapt phase.state, decision bd396a1cb5b24530baca2fe489d67c1e. Reuse parse_plan, dedup_declarations and overlap. Never run wave_layout on the checkout. |
| Python sites | import_nodes 1b3a394915984475a754405ae08afe1b, resolve_imports 9c7256f888a64ffe9a995f5f195b22e1. Adapt the components.index AST approach. Its live module catalog lacks frozen source and exact line witnesses. |
| Route | resolve_workflow b5d98eff27f44152ae46928bc2a4c10c, workflow routing 69f21ba684464379a72255f9a5bd16c1. Reuse workflow-routing resolution and provider refusal, include renamed sync destinations. |
| Installed consumers | plugin_parity a4e101d378784170be79a2fbfa09e1a2, build_plugin b9c3d027a68d4e9c817017f098d9f03f. Adapt plugins.build and plugins.parity. Use existing probe families and pins. |

### Preview contract

In skills/phase/process-phase/scripts/phase_tool.py expose `cmd_wave_exposure(pl, args)` in the normal command table with `--format json wave-exposure NN W --base FULL_SHA [--source-root src] [--harness codex|claude]`. Keep the feature inside this command family. No new dependency. Use the existing envelope. Required fields under data have this shape, with placeholders for bound values and the smallest empty wave.

```json
{"base":"FULL_SHA","phase":"01","wave":2,"source_root":"src","plans":[{"id":"01-04","path":"PATH","sha256":"HEX"}],"coverage":"complete","pairs":[],"overlap":[],"prerequisites":[],"unowned":[],"limitations":[]}
```

Add a stable repository identifier without raw paths, an attempt or input identity bound to repo, base, phase, wave, source root and ordered plan digests. Record a fresh admission identity for each attempt separately. A pair has producer, consumer and witnesses. Each witness has kind `read`, `symbol` or `import` and the location or declaration, including original symbol, module, file and line for imports. A row may carry all three kinds. Filtering by kind must recover each reason independently. Include the matched owner scope and shared ownership qualification. Capture explicit prerequisites and overlapping writes separately from the directed union. No credit for a self-pair.

1. Check the invocation, provider and planning root. Resolve only roadmap plans. Existing trusted routing and settings are live. A saved milestone or contradictory binding refuses this request with guidance and no writes.
2. Require a full commit ID. Read the selected phase plans and Python sources from Git blobs, independent of checkout changes, without checkout, filters or replacements. Reject absolute paths, path traversal, ambiguous plan identities, links on required paths, missing wave and invalid root. Avoid config or source disclosure in errors. Never run verification, imports, project code or hooks. Safe refusal exits nonzero with ok false.
3. Parse all numbered plans in the phase and bind the selected roster. Match reads against declared file, test, directory and pattern scopes. Check exact identifiers in a distinct plan against declared additions. Resolve absolute Python from imports under the selected root. Keep broad witnesses including common modules. Report syntax, unsupported forms or incomplete attribution explicitly as partial where a report is still useful. Never convert missing inputs to a clean result. Stable sort, one directional row per pair.
4. Return exit 0 for a report with coverage `complete` or `partial`. Display limitations even for complete coverage of this narrow rule. No transition, state mutation, or inferred independence. The optional dependency-exposure skill owns the operator protocol. Explain the decision and compare a preview with actual admission before using it. Keep the roadmap implementation reference before wave-start as an optional cross-link. Retain the manual path and mention the milestone limitation.

### Human entry points

Add skills/dependency-exposure/SKILL.md and explicit-only controls. Link the canonical roadmap skill and references/implement.md to it. Include an isolated recipe creating a temporary Git project from before/, with a saved roadmap workflow, on the example page or README and link the walkthrough to it. Show real projected results and how the operator asks the two plans about the limit while leaving the third alone. Update both workflow pages and sync usage. No implicit scanning.

### Distribution boundary

The starting inventory has 175 shared paths and 7 executable entries. Independent case groups contain 8 solo, 12 dual, 18 features, 133 documents, 33 observations. Review each changed path and digest against source. Exercise both installations, saved workflows, mixed histories and conflict refusals. Update build_plugins.py, plugin_inventory.json, plugin_parity.py, required cells, both independent pin callers ci_local.sh and release_plugins.py, tests and sync examples where affected. Preserve paired protocol aliases, guarded history and intentional invocation limits. Regenerate packages and refresh the component index. Check existing callers after line moves.

## 7. Decisions

| ID | Alternatives and cost | Delegated ruling, 2026-12-13 |
|---|---|---|
| D1 (plan D3) | Filtering common imports hides real dependencies, keeping them adds noise. | Keep witnesses visible and aggregate by pair. |
| D2 | Refusing all partial inputs loses usable context, silently returning empty misleads. | Distinguish explicit partial reports from nonzero refusal of unsafe or unbound inputs. |
| D3 | A draft preview avoids setup but cannot authorize a launch. | Use committed drafts with binding checks. Leave admission and opt-out unchanged. |

## 8. Tests

A. In tests/test_dependency_exposure.py assert exact ordering, distinct pairs, signals and locations for both approved keys. The covers plan stays separate. The solo writer yields no pairs. Multiple owners, globs, unit tests, near matches, unowned reads, declarations, prerequisites and overlaps have independent controls.

B. Alter working files and verify stable results, plan hashes and unchanged refs, plans, receipts and status. Attack invalid paths, symlinks, missing inputs and malformed revisions. Include syntax, unsupported imports, sources and verify commands with inert tripwires. Test dirty and committed differences. No secrets or local paths in the result.

C. Add an independent mutation in tests/test_plugin_parity.py and run it red before implementation. Prove the preview in both isolated plugins on both clients with roadmap success, saved milestone refusal, conflict, unchanged opt-out and relocated sync. Preserve earlier page checks and demonstrate documented output. Assert inventory, counts and pins through G3 and G5–G7.

### Verification selection ledger (r1)

| Obligation | Disposition | Command or evidence | Input boundary | Justification | Invalidation |
|---|---|---|---|---|---|
| E2 and earlier behavior | run | G1 | Frozen cases, plans, CLI, example and Python 3.11 | Exercise controls and real failures | Any changed input, parser or analyzed surface |
| Site | run | G2 and M1 | All pages, navigation, layout, text | Test links and controls | Page or style change |
| Distribution | run | G3, G5, G6, G7 | Sources, both installations, sync, guarded history, inventory, pins and Git | Catch coordinated loss and mismatched answers | Renderer, probes, callers or payload change |
| Components | run | G4 and strict changed against phase base | Source, component metadata, search receipts and locations | Reuse, drift and reach | Module, metadata or index change |
| Existing wave operations | run | G8 | phase_tool.py, CLI parsing and roadmap checks | Detect changed admission behavior | Any routing, parsing or wave change |
| Full regression | cadence | Close CI on main | Merged source, pinned GND, Linux and macOS matrix | Project CI policy | Expand focused tests on broader changes |

Each selected command must exit 0. Assert inner failures. Run focused controls before implementation to show the gaps.

G1 · example

```sh
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_dependency_exposure.py -q
```

G2 · navigation

```sh
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_disk_cleanup.py::test_t83_every_page_has_the_same_navigation -q
```

G3 · build

```sh
uv run --no-project --python 3.11 python devtools/build_plugins.py --check
```

G4 · index

```sh
uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict
```

G5 · exports

```sh
uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base "$(git merge-base origin/main HEAD)"
```

G6 · parity

```sh
bash devtools/ci_local.sh parity
```

G7 · packaging

```sh
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py tests/test_plugins.py tests/test_release_plugins.py tests/test_sync.py -q
```

G8 · wave

```sh
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_tools.py -k 'wave or plan_order or same_file' -q
```

dvt-verification {"driver":"codex","slow":{"command":"uv run --no-project --python 3.11 --with pytest python -m pytest tests -q","trigger":"numbered close merged into main","reason":"project close CI matrix"}}

M1 uses local Chrome with remote resources blocked. Check the answers with Enter and Space at 375 and 1280 px and retain screenshots and overflow measurements. Recheck after page changes. Check hook readiness, admission, capture at entry and completion and the commit range separately.

## 9. Out of scope

No comparison with future commits, private packet, native milestone analysis, implicit preview or dispatch change. Phases 3 and 4 own comparison and experimentation. No publication, release tag, broad automation, live trial or revision of other milestones.

## 10. Size

Estimate 250–480 lines in the command family, 50–130 skill and site lines, 220–450 test and probe lines plus catalog and pin adjustments. Exclude generated copies. Measure the result in the record.

## 11. Approval instrument

Corpus first. Bind all inputs under `tests/fixtures/dependency-exposure-phase-2` by SHA-256 before implementation. Keep the expected answers separate from product logic. The coordinator checks scope and approvals before committing the failing tests. Retain any corrections as dated additions.

## Implementation findings · 2026-12-13

The original command was absent and the old installed probe accepted a mutation dropping all preview pairs. The new baseline produced 30 failing preview cases. Initial controls also exposed a repeated plan field that could mask a path, a redirected settings file, two declarations of one symbol and an unsupported encoding. The preview validates fields separately and uses partial coverage for unresolved sites. The implementation reuses milestone_state.route for the selected delivery. The read-only exception there is scoped to this roadmap preview, including verified synced routing files.

The documented command produced one pair with import and read witnesses. A second, solo wave produced none. This does not settle the missing reader. The independently authorized inputs remain unchanged.

The [diff review](reviews/phase-2-r1/review.md) refuted the assumption that an exact identifier could safely match all text. At 5bb5a4e9, title created an extra pair with Covers from a field label. A read of a committed directory without the trailing slash also disappeared. The corrected command in bac0f40c matches meaningful task fields and preserves a directory read with either spelling. See [all seven dispositions](reviews/phase-2-r1/FINDINGS.md). Aliased imports and unresolved package re-exports remain qualified as described in the skill.
