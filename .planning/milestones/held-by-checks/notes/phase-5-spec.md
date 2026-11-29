# Phase 5 · Register phase branches and check a coder's working tree

## Obligations

| Source | Deliverable and control |
|---|---|
| Issue 55 parts 2 and 5, OO.3, O55.2, C5, P5.1–4 | The phase tool registers existing local branches by full short name. State from earlier versions contributes its phase_branch. Inspect local branch tips against the base and the phase's other registered branches, including trial branch locations. Report branches with commits to the current phase directory or a plan's task files, including unit tests. A branch is never subtracted from itself. Exercise the same topic before and after registration, merged base edits, unrelated paths and a branch at the phase tip. |
| OO.4, C3b, P5.8, D20–22 | Git supplies observations and the pinned GND judges the registration rule. An enabled transition with a relevant unregistered branch exits 1 and names the branch and remedy. A missing judgment exits 2. Neither failure changes state or roadmap. No DEC waives the rule. The full status reports registered and unregistered relevant branches. |
| K5, K9, P5.5 | Run public status on a local repository with 200 or more local branches. Time the command including rule judgment; record fixture size, elapsed time and exit. Reuse Git history and tip observations to avoid repeatedly walking the same history. |
| O55.5, P5.6–7 | Extend the existing round command used by supervisors. Run project component, search and rule checks that apply over the complete working tree relative to the round base, including a new unstaged module. Print the commands or result and append a summary of actual outcomes to the round log in the active phase evidence directory. Preserve existing path and line-budget controls and their legacy output when no project checks apply. Verify both success and refusal. |
| D4, D5, D18, D21, K11, S0.1, S0.6 | One branch and PR for phase 5. The branch check defaults off for existing installations and is enabled by the phase example for new adopters. Trial branches use the phase 4 register. Check old state without the new field and preserve normal off-mode output. |

## Interfaces and impact

Use the public plugin and synced commands from project roots. Add `branch --register NAME --phase NN` for an existing local head. Registration is idempotent and preserves the checkout. Keep `branch --set` compatible and ensure its selection is registered. Persist additional registrations by phase, with structured data that preserves Git names such as those containing commas. Switching phase must keep each phase's explicit registrations separate. Preserve unrelated fields and plan text.

Use the workflow's standard JSON envelope. Report the applicable branch observations in full `status` and consume the rule verdict before either `advance` or `complete` writes a file. Only local heads are in scope. A branch can be relevant after its files changed and changed back: inspect reachable commits rather than relying only on its end-to-end tree diff. Compare the phase folder and paths read from the existing plan parser using literal Git paths. Report unavailable observations as such. Use GND v0.6.0 at `4fa91552f34fb5ba1305bd9c3642bc27b76fe86a`, verified as the latest public release at preparation. Reuse the existing configured GND launcher, two-example rule test and reporting conventions.

The existing round allowlist, line budget and ignore options continue to apply. For projects with a catalog, check the component map against the round base including unstaged and untracked work. Use the existing search checker on that working-tree view and run project rules where configured. Exercise the supervisor invocation with an unstaged unassigned module, a repaired module and a project with no checks. A failure preserves the working tree and Git index. Recording a line cannot attest that a supervisor actually read the diff or that the round command ran on a different machine.

## Verification, evidence and scope

Start with the existing released-on-main phase tool refusing the new public registration control. Verify branch registration, history and rules in real Git fixture repositories, and time full status on a 200-branch fixture. Capture the public status, refused advance, register and repeated advance sequence for the phase page. Run the tools suite, all rule example gates, plugin comparison, strict index and changed-index checks, and the full suite. Run the mandatory independent diff review, reproduce and dispose findings, then record the refactoring review and each command's actual exit.

The component index searches for branch status and round commit checks identify phase.state, its plan reader and trial register, components.index, components.rules and the coder round gate. Reuse those entry points. Update the Implement and Orient references, state and summary templates, both plugin distributions and the phase page. S0.2–3 require portable readers and failing public controls, S0.4 reserves closure of issue 55 for phase 6, S0.5 requires the refusal at the state transition, S0.7 binds machine decisions to structured facts and S0.8 assigns the branch verdict to GND. The same instructions must work for Claude Code and Codex. Publishing hooks, CI for adopters, tagging a release and merging a phase 5 PR are outside this phase's implementation.

## Spec gate

Delegated approval (`auto=true`), 2026-11-29. The owner requested phase 5
from the merged main and authorized local commits beginning with the failing
acceptance check. PR 65 merged at `4ccb2249c4d7a23cb90bf0f698c5e8b1a2faf386`
after its three GitHub gates succeeded and the owner authorized the one-time
review bypass at `1c882f2`. The executable acceptance control exercises the
normal branch command. The opt-in setting is `phase_branch_check`. The
registration command is available independently of that setting. The
phase evidence log records a round's actual check outcome. An omitted
optional spec review adds no independent evidence.
