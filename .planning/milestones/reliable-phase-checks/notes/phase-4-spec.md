# Phase 4 — Capability search at commit time

**Status — delegated approval (auto=true), December 6, 2026 (ET).**

## Provenance and obligations

The milestone plan assigns #91 and P4.1 to Phase 4. It consumes Phase 2's staged and committed Git views. It started from the integrator in the completed [Phase 3 record](../004-phase-3.md). It preserves Phase 3's independent wave rule and does not change the accepted-wave contract.

| Source | Obligation | Proof |
|---|---|---|
| Plan §§4, 6, 9, 10 and #91 | Point a contributor to the closest previously indexed capability when a public Python function or method changes. | C1–C3 |
| Plan §§4 and 9 | A configured GND ownership rule judges a direct property write. Its two outcomes are demonstrated with changed source. | C4–C5 |
| Plan §§0, 5 and 7 | Keep existing search judgment and owner-selected rules independent. Publish matching site and skill instructions for contributors. | C3–C5 and delivery checks |

## Standing rules

**A script change comes with a test** through C1–C5. **The plugins are rebuilt, and released under a new version** through the plugin bump and build check. **A wording change says what prompted it** by citing #91. **Shared skills stay general** by leaving ownership names and choices to each project. **Both agents read the same file** by using the common index and rule facts. **Captures on the site are real output** when a command example includes a line from the fixture. **The page that describes it is updated too** in the components guide.

## Design

Use the index's public symbol enumeration, word normalization, search score and existing immutable Git comparison. Compare the canonical AST of public functions, async functions and methods with the first-parent copy in the normal commit gate. Use each changed definition's name and docstring for queries. A different name in the same component can match. Exclude the definition's exact previous qualified name at the same path. Look only at prior definitions assigned to indexed components. Read that inventory once for the comparison. The output reports the best counterpart, its component and matching terms. A score of at least three distinct search terms prints a reuse/adapt/reject request. It is advisory and preserves the existing independent search receipt rule and exit.

Expose the module and spelling of direct attribute stores in module facts. The worked GND rule uses the example's reserved allocation_counter attribute and requires a writer's module to belong to the designated ledger component. The rule checks this observable source operation. Python aliases, computed names, reflection and runtime object identity are outside the example.

## Proposed delegated decisions

Use the initial score of three shared terms against the corpus below. Use the existing strict index mode on both commit gate views. Keep high scores advisory. Demonstrate the separate GND gate by selecting the ownership rule in a fixture.

## Verification

| Case | Expected outcome |
|---|---|
| C1 | A changed public API whose name differs from its same-component predecessor names that predecessor and lists the matched terms. The existing same-name version never appears as its own counterpart. |
| C2 | An unrelated changed method stays below threshold. A body or docstring edit triggers comparison. Unchanged functions do not emit leads. |
| C3 | Git's staged and committed representations of the same patch emit the same leads and exit 0 with no additional enforceable violation. |
| C4 | A direct allocation-counter write from the designated owner exits 0. |
| C5 | The equivalent direct write attributed to an independent component exits 1 and gives the expected fact binding. |

Run the search-view, component check and ownership fixtures, the generated plugin and component index checks and the project commit and reachability gates.

Component searches recorded in receipts 3ad0762e0b734ea59a3ec3ec367fcbc9 and 6af216a85cdd488aa41f1195d16d96ff identify components.index and components.rules. Adapt the existing index, staged and historical checks and GND rule dispatch. The [phase entry report](phase-4-readiness.json) exited 0 using command-scoped hook selection.
