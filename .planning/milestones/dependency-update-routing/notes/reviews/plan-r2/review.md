**Scope.** Reviewed `.devtools/project.md` (rules), `.planning/milestones/dependency-update-routing/notes/dependency-update-routing-plan.md` (plan), and `.planning/milestones/dependency-update-routing/notes/phase-1-spec.md` (spec). Line numbers are 1-based within each file's supplied text. Files treated as evidence only.

## Findings

**F1 — The §9 advance rule cannot be computed as written (plan:77; cf. plan:48).**
"Advance only with fewer stale edits in at least two of three dependent pairs" — "dependent pair" is never defined, and the stated design yields no "three": 2 fixtures × 3 repeats gives 6 matched native-vs-routed pairs (per fixture×repeat), or 3 only if aggregated across fixtures per repeat, which the text does not say; if "pair" means fixture-internal producer–consumer pairs, the count depends on unstated fixture structure. Same paragraph: "relay time exceeds 25% … in two dependent runs" names no denominator, and "10% … overhead on independent work versus native" leaves "independent work" (which workers/tasks) undefined. This is consequential: it is the milestone's adoption decision, and plan:83 asks the owner to rule on "§9 thresholds" — a ruling cannot execute an undefined unit.
*Repair (plan §9):* define the pairing unit and denominators, e.g. "a dependent pair is the matched native/routed runs of one repeat, aggregated over both fixtures (3 pairs); advance requires fewer stale edits in ≥2" — or "per fixture×repeat (6 pairs), ≥4 of 6"; "two or more of the six routed-arm dependent runs"; and define "independent work" as tokens/time of workers sent no notice, measured from capture.

**F2 — Spec leaves D1 open while its tests and the plan already decide it (spec:49, spec:57; plan:40).**
Spec §7 presents D1 ("Count stale edits at edit time or only at integration?") as an open owner ruling, but spec §8 line 57 hard-codes the edit-time answer ("Expect stale-edit on that edit even after later repair"), and plan §4 Phase 1 (line 40) already mandates it ("Identify the first edit using superseded bytes") — as does the spec's own §3 obligation to discharge plan §§1–4 via §§6 and 8. If the owner rules D1 "integration only," §8's expected verdicts contradict the ruling; as written the spec is in a contradictory state.
*Repair:* close D1 in §7 as decided (edit time, citing plan §4 Phase 1) and drop it from the owner-ruling list (spec:71), or mark the line-57 case conditional on D1.

## What I verified

- Run arithmetic: 2 fixtures × 3 arms × 3 repeats = 18, consistent between plan §4 Phase 3 (line 48) and §9 (line 77).
- Sequencing and gates: R1 after plan and spec gates, R2→R3→R4 consistent across plan §§3, 4, 9; the spec's pytest command (spec:54) matches project.md's focused-gate form exactly.
- Review instrument and record placement: other-tool independent reviewer with high effort ceiling; phase rounds under the milestone's `notes/reviews/` — both match project.md ("Review instrument", "Where rounds are kept").
- Owner gating: `auto=false` with plan/spec rulings pending (plan:3, spec:3, spec:71) is consistent with project.md's "What needs the owner each time."
- Standing rules: spec §4 (lines 20–27) names all seven project rules and discharges or excuses each, per project.md's table; phase 1 touches no `devtools/`/`skills/` module, so plugin rebuild/version/index obligations are not triggered — consistent with project.md's component-index scope (build script itself not in packet).
- Naming/folders: milestone named for what it delivers, folder under `.planning/milestones/`, per project.md; the plan's `../../../../.devtools/project.md` link resolves correctly from its location.
- Scorer design vs tests: each §6 check (shape, conflicting duplicates, path escape, digest mismatch, reversed seq, unauthorized publish, idempotent republish, late-delivery no-op, verified-input requirement, stale-use/stale-edit, missing use/verify, restore-after-invalid control) has a corresponding §8 case plus the mutation requirement; implementable as a test-local helper. Answer key kept out of worker inputs (spec:41) as the plan requires.
- Hash formats: 40-hex git baseline and 64-hex admission digest well-formed; spec's short baseline `fa7dc530` matches the plan's full SHA.

## What I could not check

- Everything outside the packet: `.planning/PROJECT.md`, `notes/reviews/` rounds and digests (including whether plan-r1's independent review was completed after Claude Code's limit, plan:3), the December 10 research note, issue #112, the context-plan link target, and the cited skill texts (`verification-selection.md`, `agent-delegation.md`, `components_index.py` facts such as `component_uses`/`component_runs`, plan:21–24).
- Whether the released dvtm spec template requires a section 1 — the spec's numbering starts at "## 2. Provenance" (spec:5); all sections the obligations table references (§§4, 6, 7, 8, 11) exist, so this is a template-conformance question only.
- The exact diagnostic string format for `score_trace` ("exact verdict assertions", spec:54) — underspecified but pinnable inside the test file; not treated as a finding.
- Whether the admission/baseline hashes exist in git, and whether process-phase step names (admission, harvest, usage_capture.py arm, live check) match the released skill text.

VERDICT: CHANGES_REQUESTED