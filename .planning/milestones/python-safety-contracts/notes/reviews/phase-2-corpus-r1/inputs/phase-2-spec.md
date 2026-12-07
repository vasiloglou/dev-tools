# Phase 2 · Advisory paths for Python failures

**Status — draft pending Phase 1 completion, corpus review and the delegated spec gate.**

## Provenance

Milestone C2, the Phase 1 reproduced and repaired cases, and the Python reachability pilot’s restriction to named questions. The original Phase 1 cases exercise real CLI effects. Here the subject is a possible path in supported Python source.

## Obligations

| Source | Obligation | Discharge |
|---|---|---|
| Plan C2 and §9 | Find both historical defects and separate the approved tuning and held-back counts | The corpus and red/green tests below |
| Plan §2 | Show operations, callers, handler or cleanup and first unresolved edge | Diagnostic contract and path cases |
| Plan §0 | Retain the public outcome, recovery evidence and uncertainty | Stable rule IDs, ordered source anchors and advisory status |

## Standing design rules

- **Observe the public outcome.** Run the installed components CLI against isolated fixture sources. Check each expected finding, its root and source path.
- **Keep decisions and evidence recoverable.** Pin source snapshots, corpus digests, reviewed labels and the command used to evaluate them.
- **Qualify each claim.** The result is a possible source path over bounded constructs. An unresolved edge cannot support a clean result.
- **A script change comes with a test.** Add black-box CLI cases for both rules, controls and limits.
- **The plugins are rebuilt, and released under a new version.** Change the canonical skill, bump the version and rebuild both plugin trees.
- **A wording change says what prompted it.** Cite the two reproduced Phase 1 incidents and the corpus observations.
- **Shared skills stay general.** Project roots come from the caller rather than a dev-tools path in the rule.
- **Both agents read the same file.** Exercise the package from both plugin copies.
- **Captures on the site are real output.** Generate a representative advisory report from a fixture.
- **The page that describes it is updated too.** Update the components site guide with invocation, limits and example.

## Goal

From a named Python boundary, identify bounded decode-error and temporary-file failure paths. A completed advisory query exits 0 and makes findings and uncertainty explicit. An invalid request or unusable source exits 2.

## Design

Reuse the existing components CLI, source-root normalization, AST index and source spans. Keep the reachability verifier’s current outputs and dispatch intact. Add an advisory components command with an explicit entry and source scope. As part of the pre-gate pass, determine whether the existing extraction can supply the necessary direct helper binding or whether the advisory rules need a narrow local source resolver. Use a small vocabulary of known operations and matching handlers. Do not import or execute analysed code.

A finding has a rule ID, root, effect site and a path of relevant caller and handler or release sites. The two rule IDs are `escaping-json-decode` and `temporary-publication-leak`. Distinguish proved lexical or modeled call order from unresolved dispatch. A library helper intentionally exporting an exception and a resource intentionally transferring ownership to a named caller belong in the controls. Candidate finding flags never block commits.

## Decisions

| ID | Proposed decision |
|---|---|
| D1 | Include the named decode exceptions and temporary-file operations exercised in Phase 1. Keep unknown callbacks and ambiguous aliasing unresolved. |
| D2 | Evaluate existing tools on the frozen corpus before adding custom logic, keeping tool versions, commands and each partition’s count. |
| D3 | A held-back case is graded after pinning the implementation. Record whether a miss requires a scope amendment. |

## Tests and verification selection

The corpus must include 4 faulty, 4 legitimate and 2 unresolved tuning cases across both families, plus 2 faulty and 2 legitimate held-back cases. It also includes the Phase 1 original source snapshot as historical evidence, with both repairs as current controls. Add explicit invalid entry/source and installed-layout cases. Before approval, record the exact command and module surface after the implementability sweep and retain the approved fixture and answer digests. The ordinary phase selection includes the direct CLI cases and affected component and packaging consumers. Full suite remains on the milestone-close cadence.

## Deferred from this phase

Registration, replay and enforcement belong to Phase 3. Async, heap retention, cross-file dynamic dispatch and general exception inference remain outside the bounded rule set.

## Size

Draft estimate of 180–300 source lines and 100–180 test and fixture lines. Refine after the reuse check and before the delegated spec gate.

## Approval instrument

Corpus first. Keep the answer key and held-back variants separate from the tuning entry point. Have the independent reviewer check the labels and holdback procedure before the delegated ruling, and retain their review and the exact case digests.
