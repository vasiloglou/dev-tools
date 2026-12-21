# Approved planning archives

## 1. Status

owner-decided (2026-12-21) under the delegated gate in phase-1-gate.md.

## 2. Provenance

[Plan sections 0–10](approved-archive-exclusions-plan.md) at 032b970a,
[plan record](../001-plan.md) at b3d9e288. Review round plan-r1 judged
f90ccd105000289262cd1fab826755418a1c394d360f391bed8aaa427e380a3c.
The amendment and this spec have no independent opinion. The phase was
admitted under c6153774d3672e6893e052680f758ca118dffd3a1316eb6174b38a3767121ba0.
The phase start ref binds b3d9e288 to origin/main at 34e4d29a.

## 3. Harvest

| Source | Discharge |
|---|---|
| #238 and plan O1, F5 | T1 and T2 below, generated fixtures and pinned external reproduction |
| O2 and F1, F3, F4 | D1–D3, T3–T5, source and inventory guards |
| O3 and earlier alias proof contract | T2 target bytes and invalidation |
| O4, F2 and plan sections 5, 8, 9 | T6 delivery, review, verification and evidence |
| Plan section 10 and record 001 | Answer both questions in the close sweep |

## 4. Standing rules

- **A script change comes with a test**. Test authorized_exclusions via workflow_scope and workflow-check, observing the original failure before editing the reader.
- **The plugins are rebuilt, and released under a new version**. Run release_plugins.py bump and compare built exports with origin/main. Publication stays separate.
- **A wording change says what prompted it**. The old blanket refusal in build.md would tell the reporter to remove a safe link.
- **Shared skills stay general**. Use the shared milestone layout, arbitrary target and archive names, and existing approval format.
- **Both agents read the same file**. Check both plugin copies with the same paired acceptance and refusal cases and retain offline parity.
- **Captures on the site are real output**. No capture is replaced.
- **The page that describes it is updated too**. Correct docs/components.html alongside skills/components/references/build.md.

Incremental, application first, decision planning-archive-overlap. Use
components_index.authorized_exclusions as sole consumer of the structural
overlap rule. Its inputs are verified path relationships, existing typed
scope row, root list and link metadata. No new Boolean input, model or
public policy setting. Check the actual diff for unmodeled decisions.
The baseline reader printed unsafe_path .planning with the link and
returned the application module without it. Reach the first paired
comparison within one hour of implementation.

## 5. Goal

Both installed readers exit 0 and return Ready with the same greeting
modules for the approved linked and unlinked fixture. Continue to refuse
unsafe overlaps and invalid authority with exit 2. Retargeting requires
verification again, exit 3 until then.

## 6. Design

| Capability | Searches | Decision |
|---|---|---|
| Canonical scope and proof | directory aliases approved scope exclusions, canonical source census verification proof | Adapt components.index and reuse directory_aliases, safe_index_path, overlaps and workflow_scope. |
| Checks in both deliveries | Same two searches, git grep for test_workflow_directory_alias and inventory pins | Reuse index_fixture, inspect_fixture and alias_reader in tests/test_tools.py. |

In skills/components/scripts/components_index.py pass the already validated
source directories from workflow_scope to authorized_exclusions as keyword
argument source_roots. Keep existing entry and refresh call signatures.
For each alias reject an overlapping link. For an overlapping target allow
only D1–D3. Continue to check every other alias before the existing member,
module, catalog, ruling and inventory checks. No new traversal or authority.
Keep the public rule in build.md. Human-maintained parity inputs include
the build guide digest, CI and release runner pins when they change.
Regenerate the component pages, verification, plugin trees and scope pins.
Do not change unrelated settings or exclusions.

## 7. Decisions

Delegated on 2026-12-21 for every harvest row.

- D1. Require a verified root .planning link. The canonical archive must be a directory beneath target/milestones/NAME with at least one more path segment. Preserve refusal for another alias covering the same archive.
- D2. Reject a path-only pin and any archive equal to, above or below a configured source root. Keep indexed-module protection. Test with a shell file so module membership cannot mask the root check.
- D3. The exception changes only the overlap check. Existing approval, ruling, content inventory and stale-proof checks remain authoritative. Explicit scope-refresh may repair stale inventories only under its existing contract.

## 8. Tests

| Case | Expected observation |
|---|---|
| T1 | Replay issue #238 on beast-3. Both lines return the same single application path. |
| T2 | Create mixed archives in tmp_path beside the greeting fixture. Compare modules, positive and negative search, proof and approval for both plugins. Retarget unstaged, staged and reverified. Expect unsafe_path, stale_proof then Ready. |
| T3 | Missing approval, stale inventory, altered ruling and sibling source hold without replacing proof. Explicit refresh retains the boundary. |
| T4 | Reject paths-only, non-planning alias, phases layout, shallow and file exclusions, second overlapping alias and source-root overlaps in both directions and equality. |
| T5 | Run workflow_directory_alias and workflow_index_verification plus scope_pin, scope_refresh and scope_approval per dvt-close. Existing vendor, link and catalog controls stay effective. |
| T6 | Run the plan's build, parity, index, staged and range commands on beast-3. Recheck changed entries, reachability and the named decision. Obtain independent diff and close reviews. |

## 9. Out of scope

No new workflow path resolution, schema change, GND project edit, full suite,
publication, comparison run or change to #247. No trials policy was selected.

## 10. Size

dvt-estimate {"source":[8,35],"tests":[88,190],"fixtures":[0,0],"generated":[30,600]}

## 11. Approval instrument

Use the spec and narrated T1–T6 cases. The existing committed greeting
corpus and prior alias refusal cases supply the stable examples. Generate
new Git metadata in disposable repositories so fixture files do not
themselves need exclusions. No separate spec review. Retain the three
remaining review calls, with one reserved for close.
