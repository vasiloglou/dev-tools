# Phase 1 review findings

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | Exception edges lost imports | yes | blocking | fixed | 82f8b712 | test_regex_review_exception_paths covers interrupted try bodies and finally. |
| F2 | Loop exits and later iterations lost calls | yes | blocking | fixed | 82f8b712 | test_regex_review_loop_paths, test_regex_review_loop_condition and test_regex_review_transfers cover breaks, continues and later conditions without double counting. |
| F3 | Dotted imports shadowed re | yes | blocking | fixed | 82f8b712 | test_regex_review_dotted_import distinguishes aliases from root imports. |
| F4 | Historical merge with no shared base aborted inventory | yes | blocking | fixed | 82f8b712 | test_regex_review_unrelated_merge retains history and checks calls in both views. |
| F5 | Missing reader failed an unselected legacy comparison | yes | blocking | fixed | 82f8b712 | test_regex_review_unrelated_fallback verifies regex exit 0 without a policy. The independent range rule still exits 2 without a shared ancestor. |
| F6 | Runner temp alias invalidated release pins | yes | blocking | fixed | 82f8b712 | test_regex_review_trusted_workflow resolves the host temp alias while rejecting linked scripts and readers. |
