### Material Findings (Plan Blockers)

None. `.planning/milestones/gnd-application-adoption/notes/gnd-application-adoption-plan.md` can be implemented and verified as written for issue #160.

### Non-Blocking Notes (Spec-Gate Details & Unnecessary Requirements)

- **Spec-gate details (not blockers):** Missing/failing baseline refusal (plan line 37) and an adoption-path stale-target refusal before apply (line 41) are required by §2 but not individually enumerated in §9 A4 (line 85), which requires "the §2 outcomes" and replays extension controls (including stale-preview refusal). Exact per-case matrices—and confirming whether Phase 1 must include reservation facts so Phase 2 additive evolution has compatible references (lines 53–55)—belong to the phase 1 and phase 2 spec gates.
- **Unnecessary requirements:** None blocking. Replaying extension controls per plugin in A4 (line 85) adds test surface beyond adoption alone, but it is justified: Phase 2 edits the shared `skills/gnd-existing-applications/SKILL.md` (requiring paired success/refusal evidence under `CONTRIBUTING.md`) and supplies the external Python-predicate evidence that library renewal's native facts do not need (lines 25, 53, 65).

### What Was Verified

- **Sequencing, dependencies, and shared writes:** Both plans define an acyclic sequence matching the owner amendment. Adoption phase 1 runs independently on a separate branch/worktree using a standalone fixture and `tests/test_gnd_application_adoption.py`, leaving the shared skill, extension tests, packaging, parity, and docs untouched (lines 45, 53, 87–90). Adoption phase 2 requires completed adoption phase 1 and extension phase 2 records with both verified revisions as ancestors of the integration head, while extension close remains independent (line 47; extension plan §3). No circular dependencies or premature shared writes exist.
- **Cross-plan and policy consistency:** Baseline (`22393e38`), grace receipt, `review_tool.py` rules, released `dvtm` private token capture, `beast-3` over SSH for local CI, full CI once at close, and non-authorization of execution match across both plans and `.devtools/project.md` (plan lines 20, 73–77; extension plan §1, §8). Phase 2 delivery commands, `dvt-close` payload, `disable-model-invocation: true`, `allow_implicit_invocation: false`, and preservation of `skills/gnd-application/SKILL.md`'s empty-destination guard align with `CONTRIBUTING.md` and the extension plan (lines 24, 59, 69, 85, 96–106).
- **Issue #160 coverage:** A1–A4 cover pre-edit inventory, requirement mapping, native-fact recovery and equivalence (including host-branch removal and preserving denial stdout without renewal effects, lines 12, 63–64), additive policy change (lines 55, 84), zero-write refusals on collision/partial/repeat targets (lines 36–37, 85), unsupported-ID control, and offline paired `dvtp`/`dvtm` verification (lines 85, 93).

### What Could Not Be Checked

- **External GND behavior (`391db8de`):** Not in packet. Could not verify `docs/guides/evolution-and-recovery.md` for A1–A2 recovery (line 39), whether `src/gnd/evolve/service.py#L788-L871` supports A3's new operation and fact types without an owner ruling (line 55 already provides a stop-and-escalate gate), or whether `gnd.api.transition` returns all failed preconditions rather than short-circuiting so overdue priority (line 64) works regardless of evaluation order.
- **Out-of-packet repository artifacts:** Full text of issue #160 beyond the supplied claims, git history (`22393e38`), `phase-1-spec.md`, `reviews/plan-review.md`, `devtools/build_plugins.py`, `devtools/ci_local.sh`, `tests/`, and live `dvtm`/CI execution.

VERDICT: APPROVE
