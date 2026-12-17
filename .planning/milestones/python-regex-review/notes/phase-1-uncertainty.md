# Phase 1 redesign for #173

## Owner direction and boundary

The owner paused the independent review after round 6 and chose explicit uncertainty, accepting some false positives. The round 7 brief failed the local size check before dispatch. No review ran. This design proposes a material amendment to [reader limits](phase-1-spec.md#reader-limits) and the expected outcomes below. The original approval and the test evidence through e99ae1fd apply to the previous implementation. Keep phase 1 active.

The question for a changed call is whether a supported import could supply its callable. The checker need not prove that execution reaches the call. Stop adding rules for individual combinations of loops, cleanup, suppression and exception handlers.

## What stays

Keep selection, trusted Git inputs, structural argument keys, counts, inventory history, policy schema, exit codes and phase 2 diagnostics. Keep the staged and range views on one reader. A new uncertain call requires review and exits 1. A missing or unreadable required input still exits 2. Existing exclusions for wildcard-only imports, wrappers, arbitrary alias propagation, runtime replacement and other regex engines still apply. Never import or run the candidate.

## Replace the execution model with two passes

1. **Index lexical bindings.** Parse once. Use the standard library symbol table for Python's local, free, global and nonlocal classifications. Associate scopes with AST nodes by parent, kind, source location and name. Account for differences across supported Python versions, including inlined comprehensions. Resolve comprehension targets in their own lexical environment and the first iterable in the enclosing environment. Evaluate decorators and defaults in the defining scope. Skip class locals when resolving method bodies. Collect only explicit absolute imports of re and its supported operations and flags. Associate each write with its owning scope, including global and nonlocal writes. Store possible imports by scope and spelling, with source locations. Never pool unrelated functions. A parameter or function local with no matching import in that binding excludes the outer import. If scope matching is ambiguous, union plausible owners and mark the result uncertain. If parsing or symbol analysis fails, report the file and exit 2.
2. **Classify call sites.** Visit every syntactic call once. Use a small table of definite bindings within each straight-line suite. A simple unconditional import sets a known binding. A plain unconditional replacement clears it for subsequent statements in that suite. Read the right-hand side before applying a store. A valueless annotation never writes a value. At a compound statement, invalidate only names that might be written. For their uses inside or after it, use the scope's candidate set until a fresh definite write. Apply the same rule to writes inside expressions, delayed closures and cross-scope writes where order is unclear. Never use a later assignment to erase an earlier candidate. An unconditional write in a child suite cannot clear a candidate in its parent. Do not simulate jumps, exception propagation, condition truth or context manager return values.

Use scope summaries and sets of supported operations. No path enumeration, loop iteration or execution stack for pending transfers. Remove the current Reader transfer machinery when switching to the new resolver. Retain argument extraction, identity, increases and reporting. Check symbol table support on the shipped interpreters before committing to the API. If a scope cannot be paired uniquely, do not guess from traversal order.

| Evidence at a call | Result for a new occurrence |
|---|---|
| No supported import in any plausible binding, or a proven local shadow | No regex finding |
| One proven operation | Existing approval and count checks |
| A supported import and a possible shadow, missing binding or competing operation | One uncertain row per distinct possible operation, exit 1 |
| Known operation with unknown pattern or flags | Keep the unresolved argument key, independently of binding uncertainty |

Keep the existing uncertainty bit in identity. A change between definite and uncertain is reviewable in either direction. A move within the same symbol with the same identity and count stays neutral. A second uncertain copy adds one finding. A literal decision cannot authorize an uncertain row. Include a short reason and remedy outside the identity, for example “uncertain — rx may be rebound in a loop. Use a dedicated import alias.” A maintainer can make the binding unambiguous and use the existing protected decision for a legitimate call. Never clear uncertainty through an inventory edit.

## Acceptance changes to prove first

| Existing case or new control | Expected behavior |
|---|---|
| Module alias, direct import, parameter shadow, comprehension target, unrelated sibling import | Retain existing positives and negatives. No match by spelling alone. |
| Parenthesized valueless annotation after an enclosing import | Keep the round 6 positive. A simple local annotation still hides the outer name in a function. |
| Alias replaced unconditionally before the call in a straight-line suite | No finding. An assignment after the call cannot suppress it. |
| test_regex_review_transfer_shadowing, including stopped, repeated, exclusive, overridden and separate | Replace the blanket clean expectation with one uncertain location per possible operation. Even mutually exclusive handlers can produce a false positive. |
| test_regex_review_suppression_shadowing | Classify post-with calls with competing writes as uncertain. A fresh unconditional replacement after the compound statement restores a clean result. |
| Short circuit, walrus, comprehension, exception and loop regressions | Retain every supported positive location. Allow uncertainty for competing writes. Keep a definite label where the construct never writes that binding. |
| Two operations imported under one name in different branches | Report both candidates once each. Two paths to the same operation yield one row per site. |
| Same uncertain call moved, duplicated, made definite, or paired with a trusted literal decision | Check counts and confidence transitions in staged and cumulative views. A literal decision alone cannot clear an uncertain call. |
| Ambiguous scope mapping, unsupported syntax and symbol-table failure | Exercise each separately. A possible supported binding stays visible. Unavailable analysis exits 2. |

Before implementation, freeze the revised expected rows for each fixture. Compare old and new reader outputs on the same corpus on beast-3. Investigate every lost positive and every new finding by location. Reject a change that loses a supported call, accepts an uncertain row by policy, or flags unrelated names. Run focused reader tests first. Run the complete selected gates on the final implementation, then independent review when resumed. Reserve full CI for milestone close.

## Review size is a separate problem

The phase diff includes earlier rounds' patches. The first patch was about 492 KiB and the unsent seventh was about 36 MiB. Simplifying the reader does not remove that recursion. Keep every prior round intact. For a future workflow change, store each reviewed patch once and bind earlier evidence by immutable digests that a verifier reconstructs and validates. Require a replay test and reject missing or changed evidence. Until that mechanism exists, preserve the full input and require a successful lossless preflight before dispatch. No review policy or transport changes are part of this redesign.
