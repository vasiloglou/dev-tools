# Phase 1 — classify changes that require reachability evidence

Draft for the phase 1 owner gate. The milestone plan was approved as amended on 2026-12-05.

## Provenance

[Milestone plan](reachability-evidence-plan.md), sections 1–4 and 9, based on plugins-v0.1.41 at c4776d7 and the owner's 2026-12-05 request. Round one assessed the prior bytes; see [its ledger](reviews/plan-r1/FINDINGS.md). Round two assessed the archived inputs in [its ledger](reviews/plan-r2/FINDINGS.md). This draft incorporates the fourth-round growth anchors and the phase 2 acceptance cases in plan §9, alongside the earlier owner rulings, including the behavioral replay and typed failures in plan §2 R3. See the [round-three ledger](reviews/plan-r3/FINDINGS.md). Phase 1 produces the inputs for GND policy evaluation; phase 2 owns its rules and proof replay.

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

Proposed pure boundary: classify_changes(base, head, *, policy, declared_removals=()). The caller resolves §2 R1 of the milestone plan and supplies the same immutable base policy to cumulative and phase-local comparisons. Base policy fixes the logical root identities. Carry base/head blob IDs, root path/identifier, and exact-rename mapping or missing-path observation to the downstream verifier. Classifier output alone never approves a replacement or retirement. Phase 1 supplies subject and enclosing identities, base span anchors for deletions, and the counted head-side added spans for growth. Map each added span to its owning statement or literal construct so phase 2 can distinguish an added-statement hit from a caller hit and verify changed metadata for lines without a trace event. Phase 2 owns root replacement and retirement declarations, engine readiness and versioned worker failure codes. The classifier returns a stable list; the phase caller takes only deletion rows from the extra local comparison. A standalone PR has one cumulative comparison. Record comparison kind and commit pair separately from evidence equivalence. A row has kind (growth, deleted_definition, deleted_module, removed_arm, removed_lines, declared_removal), side (base or head), path, qualified name where applicable, source span, plus added and removed code-line counts. Retain distinct overlapping reasons; one verified receipt may satisfy several explicitly listed rows.

1. Read tracked regular .py blobs in the base policy's include directories minus its exclusions. Read both endpoints. Check old and new scope before matching. Use consistent repository-relative paths and stable ordering by side, path, qualified identity, span and kind. A parse or policy error is a diagnostic with nonzero exit. File and definition deletion use base identity, including moves out of scope.
2. Proposed reproducibility convention: compare Git blobs with explicit Myers line diff, zero context, no indent heuristic, external diff or text conversion. Use exact-content file rename matching only, with deterministic path order; ambiguous identical candidates are treated as deletion/addition. Changed-content cross-path moves conservatively trigger deletion. Ignore local rename settings and preserve existing per-commit gates.
3. Within paired paths, match definitions by lexical qualified name. Duplicate ambiguous identities need a diagnostic or conservative base removal; do not silently pair by name alone. For growth and removed-line totals intersect diff line numbers with the nearest surviving function body on the relevant side. Include methods and async functions. A newly nested helper's body is charged once to its nearest surviving function. A surviving nested function owns its own changes. Module-level growth is outside the existing-function trigger. Exclude signature/decorator-only lines and blank/comment-only lines; count nonblank lines occupied by a string literal, including docstrings and literal lines beginning with a hash. Proposed counts use physical lines once, with test fixtures at the boundary.
4. Compare base and head control structures inside surviving functions. Arm means an if/elif/else suite, a loop body or loop else, a match case, or a try body, except handler, else or finally suite (including try-star). Report an unmatched base arm with a base span even if it contains a single statement. Pair corresponding controls and arms by enclosing lexical scope, AST kind/role and structural selector (e.g. condition, case pattern/guard or handler type); ignore line offsets and formatting. Ambiguous correspondence conservatively requires investigation of the affected old arm. Retaining an arm while editing statements inside it still contributes to removed-line totals. Deleting either side of an inline conditional expression is a smaller behavioral edit handled by declaration unless the removed-line threshold fires.
5. Independently emit threshold-sized aggregate removals per surviving function, whole removed definitions/modules at any size and declared removals overlapping removed base source. A large replacement can trigger both growth and removal and must cover head and base. The classifier records a reason to investigate, never a verdict about liveness. Route unsupported method, class or nested identities to the phase-2 contract in plan §2 R3. Preserve stable subject/side IDs for GND facts, explicit comparison scopes and source anchors. For a declaration at module or class scope retain the enclosing module/class and old span. Automatic partial-removal detection in this draft applies to surviving functions; whether to extend it to module/class arms remains a phase-spec decision.

## Decisions

The owner adopted the four initial rulings, three round-two refinements and both round-three amendments on 2026-12-05. Proposed for the phase spec gate: exact-content rename policy, structural arm pairing, line ownership/counting above, and diagnostic treatment of ambiguous identities. Before phase implementation the spec gate must settle phase-local attribution across upstream merges and rebases, with fixtures for both so an upstream-only deletion cannot be charged to the phase or a phase-owned deletion lost. Phase 3 owns the prospective first-enablement trial. No spec approval is implied.

## Tests

Use temporary Git histories with immutable endpoints. G1: 29/30/31 yield zero/one/one growth subjects; override 10 triggers at 10; false, zero and noninteger settings fail. Split 15+15 across phases and commits, verify cumulative parity; charge a new 30-line nested helper once and measure surviving nested functions separately. Include methods, async, signatures, docstrings, multiline strings and comments. For a 30-line added conditional body assert the emitted head spans identify the additions independently of the function entry. For multiline docstring growth verify the anchor identifies the owning literal. Phase 2 consumes these observations under the acceptance matrix in plan §9. A replacement of 30 lines by 30 yields both sides. D1: delete a one-line def, class, module, undeclared one-line else arm, match case and handler; remove 30 straight-line statements with no arm change; declare a smaller removal. Require base spans; reject a declaration with no overlap. Keep an arm with a changed body as a negative arm-removal control. Check local-only removal and each arm family against base/head fixtures. V1: distinguish base identity, exact rename and missing head path. In phase 2 verify replacement and retirement declarations separately and reject missing cumulative-base policy roots at readiness. Verify identical cumulative sets alongside a phase-only removal. One canonical subject across source and generated copies, a scope-crossing move, exact rename under different Git configs, ambiguous move, and dirty working tree noise. A1: in later phases verify a positive relationship by GND witness replay; an unproved relationship needs a disposition and a replayed behavioral check, even with zero general gaps. Test that a fabricated approval, certificate for a different root, unrelated test, or failed engine control cannot discharge it. Phase 1 must preserve the old span of a one-line arm and distinguish it from the enclosing function. Phase 2 tests must distinguish an instrumented hit, a controlled non-hit on a named root, an uninstrumented run, and a head-side replay of migrated or retired public behavior. Exercise subject-level unsupported, whole-snapshot overload ambiguity, broken engine and unknown causes with the typed-failure matrix in R3. Classifier tests expect exit 0 with subjects for valid comparisons, nonzero for malformed inputs. Use the existing focused pytest, plugin-build and strict index gates.

## Out of scope

Evidence persistence, GND query changes, enforcement wiring and owner decisions about actual deletions belong outside phase 1.

## Size

Planning estimate: 120–220 source lines and 100–180 fixture/test lines. Measure the actual diff in the phase record and explain deviations.

## Approval instrument

The owner rules on this spec after the milestone plan gate. Record the approved digest. Before adding a new module, record the reuse search receipt and decision against its actual path. This draft authorizes no code changes.

## Phase 1 delegated ruling

Delegated approval (auto=true), 2026-12-05, from the owner's invocation of process-milestone reachability-evidence. Receipt f1818a72016f4ddd97b29448149fd298 located commits.check and components.reach. Place the classifier beside commits.check, sharing its immutable Git reader. Retain the proposed budget as an estimate and report measured size. Claude via the released review helper reviews the phase diff. The focused classifier tests, generated plugins and strict index are the phase gates. The broad matrix belongs to milestone close.

Implement the specified function-scope arm boundary and retain smaller module/class removals by declaration. For phase-local attribution compare the saved phase-start tree after integrating the updated upstream base with Git merge-tree, then compare that tree with the phase head. Refuse conflicts and ambiguous merge bases explicitly. Bind old source anchors to the resulting immutable tree, retain the recorded start and upstream SHAs, and use the actual phase-start tree when no upstream update intervened. Test an upstream-only deletion and an independent phase-owned deletion under both merge and rebase. Phase 3 owns the phase caller. The phase 2 replay controls remain assigned to the plan's section 9.
