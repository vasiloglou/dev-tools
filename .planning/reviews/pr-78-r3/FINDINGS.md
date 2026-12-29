# Findings ledger for PR #78, round 3

Reviewed head 665a277. Claude recommended approval. The merge recommendation is hold because F3 reproduces the no-gap false witness that blocked earlier rounds.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | Module write inventory crosses nested scopes | yes | hardening | open | — | Runtime calls helper in both the nested-function and comprehension cases. The previous head found it. This head reports an unresolved call and qualifies helper. |
| F2 | Break inside with or match can leave a dead call reachable | yes | hardening | open | — | Both runtime fixtures omit dead. The CLI reports dead reachable with a context-manager or pattern gap. |
| F3 | A script call during initialization reads a later global binding | yes | blocking | open | — | Runtime called helper. The CLI reported other with zero gaps and classified helper outside modeled paths. The same result reproduced at the previous public head. |

The original round's F2–F5 remain deferred. All three round-two examples or example groups were repaired at 665a277. The conservative module-global case now reports an unresolved call.
