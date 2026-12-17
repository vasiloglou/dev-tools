# Phase 4 diff review · 2026-12-17

Gemini requested changes on 65cea952 through 28bb9a23. The independent packet covered the product diff and cases. On beast-3, seven new assertions failed and four controls succeeded before product edits.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | A live unit can advance during attachment and lose monitoring | yes | blocking | open | — | test_resume_r1_live_worker_advances_during_attach returned before the wait barrier during the phase-2 to close exchange. |
| F2 | The host sees invalid names and harnesses and malformed grants reach indexing | yes | blocking | open | — | Four entry cases called the mock. Both missing grant fields had a generic diagnostic. The outer handler already prevented an uncaught error. |
| F3 | The ambiguity assertion accepts every exit and attachment lacks multi-unit coverage | yes | hardening | open | — | The old assertion permitted 0 with wait. Tighten expected exits and cover a live exchange separately. Both installations already compare launches and receipts to the same expectations. |
