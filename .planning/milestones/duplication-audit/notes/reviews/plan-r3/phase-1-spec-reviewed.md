# Phase 1 — Function-level reuse evidence at Plan

Awaiting owner review. Implementation depends on the plan gate and a separate phase owner gate.

## Provenance

Amended after plan-r2; the owner approved the four design rulings in plan §10 for follow-up review on 2026-12-03. Drafted 2026-12-03 against main 1e6c39f, issue 74 proposal 1, and the adjacent duplication-audit plan, §§2–5 and 9. No phase spec ruling has been issued.

## Obligations

| Source | Required outcome | Discharge |
|---|---|---|
| Plan P1.1 and issue proposal 1 | Map each planned new module and non-trivial new function to its task | Design steps 1–2 and tests A–B |
| Plan P1.2 | Inspect actual candidate definitions or document the negative search | Design steps 3–4 and tests C–E |
| Plan P1.3 and held-by-checks close | Preserve existing search receipt validation and historical behavior | Design step 5 and tests F–G |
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
5. Retain the public signatures of check_doc_file(root, path, rule, needs_tests) and check_plan_reuse(root, text, filename). Extend the latter or pass base context through its caller with a backward-compatible optional argument if needed. Proposed public check routing: call the same validator from cmd_check for an explicit plan and from gate_problems(pl, nn, "plan_approved") for every plan file in the phase. Use the existing phase_plans inventory; refuse an empty inventory. Test the transition directly without a preceding check. Advance and check may use the same issue messages but preserve their existing error envelopes. Continue to validate existing searched/external/reuse/new_component entries as today. Historical check --all must never rewrite old plans. Install the adoption contract in the phase folder as NN-DEDUP-CONTRACT.json with version 1 and base_commit. Create it idempotently on tests_approved with the phase transition; on retry reuse the saved base. For an upgrading phase already at tests_approved but not yet plan_approved, use the proposed phase_tool.py dedup-init NN command with the current committed HEAD before accepting its plan. Retain the old result for unchanged previously approved plans. A newly added or edited plan needs the new contract, including gap reapproval as described in D6. Key the legacy exemption to each plan path and its original blob digest. For already approved phases, consult the contract in committed planning history as well as the worktree before granting a legacy exemption; deletion of a tracked contract is an error. Require the contract to be committed by the implementation boundary. Create contract data atomically before advancing state. A retry validates and reuses identical data, exits 1 for conflicting or malformed data and leaves state untouched. wave-start checks the committed contract before implementation and advance to implemented checks it again.

## Phase contract for the spec gate

| ID | Proposed ruling | Consequence |
|---|---|---|
| D1 | Require automatic coverage for absent in-scope Python modules; use declarations for new functions until the actual diff exists | An omitted in-scope Python module exits 1 at Plan; an undeclared function can first be caught at implementation audit |
| D2 | Permit JSON null plus search evidence and a reason for a new capability | A legitimate first implementation can exit 0 |
| D3 | Pin plan evidence to the phase base; resolve references and identify new work there | Stable judgments after edits; an unborn repository needs an initial commit |
| D4 | Grandfather only previously approved plan bytes at upgrade; adopt new gap work under D6. Adopt at tests_approved in the normal flow | Completed plans remain readable; removing the marker from a newly generated plan must not bypass the gate. Record adoption outside editable plan prose |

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

## Out of scope

Wave audit artifacts, reviewer invocation and SUMMARY dispositions belong to phases 2–3.

## Size

Pre-implementation estimate: 250–450 source lines, 300–500 test lines including lifecycle and migration cases, plus references and generated output. Measure separately at phase close.

## Approval instrument

The owner gates on this spec and the concrete accept/refuse table. Before the phase gate exercise the proposed JSON grammar, pinned HEAD and upgrade cases with small plan fixtures. The milestone plan approval alone does not start implementation.

### Input identity (round 1 repair)

1e6c39f is the product baseline. The planning notes and receipts are new working-tree inputs. The review brief pins both notes independently; the following SHA-256 values bind their receipt inputs.

- ac70916ca78c4917bedcc9f23a85c073 — 4740ffc08ce66b1eba0ce11eacd9bf0c9f68045fee17a23b3c26fc5bf51ea7f1
- 4184fe86fe284b55ae363c7cb0363403 — c8c44b13d58e584526a3788cf93c2aa6c1c5e16ccb6edc613cbf7a78d57e5d09
- 736470b866774b3084b5431078fedc42 — 8f050f4733276b7f69916a07046d0cbdcb25162a6a0dcbdd52df97cfde476203
- d914587edc694d168ea8a4f0e2e84ea4 — b0e5f1e90e4eedcbd7ce83f04094ec477e58e772e4ac48945f5007ed8cc0866e

## Implementation proposals implementing the four owner rulings (o)

D5. Allow a future candidate as an explicit alternative to a base-tree location. Use candidate as an object, for example `{"plan":"01-01","task":"01-01-T1","target":"src/core/jobs.py","symbol":"submit_job"}`, with verdict reuses or moves. It must refer to a declared output of a transitive dependency in an earlier wave. Omit line until the producer exists. A producer in the same or later wave, an unknown output, or a dependency cycle exits 1. At consumer wave-start resolve the actual file and definition against the accepted producer tree and record its location. For a gap-closure plan, dedup-init NN records a supplemental input tree at the committed repair baseline and binds it to the new plan IDs. Earlier plans retain their original input. Exercise all three forms through public gates.

D6. Upgrade rule: a phase already at gaps_found with no adopted contract may keep legacy checks for its prior plans. Before approving any new gap plans require dedup-init NN to record the old plan set at its prior approved revision, plus the new baseline; if that revision cannot be recovered, require the owner to identify it. A previously adopted phase retains its original contract. Test both transitions. An unavailable active source tree fails with its SHA; retain the accepted evidence (candidate paths, definition identity, source excerpts/digests and reviewed plan digest) for completed reads after squash/GC. Test historical validation from that evidence without the Git object; altered plan bytes fail.

D7. Override rule: missing or invalid duplication evidence returns a distinct dedup issue. Existing missing-artifact overrides retain their own behavior. On an adopted phase an empty plan inventory also fails the independent dedup check, even with a valid DEC override. Test both refused and unaffected override cases.

Implementation acceptance also covers first adoption and retries at tests_approved, direct plan approval, predecessor declarations and invalid references, upgrade from gaps_found, changed legacy bytes and validation after source-object removal. Phase 1 checks producer declarations at Plan. Phase 3 resolves deferred locations against the accepted producer bytes before dispatch. Phase 1 must ship a usable plan contract independently of subsequent wave commands.
