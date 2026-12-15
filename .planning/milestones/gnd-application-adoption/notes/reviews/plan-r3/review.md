### Plan Review: `.planning/milestones/gnd-application-adoption/notes/gnd-application-adoption-plan.md`

The adoption milestone can be implemented and verified as written once the extension milestone closes and lands. There are **no plan blockers**. Exact CLI/API shapes, fixtures, recovery bundle layout, and test implementations are properly left to Phase 1 and Phase 2 spec gates. Two non-blocking findings (one unnecessary requirement and one minor omission) should be addressed during post-extension reconciliation or the phase spec gates.

### Findings

**Plan blockers:** None.

**Non-blocking findings:**

- **F1 (Unnecessary requirement)** — `.planning/milestones/gnd-application-adoption/notes/gnd-application-adoption-plan.md:73`
  - **Consequence:** Requiring `"Run local CI on beast-3."` in the per-phase paragraph binds execution to an undocumented host absent from `.devtools/project.md` and `CONTRIBUTING.md`, and conflicts with `.devtools/project.md:77-79` and plan line 75 (`"Full CI runs once at close."`) if read as requiring full `devtools/ci_local.sh` on every phase instead of §9's `bash devtools/ci_local.sh parity`.
  - **Reproduction:** Compare `.planning/milestones/gnd-application-adoption/notes/gnd-application-adoption-plan.md:73` and `:75` against `.devtools/project.md:77-79`, where `devtools/ci_local.sh` is for reproducing milestone-close failures when needed and no host `beast-3` is defined.

- **F2 (Minor omission — external tool contingency)** — `.planning/milestones/gnd-application-adoption/notes/gnd-application-adoption-plan.md:53,62`
  - **Consequence:** Phase 2 assumes pinned GND supports adding an operation over positive `current` and `unreserved` facts (potentially adding a fact type if Phase 1 models only original renewal behavior) and reports failed preconditions by identity so overdue takes priority over reserved. Unlike `.planning/milestones/gnd-application-extension/notes/gnd-application-extension-plan.md:46`, this plan omits an explicit stop-for-owner-ruling clause if the pinned tool cannot support these behaviors; Phase 1/2 spec gates and line 53 (`"Stop on refusal or drift"`) mitigate this, but an explicit fallback is cleaner.
  - **Reproduction:** Read `.planning/milestones/gnd-application-adoption/notes/gnd-application-adoption-plan.md:39,51,53,62,82` alongside `gnd-application-extension-plan.md:46`.

### Verified

- **Claim 1 (Workflow & safeguard):** Explicit first-adoption invocation, pre-write inventory/baseline, target-state refusal rules, and preservation of `gnd-application`'s empty-destination/hidden-file guard are specified (lines 24, 31–37, 57, 67, 83).
- **Claim 2 (Traceability, reuse, predicates, unresolved IDs):** Every ID maps to preserve/change with evidence; unresolved IDs block completion; existing extension, build, parity, release, and sync components are reused; library renewal uses native facts while A4 replays the extension Python-provider justification control (lines 14, 25, 39–45, 51, 63, 83).
- **Claim 3 (Change, scope, refusals, paired delivery):** A3 isolates the renewal change; summary and unrelated files stay intact; regressions, destination collisions, partial adoption, and repeat requests stop without writes; both `dvtp` and `dvtm` are tested with `disable-model-invocation: true`, `allow_implicit_invocation: false`, parity gates, and valid `dvt-close` JSON (lines 36–41, 57, 61–63, 81–98), consistent with `.devtools/project.md` and `CONTRIBUTING.md`.
- **Claim 4 (A1–A4 sequencing & coherence):** A1–A4 separate recovery, equivalence proof, additive policy change, and paired delivery while gating adoption on extension close and reconciliation (lines 3, 45, 51–53, 81–83).

### Could Not Check

- **External GND behavior (`391db8de...`):** Cannot verify `docs/guides/evolution-and-recovery.md`, `src/gnd/evolve/service.py#L788-L871` (including whether additive evolution permits new fact types), or whether `gnd.api.transition` reports all violated preconditions by stable identity rather than short-circuiting.
- **Outside-packet artifacts:** GitHub issue #160 text, git baseline `22393e38`, admission receipt, `phase-1-spec.md`, `reviews/plan-review.md`, `devtools/build_plugins.py`, and `dvtm` private-token rules.

VERDICT: APPROVE
