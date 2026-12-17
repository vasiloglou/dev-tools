### Review Summary & Phase-Order Feasibility

The proposed phase sequence (`phase-1` core, then `2 → 3 → 4 → 5`) is conceptually sound and builds progressively from one GND-backed planning decision to project-wide adoption, structured-reader migration, review controls, and an external-consumer replay. However, **the plan cannot yet be approved as committed**: five plan-level defects (F1–F5) create contradictions in the review declaration, machine-readable obligations/close checks, Phase 1–to–Phase 2 selection ordering, and the §2 selection contract. Four additional verification gaps (F6–F9) leave specific promised invariants unfalsified unless tightened at the plan gate or the corresponding phase spec gates.

Target file reviewed: `.planning/milestones/gnd-first-mvp-first/notes/gnd-first-mvp-first-plan.md` (150 lines, sha256 `df4ea39f9d01c3dfe4cb73ab40a8765dc32853fdb838a1f1b69976388cee09b6`).

---

### Findings

**F1** — Contradictory plan-review driver between `dvt-plan-review` and §8 (**Plan gate**)
- **Location:** `.planning/milestones/gnd-first-mvp-first/notes/gnd-first-mvp-first-plan.md`, lines 61 and 121.
- **Detail:** Line 61 declares `dvt-plan-review {"driver":"codex"}`, while line 121 specifies `Use the project's review_tool.py with Claude Code for one independent plan round against the committed draft's digest.` (The owner's substitution of Gemini for Claude after a quota refusal is in scope, but line 61's `"codex"` matches neither §8's original `Claude Code` nor the actual fallback.)
- **Consequence:** Tooling reading the structured `dvt-plan-review` declaration expects a Codex review, contradicting §8 and the owner's actual review record. Approving the draft as-is breaks auditability of the plan ruling against the committed bytes (line 121).
- **Reproduction:** Compare line 61 (`{"driver":"codex"}`) directly against line 121 (`review_tool.py` with `Claude Code`).

**F2** — `O6` (paired delivery) and cross-phase dependencies are omitted from `dvt-obligation` declarations (**Plan gate**)
- **Location:** `.planning/milestones/gnd-first-mvp-first/notes/gnd-first-mvp-first-plan.md`, lines 35, 57, 59, 67–93, 106, and 123.
- **Detail:**
  1. §1 (line 35) assigns `O6 · Paired delivery` to `C1–C5` ("extend the same installed checks with each addition") and §5 (line 106) requires per-phase parity cases and package rebuilds. Yet `O6` is declared only on Phase 1 (`dvt-obligation {"id":"O6","producer":"phase-1","consumer":"phase-1"}`, line 69) and is absent from Phases 2–5 (lines 75, 81, 87, 93).
  2. §3 (line 57) requires `One core phase, then 2 → 3 → 4 → 5. Each addition consumes the preceding proof`, and Phases 3 and 5 explicitly consume Phase 2's incremental adoption workflow (lines 83, 95). Yet all six `dvt-obligation` lines (67, 69, 75, 81, 87, 93) set `consumer` equal to `producer`, encoding no cross-phase dependency edges.
  3. `dvt-mvp` (line 59) lists `"requirement":"O1"` only, omitting `O6` even though its `"outcome"` and `"expected"` require both workflows and both plugins (`dvtm`, `dvtp`).
- **Consequence:** Automated obligation harvesting at each phase (line 123) will not pull `O6` into Phases 2–5 and will not enforce the declared `1 → 2 → 3 → 4 → 5` producer→consumer chain, refuting Claim 6.
- **Reproduction:** Inspect all `dvt-obligation` lines (67, 69, 75, 81, 87, 93) and `dvt-mvp` (line 59) against §1 row `O6` (line 35) and §3 (line 57).

**F3** — Phase 1 / Phase 2 ordering conflict on explicit selection and the legacy default (**Plan gate**)
- **Location:** `.planning/milestones/gnd-first-mvp-first/notes/gnd-first-mvp-first-plan.md`, lines 7, 41–45, 71, 77, 101, 106, 131, and 145–147.
- **Detail:** Phase 1 updates milestone and roadmap planning in both plugins (line 101) and requires running the installed plan check in a disposable existing project with "GND selected" / "Select the check explicitly" (lines 7, 71). However, §10 defers `project selection, the legacy default for unselected upgrades and the rules for switching future work` to the **Phase 2 owner gate** (line 147), Phase 1's verification (line 131) does not check that unselected legacy projects remain unaffected, and §5 forbids transitional compatibility surfaces (`Leave transitional maps empty`, line 106).
- **Consequence:** Implementing Phase 1 in the proposed order either (a) introduces a temporary Phase-1-only opt-in selector that Phase 2 must replace or bridge, (b) preempts Phase 2's owner gate, or (c) ships Phase 1 plugin updates without a guaranteed legacy default for existing unselected projects.
- **Reproduction:** Attempt to design Phase 1's explicit check selection (line 71) without deciding the legacy-default boundary or selection surface deferred to Phase 2 (line 147) and without creating a transitional map (line 106).

**F4** — Contradictory rules for changed selection vs. in-flight resume and prospective revert, plus unverified amendment/revert in `C2` (**Plan gate** for contract semantics; **Phase 2 spec gate** for test selectors)
- **Location:** `.planning/milestones/gnd-first-mvp-first/notes/gnd-first-mvp-first-plan.md`, lines 49, 77, 132, and 147.
- **Detail:** Line 49 states: `Missing GND, an incomplete required fact set, an unknown mode or a changed selection cannot produce success. Restore the approved inputs or obtain a new ruling. Preserve an in-flight unit's original contract through resume. Reverting a selection applies prospectively and cannot erase obligations.` These two clauses conflict when a project selection is reverted or switched prospectively while a unit is in flight: the first requires resume to fail until restored or re-ruled, while the second requires the in-flight unit to resume under its original contract. In addition, Claim 2 and `C2` (line 77) require preserving selection and evidence through `approval, amendment and resume`, yet §9 `C2` verification (line 132) omits executable checks for both **amendment** and **prospective revert**.
- **Consequence:** Implementers have opposite behavioral requirements for resuming an in-flight unit after a prospective project-level mode switch, and Claim 2's amendment and prospective-revert guarantees cannot be falsified by `C2`'s listed tests.
- **Reproduction:** Trace a unit approved under `Incremental` (line 46), paused in flight, followed by a prospective revert to `Legacy` (line 49), then resumed; sentences 2 and 3–4 of line 49 specify conflicting outcomes. Check line 132 for `amendment` or `revert`; neither is listed.

**F5** — `dvt-close` requirements omit focused replay checks for `C2`, `C3`, and `C4` (**Plan gate**)
- **Location:** `.planning/milestones/gnd-first-mvp-first/notes/gnd-first-mvp-first-plan.md`, lines 9, 127, 131–135, and 139.
- **Detail:** Line 9 requires `C1–C5` to hold at close and line 127 states `An absent or skipped case earns no credit.` Yet `dvt-close.requirements` (line 139) specifies focused replay commands only for `C1` (`core`), `C5` (`adoption`), and `parity`. `C2`, `C3`, and `C4` have no named test files/selectors in §9 (lines 132–134) and no keys in `dvt-close.requirements`, relying solely on the unfiltered `slow` suite (`pytest tests -q`).
- **Consequence:** A close run passing `dvt-close.requirements` plus `slow` does not explicitly assert that the new `C2–C4` tests exist and ran unskipped, leaving Claim 6 only partially enforced by the machine-readable close contract.
- **Reproduction:** Compare `dvt-close.requirements` (line 139) with `C1–C5` in §9 (lines 131–135).

**F6** — `C1` verification omits the listing-regression check after filtering arrives (**Plan gate** if added to `dvt-mvp`, otherwise **Phase 1 spec gate**)
- **Location:** `.planning/milestones/gnd-first-mvp-first/notes/gnd-first-mvp-first-plan.md`, lines 7, 59, 71, and 131.
- **Detail:** The first demonstration (line 7) requires `Keep listing working when filtering arrives.` Neither `dvt-mvp.expected` (line 59), `C1` (line 71), nor §9 `C1` (line 131) asserts that listing still returns `a.txt` and `b.csv` after filtering is introduced.
- **Consequence:** A Phase 1 change that satisfies the prerequisite check and filtering proof gate while breaking listing after filtering arrives would still pass all stated `C1` checks.
- **Reproduction:** Compare line 7 (`Keep listing working when filtering arrives`) against lines 59, 71, and 131.

**F7** — `C3` verification omits a duplicate-parsing mutation control and leaves "selected baseline records" unbounded (**Phase 3 spec gate**)
- **Location:** `.planning/milestones/gnd-first-mvp-first/notes/gnd-first-mvp-first-plan.md`, lines 83, 112, and 133.
- **Detail:** `C3` (line 83) requires guarding changed structured readers against `regex substitutes and duplicate parsing`, yet §9 `C3` (line 133) only mutates the code by reintroducing a multiline matcher (`reintroduce a multiline matcher. Require the audit to catch the mutation`), leaving the duplicate-parsing guard without an executable falsification test. Line 133 also restricts historical comparison to `all selected baseline records` without defining selection criteria against the full baseline corpus.
- **Consequence:** The duplicate-parsing guard can silently fail without tripping `C3`, and an under-specified subset of historical records could mask real historical incompatibilities.
- **Reproduction:** Compare `duplicate parsing` in line 83 with the single mutation test in line 133; inspect `all selected baseline records` on line 133 for any corpus definition.

**F8** — `C4` verification omits `O4`'s incomplete-coverage visibility and stop-rule controls (**Phase 4 spec gate**)
- **Location:** `.planning/milestones/gnd-first-mvp-first/notes/gnd-first-mvp-first-plan.md`, lines 33, 89, and 134.
- **Detail:** `O4` (line 33) requires `Keep bounded review and independent labels. Incomplete coverage remains visible even if all seeded faults are detected`, and `C4` (line 89) requires preserving stop rules and evidence for reused logic. However, §9 `C4` (line 134) checks only refusal of an unsupported exception and both seeded patches, acceptance of the general solution and an evidenced external predicate, and model-change sensitivity—omitting any test that incomplete coverage remains visible when both seeded faults are caught, or that stop rules and missing reuse evidence trigger refusals.
- **Consequence:** A review harness that reports "complete/pass" once both seeded faults are detected would pass §9 `C4` while violating `O4`.
- **Reproduction:** Compare line 33 (`Incomplete coverage remains visible even if all seeded faults are detected`) and line 89 (`preserve stop rules`) against §9 `C4` (line 134).

**F9** — `C5` verification omits a model-bypass control for retiring the host decision, full-tree rollback check, and paired/synced replay assertion; baseline hosted CI is cancelled (**Phase 5 spec gate** for `C5` details; **Plan gate / Phase 1 entry** for baseline disposition)
- **Location:** `.planning/milestones/gnd-first-mvp-first/notes/gnd-first-mvp-first-plan.md`, lines 22, 26, 95, 106, 135, and 137.
- **Detail:**
  1. `C5` (line 95) requires `Retire the duplicate host decision`, yet §9 `C5` (line 135) has no changed-model / bypass control (cf. Binding Rule #6, line 22) proving the host renewal decision was actually retired rather than kept in parallel with the model.
  2. Line 135 checks `Compare restored files to baseline`, which does not explicitly assert zero leftover newly added files (full directory inventory parity) after rollback, nor does it state that `gnd_first_adoption` executes across both plugins and offline synced delivery (lines 95, 106).
  3. Line 137 records that hosted CI gates on baseline `31a88c748421527cfab973edaedd1bf3bc7d737a` (line 26) were cancelled, with no stated entry check to confirm a green local/hosted baseline before Phase 1 parity comparisons begin.
- **Consequence:** A retained duplicate Python check or leftover generated file after rollback could pass `C5`, and pre-existing baseline failures could be conflated with Phase 1 regressions.
- **Reproduction:** Compare line 95 (`Retire the duplicate host decision`, `both plugins and synced delivery`) and line 22 against line 135; compare line 26 against line 137 (`The baseline hosted gates were cancelled`).

---

### Decisions: Plan Gate vs. Later Spec Gates

**Must be resolved before the plan gate:**
1. **Plan-review driver alignment (F1):** Reconcile `dvt-plan-review` (line 61) with §8 (line 121) and the owner's actual plan-review ruling so the committed draft's structured declaration and prose protocol agree.
2. **Obligation and dependency graph (F2):** Declare `O6` across all phases delivering plugin changes (`phase-1` through `phase-5`), add cross-phase `producer → consumer` `dvt-obligation` edges matching `1 → 2 → 3 → 4 → 5`, and align `dvt-mvp.requirement` with `O1` + `O6`.
3. **Phase 1 vs. Phase 2 selection/legacy-default boundary (F3):** Decide at the plan gate that unselected existing projects stay `Legacy` from Phase 1 onward, and specify how Phase 1's explicit selection fits Phase 2's project selection without creating a transitional map.
4. **Selection-change vs. prospective-revert contract (F4):** Clarify §2 (line 49) to separate (a) mutating an in-flight unit's approved snapshot/inputs (must fail until restored or re-ruled) from (b) switching the project-level mode prospectively (preserves the in-flight unit's original contract through resume and applies only to new/future units).
5. **Close-gate coverage policy for `C2–C4` (F5):** Decide whether `dvt-close.requirements` (line 139) adds proposed focused selectors for `C2–C4` now (matching `C1`/`C5`) or explicitly requires amending `dvt-close.requirements` as each spec gate freezes exact commands (line 127).
6. **Baseline verification disposition (F9.3):** Confirm whether a clean local `beast-3` baseline run (or re-run hosted CI) on `31a88c748421527cfab973edaedd1bf3bc7d737a` is required before Phase 1 starts.

**Appropriately assigned to later spec gates (lines 57, 127, 146–148):**
- **Phase 1 spec gate:** Exact installed check CLI/entrypoint, admissible omission-evidence schema, refusal diagnostics, `roadmap` vs. `milestone` typed-fact plumbing, and the post-filtering listing regression assertion (F6).
- **Phase 2 spec gate:** Exact project-setting file/field schema, mode-precedence rules for conflicting settings, and exact test selectors for upgrade, declined preview, amendment, resume, and prospective revert (F4).
- **Phase 3 spec gate:** Exact supported record grammar, full baseline record denominator and any justified exclusions, and the duplicate-parsing mutation control (F7).
- **Phase 4 spec gate:** Exact exception-evidence schema, independent label/ledger fields, and executable assertions for incomplete-coverage visibility, stop rules, and reuse-evidence refusal (F8).
- **Phase 5 spec gate:** Precise reserved-loan renewal policy specification, host-retirement model-bypass control, full-tree rollback inventory assertion, and paired/offline-synced replay matrix (F9.1–F9.2).

---

### What Was Verified (Claim-by-Claim against the Plan)

- **Claim 1 (First example & bounded checkpoint):** *Partially supported.* Lines 7, 59, 71, and 131 define independent prerequisite rejection (CSV export vs. necessary input reader, with GND-removal/rule-alteration control) and filtering proof gating (partial output with exit 0 vs. `a.txt` then `b.csv`) across both workflows and installations, with a bounded checkpoint (`First focused run or two hours`, line 59) and stop-and-recover behavior (line 71). Gap: post-filtering listing regression check is omitted from lines 59, 71, and 131 (F6), and Phase 1's explicit selection conflicts with deferring selection/legacy defaults to Phase 2 (F3).
- **Claim 2 (Selection contract through upgrade, amendment, resume):** *Not yet consistent.* Lines 41–49 and 77 state legacy preservation on upgrade and prospective revert, but line 49 contains an internal contradiction between failing on a changed selection and preserving an in-flight unit through resume on prospective revert, and line 132 omits amendment and revert verification (F4).
- **Claim 3 (Reader migration: historical compatibility & ambiguity refusal):** *Mostly supported.* Lines 83, 112, and 133 require preserving original bytes/digests, stopping on unexplained historical differences, hiding a heading in a fence, and refusing a duplicate visible section. Gaps: duplicate-parsing mutation control and exact baseline corpus definition need tightening at the Phase 3 spec gate (F7).
- **Claim 4 (Review controls distinguish general repairs from seeded patches):** *Mostly supported.* Lines 89, 111, and 134 use deterministic changed-input and changed-model controls to expose the literal-only fix and model-bypass patch while accepting general repairs and evidenced external predicates. Gap: `O4`'s incomplete-coverage visibility and stop-rule controls are absent from §9 `C4` (F8).
- **Claim 5 (Library example: equivalence, policy isolation, rollback):** *Mostly supported.* Lines 95 and 135 isolate L1–L5 equivalence before the policy change, restrict new `denied reserved` exits to current reserved loans (preserving overdue priority), stop on regression/occupied destination, and test rollback on a disposable copy. Gaps: host-decision retirement bypass control, zero-extra-files rollback check, and paired/synced replay coverage in §9 `C5` (F9).
- **Claim 6 (Declarations, obligations, dependencies, paired delivery, close checks):** *Not supported as written.* `dvt-plan-review` contradicts §8 (F1), `dvt-obligation` omits `O6` on Phases 2–5 and all cross-phase dependency links (F2), `dvt-mvp` omits `O6` (F2), and `dvt-close.requirements` omits focused replay checks for `C2–C4` (F5).

---

### What Could Not Be Checked

Because only `.planning/milestones/gnd-first-mvp-first/notes/gnd-first-mvp-first-plan.md` was supplied in the review packet, the following referenced artifacts and runtime facts could not be verified:
- Repository baseline commit `31a88c748421527cfab973edaedd1bf3bc7d737a`, `dvtm` 0.2.45 release state, admission receipt `dbf33403...`, and cancelled hosted CI run `49626950688`.
- Referenced project documents, skills, and prior milestone closes: `.devtools/project.md`, `ROADMAP.md`, `CONTRIBUTING.md`, `skills/components/references/rules.md`, `skills/gnd-existing-applications/SKILL.md`, `skills/gnd-application/SKILL.md`, `skills/milestone/process-phase/references/standing-rules.md`, `skills/milestone/process-phase/references/review-convergence.md`, and prior close records (`mvp-first-planning/007-close.md`, `gnd-application-adoption/004-close.md`, `structured-prove-parsing-plan.md`, `prove-experiments/009-close.md`, `gnd-application-extension/004-close.md`).
- Existing components and code surfaces (`phase.state`, `components.rules`, `components.reach`, `components.index`, `routing.setup`, `sync.copies`, `review.rounds`, `plugins.build`, `plugins.parity`, `plugins.release`, `check_sections`, `review_tool.py`, `devtools/ci_local.sh`), including whether the roadmap workflow currently supports addition-start proof gating or requires new plumbing in Phase 1.
- Existing fixtures and tests (`phase-1-corpus/README.md`, `tests/fixtures/gnd-existing-applications/library/README.md`, `tests/test_tools.py`, `tests/test_gnd_application_adoption.py`), including whether `tests/test_tools.py` already runs against the pinned GND runtime under `uv run --no-project --python 3.11 --with pytest`.
- Live execution of Codex/Claude Code drivers, `beast-3` test execution, and offline synced-consumer behavior.

VERDICT: CHANGES_REQUESTED
