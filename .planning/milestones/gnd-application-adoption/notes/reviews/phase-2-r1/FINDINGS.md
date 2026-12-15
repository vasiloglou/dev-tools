# Adoption delivery review

Gemini reviewed all 32 changes in the phase diff including the spec. It checked parity pins, both installed procedures, release metadata, routing instructions, old caller, prior equivalence, stale previews and changed case. The packet truncated later whole-file copies, including the plan. Gemini did not execute the commands or recompute the raw capture digests.

[Controls run against the reviewed sources](../../phase-2/review-controls.md)

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | Adapter accepts inconsistent reports and lacks final ownership controls | yes | blocking | fixed | 613b31db9fb852ad99ff4779c788e311da7da807 | Test malformed type and verdict cases and model mutation directly. Denied hypothetical facts are real GND output. Verify that no effect is published. |
| F2 | Existing connections classified by a single exact snapshot and reverse evidence unchecked | yes | blocking | fixed | 613b31db9fb852ad99ff4779c788e311da7da807 | Exercise both connected models, a benign addition, partial integration, alias and damaged reverse evidence. Require fresh validation and public observations before routing. |

The review also identified style limits of pinned YAML edits, redundant policy checks behind byte comparison and fixed fixture commands. The trial scope does not include arbitrary YAML formatting, edited package headers or arbitrary command arguments.

The two-round budget ends after the repair review. Stop earlier on majority repair-caused findings or two consecutive flat or increasing counts with decreasing severity. Use executable evidence if issues remain.

| Round | Seats | Counts | Caused by repairs | Blocking | Severity | Verdict |
|---|---|---|---|---|---|---|
| 1 | Gemini | 2 | 0/2 | 2/2 | Unrated | CHANGES_REQUESTED |
