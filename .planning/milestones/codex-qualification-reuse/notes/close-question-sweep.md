# Question sweep for #264

The plan and [001](../001-plan.md) ask the same two questions. The
[phase record](../002-phase-1.md) adds two. Each entry below identifies
the result or the remaining owner and decision.

## Which launches consumed a measured turn and what evidence was shared?

The installed O1 example used one measured no-edit qualification and two separately charged work turns in three sessions. The first checkout paid for qualification and its work. The second paid only for work. The OS-user store shares authenticated compatibility evidence. Each checkout retains its own grants, reservations, journal and completion. See test_qualification_reuse and the 22-case selection in notes/phase-1-qualification-repair.md.

## Which changes invalidate reuse, and which stop the run without affecting a valid result?

An exact version, user, workspace or model change selects a separate combination. A binding change needs a verified replacement. Safe inventory drift allows one authorized retry and retains compatible variants. Missing identity, insufficient capacity and refusal do not qualify the new launch. In b69a4ba2 both early and late refusal preserve the prior binding. An uncertain producer blocks use until reconciled. Clear explicitly retires the combination. See tests/test_usage_progress.py and notes/phase-1-qualification-repair.md.

## **cost-index** for the next milestone planner and the close sweep. How much of the index and reach evidence can be forecast from the changed components, search receipts and both parent comparisons before approval? Estimate inventory and reach rows separately.

The approved comparison in evidence/phase-1/cost.json includes 1,782 lines of .devtools material, including 535 lines of module listings and 612 lines of reach evidence. The parent comparison in evidence/phase-1/comparisons.json isolates 1,497 .devtools lines against #266. For the next estimate, count touched module rows and planned search receipts separately, then budget reach evidence for each changed arm against both parents. Track integrated changes separately.

## **live-identity** for the owner before any live pilot. Do supported clients actually return both identifiers on each check, and when do they emit account changes? Continue to refuse uncertain identity. No pilot was authorized.

The saved schemas permit missing identities. The synthetic account and notification tests establish refusal behavior only. No live pilot is authorized. Retain the identity requirement until live availability is established. dev-tools owner will decide before any live pilot or change to the identity requirement.

## Carryover from #256

The owner approved D7 in the [spec ruling](phase-1-gate.md). The
three existing protocol decisions and private probe boundary remain.
The dev-tools owner retains broader contract decomposition and probe
directory generalization for the next protocol redesign.

## Refuted premises and plan disposition

The close controls showed that authorization can change after a thread
has started, and that a terminal event can precede recording a measurement.
The [repairs](phase-1-qualification-repair.md) meet the original requirements
in sections 6.2 and 6.3 of the spec. No plan text or acceptance criterion
changed. The owner waived further reviews and limited retesting to the
affected paths for this close.
