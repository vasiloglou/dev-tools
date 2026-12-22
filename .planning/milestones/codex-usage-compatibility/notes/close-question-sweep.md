# Close question sweep for #256

The [plan](codex-usage-compatibility-plan.md) and [001](../001-plan.md)
ask the same two questions. [002](../002-phase-1.md) repeats both and
adds three. [003](../003-repairs.md) and [004](../004-close-repairs.md)
raise no further questions. The [verification](../evidence/close/final/verification.json)
retains all seven distinct question strings, including the two prefixed
copies from 002. The five decisions below cover every occurrence.

| Source | Question | Disposition and evidence |
|---|---|---|
| Plan 1, 001.1, 002.4 | Which versions have real protocol and measured turn evidence? | **Answered.** The [four real probes](../evidence/close/final/observations.json) exercised only version and experimental schema export for Codex 0.177.4 and 0.179.0 under both providers. The [earlier 0.177.4 pilot](../../unattended-phase-progress/evidence/phase-2/pilot.md) is the only cited live turn. The qualification and edit tests here use synthetic events. |
| Plan 2, 001.2, 002.5 | How can we distinguish configuration drift from protocol failure? | **Answered.** O1 and O2 vary the export at a fixed version before startup. O4 and the consumer tests vary the effective inventory after the probe. Reordering alone preserves qualification. A confirmed change can consume one authorized retry if capacity remains. The cause of the two earlier inventory refusals remains unknown. See [005](../005-close.md) and the [casebook](phase-1-corpus/README.md). |
| 002.1, cost-source | Why did the source comparison exceed the estimate? | **Answered.** The [cost report](../evidence/phase-1/cost.json) covers three integrations, including 1,700 lines of reach evidence and 1,482 lines of roadmap and worker code. Against the integrated #259 parent, the controller added 644 lines through f88d8312. Freeze the comparison base at estimation and report generated inventory separately. |
| 002.2, cost-tests | Why did the test comparison exceed the estimate? | **Answered.** The same report includes 1,443 additions in test_process_roadmap.py alone. The six changed Python test files against b5a90938 through f88d8312 add 622 lines. Count imported tests separately and reserve room for review regressions in the next estimate. |
| 002.3, phase review F6 | Should the contract tables move into finer model decisions and should the temporary directory policy be generalized? | **Carried.** The dev-tools owner will decide during design review before the next controller milestone's spec gate. Both binary comparisons now share require_stable. The broader redesign would change the three approved operations and the private probe boundary. See [F6](reviews/phase-1-r1/FINDINGS.md). |

The final source and test comparisons use `git diff --numstat b5a90938..f88d8312 -- skills/coders/scripts/usage_controller.py 'tests/*.py'`.
They supplement the original phase numbers in 002.

## Plan reconciliation

The [plan gate](../001-plan.md) supersedes the draft label. The
[spec ruling](phase-1-gate.md) resolves D1–D6. The owner granted the
[development capture exception](phase-1-capture.md) separately. It
changes the evidence available for this run alone. No product capture
requirement changed. The disproved assumptions about export annotations,
constraint checks, runtime paths and overlapping alternatives were
implementation errors or gaps in evidence. The repairs enforce the
existing plan. No record requests a change to O1–O5. No new plan
amendment or live pilot is implied.
