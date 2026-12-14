# Phase 4 review findings

Gemini 4 Neon requested changes on 3562dab7. One reviewer is one reviewer. The coordinator compared the real CONTEXT template, a partial installation and three root spellings on identical bytes.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | A template comment causes an independent roadmap to load the premise reader | yes | blocking | open | — | With the template unchanged a draft observation caused invalid JSON. Removing milestone_state.py in a temporary copy caused an installation error. No declared dependency existed. |
| F2 | An unresolved Planning root causes an unsafe-notes refusal | yes | hardening | open | — | A relative root and an alias of its parent both returned unsafe premise notes. The resolved root succeeded. Public find_root already resolves the alias. Check the direct reader and preserve containment inside the project. |

| Round | Seat | Findings | Self-inflicted / total | Blocking / total | Severity ceiling | Verdict |
|---|---|---|---|---|---|---|
| 1 | Gemini 4 Neon | 2 | No previous repair | 1/2 | Dependent approval | CHANGES_REQUESTED |

No completeness majority or trend. One focused repair review remains. The packet omitted generated files and parts of the existing helpers. The CLI root example was narrower than the first report. The example path in the response is generic. The existing literal_path already checks the asset path type. Preserve file checks before reading premise notes as part of F2.
