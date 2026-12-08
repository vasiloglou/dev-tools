# Architecture ontology

Draft for the plan gate, 2026-12-07. Review status is tracked in section 8. Manual owner gates.

Give a developer adding a capability a reproducible answer to three questions. Which component already owns this responsibility? Which other components participate, and how? What evidence would change that answer after the edit?

Completion requires a paired retrieval improvement on frozen cases, reproducible maintenance after a code change, and a clean adopter rehearsal from planning through verification. All targets below are proposals.

## 0. Binding design rules

Keep component IDs stable and the existing component index authoritative for membership. Separate observed source facts, explicitly maintained responsibilities, and inferred candidates. Preserve provenance, unknowns and revision identity. Semantic similarity alone never authorizes deletion or consolidation. All seven project rules in `.devtools/project.md` bind each spec.

## 1. Scope, sources and authority

The owner's request supplies the three workflow obligations. At checkout `314499028d90`, component search reported 24/24 assigned modules. Index review reported 65 leads across 17 components, including 26 repeated public names, 17 unresolved runtime loads and one description older than its code. These are leads, with no measured semantic-overlap precision. The generated graph already distinguishes imports and runtime loads, including stated loads. The component-index close (§ Residuals) expressly limits its checks on description truth. The duplication-audit close leaves semantic duplication judgments to independent review. Retain both boundaries. No prior close assigns a new implementation to this milestone.

| Obligation and source | Existing capability | Phase and evidence |
|---|---|---|
| Give overlapping responsibilities names (owner, component-index/007-close.md) | components.index, handwritten verbs and IDs | 1 fixture key, 3 paired results |
| Extract and relate components (owner) | components.index facts, components.reach, components.rules guarded joins, GND extraction workflow | 2 replayed extraction with source mapping |
| Consult in planning and during changes (owner) | component search receipts and reuse decisions | 3 ranked answers, 4 end-to-end decision |
| Maintain and verify after changes (owner, reachability-evidence/005-close.md) | commits.check, base/staged/range views | 2 reconciliation, 4 stale-evidence refusal |
| Preserve the semantic review boundary (duplication-audit/007-close.md) | independent diff review | 3 negative controls, 4 reviewer evidence |

## 2. Contract proposal and product behavior

A project defines a responsibility once with a stable ID, a preferred name, alternative names, a short scope note and optional broader responsibilities. A component can implement several responsibilities. Many components may implement one responsibility intentionally. A maintained assertion names its subject, relation, object, source and status. The ontology references component IDs and existing evidence locations. Generated observations include extraction method and input identity. A candidate carries its supporting assertions and a disposition with rationale. Reserve “equivalent” for an explicit reviewed decision. Surface superseded IDs and stale support.

For example, “publish the plugin” can involve both release and build. A query should identify the component accountable for publishing, show the build component as a collaborator if supported, and explain the difference. Adding an alias should improve retrieval without making those components duplicates. A planner records reuse, extend, intentional parallel implementation or new capability against the candidates consulted.

## 3. Dependencies and artifact homes

First compare GND's extract-model-from-code workflow and available tooling against the existing fact stream on a pinned, bounded sample. Record invocation, inputs, versions, output vocabulary, unsupported constructs and review effort. Bridge useful entity and fact types to the maintained assertions. Keep extraction reproducible offline from checked-in inputs in verification. Keep project vocabulary versioned alongside its component index, with one authored home and generated views. Phase 1 fixes proposed paths and records the dependency decision before a runtime package is adopted. No mandatory service.

## 4. Phases

1. **Measure the gap and freeze the vocabulary contract.** Capture existing search rankings, manually labelled responsibilities, hard negatives, a source-grounded GND extraction trial design and exact comparison rules. Deliver the pilot corpus and dependency decision. Gate A in section 9.
2. **Extract and reconcile.** Use the GND workflow on the pilot to extract candidate entities and relations, crosswalk to index IDs and compare with independently labelled source evidence. Implement the smallest deterministic adapter and reconciliation needed by the trial. Preserve declared, observed and unresolved relations through stale inputs, moves and deletion. Gate B.
3. **Consult and adjudicate.** Extend existing capability search with responsibility and relationship queries. Show candidate reasons, differing responsibilities, incomplete coverage and an abstention. Carry the decision into the existing reuse receipt. Gate C.
4. **Integrate and rehearse.** Extend planning, build-time component maintenance and verification in both dvt workflows, synced and plugin delivery. Exercise an adopter and dev-tools itself. Gate D, release preparation and documentation belong here and in each earlier shipping phase where applicable.

Dependencies are 1 → 2 → 3 → 4. Milestone close is separate.

## 5. Documentation, delivery and compatibility

Describe enabled and legacy behavior in the components skill, milestone and phase workflows, adoption docs and the site. Keep each contract in one home and link from consumers. Existing catalogues, receipts and disabled projects retain their behavior. Update both generated plugins through the builder, bump when a skill or agent changes, and capture the real commands in the relevant docs. Pin tooling and record license/runtime cost for any new dependency.

## 6. Risks and controls

Synonyms may conflate roles. Include same-name/different-purpose, collaborator and deliberately parallel cases. Missing static edges are unknown. Recompute or expire assertions on input changes, including renames and deleted evidence. A generated proposal cannot approve itself. Keep adjudications idempotent and preserve dismissals only while their evidence identity remains current. Record elapsed time, corpus size, missing facts, human decisions and incremental diff size. Use these measurements at phase gates before scaling coverage.

## 7. Out of scope

Whole-program semantic equivalence, automated refactoring, a hosted graph database, universal language coverage and migration of unrelated milestone records.

## 8. Execution, approval and review protocol

Plan review pending when drafted. Selected instrument is the released process-phase review helper, Claude Code with claude-fable-5-2, at most high effort. The owner requested consultation. Retain the exact packet, verbatim opinion, hashes and disposition in notes/reviews. Manual plan and spec rulings precede implementation. Use the released phase workflow, focused gates, diff and refactoring reviews. Close with the question sweep, independent close review, numbered record and full CI under project rules. The owner controls commits and publication.

## 9. Verification story

| Gate | Test and proposed outcome |
|---|---|
| A — baseline | Freeze 12 labelled prompts before tuning: four paraphrased ownership queries, four related-but-distinct cases, four unsupported queries. Include at least two independent component families. Retain exact input revisions and complete baseline rankings. A second reader can reproduce all 12 classifications and adjudicate disagreements before freeze. Record known fixture exposure. |
| B — maintenance | Compare a small labelled slice under add, rename, move, delete, unchanged rerun and extractor-unavailable scenarios. All expected typed relations and unknowns match the fixture key, invalid endpoints refuse, second identical run produces byte-identical output. An absent extractor diagnoses incomplete refresh and never advances the last successful snapshot. |
| C — usefulness | On the frozen ownership queries the top three contain the labelled owner on at least one additional case versus index search, with zero lost baseline hits. No related-only pair receives an equivalence decision and all four unsupported queries abstain. Score every case including failures. If baseline saturates, reopen corpus selection at the owner gate before tuning. Record top-one and reviewer effort alongside the primary metric. |
| D — adoption | From a fresh adopter, plan by an alias, extend the existing owner, refresh assertions, verify the staged change and replay at the cumulative PR view. Omitting consultation or leaving stale touched evidence refuses in enabled mode. Unrelated edits and disabled legacy projects follow existing rules. Cover each workflow and delivery path, plus a self-adoption transcript. |

Exact new CLI gates depend on phase 1. Record actual commands and exit codes when implemented. Existing gates include `python3 devtools/build_plugins.py --check`, the strict component check and the full-suite command in AGENTS.md at close.

## 10. Owner decisions and open questions

Propose a local opt-in profile, curated responsibility names, Python-backed structural evidence first, and advisory overlap findings. Enforce consultation and freshness in enabled projects. The plan gate decides scope and thresholds. Phase 1 decides the smallest viable GND bridge, vocabulary encoding and recurring review budget against measured pilot evidence. If extraction lacks usable component mappings, return to the owner with the failed trial before building another extractor.
