| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | An ordinary handoff note lacks independent authentication. The safe fallback was present, but fresh versus resumed was implicit. | yes | hardening | fixed | f1d7fb7e62648de13a8697b4d6dcbd89038f6b22 | clarified the same-scope intake or prior work marks a resume, including in a new chat; documented local-only fallback and voluntary restatement |
| F2 | Reviewed shared reference against the explicit linked-reference precedence rule. | yes | completeness | deferred | — | deferred shared-reference wording to a cross-plugin documentation change; executable workflow has one intake |
| F3 | Read wording about the coder decision; only an explicit maintenance choice permits a probe, and limited authorization cannot authorize an update | yes | completeness | rejected | — | retained; no failure in the no-choice case |
