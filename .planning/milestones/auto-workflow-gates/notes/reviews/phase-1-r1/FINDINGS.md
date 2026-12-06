| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | Compared coordinator with 2ea1e2f; the explicit manual-mode guard was absent | yes | blocking | fixed | ce8863d42e5bd149c0820b892c556096c6d3253f | restored manual and auto guard |
| F2 | Resume decision lacked an independent source check | yes | hardening | fixed | ce8863d42e5bd149c0820b892c556096c6d3253f | named chat or owner-authenticated handoff and safe local-only fallback |
| F3 | Blocked status had no discoverable home | yes | hardening | fixed | ce8863d42e5bd149c0820b892c556096c6d3253f | record in existing intake history |
| F4 | Version probe could precede intake and repeat absent a stamp | yes | hardening | fixed | ce8863d42e5bd149c0820b892c556096c6d3253f | skip unless selected and reuse result |
| F5 | Shared delegation reference asks each phase; milestone entry overrides prompts in linked references | yes | completeness | deferred | — | retained shared file, auto selects helpers at intake only |
| F6 | Public summary omitted the publication boundary | yes | completeness | fixed | ce8863d42e5bd149c0820b892c556096c6d3253f | restored scope on the page |
| F7 | Standalone heading and owner marks implied manual mode | yes | completeness | fixed | ce8863d42e5bd149c0820b892c556096c6d3253f | qualified; shared record format still requires the failed gate to stop completion |
