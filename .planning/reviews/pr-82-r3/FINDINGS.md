# Findings ledger for PR 82, round 3

Claude approved the two repairs at 7e73a40. V1 and F4 from round 2 are fixed. Both regressions failed at 4784c1a. The focused tests and published witness passed at the repaired head. The full PR range needed refreshed evidence IDs. That evidence-only follow-up at 22d6298 is reviewed in round 4.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | YAML block variants yield no candidate | Yes | completeness | deferred | — | Original deferred F3. Plain literal returned the command, folded/chomped and literal/keep returned none. |
| F2 | Advice gives a relative script path for a distinct reference release | Yes | completeness | rejected | — | Message explicitly identifies the working directory. Also works for temporary upstream snapshots after cleanup. |
| F3 | A future renamed verifier may require a newer inspector | Conditional | hardening | deferred | — | Simulated release removing a known probe produced manual/unavailable. The current release inventory matches. |
