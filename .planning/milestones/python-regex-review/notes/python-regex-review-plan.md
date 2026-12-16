# Independent review of Python regex changes

**Status · 2026-12-15 · Evidence lane, draft.** No review has run yet. The released workflow requires a committed draft and reviewer authorization first. The plan gate is pending. No phase has started.

**Goal.** An owner can tell when a change adds a Python regex and also edits the test inventory that would accept it. Only an independent decision can clear the finding.

**First example.** In a disposable linked worktree with the guard enabled, stage a new `re.compile(r"\bexample\b")` inside `src/parser.py` function `parse` and add its signature to `tests/test_patterns.py`. The inventory test exits 0. Run the delivered `check.py --staged`. Expect exit 1, the location in `parse`, the operation and the changed inventory path. Removing both changes restores exit 0. Reserve the first 60 minutes of phase 1 implementation for this demonstration. At the first focused run or time limit report the result and elapsed time. Hold phase 2 until the example works.

**Completion** requires C1 and C2 in order, both installed providers and sync evidence, the integrated gates in §9, the question sweep, independent close review and a separate owner ruling and close record.

dvt-mvp {"version":1,"outcome":"Expose self-approval in a linked worktree","core":["phase-1"],"requirement":"MVP","command":"uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_commit_checks.py::test_regex_review_staged_inventory -q","expected":"Inventory test exits 0, staged check exits 1 naming src/parser.py, parse, line, compile and tests/test_patterns.py, restored index exits 0","checkpoint":"First focused run or 60 minutes of phase 1 implementation"}
dvt-plan-review {"driver":"codex"}
dvt-close {"phases":["phase-1","phase-2"],"questions":["Which pattern changes can static analysis miss?","Which evidence distinguishes a working checkout from an installed release?"],"requirements":{"exit":"uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_commit_checks.py tests/test_commit_install.py -k regex_review -q","parity":"bash devtools/ci_local.sh parity"},"slow":{"command":"uv run --no-project --python 3.11 --with pytest python -m pytest tests -q","trigger":"milestone close on beast-3","reason":"Run the full local suite once at close with pinned GND"}}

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

| Source and observed evidence | Proposed obligation | Phase and proof |
|---|---|---|
| #173 criteria 1–2. `components.index` reads imports and `components.reach` tracks bindings in `python_reach.py`. The Prove audit in `tests/test_phase_trials.py` tests aliases for specific readers. Index search for regex found no dedicated component. | O1 Select paths and compare resolved calls with multiplicity | 1 · MVP, CALLS |
| #173 criteria 3–4. `commits.check` in `skills/commit-checks/scripts/check.py` supplies staged snapshots and cumulative comparisons in `main`. `python_contracts.py` checks target drift. | O2 Keep policy, approvals and inventory evidence separate across both views | 1 · HISTORY |
| #173 criterion 5. `commits.install` in `install.py` resolves delivery and reports hook readiness. The managed hook executes its adjacent checker. | O3 Identify effective enforcement and require a usable checker | 2 · HOOK |
| #173 criterion 6. `check_view` invokes `components.rules` with `--base` when selected. `rules_check.py check` judges configured facts. | O4 Explain coverage and demonstrate a failing control | 2 · GUIDE |
| Project gates, CONTRIBUTING.md installed behavior. `plugins.build`, `plugins.parity`, `plugins.release` and `sync.copies` own delivery. | O5 and O6 Ship each change through both workflows and preserve upgrades | 1 and 2 respectively · SHIP |

The index covered 48 of 48 modules. Only `cleanup.scan` had an older description. Reuse Git views and delivery checks. Evaluate import helpers against the local scope cases before relying on them. No existing advisory query establishes owner approval.

## 2. Contract proposal and product behavior

**Selection.** Use a separate, versioned project policy under `.devtools/` listing guarded Python roots, reviewed inventory files and bounded owner decisions. An owner enables it on the integration branch after installing a capable checker. Keep enabled policy authoritative until a separate owner change on that branch. Candidate policy edits cannot change their own verdict. Report candidate-only setup as pending activation. A project without selection keeps existing outcomes, including with `project_rules` enabled.

**Comparison.** Resolve a trusted integration target from owner-controlled local setup for the hook and from BASE for `--range BASE..TIP`. Pin the target commit once per invocation. Record required local enrollment outside the checkout so removing a policy on the branch cannot look like opting out. Use the unique merge base with HEAD or TIP for the source baseline and require the protected policy to agree with the target. Reconcile drift before judging. Compare the baseline with the actual index tree or TIP. Never use a feature-branch parent as the decision source. Preserve existing parent checks. Identify inventory edits anywhere in the proposed history, including edits preceding the call, and include staged changes. Flag coincident edits even when approved. Inventory contents never confer authority. A standalone edit is informational. A reverted call leaves no net new pattern obligation.

**Call identity.** Cover standard-library `re` pattern-taking functions including compile, match, fullmatch, search, split, findall, finditer, sub and subn. Resolve module and direct imports with aliases and respect local shadowing. Compare counts by project-relative path, qualified enclosing symbol, resolved operation, pattern and flags. Normalize positional and keyword arguments and literal spellings. Report each excess occurrence with line and column. A pure line move is neutral. A new copy, changed literal or flag, or move across symbols or files is reviewable. For dynamic expressions compare structural syntax and label unresolved values. An unchanged expression can hide a changed runtime value. Do not infer runtime equivalence.

**Owner decision.** For a legitimate flat-token grammar the owner first lands a separate decision on the protected target. Bind it to the exact call identity, maximum total count including existing occurrences, rationale, owner and review reference. Reconcile the branch with that target and rerun. Show the matched reference. A declaration on the candidate or a copied signature cannot clear another call. A ceiling of one cannot authorize a second copy after the first lands. Trust comes from the project's protected target and its review process. The checker cannot authenticate a name typed into a file.

**Results.** Exit 0 for clean, fully covered or unselected checks with distinct messages, 1 for outstanding findings, 2 for unavailable required evaluation. Preserve unrelated failures. Required evaluation names the affected input and remedy on missing target binding, ambiguous ancestry, invalid policy, missing required inventory, unreadable guarded source or stale enforcement. The spec must distinguish a legitimate source deletion from a failed read.

## 3. Dependencies and artifact homes

Phase 1 starts from the baseline after the plan and spec rulings. Its core includes a real checker, protected target selection and the minimum delivery needed to try it. Phase 2 depends on the verified phase 1 record and uses its fixtures to test the installation. Diagnostics cannot substitute for the working refusal.

Keep the implementation in shared `skills/commit-checks/` and use component readers only where available in all deliveries. Keep tests under `tests/`. Keep specs, review rounds and numbered records in this milestone. Store local target selection outside the candidate tree. Respect linked checkout roots, subproject prefixes and Git's selected index. The phase 1 spec must pin the policy format, target setup and failure cases before fixture approval.

## 4. Phases and acceptance criteria

### Phase 1

**C1 · Review new calls from a trusted baseline.** First prove the example through the public staged command. Extend that same comparison to the real pre-commit hook and cumulative range. Require the §9 matrix with the same decision for equivalent staged and committed trees. Include a working approval, a second copy after integration and an attempted same-branch approval. Ship the checker, target setup, scope limits and command guidance together. Retain dynamic-value limits in the record.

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

Use released `dvtm` 0.2.45, manual gates and the project's `review_tool.py`. Commit the draft with permission. One authorized independent Claude Code round with `--subject plan` precedes the plan gate. Retain the brief, verbatim answer, classifications before repair, dispositions, growth measurements and any digest delta. Additional rounds require an owner budget and stop rule. Record the ruling by path and digest only when given.

Each phase needs admission, hook readiness, component searches and reuse decision, harvested spec, owner gate, tests first, implementation, focused verification, independent diff review, refactoring review and a numbered record. Propose corpus-first approval for exits and validation. Bind the driver, commands and slow cadence at each spec gate. Require private token capture with arm, fresh driver entry and matching completed-run evidence for each phase. Missing observations block advancement. Do not carry earlier waivers forward. Record actual cost and questions before detailing phase 2.

## 9. Verification and close

The MVP node and `regex_review` cases are proposed tests to author. Run focused checks on beast-3 via SSH with Python 3.11 and pinned GND where required. Record commands, exits, executed counts and skips. Require exit 0 from the assertions and no skipped required case. The following exits refer to the checker in an otherwise clean fixture.

| Linked worktree case | Staged and cumulative expected result |
|---|---|
| Unchanged, line-only move, unrelated file or shadowed non-regex call | 0, no new call |
| New call, changed pattern or flags, additional duplicate | 1, exact path, symbol, operation, location and count |
| Same-change inventory expansion with a new call | 1, both paths visible despite the green inventory test |
| Call and inventory in separate commits, either order | 1 with both paths once both are present, including the second staged view over a committed first change |
| Matching prior decision on target, branch reconciled | 0, matched reference and any inventory change visible |
| Candidate-only decision or wrong scope on a protected base | 1, outstanding call remains |
| Required evaluation unavailable | 2 with affected input and recovery action |

**Phase 1 · MVP, CALLS, HISTORY.** Run the exact MVP command above, then the proposed `regex_review` selection in `tests/test_commit_checks.py`. Assert the matrix for canonical imports, aliases and direct imports. Use disposable history construction to preserve refused commits for range tests. Check Git's actual hook refusal separately from the checker exit. Include an unselected control with component rules enabled and an enabled control with component rules off.

**Phase 2 · HOOK, GUIDE.** Run the integrated `exit` selection above. Assert named plugin and checker identities, effective coverage and recovery for missing, stale, current and unselected installations. Preserve readiness exit 1 for an unusable hook and 2 for inspection errors. Show a required preflight refusal even if an old hook reports success. In a fresh linked worktree follow the published example through refusal and correction. Capture both results. Select affected upgrade, sync and report callers in the spec.

**Both phases · SHIP.** Use [project gates](../../../../.devtools/project.md#gates) for build, merge-base parity, isolated behavior with success and refusal mutations, strict and changed index, staged and range checks and applicable reachability evidence. Bump and regenerate with skill changes. Recheck previous-release upgrade and relevant focused suites. Exact new fixture selectors beyond the declared commands remain for the specs.

**Close.** Replay integrated requirements on the final candidate, record input revisions and outputs, and run the slow suite once on beast-3. Check required GitHub results when available. The hosted matrix follows the numbered close on main. Sweep both declared questions and every phase question with evidence or owner and destination. Retain verification, a distinct independent close review and the owner's separate close ruling.

## 10. Owner decisions and open questions

| Decision | Proposal awaiting ruling |
|---|---|
| Plan gate | Two required phases, manual approval, trusted integration target and an exact owner decision landed separately. |
| Phase 1 owner gate | Ratify policy schema, supported signatures, dynamic-expression limits, binding of the local target and handling of policy changes. Which pattern changes can static analysis miss? |
| Phase 2 owner gate | Ratify compatibility of diagnostics and required preflight. Which evidence distinguishes a working checkout from an installed release? |

The owner's request authorizes planning. Implementation remains pending the plan ruling, execution request and phase 1 owner gate.
