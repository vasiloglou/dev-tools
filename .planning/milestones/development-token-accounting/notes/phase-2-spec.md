# Phase 2 specification — Recover historical usage

**Status:** Delegated approval (auto=true) after the linked corpus gate is committed.

## Provenance

The milestone plan sections 0–7, 9 and 10 and the Phase 1 record 002-phase-1.md establish the obligations. The Phase 1 source matrix and local metadata check establish the initial writer versions. The Phase 2 corpus is first authored in tests/test_usage_accounting.py.

## Obligations

| Source | Obligation | Discharge |
|---|---|---|
| C2 and §9 | Recover and deduplicate both retained trace families, quantify open coverage and document the intake | Focused corpus and bounded dev-tools historical report |
| §§0, 2, 6 | Keep usage, model, role and attribution provenance distinct, and make conflicts, lineage and interrupted evidence visible | Response identity controls, partial data and conservative reporter |
| §§3, 5 | Private replay manifest and normalized rows, tracked aggregates, native phase attribution deferred when unsupported, documented migration | Snapshot and pilot report |
| C2 fresh and in-progress worktrees | A checked historical mapping reproduces totals and an unrelated checkout contributes zero | Repository scope fixture |
| C2 both review locations | Inventory tracked and local-only, both harnesses and outcomes, with unavailable joins explicit | Review inventory fixture and holdout |
| Phase 1 refuted premises | A visible cache count is not a new request, and successful reviewer logs need an explicit join | Native-response and review coverage controls |

## Standing design rules

| Rule | Discharge |
|---|---|
| Provider evidence governs consumption | Pin the initial writer versions. Keep optional cache and reasoning fields unavailable when absent. |
| One observation contributes once | Native response identities supersede overlapping snapshots. Quarantine conflicts. |
| Attribution has provenance | Classify matched worktree or corroborated historical file independently of numeric usage. A match supplies project scope. |
| Evidence stays local | The replay manifest and per-event observations stay private. The report includes aggregates and digest. |
| Money has a named basis | Phase 2 shows token amounts. Dated pricing is Phase 4 work. |
| A script change comes with a test | tests/test_usage_accounting.py invokes the same CLI as an owner. |
| The plugins are rebuilt, and released under a new version | The shared coders script changes both built plugins. Bump and check the generated release before the phase record. |
| A wording change says what prompted it | Historical intake instructions derive from the executable fixture and the pilot. |
| Shared skills stay general | The program accepts arbitrary projects and roots. A dev-tools-only pilot stays in planning. |
| Both agents read the same file | The shared script ships byte-for-byte in both plugins. |
| Captures on the site are real output | Source examples use the matching fixture or sanitized pilot result. |
| The page that describes it is updated too | Update the coders documentation with the new historical command and limitations. |

## Goal

The focused tests exit 0 for disjoint complete and partial measurements, duplicate or conflicting copies, stable replay, mapping and review coverage. A bounded local report exercises both initial versions and records unsupported evidence.

## Design

The importer lives at skills/coders/scripts/usage_accounting.py. Component receipt 0ea34d9c4f0440178c73737ec36166b1 found no importer. Receipt 0e51579f44f3486288997e73d7e6b915 found cleanup.scan for worktree and safe trace walking. Adapt its Git porcelain conventions without depending on the cleanup command. Receipt c46d3bb80ce645b3bc49b95045a3382e located review.rounds; consume its reviewer, state and argv semantics. coders.attribution can corroborate the role once an explicit join is available.

The entry point is main(argv: list[str] | None = None) -> int. Use import --repo PATH --start YYYY-MM-DD --end YYYY-MM-DD --snapshot FILE with optional --codex-root PATH, --claude-root PATH, and --historical-map FILE. A source root selects a harness. Codex root contains sessions and archived_sessions. Claude root contains projects. Dates are UTC and end is exclusive. Write the snapshot outside the selected checkout and report only aggregate JSON to stdout. Write the private file exclusively or accept exact identical bytes on retry. Private normalized data contains source family, version, timestamp, pseudonymous session and response keys, candidate model plus basis, provider, scope, safe issue status and disjoint token buckets. Snapshot schema version is 1. Its date bounds, capture date, selected source labels, fingerprints and normalized observations are separate from the aggregate. A report holds snapshot_sha256, coverage, totals and by_model. Report aggregates summarize known amounts and unknown-row denominators separately.

Fresh lookup defaults to checked Git worktree identities. A historical map is a JSON list of objects containing cwd, commit and sha256. The listed Git commit must be an ancestor of the repository head and the source file digest must match. Mapping explicitly offers a historical cwd and a corroborated, exact file. Use the real worktree list for current matching. Reject symlink sources and simple name-only mappings. Unknown work remains unassigned at project scope only when project association is supported.

Pin Claude Code 2.1.334 transcript fields. Input, cache read and cache write are observed when valid. Assistant streaming or transcript status alone does not establish final output, so preserve output as unknown for these retained sources. Reconcile request and message keys across copies. Pin Codex 0.174.0-alpha.17 direct OpenAI native token_usage_record with response identity. Input includes cache reads, output includes reasoning when supported by the direct source, and cache write is zero or unknown. Mark a nonzero cache-write shape unsupported pending validation. Use response usage only. Snapshot-only rollouts, unknown writer versions and unstated providers remain visible as unsupported. Track exact same copy once and quarantine a same-identity material conflict.

The review census reads committed baseline and local-only review run records across milestone and pull-request scopes. Label missing or unverified joins explicitly. The later collector supplies verified joins. Publish only numeric coverage, safe source versions and model labels, bounds and manifest digest.

## Decisions

D1 accepts bounded project as-of observations with a separate unknown-field count. D2 measures Codex native response-level counters and conservative Claude input buckets under the initial writer contracts. D3 retains native traces locally and pins only safe aggregates publicly. These are delegated under the milestone intake.

## Verification

Run python3.12 -m unittest discover -s tests -p test_usage_accounting.py -v, expected exit 0 after implementation. Both plugin copies must agree at the build check. The dev-tools pilot uses the pinned December 6 UTC holdout and the owner-selected replay root with default source labels. Repeated import produces the same report and snapshot bytes. The focused component, staged and reachability gates apply. Review has one authorized initial round and one follow-up if necessary. The full matrix remains at close.

## Out of scope

Continuous collection, installed phase crossing, live billing, inferred output without evidence and a claim of complete historical coverage.

## Approval instrument

Corpus-first. The concrete fixture inputs and independent assertions are in tests/test_usage_accounting.py. Lock the specification and red corpus before adding the module.

## Implementation finding and delegated verification amendment

Retrying unchanged evidence on a later date refused the existing private file because the newly generated capture date differed. The added focused control exited 1 before the correction. The importer now keeps the original capture date and exact canonical bytes when the rest of the snapshot is unchanged. Changed source or review evidence still requires a different snapshot path. This amendment keeps the pilot bounds and privacy contract in effect.

The independent review exposed an asymmetry in subdirectory discovery and nested Git checkout scope. The importer now inspects candidate Claude project namespaces and corroborates each accepted current cwd with its actual Git top level. A new synthetic normal subdirectory and nested foreign checkout exercise both paths. Changed coverage keeps raw exclusion row counts distinct from reconciled observations. Route-qualified public model names preserve their labels and opaque aliases stay pseudonymous.

The follow-up review reproduced a gap for deleted historical directories. A removed directory does not establish its former Git identity. Count that unresolved file or row explicitly, preserve any separately verified project rows in the same Claude transcript, and allow the existing file-and-commit mapping to recover the ambiguous row. The public-model cases now cover the OpenAI route prefix for reasoning models and the Codex mini family. Both added regression cases exited 1 against the follow-up packet and exit 0 on the repaired bytes.
