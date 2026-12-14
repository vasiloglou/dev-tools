# Findings ledger for phase-1-r1

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | Link syntax can bypass the check | yes | hardening | fixed | 41f8e436 | A broken single-quoted link escaped G1. Check HTML links and Markdown destinations with negative cases. |
| F2 | Hidden graphics could supply the only description | yes | hardening | fixed | 41f8e436 | Dropping the first explanatory paragraph escaped G1. Test the accessible text and caption separately. |
| F3 | Outcome labels could contradict captured bytes | yes | hardening | fixed | 41f8e436 | A false exit 0 escaped G1. Compare labels, evidence locations and README outcomes with the corpus. |
| F4 | A write error also exited 1 | yes | hardening | fixed | 41f8e436 | Injected OSError(28) yielded empty stdout and status 1. Test process exit 3 with a diagnostic. Python 3.11 remains the stated minimum. |
| F5 | Legal HTML edits could break the controls | yes | hardening | fixed | 41f8e436 | A nonbreaking space entity triggered ParseError. Use HTML semantics and distinguish external links and fragments. |
| F6 | The path abbreviation note covered only the index | yes | completeness | fixed | 41f8e436 | The phase page also uses phase-tool. Clarify the site-wide convention and literal example commands. |
