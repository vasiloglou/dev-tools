# Phase 1 review findings

The owner accepts incomplete detection of unusual bindings. The primary check covers ordinary imports and aliases and keeps candidate inventory edits separate from trusted decisions. Gemini requested changes. The classifications below use the owner's narrower best-effort scope. The examples were checked on beast-3 against d261c241.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | Generator created before a later import | no | hardening | rejected | | The reader has two independent if statements. All three generator examples returned a compile row marked uncertain, including parse at 2:12. |
| F2 | A helper installs a global import inside a conditional or after the caller definition | yes | hardening | deferred | | Carry to the milestone close residuals and phase 2 coverage guidance. Both examples compiled a pattern at runtime and produced no row. Call effects across scopes are incomplete. Use a direct import in the consuming scope. |
| F3 | A later loop iteration imports into an earlier closure's cell | yes | hardening | deferred | | Carry to the milestone close residuals and phase 2 coverage guidance. Calling the closure after iterations False and True compiled a pattern and produced no row. Use a dedicated import outside the loop. |
