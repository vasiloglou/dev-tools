# Phase 2 · Select a console route and follow a literal import

**Delegated approval (auto=true), December 7, 2026.** The [plan](python-command-reachability-plan.md) and [verification selections](plan-gate-checks.md) fix the required behavior. Use Phase 1’s accepted fixture, pinned snapshot digest and exact target identities.

## Obligations

| Source | Phase 2 acceptance |
|---|---|
| §4 P2 and §9 | Early concrete argv pruning, unknown alternatives, literal absolute imports via direct and aliased bindings, and source spans for guard, import and invocation. |
| §2 and plan review dispositions | Compare the static revision, source directories and digest, console, ordered argv and target rows with the runtime report. Re-run on a dirty working tree. |
| §0 and §6 | Keep the static entry source-only. Invalidate stale argv through writes, escaping references, and unsupported effects. Preserve gaps for an opaque branch, computed import, shadowed loader and ambiguous binding. |
| §5 and §10 | Preserve the legacy CLI, v1 declaration inputs and exit bands. Update the reach reference and component guide. Ship the same implementation in both plugins and the synced layout. Defer computed imports and framework-specific adapters. |

## Standing rules and reuse

- **A script change comes with a test.** The public commands and the source worker are exercised through the pinned fixture and the negative route corpus.
- **The plugins are rebuilt, and released under a new version.** Bump and verify both generated plugins with the component index.
- **A wording change says what prompted it.** Document the difference between supplied arguments and an unknown vector, and show a measured literal import witness.
- **Shared skills stay general.** The behavior is based on Python source and package metadata.
- **Both agents read the same file.** Verify both plugins and the synced layout against the same static revision.
- **Captures on the site are real output.** Use the worker’s actual route and gap rows.
- **The page that describes it is updated too.** Update the component guide and the shipped reach reference.

Reuse the index’s immutable regular-tree enumeration and blob reader, the worker’s console resolver and source digest, the extractor’s path state and initializer scheduler, and the existing proof relations.

## Interface and bounded semantics

- `components_index.py reach forward --console NAME --argv-json '["token"]'` runs from the working tree with an explicit argument vector. Missing `--argv-json` preserves unknown arguments. Explicit `[]` selects no command arguments. The static argv zero follows Phase 1’s command name convention.
- `components_index.py reach forward --revision REF --scenario FILE` pins the Git commit and reads the version 1 Phase 1 scenario. The caller can supply the same ordered `--source-dir` values as the observer. Read the scenario file at invocation. Static project sources, pyproject metadata and any relative context come from Git objects.
- The static report retains its v1 output. Opt-in binding fields include `revision` when pinned, `console`, `argv`, and `targets` with `target`, `path` and `line` for each requested definition. Keep `snapshot` and `source_dirs` compatible with observation. Scenario fields that describe expected runtime output do not influence static results.
- Recognize direct equality and inequality between a statically bound `sys.argv` literal index or integer slice and the corresponding string or string list. Handle omitted bounds and negative indexes. An unsupported or potentially failing comparison keeps both branches. Exclusively schedule the known branch and retain its test span in the witness.
- Carry argv validity in the same path summaries that carry imports, including across return, unknown branch joins and calls. Visible mutation and escapes discard that binding. Dynamic calls that might change the argument vector discard it when they cannot be tracked. Keep a helper’s before-write and after-write call contexts distinct.
- Recognize a direct or bound alias of the standard-library `importlib.import_module` with one positional constant absolute module name. Reuse initializer ordering, cache state and cycle handling. Retain the import span on the resulting module value and place it in the witness for a subsequent named call. Import alone records initialization. Dynamic, shadowed or ambiguous targets preserve gaps.

## Acceptance and gates

1. The same render and scan scenarios yield only the selected handler and cite the guard, literal import and invocation. Unknown arguments leave both handlers possible. Empty arguments select neither.
2. A dirty checkout leaves the pinned result and join identity equal to the runtime identity. Direct and bound-alias import cases carry equivalent witnesses.
3. Computed and unbound module names, shadowing and an ambiguous binding produce no handler witness and keep a gap. An import-only case reaches initialization without a handler.
4. A helper called before and after argv mutation acquires separate contexts. Unknown or unsupported mutation retains alternative witnesses. A fan-out control verifies that pruning happens before the context ceiling.
5. Run the pinned-engine reachability, evidence, gate and plugin tests plus build, strict index, staged, reachability and commit-range gates. Verify plugin and sync CLI delivery. Full historical regression is scheduled at close.

Use a corpus-first gate with commands and expected outcomes committed before product edits. The initial and at most one repair round use the authorized Claude Opus diff review. The approved plan’s evidence scope and legacy compatibility rules apply.

## Delegated owner gate

The owner’s milestone intake authorizes the corpus-first ruling. The normal query engine and existing import and binding semantics remain the basis of the new mode. The review budget is one Claude Opus diff review and one repair round. Optional spec review is omitted.

The revision view adapts the immutable Git readers under decision `cc9a7ef78698433faaeb9bf184fb4170` and receipts `c2dcfa5ca81a4ad3ba30f5d12b739cba`, `89ff4c2bfd0f4f1ca82f57b1fb2ca55c`. The worker and observation reuse decision is `9ba032387d4d4a2e8dbcc60ea1405f41` and its added receipts are `d70f830cb9ef4936a6277d181a07c2e0`, `8cfe314aacd54b9f8f76bb170dc7728a`.

The implementability sweep identified a regular Git tree source for each input and a reusable initializer scheduler with per-invocation summaries. For selected argv, narrowing before scheduling is observable through the fan-out control. An unsupported syntax or operation admits both branches and produces no literal import witness where the binding cannot be resolved.

The focused predecessor command exited 1 with eight missing-feature failures and three unresolved-input controls passing. All eleven collected and ran with the pinned GND. The test selector is `pinned_console_route or argv_unknown_and_empty or literal_import_boundaries or argv_erasure or prunes_before`.

## Implementation findings

The pinned render and scan scenarios each matched the runtime source identity and produced only the selected route witness. The unrestricted fan-out returned the inherited context limit, while the selected query completed. The unknown, explicit-empty, ambiguous-import, and argv-mutation controls distinguish the intended paths.

The final selected compatibility suite exited 0 with 205 passed, including both plugin deliveries and the sync layout. The staged reachability gate identified the changed planner arms and the relocation of the shared scenario helpers. Their configured builder-root replays closed all 19 cumulative and 20 phase-local obligations. The public route tests independently exercise the changed worker.

The initial independent review’s stale-argv, stale-loader and pinned-view counterexamples reproduced with twelve failures and exited 0 after repair. Opaque execution invalidates argv, including decorators, constructors, operator and attribute hooks. Local summaries propagate visible mutation of importlib bindings and dynamically loaded module members. The pinned default distinguishes a file named src from a folder in the recorded tree. The repaired range preserves the earlier replay records and supplies the new comparison IDs.
