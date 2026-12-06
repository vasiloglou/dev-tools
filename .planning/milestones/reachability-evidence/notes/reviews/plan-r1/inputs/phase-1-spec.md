# Phase 1 — classify changes that require reachability evidence

Awaiting owner review. Draft only; plan review and plan gate precede the phase owner gate.

## Provenance

[Milestone plan](reachability-evidence-plan.md), sections 1–4 and 9, based on plugins-v0.1.41 at c4776d7 and the owner's 2026-12-05 request. No review round has assessed these bytes.

## Obligations

| Source | Criterion | Discharge |
|---|---|---|
| Owner threshold and plan §2 | G1 | Inclusive threshold and Git comparison below |
| Owner base-revision requirement | D1 | Base-only identities for deletions |
| Owner advisory policy and pilot D4 | A1 | Output describes an investigation and emits no removal verdict |
| Plan §§3, 6 and 9 | V1 | Stable byte inputs, testable scope attribution and identical result across split commits |

## Standing rules

**A script change comes with a test:** use Git-backed classifier fixtures. **The plugins are rebuilt, and released under a new version:** regenerate both distributions with any changed skill. **A wording change says what prompted it:** cite the existing-function gap observed at 0.1.41. **Shared skills stay general:** use repository-neutral Python examples and project settings. **Both agents read the same file:** verify source and installed plugin paths for both tools. **Captures on the site are real output:** any changed capture comes from the fixture run. **The page that describes it is updated too:** update the affected component or gate documentation when its public behavior ships.

## Goal

The classifier identifies a deterministic set of obligations from two immutable revisions. A valid comparison with zero obligations exits 0. Invalid configuration or unreadable inputs exit nonzero with the affected setting or source path.

## Design and reuse

| Capability searched | Component and decision |
|---|---|
| Immutable Git revisions; commit checks | Adapt the commit runner's Git-view handling in skills/commit-checks/scripts/check.py; avoid a second checkout manager |
| Python reachability; phase gate | Reuse components.index and components.reach identifiers when representable; preserve qualified source locations for fallback. Keep phase.codex_gate's existing file-level budget independent |

Proposed pure boundary: classify_changes(base, head, *, growth_lines=30, declared_removals=()). Inputs name immutable Git trees; settings come from the approved/base policy. Proposed record fields: kind (growth, deleted_definition, deleted_module, declared_removal), revision (base or head), path, qualified_name, source_span, added_lines. A module has no qualified function name. Sort by revision, path, source span, kind. Process ordinary files from Git objects; report unsupported parsing explicitly.

1. Match surviving definitions by path and lexical qualified name; use a recognized Git rename to match paths. A new function is covered by existing development rules. An unmatched old definition remains a base deletion candidate even if replacement code exists.
2. Intersect added head line numbers with the innermost owning definition. Use Python tokens to exclude blank and comment-only lines. A line with code and a trailing comment counts once. Use body ownership, excluding decorators and signature-only lines. Avoid counting nested bodies in an enclosing function. Match methods and async definitions even if the reach CLI later needs fallback evidence.
3. Emit growth at or above the configured threshold. Detect removed definitions including classes and removed modules from base syntax. Group evidence for removals sharing a file while retaining every affected identity. Resolve declared partial removals to an enclosing base span and require overlap with removed source lines.
4. Escape paths safely; reject invalid thresholds (including booleans), missing revisions and invalid spans. A dirty working tree, test fixture or generated report must not change a result for the same immutable inputs.

## Decisions

D1: approve conservative treatment of an unrecognized move as a deletion obligation; a maintainer can explain the replacement in phase 2. D2: approve lexical body ownership and inclusion of methods/async definitions. D3: confirm project enablement for adopters. All three await the owner gate.

## Tests

Use a temporary Git repository. G1: 29 gives no growth row; 30 and 31 give one; override to 10 triggers at 10. A 30-added/30-removed edit and two commits adding 15 lines each trigger. Blanks, comment-only lines, nested bodies and signature-only additions do not inflate counts. D1: one-line deletion, deleted class, deleted module, file rename, ambiguous move and a declared removed branch all report the appropriate side and identity. A1: results contain no safe-to-delete verdict. V1: staged or unstaged noise has no effect on fixed revisions; invalid thresholds, missing blobs and non-overlapping declarations exit nonzero. Run focused pytest and the generated-plugin/index gates. The exact new test path is settled after a recorded reuse search before creating a module.

## Out of scope

Evidence persistence, GND query changes, enforcement wiring and owner decisions about actual deletions belong outside phase 1.

## Size

Planning estimate: 120–220 source lines and 100–180 fixture/test lines. Measure the actual diff in the phase record and explain deviations.

## Approval instrument

The owner rules on this spec after the milestone plan gate. Record the approved digest. Before adding a new module, record the reuse search receipt and decision against its actual path. This draft authorizes no code changes.
