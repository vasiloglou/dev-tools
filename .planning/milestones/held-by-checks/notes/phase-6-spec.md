# Phase 6 spec — Install the checks

## Obligations and verification

| Plan | Public control |
|---|---|
| P6.1, P6.6, P6.7, D9 | Deliver an executable pre-commit hook and repeatable local installer. Respect existing custom hooks and active Git hooks, preserve their bytes and configuration, and print a manual invocation on conflict. Doctor distinguishes fresh clones from installed clones for projects that took the unit. Existing adopters see a newly available unit before they choose it. |
| P6.2, P6.3, P6.8 | Each example installs through sync after_apply and delivers the index and PR job. A real staged module without a component is refused, then accepted when assigned and its configured search obligation is discharged. Check only the staged tree for the commit. Optional absent equipment is named. A required check that cannot run refuses. |
| P6.4, P6.5, D8, D20 | Run configured project commands and report the command, its exit and findings. A committed override names the failing command, affected files and reason and a valid decision in phase projects. The override is visible in the judged tree and its use is printed. Missing equipment and unavailable judgment cannot be excused. |
| P6.9, P6.12 | Judge each commit in a pull request against its parent using immutable revisions. The first bad commit remains visible after a later correction. The delivered job pins GND and checks the actual PR head. The local branch population is a clone observation and is explicitly outside the PR job. |
| P6.10, P6.11, D22 | An enabled requirement depends on an available supported GND judge. Exercise missing/old GND, failed judgment with exit 2, and a genuine finding. Verify hook, PR, doctor, takeover, rehearsal, advance and complete through their public routes, with HEAD, launch and phase-state preservation as applicable. |
| D15, O54.5, O55.3 | Use the unit and search requirement in dev-tools. Update both adopter configurations, installation guidance and the project’s gates. Existing projects opt in by taking the unit. The PR supplies the workflow run URL; issue closure follows completed gates and the owner’s GitHub direction. |

## Interfaces and implementation

Keep one shipped unit under skills/ with an executable hook and a Python entry point for installation, staged checks and revision-range checks. Reuse the component index’s staged and range commands, existing project-rule and phase judgments, committed override data and settings discovery. A private temporary checkout can execute project commands against the actual staged or committed bytes. Preserve the caller’s Git index and working tree. Run commands with explicit argument vectors. Keep hook installation local to the checkout's Git configuration. A new clone installed from Git requires the local installer and doctor reports that condition.

## Gates and standing design rules

The first control applies each shipped example and makes a real commit attempt. Run focused sync, hand-off and hook tests, public examples, generated plugin equality, strict index and changed-index checks, all existing GND example gates, independent diff review and the local CI matrix. CI and the example workflow must exercise the shipped range command. The hook and CLI have regression tests. Both plugins are generated and versioned together. Adoption guidance names the demonstrated failure. Unit logic is shared and both agents consume the same instructions. Site command captures come from the real fixture. Update the pages describing adoption, components and phase work together with the behavior.

## Boundaries

An undelivered hook cannot act in that clone. The PR workflow supplies a separate enforcement point for local Git bypass. A branch present only on another machine cannot be inferred from a PR. Recorded command results attest only the checks actually run.

The whole unit is skills/commit-checks. Both examples sync it to .devtools/commit-checks. The public entry points are scripts/install.py and scripts/check.py with --staged or --range BASE..TIP. Project commands have stable names and explicit argument vectors. The adopter settings live at .devtools/commit-checks.settings.json. GND v0.6.0 was the latest public release at the gate.
