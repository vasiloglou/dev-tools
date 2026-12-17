# Findings ledger: phase-2-r1

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | GitHub source links fail | yes | hardening | fixed | 68f72a11 | Two broken source-relative targets reproduced. test_desktop_route_guide checks both canonical source links and heading targets for both installs. |
| F2 | Guide snippet can drift | yes | hardening | fixed | 68f72a11 | test_desktop_route_guide_example now executes the snippet from both installed guides against a synthetic peer. |
