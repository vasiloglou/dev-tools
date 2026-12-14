# Consumer readiness

**Status · 2026-12-13 · Revised draft, auto=true.** Claude Code round 1 requested changes on SHA-256 `99a04ced499f8209724ee11cfc0c714dd05e62b19606415bcae5d4960e132b33`. Round 2 requested changes on SHA-256 `ec87d6435aea572c5c0b2f717498fb9bce5f32b6cfe379e8d3929377bce15c94`. The r2 repairs have no independent opinion. See [current review status and digests](../README.md). See the milestone index for the applicable ruling. Changes marked r1 address the [review](reviews/plan-r1/review.md).

**Goal.** An owner can tell which dev-tools features work in a particular checkout, resolve missing setup on first use or upgrade, and trust that a numbered completion record carries the evidence their workflow requires.

**Completion predicates**

1. One read-only report explains every feature in [issue #142](https://github.com/vasiloglou/dev-tools/issues/142), identifies the inspected delivery and checkout, and states what remains untested.
2. Every entry in a dated, owner-confirmed consumer inventory has an audit disposition, including historical token recovery. The owner has a sanitized table fit for the issue.
3. A new governed phase cannot silently proceed with an undecided requirement. A handwritten record missing required evidence fails both the staged check and the PR range check. A valid record replays without private data.
4. Both plugins offer setup and upgrade guidance on both clients. A healthy project stays quiet. Existing sync and mixed installations retain their choices, history and custom hooks.
5. An owner can compare two implementations of one brief using measured outcomes and see which measurements are missing. No diagnostic launches a coder.
6. All six phase records, the final audit reconciliation, independent close review, question sweep and owner close ruling are retained.

## 0. Binding design rules

| Rule | Failure it prevents | Each spec names |
|---|---|---|
| Separate policy from observation | A package or committed intent looks like a working checkout | Authority, view, freshness and negative control for each claim |
| Preserve existing authority | An update weakens a gate or authorizes spending | Protected inputs, applicable exceptions, consent and rollback |
| Keep private evidence local | Journals, absolute paths or private consumers leak into Git | Public fields, private storage and a disclosure test |
| Reuse the existing verifier | Two readers disagree on the same evidence | Shared reader, consuming gates and a disagreement case |
| Ship both plugins together | One provider silently loses behavior | Shared source, both isolated installations, sync impact and paired refusals |

The seven standing design rules in [project rules](../../../../.devtools/project.md#standing-design-rules) and the [plugin contribution rule](../../../../CONTRIBUTING.md#every-feature-ships-in-both-plugins) apply to every spec.

## 1. Scope, sources and authority

The owner selected this evidence-lane milestone for #142. The issue and its [assessment](https://github.com/vasiloglou/dev-tools/issues/142#issuecomment-7674126447) supply requirements. They grant no access to private projects, traces, client settings or paying services. The repository roadmap assigns no conflicting work. Source paths below are repository-relative or relative to `.planning/milestones/` for prior records.

### Baseline at f1b498de, plugins-v0.2.14

The issue reports 0.1.91 behavior. Its private example is an inherited observation. Keep that project untouched until separately selected. The earlier investigation reproduced these results in a disposable 0.2.14 milestone project with a managed hook and no hook exception.

| Observation | Exit or result | Meaning for acceptance |
|---|---|---|
| Installer's passive doctor before adoption | 0 with an empty list | Absence of rows cannot establish readiness |
| Phase readiness after hook installation | 0 with index and project rules unconfigured | Report each check independently |
| Native milestone start, then unarmed usage check | Active, then 1 | Check the actual driver before implementation |
| Direct ontology start without policy | 3 while the native start admitted | Reconcile workflow and standalone policy selection |
| Handwritten record through Git hook and single-commit range | Both 0 with skipped checks | Enforce at both boundaries |
| Native completion on that record | 1, BAD_VERIFICATION | Reuse the public proof verifier |

In a [fresh public gnd-public clone](https://github.com/vasiloglou/gnd-public/tree/e8314c35419a52807808a92fe1f58e7984552600) synced from 0.1.67, strict checking exited 1 on `dev/components/modules/skills.md`. Review listed 96 descriptions older than their code. Those are reread leads. The graph existed without ownership policy. The fresh clone lacked the hook. Checking `69abaffb^1..e8314c35` with default exclusions refused 9 of 11 counted commits for absent Coded-By trailers. A current sync comparison reported omitted coders but missed commit-checks. No inference about another clone or private usage follows.

Here the preflight observed a managed hook, configured index, unconfigured project rules, enabled reachability and an owner grace policy. The index covered 38 of 38 modules with one description older than its code. [Consultation A–J](component-search.json) preserves both searches and the planning decision per capability. Refresh implementation receipts against the actual phase base.

### Obligations and carryovers

| ID | Source and section | Existing evidence or inherited limit | Owner and gate |
|---|---|---|---|
| O1 | #142 request 1–3 and proposal 1. `reliable-phase-checks/003-phase-2.md` boundary | `commits.install`, `commits.check`, `handoff.notes` observe wiring. Hook state alone can exit 0 | Phase 1 G1, phase 2 G2 |
| O2 | #142 observations on sync. `sync-reports/004-close.md` Q1–Q3 | `sync.copies` reports names and new units. A copy on one client does not prove the other has it | Phase 1 G1, phase 3 G3 |
| O3 | #142 request 1–2. `ownership-modes/003-close.md` sweep, [#126](https://github.com/vasiloglou/dev-tools/issues/126) | `components.index` produces graph pages. `components.ontology` distinguishes verified ownership, advisory, disabled and grace | Phases 1–4 G1–G4 |
| O4 | #142 request 4 and proposal 6. `development-token-accounting/notes/close-question-sweep.md` coverage and historical mappings | `coders.usage` recovers bounded observations. Unknown counters, overlap and unassigned phases persist | Phase 2 G2, phase 6 G6 |
| O5 | #142 proposals 3–4. `ask-phase-capture-hooks/003-close.md` boundary and `enforce-phase-token-tracking/003-phase-1-review-repair.md` | `coders.capture` checks exact turns. Earlier stream evidence does not prove native hook firing | Phases 1, 3–5 G1, G3–G5 |
| O6 | #142 assessment on bypass. `plugin-feature-parity/008-phase-7.md` What shipped and `notes/close-sweep.md` row 008 | `phase.state` already checks selected public proof. A record filename and unsigned claims alone are weak | Phase 4 G4 |
| O7 | #142 proposals 2 and 5. `automatic-workflow-routing/006-close.md` residuals and `reachability-upgrade/006-close.md` boundaries | `routing.setup`, `routing.prompt` manage project hooks. Claude live slots and custom CI remain separate evidence | Phase 5 G5 |
| O8 | #142 request 5 and proposal 7. `agent-quality/008-close.md` Q3–Q6 and phase 6 findings | `coders.attribution`, `phase.coder_pool` and milestone trial_of already support comparisons. No cost equivalence established | Phase 6 G6 |
| O9 | #142 proposal 6 and limits. `devtools/sync.py` survey and `cleanup.scan` | Neither sync files nor caches identify every plugin-only consumer | Phase 2 G2 and close reconciliation |
| O10 | `plugin-feature-parity/011-close.md` boundary, CONTRIBUTING and §0 | `plugins.build`, `plugins.parity`, `plugins.release` protect delivery. Prior approvals do not carry forward | Every phase G0, close G7 |

## 2. Contract proposal and product behavior

**What is on?** Show project intent, observed setup and the last applicable verification separately. Scope local facts by worktree and client. Scope committed policy by revision and target. Show active provider, project delivery and version where known. A stale page, skipped test, absent configuration and explicit decline require different advice. A passive check can establish setup only. Deep audit adds fresh verdicts and evidence limits.

**How does an owner resolve a gap?** Offer one command when a safe, existing command does the job. Where setup requires a decision, trust or a private location, route to a single guided action. This qualifies proposal 1 of #142 and needs a ruling under Q1. A diagnostic never chooses credentials, runs a remedy or treats an offer as acceptance.

**What needs a decision?** At a new workflow entry, require setup or an applicable recorded choice for every relevant feature. Decisions carry the owner's authority, date, scope, reason and version. Resolve protected requirements first. Preserve a required capture gate, phase-specific hook exceptions, enabled-base reachability, ownership modes and existing approvals. Declining optional trials is permitted. A mandatory capture setup refusal leaves implementation pending. Never infer a feature decline from an omitted sync unit or a declined agents bundle.

**Where does enforcement live?** A diagnostic advises. The entry and completion commands enforce prerequisites. The staged and range checkers judge new completion artifacts using the policy effective before the change. For a new adopter, trial the new policy on its own change and enforce it on subsequent governed work. Detect removal of policy, attestation or required companion. Require an explicit, independently authorized migration for any relaxation. Keep pre-adoption history readable. A checkout with no enforcement installed can still bypass local tools. Report that exposure and require a functioning PR check before claiming repository-wide enforcement.

**What happens on install?** Make diagnosis and an actionable offer automatic at the first supported trusted event and at workflow entry. Every write has a preview and owner choice. Approval of project policy cannot grant another developer's client trust, private trace access or permission to spend. Keep generic plugin installation free of unsolicited project writes.

## 3. Dependencies and artifact homes

Run **phase-1 → phase-2 → phase-3 → phase-4 → phase-5 → phase-6**, then close. This order fixes the baseline before changing consumer state. Each phase depends on its predecessor's verified record. No optional review, live trial or private import supplies a prerequisite. Missing required live qualification holds the corresponding claim and gate pending unless the owner amends scope.

Keep plans, specs, public verification and independent rounds under this milestone. Use `notes/phase-N-spec.md`, `evidence/phase-N/`, `notes/reviews/` and immutable numbered records. Keep raw inventory, user paths, traces and private journals outside all Git worktrees. Place product policy in the adopting project's `.devtools/` and existing sync choices in `.devtools.toml`. Resolve configured planning and index directories. Keep one implementation under `skills/` with source-only orchestration in `devtools/` where appropriate.

## 4. Phases, deliverables and criteria

### Phase 1. Diagnose one checkout

[First draft spec](phase-1-spec.md). **P1A** Add a separate read-only feature report to the existing installer with text and JSON, deterministic exits and one next action for each gap. **P1B** Cover both workflows, clients, partial sync, mixed delivery, fresh clones, linked worktrees with inherited handlers, custom destinations and broken inputs. **P1C** Preserve the old doctor and phase-readiness contracts, keep the target unchanged and prove parity.

**Residual.** Passive inspection cannot prove hook execution, capture of a particular turn, index freshness or successful trial execution.

### Phase 2. Audit known consumers before changing them

**P2A** Freeze a dated roster from owner-approved roots, explicit plugin-only projects and sync receipts. Reconcile duplicates, linked worktrees and inaccessible entries. Retain repository totals and per-checkout differences. **P2B** Run the doctor on each accessible entry with the verified phase 1 build from its tested commit (r1). Record its commit, package digest and candidate version separately from any published tag and the observed consumer version. No release is required. Supplement it with bounded strict index checks, reread leads, graph freshness, policy validation, hook and CI evidence, scoped trailer checks, capture and comparison evidence. Use isolated disposable copies for probes that write. Never repair a consumer during audit. **P2C** Report recovery per repository as replayed for enumerated inputs, partial, unavailable or unassessed with reason. Use authorized local import and digest replay only. Produce the private table and a separately reviewed, sanitized issue attachment. Posting requires owner approval.

The private table has one row per checkout and client, grouped by repository. Include the revision, delivery and version, observed setup per feature, probe and outcome, evidence date, recovery window, uncovered intervals and next action. Reconcile the number of distinct checkouts independently of the row count. Count a feature as working only with fresh positive evidence in that scope. Record failed, untested and inapplicable separately. Aggregate private entries for export unless explicitly cleared. A fixture demonstrates the method only. Without an approved real inventory G2 stays pending. (r2) Phase 3 waits for G2 even in auto mode. An owner-confirmed roster can include unassessed entries. A private import is never required to document missing consent. No fixture can replace the roster.

**Repeatable audit and limits (r1).** Ship the phase 2 audit runner with a single-checkout mode using the same probes as the roster. G2 must reproduce the same redacted verdicts for one checkout through both modes. Require an independent input manifest and a matching digest replay for every enumerated source and interval before reporting replayed. Missing counters, overlaps, gaps or unmatched inputs yield partial. Confirmed absence of recoverable inputs yields unavailable. Missing consent yields unassessed. Test all four. Project history completeness stays unknown. Inspect PR wiring separately from the nine local rows. Only an observed required PR run rejecting a known invalid change supports enforcement. Otherwise show bypass exposure.

### Phase 3. Record choices and detect drift

**P3A** Define one versioned feature inventory and dated project decisions. Separate applicable, optional and mandatory features by selected workflow. Retain legacy choices with provenance. Resolve ambiguous, missing or incompatible decisions explicitly. **P3B** Compare installed release, recorded inventory and actual delivery per client. Surface new, moved, stale and omitted requirements even on a no-op sync. Acknowledge a release only after reconciliation. **P3C** Preserve owner exceptions at their existing scope and refuse contradictory or stale exemptions. Test downgrade, re-enable and interrupted migration.

### Phase 4. Enforce evidence on every governed path

**P4A** Resolve decisions before new work. Separate planning from the first implementation turn. Require actual hook readiness or authorized exception, current ownership disposition and live capture where mandatory. Recheck after hand-off. **P4B** Bind the approved scope, check outcomes, component comparison against the phase base, public usage attestation and applicable decisions to the reviewed revision. Validate counted commit trailers when messages exist. **P4C** Use shared validation on staged bytes and each proposed commit, including newly introduced handwritten records, deletions and policy changes. Cover native milestone and roadmap completion plus synced procedural records with an explicit compatible evidence format. Reject missing proof even when the normal writer never ran. Exercise a fresh clone with no journal. Keep private live checks distinct from replay of reported facts.

**Migration and replay limits (r1).** G3 also exercises retention of legacy choices, downgrade refusal and idempotent restart after interruption. G4 refuses a bad intermediate governed record even if repaired later. Preserve the original history and propose a clean replacement branch from the last valid parent. No history rewrite is automatic. Include deletion, policy removal, old readable records, roadmap completion, synced evidence and a post-handoff live check in G4. Public replay proves consistency of claims only. A fabricated but internally consistent observation may replay. Use isolated adopters. Do not activate the new policy in dev-tools during this milestone. The released workflow continues to write its records.

### Phase 5. Offer setup and signal upgrades

**P5A** Deliver one preview and an approved apply through the existing setup workflow. Include component scope and catalog, graph, ownership choice, hook and CI integration, capture setup and opt-in trials. A starter catalog needs validation before claiming coverage. Never overwrite custom hooks. **P5B** Qualify the earliest supported trusted client event for both plugins. Prefer session start. If unavailable, document the limitation and require an owner ruling on equivalent prompt coverage. Also run at first workflow entry and sync upgrade. **P5C** Show one actionable line on drift, stay silent on a healthy project and recover from interruption without duplicating handlers. Verify client trust and a fresh event before claiming activation.

**Startup boundary (r1).** Resolve the target from the explicitly saved integration ref, falling back to HEAD for a local-only diagnostic that cannot claim target enforcement. Require separate local consent for automatic inspection of the selected client and delivery root. Store only the permission scope locally. Missing, stale or revoked permission, missing required setup, unknown inherited capture, changed version or unresolved choices produce one actionable line. Silence requires current permission, a resolved route, configured applicable requirements and valid optional choices. Outside active work, a settled optional trial decision suffices. An inactive trial and an unarmed future turn do not imply drift. At implementation entry require fresh live evidence regardless of startup silence. G5 tests all of these transitions.

**Local choice and linked checkouts (r2).** Honor a saved local refusal of automatic inspection for this client and checkout. Stay silent without reading local settings until the choice expires or is revoked. Mark monitoring off at explicit entry and still enforce mandatory evidence there. A disabled client is inapplicable. In linked checkouts accept explicit, scoped evidence of the effective producer set from the trusted client, tied to the checkout, handler definitions and current session. Unknown or stale evidence requires inspection before adding handlers. G5 times unresolved and resolved inheritance and local refusal separately under the same timing budget. Exercise both silence and drift. Do not claim this support until the live client path is qualified.

### Phase 6. Compare implementations of the same brief

**P6A** Extend existing trials and milestone tracks. Bind the same base, brief, requirements, locked tests, allowed paths and budget to distinct coders in isolated copies. **P6B** Show test outcomes, additions and deletions, elapsed time, reproduced review findings by class and observed token buckets per candidate. Separate skipped, unmeasured and failed runs. Report denominators for comparable pairs. **P6C** Preserve consent, concurrency caps, private logs and the existing workflow's retention and adoption rules. Never pick or merge a winner automatically.

## 5. Documentation, skill and compatibility surfaces

| Phase | Implementation and guidance | Documentation and checks |
|---|---|---|
| 1 | `skills/commit-checks/scripts/install.py`, commit-checks skill, installer parity probe | `docs/adopt.html`, hand-off doctor distinction, G1 |
| 2 | Trusted audit runner, survey and existing accounting/report readers | Adoption and token-accounting guides, redacted sample, G2 |
| 3 | Sync, feature choices, release inventory, upgrade inspection | Examples, adoption, ownership and upgrade guidance, G3 |
| 4 | Both phase protocols, verification, record references, commit checks, delivered PR workflow | Milestone, phase, components, coders and token-accounting guides, G4 |
| 5 | Workflow routing, setup, hooks, capture guidance and first-use instructions | README, adoption, hooks and upgrade troubleshooting, G5 |
| 6 | Coders, pool, execution and comparison report | Coders and milestone examples, G6 |

Every changed skill ships from shared source. Check `devtools/plugin_inventory.json`, `tests/fixtures/plugin-parity/cells.json`, `devtools/plugin_parity.py` and the pins in `devtools/ci_local.sh` and `devtools/release_plugins.py`. Review changed workflow and manifest contracts before adding a hook. Keep both transitional maps empty. Use observed output for captures. Measure counts on the built artifacts and retain both positive and refusal mutations.

## 6. Risks and required controls

| Risk | Control and owner |
|---|---|
| R1. Mistaking availability for evidence | Phases 1–2 use missing, stale and partially wired controls alongside healthy cases |
| R2. Executing consumer code or disclosing a private identity | Phases 1–2 isolate trusted readers, reject path escapes, restrict report fields and test seeded sensitive values |
| R3. A new choice weakens an established requirement | Phases 3–4 replay protected policy against removal, migration, alternate roots and conflicting providers |
| R4. A green local hook hides a bypass | Phase 4 tests staged, committed and bypassed-hook cases independently, including an invalid intermediate commit repaired later |
| R5. A prompt hook never fires or becomes disruptive | Phase 5 verifies live activation, bounded cost, silence, idempotence and recovery |
| R6. Comparisons reward missing data or cause unapproved spend | Phase 6 uses synthetic ledgers, explicit eligibility, matching evidence and zero-launch controls |
| R7. Mirrored regressions or stale examples | All phases independently mutate both deliveries and check current documentation against actual results |

## 7. Out of scope

No global filesystem census, automatic migration of old records, recovery of missing authorship by inference, subscription cost ranking, new coding pool, automatic selection of a winning patch, weakening of owner gates or change to dev-tools' own ownership mode. No public posting, live paid work, release or merge is authorized by this plan.

## 8. Execution, approval and review

Use the released dvtm milestone workflow. The owner rules on the reviewed plan digest, then each concrete spec and its decisions. Record the plan gate only when ruled. Propose corpus-first approval for formats, exit contracts and validation predicates. No implementation before the spec ruling. If native progress is selected, use version 2 receipts and verify the committed plan gate before starting. No admission or review transfers a prior milestone's delegation.

Each numbered phase requires private capture before implementation, a fresh driver check and the matching completed observed run before the record. Preserve gaps and require measured re-verification. Obtain separate consent for changed setup or a controller. Keep reach and safety anchors where required. Run focused tests first, review the diff independently, reproduce and classify findings, perform refactoring review and retain a numbered record. Commits and external actions remain subject to repository instructions.

Use the configured review helper, Claude Code for a Codex driver, at most high effort. Plan and close each require their own independent round. Budget at most two plan rounds, only as separately authorized. Apply the installed `review-convergence.md` stop rule and compute its ledger before any repeat. A changed artifact has no inherited review opinion. (r1) Stop if more than half the findings concern the last repair, most findings are completeness, or two successive flat or rising counts coincide with falling severity. The owner authorized two required calls per gate, sixteen total.

## 9. Verification and close

**G0 · Every phase.** Select the focused tests below and affected callers. All ordinary success gates require exit 0. Each refusal needs the expected reason and evidence of unchanged protected state. Follow project gates for strict component changes, recorded search before new modules, scoped reachability, applicable safety checks and attribution. Rebuild and bump changed skills or agents. Run build, merge-base parity and installed parity checks for affected deliveries. Preserve reviewer evidence and the owners of residuals.

| Gate | Required observation |
|---|---|
| G1 | Both isolated plugins and a relocated sync report the expected feature rows and exits on healthy, incomplete and malformed inputs. Legacy output stays compatible. No project, Git configuration or private journal changes. |
| G2 | Inventory totals reconcile exactly. Every admitted checkout and client pair has one result and every exclusion has a reason. Replay distinguishes stale graph, absent hook, partial token history and missing local authorization. The export contains zero seeded identifiers. |
| G3 | A previously omitted dependency and a newly required feature appear after update. A valid decline survives a repeat. A conflicting or expired one cannot authorize a start. Repeating reconciliation yields no diff. |
| G4 | Reproduce the baseline record bypass, then require refusal through both Git views and the native verifier. A valid record succeeds without private files in a fresh replay. An unarmed mandatory driver cannot begin implementation. |
| G5 | Exercise each plugin and client, both workflows, mixed delivery, existing hooks and a version transition. For each supported native path, retain live activation evidence. On a named local reference machine measure 100 fresh invocations per healthy and drift case after five warmups. Require p95 at most 300 ms, zero healthy output and one drift line. Exclude client startup and report cold timing separately. |
| G6 | Two offline candidates on identical inputs yield independently recomputed metrics. A missing test, incompatible base, unknown token count or absent consent changes eligibility or reported coverage. No hidden launch or adoption. |

Proposed focused homes for G2–G6 are `tests/test_sync.py`, `tests/test_usage_accounting.py`, `tests/test_reach_upgrade.py`, `tests/test_tools.py`, `tests/test_commit_checks.py`, `tests/test_workflow_routing_hooks.py` and `tests/test_coders.py`. Final case selectors, the private roster, native event commands and benchmark host remain unresolved until the corresponding spec. The controlled cases do not authorize real reads or writes.

**G7 · Close.** Reconcile the frozen audit against the final release candidate, disclose remaining unknowns and changes in coverage, and verify all six records and their evidence. Repeat installed parity and the strict index check. Keep the full hosted matrix on the project's close cadence. Review the close separately, disposition all questions and deferred refactors, and obtain the owner ruling. **Required reconciliation (r2).** Retain a sanitized comparison and owner-checked totals in the close evidence alongside parity and index outcomes. Join the frozen roster to final candidate results by stable private checkout and client keys. Compare delivery, version, nine feature states, probe coverage, PR evidence and recovery disposition. Require one result per original pair with every change explained, no duplicate or unexplained omission, and separate totals for additions and exclusions. Use authorized retained inputs for replay. New consumer reads require current scoped permission. Label stale, inaccessible or unrepeatable results explicitly with a residual owner. G7 refuses missing reconciliation even if both command gates exit 0. Require the close reviewer to inspect the comparison and record the corresponding sweep answer.

The following selection supports native close if adopted.

```text
dvt-close {"phases":["phase-1","phase-2","phase-3","phase-4","phase-5","phase-6"],"questions":["Which decisions may excuse a gate?","Which consumers and recovery windows are authorized?","What evidence is required for a governed record?","Which startup events meet the budget on each client?","Which trial outcomes are comparable?","Does the frozen roster reconcile with the final candidate?"],"requirements":{"parity":"bash devtools/ci_local.sh parity","index":"uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict"},"slow":{"command":"uv run --no-project --python 3.11 --with pytest python -m pytest tests -q","trigger":"Hosted milestone-close CI on main","reason":"Each phase runs its focused selection and affected callers."}}
```

## 10. Owner decisions and open questions

All rows are proposals. The plan gate chooses direction. Each later owner gate binds the exact contract.

| ID and owner | Proposed ruling | Cost or alternative |
|---|---|---|
| Q1 · Plan and phases 1, 3. Which decisions may excuse a gate? | Retain mandatory capture and existing scoped exceptions. Distinguish declared setup from verified operation. Offer a guided action where a command alone cannot provide consent | A blanket decline would let a new file waive protected requirements |
| Q2 · Phase 2. Which consumers and recovery windows are authorized? | Approve a bounded roster and named trace scopes separately. Report inaccessible entries explicitly | Coverage outside that roster remains unknown |
| Q3 · Phase 4. What evidence is required for a governed record? | Extend both staged and range judgement, preserving historical protocols before adoption | New records need machine-readable proof and a trusted PR runner |
| Q4 · Phase 5. Which startup events meet the budget on each client? | Prefer session start with a workflow-entry fallback. Qualify both clients before making live claims | A prompt-only fallback misses sessions with no prompt |
| Q5 · Phase 6. Which trial outcomes are comparable? | Compare matched implementations and report observed counts with coverage | Missing measurements reduce the denominator. No cross-provider cost verdict |

**Does the frozen roster reconcile with the final candidate?** G7 owns the comparison and the owner rules on residuals at close.

### Close amendment · 2026-12-14

The text above preserves the prior plan at bb213bef, SHA-256 c5986fa6389c8b32bf0274d3bcc4d4d175edf617ca10a3ddb10f99607d2a0a99. This amendment supersedes the draft status, the live prerequisite in §§3–4 and G5, and the review route in §8 for the remaining work. The original scope, tests and limits otherwise stand.

- [006-phase-5.md](../006-phase-5.md) and the [owner amendment](phase-5-amendment.md) record the owner's decision to carry native startup qualification for both clients. The completion predicate for setup covers isolated behavior and timing. T8 stays with the owner before any live support claim. Keep hooks disabled here.
- The owner changed independent review to Gemini 4 Neon after the interrupted Phase 2 call. [Auto intake](auto-intake.md) retains the high-effort selection and the single replacement authorization. The original two-per-gate and sixteen aggregate limits still apply elsewhere.
- [007-phase-6.md](../007-phase-6.md) qualifies comparisons by locked inputs and observed metric coverage. An actual failure with zero changed lines can be measured. Neither an omitted result nor an unconfirmed observation is a success.
- The [question sweep](close-question-sweep.md) disposes of the other refuted premises without changing their acceptance criteria. The original independent plan rounds do not cover these amendments.
