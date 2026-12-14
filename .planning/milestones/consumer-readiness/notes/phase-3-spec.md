# Phase 3 · Record choices and detect drift

Owner-decided (2026-12-14) by delegation under auto=true. No adoption in dev-tools.

## 2. Provenance

Plan §§0–10 at bb213bef. 002-phase-1.md supplies the nine structural rows. 003-phase-2.md at 715b1423 supplies the frozen planning-alias refusal and audit scope. #142 asks how to recognize upgrades when a checkout omitted a dependency. Use dvtm 0.2.14 procedurally. Admission under existing grace and readiness exited 0. Preserve the phase start and public evidence. The two real consumer snapshots remain unchanged.

## 3. Obligations

| Binding source | Obligation | Verification |
|---|---|---|
| §4 P3A, §2, O2, O3 and Q1 | Record dated, scoped feature policy per workflow. Preserve legacy intent and provenance. Resolve unknowns before acknowledging | T1–T3 |
| §4 P3B, O2, sync-reports Q1–Q3 | Compare the actual installed client, package inventory and recorded choices. Detect a moved or previously omitted unit even on a no-op | T4–T5 |
| §4 P3C and migration limits | Keep protected decisions authoritative. Revalidate scope, expiry, older releases, re-enable and interrupted migration | T2–T6 |
| §5 and O10 | Shared source, pinned parity callers, upgrade, adoption and ownership guidance | T7 |
| §6 R1–3 and R7 | No private capture, false effective claims, policy weakening or untested mirror | T2–T7 |
| §9 G3 | “A previously omitted dependency and a newly required feature appear after update. A valid decline survives a repeat. A conflicting or expired one cannot authorize a start. Repeating reconciliation yields no diff.” | T2, T4, T5, T6 |
| Prior boundaries | Distinguish a safe internal planning alias from a symlink escape in the new inspection path. Keep Phase 2 refusal reproducible with its pinned inspector. Live checks and record enforcement belong to Phase 4. | T5 |

## 4. Standing rules

Separate policy from observation with independent decision and delivery states. Preserve existing authority by resolving protected requirements before project choices. Keep private evidence local and exclude settings, prompts and traces. Reuse the existing verifier for facts and route selection. Ship both plugins together.

A script change comes with a test for each added decision, inspection, sync and parity path. The plugins are rebuilt, and released under a new version through bump and build checks, without publication. A wording change says what prompted it through the missed commit-checks dependency. Shared skills stay general by selecting workflow and locations from the consumer. Both agents read the same file with commands verified in each package. Captures on the site are real output or omitted. The page that describes it is updated too in adoption, sync, ownership and upgrade guidance where present.

## 5. Goal

Expose one authoritative inventory and a reusable decision resolver. Require an explicit owner-approved write after preview. Resolve existing valid choices without asking again. Never treat an acknowledgement as evidence of local setup, trust, token use or approval to spend.

## 6. Design

| Searches | Decision |
|---|---|
| sync receipt compare copies / survey omitted unit | Adapt sync.copies unit reporting and desired files, preserving read-only receipt checks. |
| workflow routing settings / feature report delivery | Reuse routing.setup and commits.check for selected client, provider and path evidence. |
| reach upgrade inspect / ownership policy decision | Adapt protected policy and components.ontology semantics. Retain their scopes and provenance. |
| inventory release parity / check project choices | Reuse plugins.release and parity validators. No existing combined dated choice resolver. |

Refresh recorded searches before functions. Ship shared skills/commit-checks/scripts/feature_choices.py or equivalent paired entry. Use a versioned inventory mapping stable feature IDs to workflow applicability, required dependencies and decision revision. Derive package version from the selected package or trusted source. Persist only explicit choices and reconciled versions in .devtools/feature-choices.json, schema 1. Store workflow and per-client scope, feature, decision, owner, ISO date, reason, requirement version and optional expiry. Distinguish current, missing, expired, incompatible and conflicting decisions. Reject duplicate or unknown keys and unsafe paths. Define exact serialized examples in the shared skill. Expose a reusable resolve function taking project, workflow, client, target and release inputs and returning normalized observations, actions and eligibility. Keep it callable without a write for Phase 4.

Provide a JSON preview and opt-in apply. The owner supplies a specific proposal under a stale-preview guard. Acknowledgement follows complete reconciliation, separately per client. Atomic replacement, no partial writes, no change on repeat. Retain legacy sources in place. No uncontrolled shell, remote lookup, consumer executable or private read. Project choices can narrow permission. They cannot lift target or workflow obligations. Mandatory capture for milestone implementation stays pending when declined. Hook exceptions require their existing exact phase scope. Optional trials can be declined. A disabled client is inapplicable. Respect enabled-base reachability and valid ownership modes.

Sync inspection compares desired and actual destinations, receipt and selected workflow dependencies independently of file-action count. Include commit-checks and coders when absent. Read-only legacy sync or upgrade operations never mint acknowledgements. Prefer one actionable command or guided choice. Keep old modes compatible. New decision CLI exits 0 resolved, 1 unresolved and 2 invalid or unsafe. Clearly distinguish an operational live check still owed.

## 7. Decisions

Q1 retains every protected requirement. Activation is explicit in isolated adopters. No automatic policy writes, settings edits, decline synthesis or local workflow adoption. A no-op inspection must disclose drift. Keep the Phase 1 inspector immutable for historical comparisons. Resolve the alias in the new route or a bounded shared path with independent refusal tests for escaping, private, missing and cyclic targets. Do not alter any real consumer.

## 8. Tests and verification selection

| Test | Expected contract |
|---|---|
| T1 | Both workflows, both providers and both harnesses, disabled and mixed clients. Complete scoped choices resolve 0. Missing applicable decisions give 1 and a next action. |
| T2 | Valid optional decline survives replay. Expired, mismatched, conflicting or incompatible choices never give 0. Invalid schema, duplicate keys and unsafe writes give 2 and leave state unchanged. |
| T3 | Legacy decline with provenance retains its actual scope. Missing sync unit and omitted agents grant no exception. Mandatory capture, ownership restrictions, hook exceptions and enabled-base reach retain authority. |
| T4 | Release transition reveals newly required and previously omitted features, including both omitted units, even with no file actions. Stale receipt, moved files and provider changes affect the right client. |
| T5 | Refuse downgrade and stale acknowledgement. Re-enable after decline prompts reconciliation. A safe in-tree planning alias can be inspected, escaping links cannot. |
| T6 | A failed write preserves prior bytes. Restart reconciles atomically. Repeating approved reconciliation yields identical bytes. No automatic journal or settings changes. |
| T7 | Exact copies and documentation in each installation. Mirrored mutation must fail parity. Check inventory, pins, both release callers and empty transitional maps. |

V1 covers T1–T6. V2 checks sync, upgrade, routing and doctor callers. V3–V6 cover T7. V7–V11 check component coverage, staged and committed scope and attribution. Repeat strict changed against the actual phase base and retain cumulative and phase-local reach. Extend the selection when other callers change. Hosted close matrix stays on its existing cadence.

```bash
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_feature_choices.py -q
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_sync.py tests/test_reach_upgrade.py tests/test_workflow_routing_setup.py tests/test_commit_install.py -k 'sync_noop or survey or unit_report or declined or disabled or moved or upgrade_inspect or feature_corpus or r2_skill_links or planning_alias' -q
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py tests/test_plugins.py tests/test_release_plugins.py tests/test_ci_local.py -k 'choice or feature_inventory or audit or scripts_are_copied or paired_catalog or parity_behavior or parity_wiring or parity_job or parity_release_refusal' -q
uv run --no-project --python 3.11 python devtools/build_plugins.py --check
uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base "$(git merge-base origin/main HEAD)"
bash devtools/ci_local.sh parity
uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict
uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base origin/main --strict
uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged
uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --range origin/main..HEAD
uv run --no-project --python 3.11 python plugins/dvtm/skills/coders/scripts/coders_tool.py check --base origin/main
```

## 9. Out of scope

No adoption, new live enforcement, automatic client hooks, paid trials, publishing, rewriting records or editing existing consumer installations. Phases 4–6 own those product paths.

## 10. Size

Estimate 600–950 lines of resolver, delivery comparison and sync integration, 450–850 tests and 100–200 guidance and parity lines before generated output. Report deviations.

## 11. Approval instrument

The delegated ruling approves T1–T7 before implementation. Start with a failing subset that checks actual diagnostics. Use the supervised driver with a fresh phase binding and completed-run evidence. Review the diff with the authorized Gemini 4 Neon high route. Preserve the 16-call total, two-call gate ceiling, convergence rules and local-only commits.
