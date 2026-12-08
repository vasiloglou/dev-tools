# Phase 3 native review findings

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| B1 | A defaulted synced overlay could relax required review | Yes, a project overlay omitted the policy | blocking | fixed | Pending commit | Overlay inherits prior defaults. A required synced policy requires coordinator-backed evidence even when the project overlay is empty or says legacy. |
| B2 | PR-bound spec briefs skipped PR freshness | Yes, a spec may name a PR when it also supplies a named file | blocking | fixed | Pending commit | PR metadata triggers the same base, head, URL and ref checks for both subjects. |
| B3 | A gateway handler could forward after teardown | Yes, shutdown neither revoked admission nor waited for handlers | blocking | fixed | Pending commit | Gateway teardown closes admission under lock and joins its handlers. |

Round two reviews the repairs. The original review also records non-blocking observations about production wiring and documentation. No saved synthetic outcome was changed.
