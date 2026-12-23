# Reliable delivery · plan review 1

Claude Code (`claude-fable-5-2`, high effort) reviewed the [committed plan](../../reliable-delivery-plan.md) at `64847da17b110523462d3e01660abf8e256703a2`. The [independent answer](review.md) requests changes. The owner requested five amendments and retained two deferrals. The amended plan awaits a ruling.

## Findings

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes | Seat | Action | Obligation | Target | Why now | Prior repair |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| F1 | The immutable input includes the handler to change | yes | blocking | fixed | 6fb5f3547c3d40d26a047b9afd9d29704e009e93 | The plan pins the event fixture from 5c8baf47. Source-only changes kept prerequisite exit 0. A fixture change produced exit 1. | claude | simplify | delivery | §0 | The first handler edit would stop progress. | none |
| F2 | Three decisions share one incompatible consumer | yes | blocking | fixed | 6fb5f3547c3d40d26a047b9afd9d29704e009e93 | The installed route lookup exited 0 for the structured operations. Sections 0 and 9 require separate proofs at the three callers. Consumer verification belongs to the implementation phases. | claude | simplify | delivery | §0 | The first ruling freezes the binding. | none |
| F3 | The boundary for hook edits is ambiguous | yes | hardening | fixed | 6fb5f3547c3d40d26a047b9afd9d29704e009e93 | Sections 4 and 7 allow changes to the shipped diagnostic handler after spec approval. Live registration, settings and eligibility stay unchanged. | claude | simplify | delivery | §§0 and 7 | The phase 1 spec needs a clear scope. | none |
| F4 | The ordinary submit control could require live delivery | yes | hardening | fixed | 6fb5f3547c3d40d26a047b9afd9d29704e009e93 | Sections 4 and 9 specify ordinary synthetic submit and stop controls. Both installed handlers completed one observation on beast-3. Live Desktop behavior remains unverified. | claude | simplify | privacy | §§4 and 9 | The owner needs a reproducible acceptance criterion. | none |
| F5 | Historical evidence for two holds is absent from this branch | yes | completeness | deferred | — | Neither aa1d0bb1 nor d0441bf6 is an ancestor. Keep both holds. Include sanitized evidence and source digests with the decision report. | claude | defer | decisions | Phase 4 decision report before close | The earlier studies remain paused. | none |
| F6 | Privacy and study decisions lack explicit verification mapping | yes | completeness | fixed | 6fb5f3547c3d40d26a047b9afd9d29704e009e93 | Section 9 binds privacy to the delivery test. Section 10 assigns a separate close question to each study. All six active obligations and three deferral IDs were checked. | claude | simplify | decisions | §§4 and 9 | Separate the owner’s decisions from executable panel coverage before the gate. | none |
| F7 | No explicit transition for three API seats | yes | hardening | deferred | — | The existing panel permits API routes for GLM, Qwen and DeepSeek. Specify how unqualified seats refuse and how quorum is reported. Keep the minimum and route requirements intact. | claude | defer | harness | Phase 4 spec and route matrix before implementation | Line 85 already requires a verified route or specific refusal. | none |

## Verification and judgment

On beast-3 the unchanged plan’s prerequisite, staged and commit-range checks exited 0. The four planning status commands also exited 0. These results apply to the draft before implementation.

- **F1.** In a fresh clone, `phase_tool.py check --prerequisites --milestone reliable-delivery` exited 0. Appending only a comment to `skills/coders/scripts/usage_capture.py` produced `BAD_PREREQUISITE` with `changed input directory: skills/coders/scripts` and exit 1. Restoring the file returned exit 0. The released `milestone_state.py` checks the approved and current trees in `plan_prerequisites`.
- **F2.** Ran `phase_tool.py adoption --milestone reliable-delivery --permit extend --verify` first with only `capture_probe_matches` bound to `skills/coders/scripts/usage_capture.py:hook`. Exit 1 required every decision. Adding `decision_manifest_valid` and `panel_harness_eligible` at their separate builder and review consumers returned `consumer differs from approved plan`, exit 1. The declared short name fails even for the first path. The `--route-only` variant exited 0 and provided no consumer proof. I raised this from hardening to blocking because the documented verification cannot run as declared. A valid application proof would resolve it.
- **F5–F7.** The historical branches have local evidence outside the reviewed tree. The coverage reader permits shared requirements and checks mappings at the spec. The gap is what those commands can observe. No one-to-one rule or automatic failure from absent deferral rows was established. The panel currently lists four CLI drivers and permits API seats to use CLI drivers. The actual number of available seats remains unknown.

## Measurements at review

Initial and current measurements agree. There is no previous version, growth warning or phase spec. The verdict applies only to this draft.

| Scope | Words | Gates | Obligations | SHA-256 |
|---|---:|---:|---:|---|
| Plan | 2688 | 4 | 7 | `83ad4702d242623f38b12084877a0710f96d0c33c8387a0b8ea17420fb038eb6` |
| Phase 1 | 134 | 0 | 2 | `ba95abb4c137d3efe769aec7fb3e6627542c5b7b7ca9d78e1933184ee7d0a682` |
| Phase 2 | 97 | 0 | 1 | `c28dac3f66e510b4a2260e81ca4c8ce1e345b5d5993f479a5eec0b59bb5cc407` |
| Phase 3 | 125 | 0 | 2 | `5018b58af171df4e71ca156e2ab8c365f7bb3047fcc649cb5b674a40f780027d` |
| Phase 4 | 120 | 0 | 2 | `9d93b90d96347c4076ad9985effe449bbba31eafd806e22ed14fae0258fa8a18` |

The one authorized review reported seven findings. Initial classification at `a5976e57` left five open and deferred F5 and F7.

## Amendment for the plan gate

The owner requested F1–F4 and F6 addressed and F5 and F7 left deferred. The [amended plan](../../reliable-delivery-plan.md) at `6fb5f3547c3d40d26a047b9afd9d29704e009e93` has SHA-256 `710c892bf22f550965336520837eb0289d60bc562e706227aed44569cc4e4448`. Only the original draft has an independent opinion. The owner’s approval remains pending.

On beast-3 the released reader compared the amendment against the first and previous draft, both `64847da1`. Four planning checks exited 0 with no growth or transfer warnings. Phase 1 has 128 words and phase 4 has 113. Phases 2 and 3 are unchanged. The plan has 3,064 words and four executable gates. The six active obligations map to those gates. The former `decisions` row moves to the close sweep with separate deferrals for study-288, study-209 and study-221.

The fixture comparison used both installed handlers. No event and an ordinary event on unarmed main left the journal unchanged. An ordinary synthetic B pair produced one observation per installation. These are baseline controls. The proposed diagnostic and phase-specific model proofs remain future work. No further review round ran.
