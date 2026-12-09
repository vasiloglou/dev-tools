# Findings ledger — plan-r4

Claude Fable 5.2 returned `REVISE` at `high`. [The brief](BRIEF.md) binds this review to the preserved round-four [plan](reviewed/review-panel-plan.md) and [spec](reviewed/phase-1-spec.md). [The full review](review.md) confirms the design for sealed synthetic qualification and for distinguishing ordinary outages, stale input, control incidents and interruption. It assessed documents only. The plan gate remains pending.

| ID | Finding | Reproduced against the drafts | Class | Disposition | Notes |
|---|---|---|---|---|---|
| B1 | An incident can disable the affected profile while another profile retains the same unsafe controls | Yes | Blocking | Open | Spec §6 associates qualification state with an immutable route pin and profile, but the effect table does not define the scope of the disable action. A shared boundary failure in light can leave full eligible. Define route identity separately from per-profile evidence, hold all relevant profiles, and test the cross-profile refusal. |
| B2 | A successor pin can bypass the owner's readmission ruling | Yes | Blocking | Open | Spec §6 requires an owner ruling on a disabled pin, but a new declared pin gets new qualification without an explicit inherited seat hold or named promotion authority. Carry the seat hold across replacement pins, require explicit owner acceptance and readmission, and test the attempted bypass. |

The review also records hardening on evidence checks after transport errors, outcome reason mapping, exception eligibility while a route is held, the verification entry point and evidence consumers, synthetic fixture generation and recovery terminology. No live provider capability was verified in this round.

## Repairs submitted in round 5

| Finding | Draft change |
|---|---|
| B1 | Plan §5 and spec §6 hold the fixed seat ID in one authoritative safety record. The hold fences both profiles and every configuration. T8 exercises a Light incident against Full preflight and an already admitted Full launch, including cross-driver and config reload checks. |
| B2 | Spec §6 separates owner acceptance of per-profile qualification from explicit readmission of a candidate pin against the current incident and seat generation. T6 covers same-pin and successor qualification without readmission, stale and incomplete rulings, and successful reproduction with a new grant after the owner approves. |
