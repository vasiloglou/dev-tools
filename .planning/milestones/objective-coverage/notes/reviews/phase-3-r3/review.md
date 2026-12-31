All 223 SHA-256 values in the brief match the files I read. The `44ed2644` repairs do what the round 2 ledger asked. I found no blocker for the approved contract, and three non-blocking findings follow. Nothing under review was executed, so every finding is by reading and needs a confirming run on `beast-3`. I ran only `shasum`, read-only `git`, and one standalone recomputation of the two runner pins.

## Findings

F1. **Hardening, by reading, and a fail-open regression against the round 2 state. A delegated group ruling worded without "phase" or "plan" no longer requires independent comparison.** `skills/phase/process-phase/scripts/phase_tool.py:9020-9021`, consumed at `:9043-9044`.
- **What is wrong:** `roadmap_register_delegation` returns False for any decision cell that has neither word. Every refused row in `delegated_ranges` (`tests/test_objective_coverage.py:1354-1356`) contains one of the two words, so the gate is fitted to the fixtures.
- **Breaking input:** `| DEC-008 | 2026-12-30 | Approve all gates through close | Rule | delegated (auto=true) approved |`, checked for phase `01`, with a valid manual `objective-source` row and note. `Delegate all approvals` behaves the same.
- **Returned:** no refusal, so the manual confirmation is accepted.
- **Expected:** `delegated approval requires independent plan review`. Case 5 and `skills/phase/process-phase/SKILL.md:387` require independent comparison for delegated groups.
- **History:** the round 2 state refused both rows, because its verb filter matched `approve` and `approvals`. The baseline at `3a1c0da0` accepted both, because it only read rows naming a phase number.
- **Other direction:** a delegated row for another phase in unparsed wording, such as `Phase 2 plan approval delegated`, now blocks manual confirmation for every phase. The baseline blocked only phase 2. Independent plan review remains available as the remedy.
- **Why I class it hardening:** it matches the baseline, the structured `dvt-decision` notes are read correctly, and `plan.md:233` says prose alone cannot record delegation. The earlier ledgers classed this kind of wording hole as blocking, so the class is yours to assign.
- **Reproduce:** add the row above to the refused list in `delegated_ranges`.

F2. **Completeness, by reading. The guard that limits recovery to attempts without progress has no executed case.** `skills/phase/process-phase/scripts/milestone_state.py:982-990` and `:973-980`; `tests/test_objective_coverage.py:1198-1252`.
- **What is wrong:** no test commits a progress checkpoint or phase record between a refused ruling and its successor. `no_scope_progress` therefore never returns False under test, and a version that always returned True would still exit 0 on the approved selector.
- **Also unexercised:** both `scope_assignment` refusals. Round 2's second finding named a valid DEC touching a completed phase as a third exit. The ledger marks it fixed, but its regressions cover only the reformat and altered-row exits.
- **Consequence:** of the three classes the brief asks about, two are proven. Lost evidence stays refused (`intermediate`, `retained_ruling`, the close and resume register removals). An invalid attempt without progress is superseded (`restore`, `reformat`, `altered-row`, `early_ruling`). An invalid attempt with progress staying refused is unproven.
- **Reproduce:** in the `restore` case, commit a `phase-1-progress.json` between `p.rule(2)` and `scope_round(p, source, 3)`, and expect `setup` at ruling 3 to stay pending.

F3. **Hardening, by reading, and present at the baseline. A phase approval committed between a refused ruling and its correction still blocks that phase after recovery.** `skills/phase/process-phase/scripts/milestone_state.py:1382`, `:1447-1448` and `:986-990`.
- **What is wrong:** `approval_history` replays `approval_at` at every commit of the approval file, and each replay binds objectives under the ruling that was latest then. The progress window counts only progress checkpoints and phase records, not approvals.
- **Breaking input:** ruling 2 drops `comparisons` with no DEC row. A v3 phase approval citing that plan is committed before any tool check. Ruling 3 restores the declaration, and the approval is renewed citing the earlier receipt.
- **Returned:** `setup` reports `plan_record` `003-plan.md`, while `check` and `status` for the phase refuse with `pending comparisons: restore the original approved objective declaration`, raised from the replay at the first approval commit.
- **Expected:** one answer from both commands. The remedy named has already been applied, and the approval commit cannot leave the file's history.
- **Why not blocking:** the baseline refused the same replay, the failure is closed, and an agent that runs `setup` straight after a ruling never reaches it.

## What I checked and found true

- **Scope recovery (`milestone_state.py:992-1038`).**
  - `scope_introduction` reads only the registers at `gate^1` and `gate`, the inventory and history at `gate`, and earlier accepted rows. Later commits cannot change its answer.
  - The retention check sits outside the recovery handler, so a withdrawn or edited row raises a plain `ValueError` and stays refused whatever came after.
  - A skipped ruling leaves `previous` on the last accepted plan, so a later change still needs rows naming that plan's digest. I found no way to launder a change through the skip.
  - An unavailable judge, or a reversed rule with every row present, is not treated as a rejected attempt.
- **Review faults (`review_tool.py:3862`, `:3926`, `:4006-4017`, `:4044`, `:4108-4139`).** Every `ruling_require` site depends only on blobs and ranges at the ruling's own revision. Ref resolution was split into `ref_problems` and still blocks, as `retained_ruling` expects. `UnapprovedPlan` subclasses `Stop`, so `plan_dispatch` and `roadmap_plan_review` behave as before.
- **Code-span pipes.** `owner_row(scope=True)` and `scope_rulings` now read cells through `_inline_row`. A five-cell row ending in a pipe gives six cells in one and five in the other, consistently. The three other `owner_row` callers keep the old path.
- **Callers.** `MissingScopeRuling` is consumed only in `scope_introduction`; `RoadmapScope.reconcile` catches `ValueError`. `check_ledger` keeps its old behavior when `ref_problems` is omitted, as `phase_verification.py:140` relies on.
- **Pins and copies.** My recomputation gives `85ddaa75…e58d1` for the runner and `00034180…d812` for the 16 dependencies, the committed values. The workflow, case catalog and `phase_tool.sha256` pins match. The three changed scripts have one hash each across `skills/` and both plugins. The cases digest in the ruling matches `phase-3-cases.md`.
- **This milestone's own history.** Rulings 001 and 002 carry no `dvt-objectives` line, so 005 is the first anchor and no transition is replayed.
- **Offline journey.** `Owner.review` requests, authorizes and invokes through the installed action and checks the ledger reservation and packet bytes. I accept the mapping onto peer metadata as the brief states.
- **Matchers tried, by reading only:**
  - `roadmap_register_delegation`: all seven refused fixture rows and the three accepted ones read as the test expects. `Delegate gates from phase 2`, `Approve plans except phase 2`, `Phase 1: delegate plan approval` and a bold-wrapped row fail closed. The failures are in the first finding.
  - `roadmap_delegation_applies` on notes: a null, list, numeric and `phase-1` value apply or fail closed.
  - `scope_rulings`: plain pipe, escaped pipe and code-span pipe pass; a trailing empty cell and a row hidden by a comment are rejected.
- **Style, no finding.**
  - A behavior containing a line break, a literal backslash-pipe, `<!--` or a trailing no-break space still has no acceptable owner row.
  - The skill says to use "successive" plan digests but does not say that OLD is the last accepted plan after a refused ruling.

## What I could not check, and why

- **Any execution.** The brief forbids tests, builds and reviewed code on this Mac, so all three findings are predictions.
- **Focused results after the repair.** Commit `7bfe9fb9` records the regressions in the ledger, but I found no retained command output to read.
- **Hosted checks.** No PR has run the pinned runner step.
- **Generated output.** I compared hashes of paired copies but did not run `build_plugins.py --check`, and I did not read `.devtools/components/` or `reach-evidence.json` beyond their hashes.
- **Unchanged parts of the diff.** For the workflow, release export, reach scripts and docs I relied on the two earlier rounds, since `44ed2644` touches none of them beyond the dependency pin. I did not read the `.planning/reviews/pr-*` archive.

VERDICT: APPROVE
