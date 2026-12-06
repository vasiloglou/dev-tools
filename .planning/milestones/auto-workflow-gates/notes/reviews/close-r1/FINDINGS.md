| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | Round ledgers used headers the review helper could not parse | yes | blocking | fixed | 1634eb0 | Replayed status; original six malformed or empty ledgers were detected. Normalized prior ledgers; final close review binds the corrected files. |
| F2 | Phase review exceeded the original one-repair budget by a hardening round | yes | hardening | deferred | — | Retain the actual history. Enforce the agreed stopping rule in future milestones; this produced one additional phase review. |
| F3 | Phase front matter omitted some selected commands | yes | completeness | fixed | 1634eb0 | Supplement in close record with exact reruns and limits; phase record stays immutable. |
| F4 | Three product commits lacked coder trailers | yes | hardening | fixed | 1634eb0 | Reissued identical trees locally, retained reviewed commits, and ran coder check with zero refused. Mapping is in notes/attribution.md. |
| F5 | Planning drafts retain pre-ruling status text | yes | completeness | rejected | — | Retain the hash-bound drafts. Numbered plan and phase records hold their subsequent status. |
