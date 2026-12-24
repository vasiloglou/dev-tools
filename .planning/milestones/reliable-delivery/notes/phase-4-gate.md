# Phase 4 gate

2026-12-23. Delegated approval (auto=true) of the [spec and estimates](phase-4-spec.md) by the driver,
claude/claude-opus-5-6, under the owner's [instruction](auto-intake.md). The owner has not read
this spec. This ruling supersedes its pending status and open decisions.

| Decision | Ruling |
|---|---|
| D1 | Refuse raw chat routes in a panel. The approved plan rejects them. Tell the owner at close that this stops an API-based panel until it is repinned. |
| D2 | Approve this prose with the matrix in the test. |
| D3 | Keep a short family table per driver and refuse an unknown family. |

**Implementability sweep.** `panel_check` already refuses a seat with a reason and `_panel_preflight` reports every
seat. Existing panel tests use API pins, so their fixture moves to CLI pins. No live call is needed.

Delegated (auto=true) approved the spec and estimates on these bytes.

## Bound inputs (SHA-256)

    710c892bf22f550965336520837eb0289d60bc562e706227aed44569cc4e4448  reliable-delivery-plan.md
    4274f0914a7f8163d6869cff2ea52bede2fe50d423db8397fa71bc003d687cd5  phase-4-spec.md
