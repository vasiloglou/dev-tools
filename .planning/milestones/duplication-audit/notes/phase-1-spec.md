# Phase 1 — Function-level reuse evidence at Plan

Awaiting owner review. The owner approved the milestone plan and amendment on 2026-12-03. This revision is submitted at the phase 1 owner gate.

## Provenance

The binding sources are ../001-plan.md, the approved duplication-audit plan §§0–10, its plan-gate amendment, and issue 74 proposal 1. Product baseline 1e6c39f. Round 3 read draft 58858f3a8838017311121915ac5940b59adfd34857a953775368f813e6a1f15c, retained in reviews/plan-r3/phase-1-spec-reviewed.md. This revised spec incorporates F2, F4 and F5. The owner is reviewing its concrete contract for the first time.

## Obligations

| Source | Required outcome | Discharge |
|---|---|---|
| Plan P1.1 and issue proposal 1 | Map each planned new module and non-trivial new function to its task | Design steps 1–2 and tests A–B |
| Plan P1.2 | Inspect actual candidate definitions or document the negative search | Design steps 3–4 and tests C–E |
| Plan P1.3 and held-by-checks close | Preserve existing search receipt validation and historical behavior | Design step 5 and tests F–G |
| Amendment, plan-r3/F2 and F5 | Frozen original base, plan-scoped gap baseline, reproducible upgrade and conflicting retry | D6 and cases I–M |
| Amendment, plan-r3/F4 | Empty inventory and DEC behavior in both modes | D7 and case N |
| Plan §§5, 9 | Exercise the public check and shipped files in both delivery modes | Test H and release gates |

## Standing rules

- **A script change comes with a test.** Exercise check_plan_reuse through check --plan, including a formerly accepted uncovered addition.
- **The plugins are rebuilt, and released under a new version.** Use the existing release bump and generated-file check when shipping changed skills.
- **A wording change says what prompted it.** Issue 74 describes a parallel submit loop passing the existing component-level check.
- **Shared skills stay general.** Model tasks, definitions, references and reuse decisions without embedding the reporter's project vocabulary.
- **Both agents read the same file.** Check source, generated phase plugin and synced templates with Claude Code and Codex paths.
- **Captures on the site are real output.** Any changed terminal capture must come from the downstream fixture.
- **The page that describes it is updated too.** Update docs/phase.html and the plan reference with the format and failure remedy.

## Goal

For a newly planned module, check --plan exits 1 when its task supplies only a component ID. It exits 0 when the capability names a verified candidate and a permitted disposition, or explains its absence with an identifiable search. Keep unrelated acceptance checks active.

## Design

| Capability | Searches and receipts | Decision |
|---|---|---|
| Parse and judge the plan | reuse ac70916ca78c4917bedcc9f23a85c073, plan 4184fe86fe284b55ae363c7cb0363403 | Adapt phase.state, including check_doc_file, check_plan_reuse and existing task/frontmatter parsing |
| Locate candidate definitions | Same two receipts; components.index module pages and components_index.py review | Reuse index paths and definition locations; read the cited source directly when checking a candidate |
| Later compare declared units with wave inventory | wave 736470b866774b3084b5431078fedc42, independent review d914587edc694d168ea8a4f0e2e84ea4 | Preserve task IDs for phases 2–3; review.rounds belongs to phase 2 |

1. The canonical syntax lives in the phase plan reference. Under each task, declare additions as one item per module or substantive function. Example task declaration: `- **adds:** [{"target":"src/jobs/submit.py","symbol":"submit_job"}]`. A module-only declaration omits symbol. Substantive means a distinct capability with its own decision, transformation, query or observable side effect. Pure wiring can be identified as such during actual diff review. Preserve the existing task files list. For supported source modules in the task's files list that are absent at the phase base, require module coverage even if the author omitted adds. Use configured source roots and the existing Python AST inventory. Other product languages require explicit task declarations and reviewer coverage for each changed file. A function in an existing file must be declared by the writer; phase 2 detects omissions from the real change.
2. In ## Reuse add repeatable capability rows, separate from the existing component decision. The literal prefix `capability:` takes a JSON object on one line. Example: `capability: {"task":"01-01-T1","target":"src/jobs/submit.py","symbol":"submit_job","candidate":"src/core/jobs.py","line":42,"verdict":"reuses"}`. Target and candidate are repository-relative paths; omit symbol for a module. A candidate path in the base tree requires a positive integer line. For a deferred reference use the distinct form in D5. Repeat rows for multiple candidates. For a negative search use JSON null for candidate, omit line and require a nonempty search field and a verdict of the form `new because <reason>`. Use exactly `reuses`, `moves` or `new because <reason>`. Reject inconsistent combinations. Task declarations use JSON objects with the same target and optional symbol in an adds array, so punctuation in paths is unambiguous.
3. Resolve candidate paths within the project's planning-base tree; lines are one-based. The row must identify the candidate definition rather than an arbitrary line. For Python check the AST definition span in the pinned source. For non-Python accept a readable location with reviewer-checked identity and exercise this fallback in Phase 2. External dependency checks remain in external:. Candidate paths in capability rows are local; explain external reuse in the existing dependency field and record the local negative search when no local equivalent exists. Do not execute project code. An unavailable base or unreadable required source is a diagnostic naming the missing input. Record the base commit as the then-current HEAD when the ordinary transition to tests_approved succeeds. This transition precedes planning and also runs for an out-of-order phase. Refuse an unborn HEAD with an actionable diagnostic to make the initial commit before planning. Read candidate lines and determine absent modules in the recorded tree.
4. For a genuine negative search, use JSON null, give the substantive query or receipt and use `new because <reason>`. A candidate that was checked and rejected keeps its path and reason. Check the structural evidence mechanically; semantic adequacy goes to the reviewer. A missing base-tree candidate with reuses or moves fails unless a valid D5 producer reference is supplied.
5. Retain the public signatures of check_doc_file(root, path, rule, needs_tests) and check_plan_reuse(root, text, filename). Extend the latter or pass base context through its caller with a backward-compatible optional argument if needed. Proposed public check routing: call the same validator from cmd_check for an explicit plan and from gate_problems(pl, nn, "plan_approved") for every plan file in the phase. Use the existing phase_plans inventory. Apply D7 separately for adopted and legacy phases. Test the transition directly without a preceding check. Advance and check may use the same issue messages but preserve their existing error envelopes. Continue to validate existing searched/external/reuse/new_component entries as today. Historical check --all must never rewrite old plans. Install the adoption contract in the phase folder as NN-DEDUP-CONTRACT.json with version 1 and base_commit. Create it idempotently on tests_approved with the phase transition; on retry reuse the saved base. Resolve mode and revision using D4 and D6 below. Persist data before advancing STATE. The wave-start commitment check belongs to phase 3; phase 1 validates its own adoption and plan approval without that command.

**Delivery surfaces.** Adapt parse_plan to expose task additions, cmd_check and gate_problems to call the same plan validator, and cmd_advance to publish adoption or accepted provenance before changing phase status. Add dedup-init to the existing phase_tool CLI. Preserve existing positional callers of check_plan_reuse. Extend the shipped PLAN template, references/plan.md, the phase skill, phase site page and component descriptions. Run focused tests on both the generated plugin and a scratch sync; generate both plugin trees through release tooling. Test exit 1 through the existing CHECK_FAILED or GATE_BLOCKED envelope and preserve failed transitions' prior status.


## Phase contract for the spec gate

| ID | Proposed ruling | Consequence |
|---|---|---|
| D1 | Require automatic coverage for absent in-scope Python modules; use declarations for new functions until the actual diff exists | An omitted in-scope Python module exits 1 at Plan; an undeclared function can first be caught at implementation audit |
| D2 | Permit JSON null plus search evidence and a reason for a new capability | A legitimate first implementation can exit 0 |
| D3 | Pin plan evidence to the phase base; resolve references and identify new work there | Stable judgments after edits; an unborn repository needs an initial commit |
| D4 | Grandfather only previously approved plan bytes at upgrade; adopt new gap work under D6. Adopt at tests_approved in the normal flow | Completed plans remain readable; removing the marker from a newly generated plan must not bypass the gate. Record adoption outside editable plan prose |

### D5. Deferred producers

For a future definition, encode candidate as an object such as `{"plan":"01-01","task":"01-01-T1","target":"src/core/jobs.py","symbol":"submit_job"}`. Omit line and use reuses or moves. Match its plan, task, output path and symbol to a declared addition in a transitive prerequisite in a strictly earlier wave. Refuse missing declarations, same/later waves and cycles. Phase 1 validates the declaration before plan approval. Phase 3 resolves the definition and line in the accepted producer tree before admitting the consumer.

### D6. Adoption, upgrades and gap baselines (plan-r3/F2 and F5)

- **Normal entry.** After all tests_approved prerequisites succeed, atomically create NN-DEDUP-CONTRACT.json with version 1 and base_commit equal to committed HEAD. Reuse an identical file after interruption. On conflicting bytes refuse and preserve STATE. An upgrading phase already at tests_approved uses `dedup-init NN`. Refuse an unborn repository or unresolved revision.
- **Prior approval.** For legacy plans at gaps_found, run `dedup-init NN --approved-rev SHA` using the owner-identified commit containing the previously approved plan set. Require a resolvable full commit reachable from current HEAD, a matching phase directory and plan set at that revision. Freeze its relative paths and blob IDs. A path and identical bytes retain the old validation outcome. New paths, renames and changed bytes enter the new check. Do not infer historical approval from the current working tree. For an adopted phase, use the accepted plan receipts from its last plan gate to identify changes.
- **Supplement.** For either kind of gap phase, run `dedup-init NN --gap-plan NN-MM --base REV` per new or edited plan. REV is a full reachable commit containing the integrated work the gap plan can reuse. The original contract stays immutable. Store a separate immutable record at `NN-EVIDENCE/dedup/bases/NN-MM/<plan-sha256>.json` with version 1, phase, plan ID, SHA-256 of the current plan file, and resolved base_commit. An identical retry exits 0. A second base for the same plan bytes exits 1 and preserves the first record. Editing the plan creates a different key and requires a new explicit registration. Reject a mismatched phase/ID or missing plan. At reapproval select the matching supplement for that plan only. A changed gap plan missing its supplement exits 1. Check candidate paths and absent modules in the selected base.
- **Acceptance evidence.** At successful plan approval persist a receipt keyed by plan ID and plan SHA-256 with its base, the checked rows, candidate blob IDs, line locations, excerpt digests and the inspected excerpts. Bind the validated search receipt bytes and decision result as well. Persist all necessary receipts before advancing STATE. Publish complete immutable files atomically without replacement, reuse identical contents on retry, and refuse conflicts. A partial retry may fill missing entries. Concurrency with different input must leave the losing transition refused; recheck state and input identities under the same transition lock before publication. Keep receipts and the adopted contract with the phase. On a completed phase with unavailable base objects, validate unchanged plans against retained accepted bytes; missing, mismatched or damaged evidence exits 1. During active planning an unavailable base is an error, even if there is old acceptance evidence.
- **Scope at upgrade.** Previously approved unmodified work remains eligible for the legacy route. A missing tracked contract or receipt in an adopted phase is an error. Carry the mid-implementation dispatch and final transition rehearsal to phase 3 per the approved amendment.

### D7. Missing plans and DEC overrides (plan-r3/F4)

For adopted work a missing contract, empty plan set, or missing/invalid coverage produces a hard issue prefixed `dedup:` before gate_problems returns. Passing a valid DEC still yields exit 1 and leaves STATE unchanged. For an eligible legacy phase use the existing missing-artifact gate, including its existing configured threshold and DEC behavior. Legacy status and previously approved identities must be established independently of the missing plan. A missing plan on its own never proves exemption.

## Tests and expected exits

Use the existing downstream CLI fixture in tests/test_tools.py and receipt cases in tests/test_search_requirement.py. Each row exercises a distinct branch.

| Case | Public behavior |
|---|---|
| A | New module listed only under files, with otherwise valid old reuse evidence, exits 1 |
| B | Declared function in existing module without a matching task row exits 1; a row for another task still exits 1 |
| C | reuses and moves with valid local definitions each exit 0; missing file, out-of-range line, path escape and non-definition line in Python each exit 1 |
| D | new because with checked candidate exits 0; empty reason exits 1 |
| E | JSON null with reason and negative search exits 0; JSON null with moves or missing search exits 1 |
| F | A missing required search receipt still exits 1 even with a valid new capability row |
| G | Explicit check --plan of an already approved, pre-adoption phase retains the legacy check result for both valid and invalid old plans. On new work run advance --to plan_approved directly with missing rows or a missing contract; both refuse. Removing a committed contract remains an error. Check initialization and interrupted retry for mid-upgrade phases |
| H | Repeat the canonical refusal and success through a fresh synced project and the generated phase plugin; confirm the documented remedy works |
| I | Ordinary tests_approved pins HEAD once. Interrupted same-input retry exits 0; conflicting contents exit 1. Out-of-order phases use the same transition. |
| J | Legacy gap initialization with the approved revision exits 0 and captures plan identities. Missing, unrelated or insufficient revision exits 1. Changed legacy bytes receive the new check. |
| K | In an adopted phase a gap plan cites retry() introduced after the original base. Without the supplement the gate exits 1; after registration against the repair tree it exits 0. The original base and other plan receipts retain their digests. |
| L | Identical supplement retry exits 0. Same plan bytes and a different base exit 1. Edited plan bytes require a new registration. Partial and concurrent retries preserve evidence and STATE. |
| M | A future producer in an earlier transitive dependency exits 0; missing, same-wave, later-wave or cyclic references exit 1. A completed unchanged plan with verified retained evidence exits 0 after the base becomes unavailable; changed bytes or corrupted evidence exit 1. |
| N | In an otherwise eligible legacy fixture with a missing plan, the existing valid DEC override succeeds. An adopted empty inventory with the same override exits 1. Under both modes unrelated hard failures retain their existing behavior. |

The phase 3 owner retains solo integration, early-dispatch refusal and dispatch on mid-upgrade phases. Phase 1 establishes the evidence that those gates will consume.

### Verification selection

| Selection | Gate and evidence |
|---|---|
| Plan §9 | Run A and C through check --plan and G through advance --to plan_approved. Capture the failing and corrected JSON responses and check STATE on refusal. |
| Direct | Run the new A–N cases in tests/test_tools.py and tests/test_search_requirement.py, including receipts on and off. |
| Impact | Run affected transition tests in tests/test_phase_branches.py, nested phase IDs, sync fixtures and tests/test_plugins.py. Exercise the normal and gap routes in a fresh checkout. Check for a false refusal on a phase with no new definitions. |
| Generated files and site | Run the release bump, build_plugins.py --check, regenerate the project's component index, run its strict check and verify the site command against the downstream fixture. |
| Broader suites | Per .devtools/project.md, the full cross-platform suite belongs to milestone close. No live reviewer call is needed for the phase 1 structural gate. |

## Out of scope

Wave audit artifacts, reviewer invocation and SUMMARY dispositions belong to phases 2–3.

## Size

Pre-implementation estimate: 250–450 source lines, 300–500 test lines including lifecycle and migration cases, plus references and generated output. Measure separately at phase close.

## Approval instrument

The owner gates on this spec and the concrete accept/refuse table. See phase-1-fixtures.md for the exercised Git/JSON inputs and baseline CLI result. Cases A–N specify the required implementation gates. Approving this spec authorizes phase 1 implementation against them. The milestone plan approval alone does not start implementation.

### Input identity (round 1 repair)

1e6c39f is the product baseline. The planning notes and receipts are new working-tree inputs. The review brief pins both notes independently; the following SHA-256 values bind their receipt inputs.

- ac70916ca78c4917bedcc9f23a85c073 — 4740ffc08ce66b1eba0ce11eacd9bf0c9f68045fee17a23b3c26fc5bf51ea7f1
- 4184fe86fe284b55ae363c7cb0363403 — c8c44b13d58e584526a3788cf93c2aa6c1c5e16ccb6edc613cbf7a78d57e5d09
- 736470b866774b3084b5431078fedc42 — 8f050f4733276b7f69916a07046d0cbdcb25162a6a0dcbdd52df97cfde476203
- d914587edc694d168ea8a4f0e2e84ea4 — b0e5f1e90e4eedcbd7ce83f04094ec477e58e772e4ac48945f5007ed8cc0866e
