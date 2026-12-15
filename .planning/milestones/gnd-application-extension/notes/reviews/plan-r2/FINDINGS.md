# Extension plan review · Findings ledger

Gemini requested changes on 2026-12-14. Antigravity returned `gemini-4-neon-high` at high effort. The owner selected this provider for both plan reviews after Claude reached its weekly limit. The first attempt produced no opinion. This is the first substantive review of these bytes.

[Plan](../../gnd-application-extension-plan.md) SHA-256 `1b41c30776021a628cd8d7ece5744027b83eaf51e041cb05115b750fa7068a10` · [Brief](BRIEF.md) · [Review](review.md) · [Run](run.json)

The IDs below match Gemini’s numbered findings. Codex checked the claims by inspection at `22393e38` and assigned the classes and dispositions. No plan, spec or implementation change is included. Two of five findings block the plan.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| 1 | Explicit invocation in Codex | yes | blocking | open | — | Plan lines 52–56 name the frontmatter alone. The builder excludes the agents folder and makes exceptions for three other skills. Add the Codex policy, ship it through both plugins and sync, and prove removal or a permissive value fails. |
| 2 | Reviewer independence after a driver switch | yes | hardening | open | — | Lines 70–72 select Claude even if Claude drives close. Project policy lines 84–88 require another tool. Select by driver and document the authorized Gemini substitution for this plan review only. |
| 3 | Demonstrating E4 through the installations | yes | blocking | open | — | Lines 48, 56, 81 and 95 leave the behavior trial method and required client coverage unspecified. Define how each of seven cases per installation reaches the actual instructions and how close checks the evidence. Establish a feasible model change before relying on it. No paid-run count follows from this requirement. |
| 4 | Focused regression coverage and repository checks | yes | hardening | deferred | — | Target the extension phase 2 spec. Line 74 already requires strict index, changed, staged and range checks. Identify the affected components, refresh them and include the existing GND test file alongside the new tests. Apply search evidence to new modules. There is no unconditional extra ownership ruling under current grace. |
| 5 | Referencing a pending spec creates a cycle | no | completeness | rejected | — | Lines 46 and 80 define the observable E1–E3 outcomes and delegate detailed cases to the spec. Its section 8 exists and its plan digest matches. A later amendment requires refreshing the binding before approval. No spec approval is required to review the plan. |

## Driver verification

- [Builder lines 187–203](../../../../../../devtools/build_plugins.py#L187-L203) and line 85 explain why adding a policy file alone would lose it. The existing GND installation contains only SKILL.md in both packages. The [Codex skill documentation](https://learn.chatgpt.com/docs/build-skills) gives the default for `allow_implicit_invocation` as true. Include `policy: {allow_implicit_invocation: false}` in the installed inventory and negative controls.
- The [pinned evolution implementation](https://github.com/vasiloglou/gnd-public/blob/391db8dea8f0fd488d1e07fce7fae34d3579bb52/src/gnd/evolve/service.py#L788-L871) permits an additive operation under stated conditions. Editing an existing operation is refused with exit 18. The [badge adapter](../../../../gnd-application-skill/notes/phase-2/trial/app/service/badge.py) selects `record_entry` by ID. Adding another operation alone will not demonstrate a changed result on that CLI. Select an observable supported example with a caller and retain a stale-preview refusal. The exact fixture and commands can be fixed at the phase 2 spec gate.
- The old malformed fixture contains `{"person":"Ada"}`. It remains distinct from the proposed members envelope. No application execution, CI or live client trial was part of this review.
