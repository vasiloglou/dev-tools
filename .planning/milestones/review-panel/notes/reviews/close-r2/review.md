This clears the three close r1 findings, judged on the submitted text alone: I did not open the ledgers, recompute the hashes, or rerun anything.

**Launch versus send accounting: cleared.** The numbers close with nothing left over:

| Step | Count |
|---|---|
| CLI launches | 31 |
| Codex starts recorded as `pre_dispatch_refusal` (no request sent) | −2 |
| Inference calls sent | 29 |
| Covered by the original authorization | 28 |
| Covered by the separate owner grant (the retry) | 1 |
| Failed verdict validation | −1 |
| Valid outcomes | 28 |

The 28 valid outcomes match the roster: 7 qualification plus 7 verification seats, in each of 2 profiles. Treating the two Codex relaunches as inside the original 28 is sound, because the authorization counts calls and those starts sent none.

**Replacement-seat mapping: cleared.** Stable seat ID `deepseek` is served by Gemini CLI with `gemini-3-flash-preview` under the owner-approved replacement roster. The retry is pinned to the same seat, model, Full profile, high native setting and packet hash, and no other seat was repeated. That matches the one same-packet retry the owner authorized.

**Green wider suite: cleared.** The command exited 0 with 479 passed and 4 skipped on tree `253bbd6f…`, which is the stated release tree and the tree of release `d81a3b3`. It ran with `DVT_REQUIRE_PANEL_BOUNDARY=1`, and the note correctly says the earlier 66-test result is not a substitute.

**Non-blocking notes** worth adding to the close record:

- **Skips:** The 4 skips are not identified. Record their reasons, and confirm none is one of the three named repair tests or a boundary probe.
- **Zero-send evidence:** The evidence for the two refusals is a loopback reproduction, not a capture of the original starts. That is adequate for a parse-time failure, but the reproduction launches are not among the 31, so say explicitly that they sit outside the campaign count.
- **Ledger split:** The text does not say how the 31 launches divide between the campaign and retry ledgers. A one-line split would make the hashes auditable against the counts.

Publication, the GitHub branch and check requirements, and production live project dispatch remain open and are disclosed as gates or residuals, not claimed as done. A READY verdict here does not cover them.

VERDICT: READY
