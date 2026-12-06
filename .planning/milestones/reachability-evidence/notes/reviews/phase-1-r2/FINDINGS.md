# Phase 1 second review

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | Scope exclusions vary with spelling | yes | hardening | fixed | phase 1 record | Normalize directory spelling and match the top-level case of a leading double-star. |
| F2 | Mistyped policy can silently exempt changes | yes | hardening | fixed | phase 1 record | Fail explicitly for nonobjects, unknown fields and explicit include directories with no source at either endpoint. |
| F3 | Bare CR source line numbers disagree with Git | yes | hardening | fixed | phase 1 record | Refuse with the path for unsupported line endings. |
| F4 | Identical sibling guards in an edited function can require extra evidence | yes | hardening | deferred | — | Phase 1 adopts the specified conservative ambiguous-arm rule. Revisit with a maintainer example if burdensome. |

Verdict APPROVE on the pre-hardening phase 1 inputs. Focused regressions cover the later hardening. Two rounds of one reviewer.
