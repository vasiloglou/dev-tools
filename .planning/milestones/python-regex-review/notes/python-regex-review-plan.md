# Independent review of Python regex changes

**Status · 2026-12-15 · Evidence lane, draft.** Gemini 4 Neon High via agy requested changes on SHA-256 `ee54375fdb09d7fe99afb093cea065cd3c8242badf36a346ecd07aeca020c87b`. This draft addresses the [three findings](reviews/plan-r2/FINDINGS.md). The owner requested no further reviews. The final changes have no independent opinion. The [plan gate](../README.md#change-awaiting-the-plan-gate) remains pending. No phase has started.

**Goal.** An owner can tell when a change adds a Python regex and also edits the test inventory that would accept it. Only an independent decision can clear the finding.

**First example.** In a disposable linked worktree with the guard enabled, stage a new `re.compile(r"\bexample\b")` inside `src/parser.py` function `parse` and add its signature to `tests/test_patterns.py`. The inventory test exits 0. Run the delivered `check.py --staged`. Expect exit 1, the location in `parse`, the operation and the changed inventory path. Removing both changes restores exit 0. Reserve the first 60 minutes of phase 1 implementation for this demonstration. At the first focused run or time limit report the result and elapsed time. Hold phase 2 until the example works.

**Completion** requires C1 and C2 in order, both installed providers and sync evidence, the integrated gates in §9, the question sweep, independent close review and a separate owner ruling and close record.

dvt-mvp {"version":1,"outcome":"Expose self-approval in a linked worktree","core":["phase-1"],"requirement":"MVP","command":"uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_commit_checks.py::test_regex_review_staged_inventory -q","expected":"Inventory test exits 0, staged check exits 1 naming src/parser.py, parse, line, compile and tests/test_patterns.py, restored index exits 0","checkpoint":"First focused run or 60 minutes of phase 1 implementation"}
dvt-plan-review {"driver":"codex","decision":"owner selected","rounds":[1,2],"budget":2,"stop":"Stop after native round 2, the final owner-authorized extension. No further dispatch."}
dvt-close {"phases":["phase-1","phase-2","phase-3","phase-4"],"questions":["Which pattern changes can static analysis miss?","Which evidence distinguishes a working checkout from an installed release?"],"requirements":{"exit":"uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_commit_checks.py tests/test_commit_install.py -k regex_review -q","parity":"bash devtools/ci_local.sh parity"},"slow":{"command":"uv run --no-project --python 3.11 --with pytest python -m pytest tests -q","trigger":"milestone close on beast-3","reason":"Run the full local suite once at close with pinned GND"}}

## 0. Binding design rules

| Rule | Failure prevented | Each spec identifies |
|---|---|---|
| Separate decisions from candidates | An inventory or policy edit approves itself | Trusted inputs, consumer and a same-PR negative control |
| Compare source structurally | Moving a line produces noise or a second copy disappears | Python AST reader, identity, counts and limits |
| Name the running checker | A current plugin conceals a stale bundle | Actual dispatch path, required capability and failing fixture |
| Preserve opt-in | Upgrading changes unrelated gates | Unselected behavior and compatibility cases |

Discharge the seven [standing design rules](../../../../.devtools/project.md#standing-design-rules) and the [plugin contribution rule](../../../../CONTRIBUTING.md#every-feature-ships-in-both-plugins) by name in each spec. Use fictional inputs. Keep consumer Python and inventory files as data.

## 1. Scope, sources and authority

The owner selected planning in the evidence lane for [#173](https://github.com/vasiloglou/dev-tools/issues/173). The reported downstream run saw a successful hook, skipped project rules and six rules with zero new violations on explicit invocation. This is reported evidence. Reproduce the behavior in a public fixture without assuming the downstream configuration.

Baseline `31a88c748421527cfab973edaedd1bf3bc7d737a` on main. The [roadmap](../../../ROADMAP.md) assigns no prerequisite. [Held by checks, phase 6](../../held-by-checks/009-phase-6.md#refuted-premises) distinguishes clone state from history. Its [close](../../held-by-checks/010-close.md#question-sweep-and-residuals) preserves the limits of passive inspection. [Consumer readiness](../../consumer-readiness/008-close.md#boundary) leaves live activation to the owner. [Structured Prove parsing](../../structured-prove-parsing/006-close.md#open-questions) closed its bounded parser work. No prior approval, exception or open question transfers.

| ID | Source and observed evidence | Obligation | Phase and proof |
|---|---|---|---|
| O1 | #173 criteria 1–2. `components.index` reads imports. `components.reach` tracks bindings. The Prove audit tests specific aliases. No dedicated regex component surfaced. | Select paths and compare resolved calls with multiplicity | 1 · MVP, CALLS |
| O2 | #173 criteria 3–4. `commits.check` supplies staged snapshots and cumulative comparisons. `python_contracts.py` checks target drift. | Separate policy, approvals and inventory evidence across both views | 1 · HISTORY |
| O3 | #173 criterion 5. `commits.install` resolves delivery. The managed hook runs its adjacent checker. | Identify actual dispatch and require a usable checker | 2 · HOOK |
| O4 | #173 criterion 6. `check_view` invokes `components.rules` with `--base` when selected. | Explain coverage and demonstrate a failing control | 2 · GUIDE |
| O5 | Project gates and CONTRIBUTING.md installed behavior. `plugins.build` and `plugins.parity` own the exports and checks. | Ship the comparison through both workflows | 1 · SHIP |
| O6 | Same gates. `plugins.release` and `sync.copies` own release and sync. | Ship diagnostics in both workflows and preserve upgrades | 2 · SHIP |

The index covered 48 of 48 modules. Only `cleanup.scan` had an older description. Reuse Git views and delivery checks. Evaluate import helpers against the local scope cases before relying on them. No existing advisory query establishes owner approval.

## 2. Contract proposal and product behavior

**Authority.** The owner selects guarded Python roots, inventory files and decisions in a versioned policy under `.devtools/` on the protected integration target. Install a capable checker before activation. Keep the owner’s staged target binding outside the checkout, scoped to repository and project prefix. Resolve it for each linked worktree. Pin the owner-approved, fully qualified integration ref in trusted setup. Refresh it before protected use. Require exact ref identity and reject the feature branch itself, HEAD, ambiguous names and mutable aliases. In the hook, recheck the binding against that independent selection on every invocation. For `--range BASE..TIP`, trusted CI supplies BASE independently. Pin the resolved target commit once per invocation.

**Staged selection.** Phase 1 must test each row, including a fresh clone and a checkout updated after activation. Policy presence includes invalid files. Any inspection error exits 2 with a remedy.

| Local target | Policy in HEAD or selected index | Staged action |
|---|---|---|
| Missing, no enrollment | Neither | 0, unselected locally. No claim about remote protection. |
| Missing, no enrollment | Either or both | 2, bind the trusted target before checking, even for proposed setup |
| Broken or mismatched binding, or enrollment missing its required target | Any | 2, restore the binding |
| Resolved and matched to the trusted selection | Any | Apply the common comparison below, even if the candidate removed its policy |

A standalone hook cannot detect protection when all local signs are absent. Protected projects require a separate trusted preflight against the owner-supplied target before local use (§9) and an independent CI range check. Neither may infer opt-out from the checkout.

**Common comparison.** Require a unique merge base M of the pinned target T and HEAD (staged, subject to the pending merge rule below) or TIP (range). Missing or non-unique M exits 2 when protection or policy is indicated. Preserve legacy checks when no policy or enrollment is present. Compare policy blobs at M and T, including absence. A difference exits 2 with instructions to reconcile and rerun. Candidate policy edits never affect this comparison. If both lack policy, exit 0 with pending activation for a policy in the candidate tree, otherwise unselected. If both have identical valid policy, apply it even to a candidate that edits or deletes it. Keep existing behavior for unrelated unselected projects, including those using `project_rules` alone.

Compare calls at M with the actual index tree or TIP. A reverted call leaves no net new obligation. Inventory edits alone are informational while all required files remain readable. They never grant authority.

**Inventory attribution.** Report net entry changes from M and retain earlier edits even if reverted. Walk candidate commits outside T’s ancestry. Compare a non-merge with its parent (empty tree for a root). Compare a merge with its own merge base with T when unique. Count a retained old entry against an incoming target update. Clean inheritance adds no notice. For a pending merge, use the selected index and all pending parents as a virtual tip when deriving M and walking history.

**Multiple bases at an earlier merge.** Keep M as the sole policy and call baseline. For inventory only, consider all best common ancestors of the earlier merge and T. If their entries agree, use that entry. Otherwise, among commits reachable from those bases, take the last changes to that path on each line of history. A change differs from at least one parent, including creation or deletion. Discard any change that is an ancestor of another retained change. Compare by ancestry, never by date or parent order. If the remaining entries agree, compare the historical merge to that value. If they disagree, disclose the path and conflicting bases as uncertain attribution without assigning an edit to the author. Preserve all other evidence. Multiple historical bases alone never force exit 2. Missing history or unreadable required objects still do under protection.

**Call identity.** Cover standard-library `re` pattern-taking functions including compile, match, fullmatch, search, split, findall, finditer, sub and subn. Resolve module and direct imports with aliases and respect local shadowing. Compare counts by project-relative path, qualified enclosing symbol, resolved operation, pattern and flags. Normalize positional and keyword arguments and literal spellings. Report each excess occurrence with line and column. A pure line move is neutral. A new copy, changed literal or flag, or move across symbols or files is reviewable. For dynamic expressions compare structural syntax and label unresolved values. An unchanged expression can hide a changed runtime value. Do not infer runtime equivalence.

**Owner decision.** For a legitimate flat-token grammar the owner first lands a separate decision on the protected target. Bind it to the exact call identity, maximum total count including existing occurrences, rationale, owner and review reference. Reconcile the branch with that target and rerun. Show the matched reference. A declaration on the candidate or a copied signature cannot clear another call. A ceiling of one cannot authorize a second copy after the first lands. Trust comes from the project's protected target and its review process. The checker cannot authenticate a name typed into a file.

**Checker exits.** The trusted `check.py` reports 0 for clean, approved, pending or unselected, 1 for outstanding calls and 2 for unavailable evaluation. Name the input and remedy for unsupported or invalid trusted policy, unavailable evaluator, unresolved required ancestry, missing inventory or unreadable guarded input. Run this comparison before project commands. Keep the existing command rules. Report each raw exit and the regex result separately. Normalize project exits other than 0 or 1 to 2, honor applicable project-command overrides only for their own exit 1, and return the maximum effective status. External readiness has its own exits in §9. A legacy bundle need not recognize this policy.

## 3. Dependencies and artifact homes

Phase 1 starts from the baseline after the plan and spec rulings. Its core includes a real checker, protected target selection and the minimum delivery needed to try it. Phase 2 depends on the verified phase 1 record and uses its fixtures to test the installation. Diagnostics cannot substitute for the working refusal.

Keep the implementation in shared `skills/commit-checks/` and use component readers only where available in all deliveries. Keep tests under `tests/`. Keep specs, review rounds and numbered records in this milestone. Store local target selection outside the candidate tree. Respect linked checkout roots, subproject prefixes and Git's selected index. The phase 1 spec must pin the policy format, target setup and failure cases before fixture approval.

## 4. Phases and acceptance criteria

### Phase 1

**C1 · Review new calls from a trusted baseline.** First prove the example through the public staged command. Extend that same comparison to the real pre-commit hook and cumulative range. Test §2 selection and §9 phase 1 cases. Require the same call verdict for equivalent trees and trusted inputs. Include a working approval, a second copy after integration and an attempted same-branch approval. Ship the checker, target setup, scope limits and command guidance together. Retain dynamic-value limits in the record.

dvt-obligation {"id":"O1","producer":"phase-1","consumer":"phase-1"}
dvt-obligation {"id":"O2","producer":"phase-1","consumer":"phase-1"}
dvt-obligation {"id":"O5","producer":"phase-1","consumer":"phase-1"}

### Phase 2

**C2 · Show what Git actually checks.** After C1, extend trusted installation diagnostics and readiness for managed and manual dispatch. Distinguish the inspecting release, resolved hook and bundled checker path and identity, selected policy, project-rule coverage and regex selection. Distinguish what the inspector sees from what a real run evaluated. Label unknowns. Demonstrate an outdated bundle with a current plugin, repair in a disposable clone, and run the documented negative control. Preserve prior unselected results and the distinction between inspection and execution.

dvt-obligation {"id":"O3","producer":"phase-2","consumer":"phase-2"}
dvt-obligation {"id":"O4","producer":"phase-2","consumer":"phase-2"}
dvt-obligation {"id":"O6","producer":"phase-2","consumer":"phase-2"}

## 5. Documentation, skills and compatibility

| Phase | Surfaces and checks |
|---|---|
| 1 | Update `skills/commit-checks/SKILL.md`, `docs/rules.html` and `docs/adopt.html` for selection, shared hook and range semantics, owner decisions and unsupported cases. Exercise the installer runtime list, sync destinations, previous-release upgrade and trusted PR invocation. |
| 2 | Update those instructions for doctor, readiness, recovery and the failing example. Check feature report consumers, hand-off doctor, upgrade advice and existing manual hooks. Preserve existing report fields and feature choices. Exercise both clients. |
| Both | Review `devtools/plugin_inventory.json`, `tests/fixtures/plugin-parity/cells.json`, `devtools/plugin_parity.py`, `devtools/ci_local.sh` and `devtools/release_plugins.py` together. Check catalog, runner, workflow and document pins where affected. Regenerate exports from source. Use captures from real runs. |

## 6. Risks and required controls

- **Circular trust.** Run the required PR comparison from an independently supplied capable release or protected checkout. The reachability condition in `.github/workflows/gates.yml` alone cannot establish this for a regex-only consumer. Test a candidate that removes its policy and replaces its checker. Run the protected comparison before any project commands and preserve its exit through the existing checks.
- **Absent hook.** A missing hook cannot report its own absence. Require an external trusted readiness check before protected use and an independent range gate in CI. Check the hook's actual target against known release bytes or an equivalent trusted capability check. A version string alone proves nothing. Never execute an unknown bundle for diagnosis.
- **False confidence.** Separate configured component rules, observed rule results and regex selection. Preserve existing GND behavior. Pin each control's expected output and exit. A runner that skips a required fixture must fail verification.
- **Wrong view.** Exercise alternate indexes, unstaged reversals, mixed commits, scope changes, merge histories, duplicate calls and misleading shadowed names. Treat invalid or ambiguous protected inputs explicitly.

## 7. Out of scope

No blanket regex prohibition, automatic grammar verdict, execution of consumer code by the scanner, general data-flow analysis, third-party pattern engines, or inference through arbitrary wrappers and reflection. No changes to live consumer policies, hook installation, branch protection, private audits or dev-tools' own selection. No release or GitHub action is implied.

## 8. Execution, approval and review

Codex drives planning under released `dvtm` 0.2.45 with manual gates. The [first agy answer](review-history/plan-r1/review.md) used numeric IDs outside native numbering. Two native rounds followed, including the owner’s one-round extension. Retain the [history](../README.md#plan-review-history), classifications before repair, dispositions and measurements. No more plan reviews. Only the owner can rule on the plan and account for the changes since the last reviewed digest.

Each phase needs admission, hook readiness, component searches and reuse decision, harvested spec, owner gate, tests first, implementation, focused verification, independent diff review, refactoring review and a numbered record. Propose corpus-first approval for exits and validation. Bind the driver, commands and slow cadence at each spec gate. Require private token capture with arm, fresh driver entry and matching completed-run evidence for each phase. Missing observations block advancement. Do not carry earlier waivers forward. Record actual cost and questions before detailing phase 2.

## 9. Verification and close

Use beast-3 over SSH for focused tests with Python 3.11 and pinned GND where required. Record commands, exits, counts and skips. Require exit 0 from each test selection with every required case executed. The exits below are the commands under test in otherwise clean fixtures.

**Phase 1 · MVP, CALLS, HISTORY.** Author and run the exact MVP node, then all `regex_review` cases in `tests/test_commit_checks.py`. Exercise §2 and this matrix through staged and cumulative checks in a linked worktree wherever both apply. Include direct imports, aliases and canonical imports. Preserve refused commits in disposable histories. Test Git’s hook refusal separately from checker exits.

| Case | Required observation |
|---|---|
| Unchanged, line move, unrelated edit, shadowed name or deleted source | 0, no new call |
| New, duplicated or changed pattern, flags or move across files or symbols | 1, exact path, symbol, operation, location and count |
| Same-change inventory expansion with a new call | 1, both paths despite the green inventory test |
| Call and inventory in separate commits, either order | Call alone 1, inventory alone 0 with notice, both 1 naming both paths even in the second staged view |
| Inventory edit reverted with a new call retained, including via merge | 1, still disclose the inventory path. Revert the call too for 0 with notice. |
| Target alone changes inventory | Clean merge in either parent order, including synthetic PR merge, adds no notice. Keeping the old entry instead must disclose the path. Test pending and committed merges. |
| Stacked branches with multiple historical bases | Reproduce the [G and G2 history](reviews/plan-r2/FINDINGS.md#driver-checks). G as tip against T2 exits 2. Pending or committed G2 exits 0 without an inventory notice. The only latest shared inventory change is T1. |
| Historical merge variants | Keeping V0 at G then restoring V1 at G2 still reports the path. Exercise equal base entries and incomparable conflicting changes. The latter disclose uncertainty. With no new calls each exits 0. An uncovered call still exits 1. |
| Target adds matching decision after divergence | 2 for drift, then 0 after reconciliation with reference and inventory edit visible. A second copy above the ceiling exits 1. |
| Candidate-only decision, wrong scope or policy removal plus replacement checker | With each variant a new uncovered call still exits 1 via the trusted runner. Policy-only edits or removal with no new calls exit 0 under unchanged target rules. |
| Unselected target with proposed policy, or component rules alone | 0 pending or unselected respectively. With guard enabled and component rules off, a new call exits 1. |
| Alternate index containing a new call under a nested project, unstaged reversal | 1 for that index and committed equivalent. A clean selected index ignores unstaged additions and exits 0. |
| No unique tip base M under protection, unsupported schema, missing evaluator, failed source read or missing or deleted mandatory inventory | 2 with remedy. Exercise each separately. |
| Later project command without override | For regex results 0, 1 and 2 observe that result first. Command exit 1 gives totals 1, 1 and 2 respectively. Each of 2, 5 and 127 gives three totals of 2. Assert both diagnostics. |
| Same command with a valid scoped override | For regex results 0, 1 and 2, command exit 1 gives totals 0, 1 and 2 respectively. Each of 2, 5 and 127 gives three totals of 2. Assert both diagnostics and show the applied override only for command exit 1. |

**Phase 2 · HOOK, GUIDE.** Run the integrated `exit` selection above. Exercise trusted `install.py --phase-readiness --target REF` against the real checkout. Determine protection from the supplied target independently of local setup. Inspection failures, including an unreadable input, invalid trusted policy or unresolved supplied target, exit 2. A readable but unusable local configuration exits 1 with recovery advice.

| Checkout with otherwise healthy dispatch | Readiness and staged expectations |
|---|---|
| Any local enrollment or binding, with or without target policy | Require the same canonical ref, resolved commit, repository and project prefix. Broken binding, missing required target or any mismatch gives readiness 1 and staged 2 against the same trusted selection. Test each field independently. |
| Unselected target, local binding to a different protected ref, no policy in HEAD or index | 1 and 2. After binding the correct target, both exit 0, unselected. |
| Unselected target, proposed policy in HEAD or index | Test absent binding and a sibling feature ref sharing the target commit. Both give 1 and 2. Bind the correct ref for readiness 0 and staged 0 pending activation. |
| Protected target, no enrollment | Readiness 1 even when policy is absent locally. Assert the staged distinction in §2. |
| Protected target, candidate ref bound at the same commit | 1 and 2. Advancing that ref with a policy edit cannot authorize the next staged call. |
| Unselected target, no enrollment or binding and no local policy | Preserve existing behavior. A healthy hook gives readiness 0 and staged selection is unselected. |

Under protection require readiness 1 for a missing hook, stale bundle or unverifiable manual dispatch. Pair a current plugin with a known old hook observed separately to exit 0. Confirm inspection never executes that hook. Require 0 for correctly bound managed dispatch or verified manual dispatch to known capable bytes. For manual dispatch require a reviewed launcher with unconditional status propagation. Test the same manual hook with the expected line but unverified control flow (0 in the unselected compatibility case, 1 protected) and a missing hook (1 in either case).

Compare source-only and installed-plugin checkouts with identical working dispatch (both 0), then remove dispatch with the release still installed (1). Assert release or source identity, hook path, bundled checker identity, rule selection and unknowns separately. Follow the published example in a fresh linked checkout. Capture refusal and correction. Select affected upgrade, sync and report callers in the spec.

**Both phases · SHIP.** Use [project gates](../../../../.devtools/project.md#gates) for build, merge-base parity, isolated behavior with success and refusal mutations, strict and changed index, staged and range checks and applicable reachability evidence. Bump and regenerate with skill changes. Recheck previous-release upgrade and relevant focused suites. Exact new fixture selectors beyond the declared commands remain for the specs.

**Close.** Replay integrated requirements on the final candidate, record input revisions and outputs, and run the slow suite once on beast-3. Check required GitHub results when available. The hosted matrix follows the numbered close on main. Sweep both declared questions and every phase question with evidence or owner and destination. Retain verification, a distinct independent close review and the owner's separate close ruling.

## 10. Owner decisions and open questions

| Decision | Proposal awaiting ruling |
|---|---|
| Plan gate | Two required phases, manual approval, trusted integration target and an exact owner decision landed separately. |
| Phase 1 owner gate | Ratify policy schema, supported signatures, dynamic-expression limits, binding of the local target and handling of policy changes. Which pattern changes can static analysis miss? |
| Phase 2 owner gate | Ratify compatibility of diagnostics and required preflight. Which evidence distinguishes a working checkout from an installed release? |

The owner authorized planning and local commits. Plan review has stopped. Implementation remains pending the plan ruling, execution request and phase 1 owner gate.

## Integration amendment for PR 182

The owner delegated a third phase for main at 993c0a21, the tested correction in 843f71df and the close findings in 428da021. Both earlier phases retain their original scope and measured evidence. The two-phase sequence and earlier candidate as a final delivery are superseded. Keep the detector unchanged. No further plan review.

dvt-obligation {"id":"O7","producer":"phase-3","consumer":"phase-3"}

Phase 3 integrates the current plugin release line and preserves batched parity probes, upgrade history, delivery checks and the targeted feature mutation. Verify generation, exports, parity, index, reach and range on beast-3. Recheck both integrated requirements and the full suite on the integrated candidate, accounting for all skips. Include the first close findings and remaining detection limits in the sweep. Retain the delegated close ruling only after verification. The owner authorizes draft PR 182 and its updates. Merge into main and publication of a release remain owner actions.

## Integration repair after the full run

The integration authorization continues through close. Main advanced to 020fde87 during phase 3. Its new review helper and pins are synchronized at cdf8e6ac. The earlier records and approvals remain intact. Phase 3 remains verified for its selections. The full run refuted the assumption that the upgrade catalog and paired counts still matched. Preserve that exit 1. Supersede phase 3 as the terminal candidate.

dvt-obligation {"id":"O8","producer":"phase-4","consumer":"phase-4"}

Phase 4 covers the two existing provider checks and upgrade compatibility for the exact 0.2.45 governed script. Retain refusal of edited content. Change no detector logic. Replay both upgrade paths and inventory checks, release and build gates, and all failed cases on beast-3. Keep agy scratch outside project or home configuration. The two full runs already exercised the suite. For this repair, retain the raw results and require exit 0 for all failed nodes and affected selections on the repaired candidate. No clean full-suite claim. Recheck the integrated exit and parity commands, accounting for skipped cases and retained residuals in the final sweep. Keep the same review and capture scope, with no release or merge to main.
