# Study decisions for the owner

Prepared in phase 4, 2026-12-23. This report starts no study. The driver recommends and the owner rules at close.
An unanswered row blocks close.

| Study | Recommended ruling | Owner of the decision | Next authorization condition |
|---|---|---|---|
| [#288](https://github.com/vasiloglou/dev-tools/issues/288) overlap trial | Hold | the maintainer | A recorded wait with two approved plans, then an approved trial plan with its findings settled |
| [#209](https://github.com/vasiloglou/dev-tools/issues/209) timing pilot | Keep paused | the maintainer | A ruling on the amendment, frozen inputs, a revised spec and a renewed budget |
| [#221](https://github.com/vasiloglou/dev-tools/issues/221) CLI study | Hold | the maintainer | An explicit instruction to start |

## Evidence

The ticket digests are SHA-256 of each issue body as GitHub returned it on 2026-12-23.

| Study | Evidence | Gap |
|---|---|---|
| #288 | Ticket body `8dcc59a1702f3effbc9a2ac1e3f6abd87d1c49e534f1cf9c2c1d2b206b35891e`. The [milestone plan](reliable-delivery-plan.md) reports eight handoffs with one successor plan each, approved after close. It also reports seven open plan findings. | Commit `aa1d0bb1` and the review it holds are not in this clone, on origin or on beast-3. The handoff count could not be rechecked. No measured wait with two approved plans exists. |
| #209 | Ticket body `5e9eeb55a5cbf6fa38b6720653677fba673f7c3eb92767e186a6c6078e1a5ef5`. The [latest update](https://github.com/vasiloglou/dev-tools/issues/209#issuecomment-7862190698) says phase 1 is complete, phase 2 is paused, no pair completed and the 25% saving is unproven. | Amendment `d0441bf6` and its verdict are not in this clone, on origin or on beast-3. |
| #221 | Ticket body `6e3824bbe33898f7ffa5380586a1da0624e37c6f19825e293e6b1247f41e8a32`. It records an approved scope and an instruction to wait. | No setup, build or trial has run, so there are no observations. |

## Budget if the owner selects a study

| Study | Proposed limit |
|---|---|
| #288 | None proposed. First measure one real wait from existing traces, with no paid call. |
| #209 | None proposed. Round 1 already counts against its cap of three rounds. |
| #221 | The approved cap stands: two engineering days on beast-3 and no paid prompts. |

## Why hold

- **#288:** no evidence shows a wait that overlap would remove. Preparing the successor plan earlier may be enough.
- **#209:** the pilot has zero complete pairs. This milestone measured no comparison that would change that.
- **#221:** nobody has given the start instruction. Phases 1 to 4 do not depend on it.

## Rulings

The owner ruled on all three in this session on 2026-12-23. These are the owner's own rulings, not delegated ones.

| Study | Ruling | Standing condition |
|---|---|---|
| #288 | Hold | No trial until a real wait with two approved plans is recorded and a trial plan is approved |
| #209 | Keep paused | No runs and no new budget until the owner approves an amended spec, frozen inputs and a budget |
| #221 | Hold | No setup, build or trial until the owner says to start. The approved scope and two-day cap stay |
