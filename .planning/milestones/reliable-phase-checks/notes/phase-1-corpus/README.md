# Phase 1 owner-gate corpus

Proposed scenarios for the Reliable phase checks milestone. Use disposable adopter checkouts and reset the fixture between cases. Each scenario maps to the same identifier in the [phase 1 spec](../phase-1-spec.md).

| Case | Setup and action |
|---|---|
| T1 · Entry inventory | Enumerate public source and delivered entries, including hooks and stdin workers. Start each under 3.11 with its usual protocol. Invoke supported direct entries under 3.9 and 3.10. |
| T2 · Interpreter selection | Launch a sentinel script that prints its interpreter and argument vector and returns 7. Use the default lookup, a named newer interpreter, a path containing spaces, an unavailable executable and an old interpreter. |
| T3 · Delivery | Exercise commands and Git commits in isolated dvtp and dvtm adopters, custom-destination sync and single-file sync. Include a recognized manually chained hook. |
| T4 · Specialized runtimes | Give the project replay environment a fixture dependency absent from the tools interpreter, and select a GND worker explicitly. On an enabled base, replay a receipt, then remove the required receipt. Substitute a distinguishable head runner. Exercise the hand-off stdin route with a receiving host represented by a local fixture. |
| T5 · GND provenance | Inspect a pinned VCS install, a tag resolving to the same commit, another commit at the same version, a different executable first on PATH, an opaque wrapper and an installation without VCS metadata. |
| T6 · Passive and missing GND | Use a custom GND command with a sentinel side effect. Run passive doctor. Separately exercise staged and range checks with required GND unavailable. |
| T7 · Release pin | Change the single declaration in a disposable source tree. Build the shipped layouts and deliberately stale one generated consumer. Exercise the minimum-version smoke. |
| T8 · Existing CI copies | Install a matching local GND. Copy an older pinned workflow into two projects, one with an untouched sync receipt and one with a receipt and a project-added step. Run doctor and follow the documented CI comparison and update for each copy. |
