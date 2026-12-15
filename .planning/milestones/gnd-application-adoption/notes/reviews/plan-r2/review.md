### Plan blockers

1. **Approval gate contradicts the extension prerequisite**
   - **File and line:** `.planning/milestones/gnd-application-adoption/notes/gnd-application-adoption-plan.md` lines 3, 27, 39, 103 (context: `gnd-application-extension-plan.md` lines 3, 48).
   - **Consequence:** Line 39 states this draft cannot be approved until the extension milestone closes and this plan is refreshed against the landed revision (`Refresh this draft against the landed revision before approval`), whereas lines 27 and 103 defer reconciling extension close residuals (including model-change limits) to before Phase 1 / the first spec ruling. Because §§2–3 (lines 32, 35, 39, 43) delegate baseline, ownership, source-recheck, diff, and test-harness contracts to an unlanded extension milestone, the plan cannot be approved or executed on baseline `22393e38` as written.
   - **How to reproduce:** Compare lines 3 and 39 (`Blocked on extension`; `Refresh this draft against the landed revision before approval`) with lines 27 and 103 (`before phase 1`; `before the first spec ruling`), and check `gnd-application-extension-plan.md` lines 3 and 48 (still an unapproved draft whose GND model-change feasibility is deferred to its Phase 2 spec gate).

2. **Contradictory routing rule for an already-modeled target and missing candidate-apply / partial-adoption boundary**
   - **File and line:** `.planning/milestones/gnd-application-adoption/notes/gnd-application-adoption-plan.md` lines 32, 34–35, 49, 63, 68, 84 (context: `gnd-application-extension-plan.md` line 36).
   - **Consequence:** Line 32 requires confirming the owner selected first adoption, then states both `Route a clearly modeled target to extension` and `Stop if the evidence is ambiguous, partial or in conflict with the selected target.` On a repeat invocation of adoption against an already-adopted app, those two sentences conflict (auto-route to extension vs. stop on conflict with the selected target). In addition, §2 generates only in an isolated candidate (line 34) and line 68 excludes generating into the live project root, without defining the controlled candidate-to-target apply step (unlike `gnd-application-extension-plan.md` line 36) or what target artifact footprint distinguishes a complete adoption (recognized on repeat routing, lines 49 and 84) from a partial prior adoption (must stop before writes, lines 32, 49, 63).
   - **How to reproduce:** Read line 32 end-to-end against lines 49 (`repeat invocation recognizes the model`) and 84 (`partial adoption and repeat routing`), then inspect §§2–4 for any apply-to-target step or complete-vs-partial criteria.

3. **Inherited `gnd-application` publication/stdout rule conflicts with preserving host denial output, and A3 dual-violation precedence is unspecified**
   - **File and line:** `.planning/milestones/gnd-application-adoption/notes/gnd-application-adoption-plan.md` lines 12, 27, 34, 49, 83 (context: `skills/gnd-application/SKILL.md` lines 88–96; `phase-1-spec.md` line 59).
   - **Consequence:** Line 27 adopts the delivered publication rules, which in `skills/gnd-application/SKILL.md` lines 88–96 reserve CLI stdout strictly for accepted effects and leave output untouched on denial/failure. That directly conflicts with preserving an existing host's denial formatting (line 34; illustrated in `phase-1-spec.md` line 59 where `L2` writes `denied overdue` to stdout with exit 1). Separately, in A3 (`overdue=true` and `reserved=true`, lines 49 and 83), two preconditions fail at once; the plan requires preserving the overdue denial reason without defining how the host maps multiple failed GND preconditions into a prioritized reason without violating §0's `One decision owner` rule (line 12).
   - **How to reproduce:** Compare adoption plan lines 27, 34, 49, and 83 against `skills/gnd-application/SKILL.md` lines 88–96 and `phase-1-spec.md` line 59 (`L2`), then trace A3 on `{"id":"L7","overdue":true,"reserved":true}`.

4. **A3 policy-change mechanism (GND evolution vs. direct model edit + regeneration + adapter update) and post-change provenance are unspecified**
   - **File and line:** `.planning/milestones/gnd-application-adoption/notes/gnd-application-adoption-plan.md` lines 35, 49, 103 (context: `gnd-application-extension-plan.md` lines 35, 48; `phase-1-spec.md` line 71).
   - **Consequence:** A3 is the milestone's only behavior change (Issue #160 criterion 3), adding a reservation restriction not present in the Phase 1 recovered model (requiring a new model fact/precondition, regenerated code, and an adapter update). Unlike `gnd-application-extension-plan.md` line 35, adoption plan line 35 says only `apply the approved delta` and `separately identify the current model`—leaving unspecified whether A3 must use GND's evolution preview/apply workflow or direct model authoring, what happens if pinned GND `391db8dea8f0fd488d1e07fce7fae34d3579bb52` cannot evolve that change (unresolved per `gnd-application-extension-plan.md` line 48), and which recovery vs. current model artifacts remain in the adopted application vs. milestone notes once the model diverges from the frozen source.
   - **How to reproduce:** Compare adoption plan lines 35, 49, and 103 with `gnd-application-extension-plan.md` lines 35 and 48, noting that `gnd recovery verify` binds the recovery report to the frozen original source while A3 intentionally changes the model away from it.

### Non-blocking plan inconsistencies (fix during plan refresh)

5. **Codex explicit-invocation policy file (`agents/openai.yaml`) not addressed in §5**
   - **File and line:** `.planning/milestones/gnd-application-adoption/notes/gnd-application-adoption-plan.md` line 55 (context: `CONTRIBUTING.md` lines 221–229).
   - **Consequence:** Line 55 specifies `disable-model-invocation: true` in `SKILL.md` while claiming to cover both Claude Code and Codex explicit invocation, but omits Codex's `agents/openai.yaml` (`policy: {allow_implicit_invocation: false}`) contract from `CONTRIBUTING.md` lines 221–229.
   - **How to reproduce:** Compare plan line 55 with `CONTRIBUTING.md` lines 221–229.

6. **Unresolved-requirement control assigned to A3 in §1 but to A4 in §§4 and 9**
   - **File and line:** `.planning/milestones/gnd-application-adoption/notes/gnd-application-adoption-plan.md` lines 25, 49, 83–84 (context: `phase-1-spec.md` line 94).
   - **Consequence:** Traceability mismatch between §1 (`A3 approved change and unresolved control`) and §§4/9 (`A4 ... unsupported requirement` / `unresolved ID`), while `phase-1-spec.md` line 94 also puts unsupported rows in Phase 1 (`T6`). Similarly, §1 line 25 maps `#160 criterion 2 ... explain Python` to A2, though the library fixture uses only native facts (`phase-1-spec.md` lines 26, 71); the plan should state explicitly that adoption tests the negative boundary (line 34) while positive Python-predicate justification is carried by extension + A4 replay.
   - **How to reproduce:** Compare line 25 with lines 49 and 83–84.

7. **Hardcoded Claude Code reviewer in §8 conflicts with `.devtools/project.md` when the driver is unselected**
   - **File and line:** `.planning/milestones/gnd-application-adoption/notes/gnd-application-adoption-plan.md` lines 72, 74 (context: `.devtools/project.md` lines 83–87).
   - **Consequence:** Line 72 fixes Claude Code as the plan and close reviewer while line 74 defers driver selection to each phase gate. If Claude Code drives Phase 2 or close, line 72 conflicts with `.devtools/project.md` lines 83–87 (`the reviewer is the other tool`).
   - **How to reproduce:** Compare plan lines 72 and 74 with `.devtools/project.md` lines 83–87.

### Details properly left to later spec gates

- Exact library fixture structure, CLI arguments, line-count estimates, and `L1–L5` test cases (Phase 1 spec gate; drafted in `phase-1-spec.md` §§6, 8).
- Exact GND CLI flags, population representation, adapter imports, and report schema bindings against the landed extension implementation (`D3` in `phase-1-spec.md`).
- Exact A4 installed invocation commands, fixture hashes, concrete unsupported-requirement scenario, `cells.json` digests, and whether A4's installed runs use an offline harness or owner-authorized live agent runs (Phase 2 spec gate; plan line 84).
- Phase driver selection, focused gate cadence, and optional native `dvt-close` selection (plan lines 74, 95, 98).

### What I verified

- Inspected all six files in the supplied packet: `gnd-application-adoption-plan.md`, `phase-1-spec.md`, `.devtools/project.md`, `CONTRIBUTING.md`, `skills/gnd-application/SKILL.md`, and `gnd-application-extension-plan.md`.
- Verified `phase-1-spec.md` line 7 references `gnd-application-adoption-plan.md` at SHA-256 `5b84e6ca0cb7c1afa3b86f1a0389a7939fb723619cabe7d2a9b8da58ed8ffbc6`, matching the packet digest.
- Checked internal consistency of `gnd-application-adoption-plan.md` §§0–10 and cross-checked its coverage against all four Issue #160 claims, project standing rules/gates in `.devtools/project.md`, paired plugin parity and invocation rules in `CONTRIBUTING.md`, the `gnd-application` guard/publication contract in `skills/gnd-application/SKILL.md`, and the upstream dependency in `gnd-application-extension-plan.md`.

### What I could not check

- **External GND behavior at pinned revision `391db8dea8f0fd488d1e07fce7fae34d3579bb52`:** The external recovery/evolution guide (`docs/guides/evolution-and-recovery.md`), `recovery-contract.md`, and the GND CLI/API are outside the supplied packet. I could not verify `gnd recovery inventory` / `gnd recovery verify` flags, bundle layout, or exit codes (`3` and `66` in `phase-1-spec.md` line 90); whether pinned GND supports evolving a model to add a new fact type and precondition for A3; or whether `gnd.api.transition` reports all failed preconditions with deterministic IDs/ordering when both `overdue` and `reserved` fail.
- **Unincluded repository artifacts and execution:** I could not inspect git baseline `22393e38`, milestone admission receipt `785ad380df51e62f4e29335578ce1e20ebc6c766c43dccb58b023047f1c42bf6`, `.planning/milestones/gnd-application-skill/005-close.md`, `devtools/build_plugins.py`, `devtools/plugin_parity.py`, `devtools/plugin_inventory.json`, `devtools/ci_local.sh`, `devtools/release_plugins.py`, `tests/fixtures/plugin-parity/cells.json`, any `skills/gnd-application/agents/openai.yaml`, `docs/*.html`, or `examples/*-project.devtools.toml`. No tests, CI, or commands were run.

VERDICT: CHANGES_REQUESTED
