# Findings ledger for phase-1-r1

The reviewer restarted numbering in each section. F1–F4 follow Blocking,
F5–F8 follow Hardening and F9–F10 follow Completeness, in the order returned.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | Missing stable launcher or mismatched source | yes | blocking | fixed | 1c303434 | test_passive_detection initially reported a foreign delivery as configured. Check the selected standard home, exact provider, version and fixed launcher path. |
| F2 | Absent journal parent or runtime collision | yes | blocking | fixed | 1c303434 | test_unsafe_journals_and_existing_launcher initially accepted active.json. Verify the nearest existing parent and keep runtime state separate. |
| F3 | Worktree substring in project name | yes | blocking | fixed | 1c303434 | test_checkout_name_and_detached_ref reproduced the false refusal. Count NUL-delimited worktree fields. |
| F4 | No measured fallback witness | yes | completeness | fixed | 1c303434 | The original test was unarmed. Record one full fallback turn and four simultaneous turns in separate sessions and verify all five observations. |
| F5 | Detached branch lookup | yes | hardening | fixed | 1c303434 | A local name can be absent even with a matching origin branch. Verify the remote-tracking ref against HEAD and test an unknown ref. |
| F6 | Settings change during lock acquisition | yes | hardening | fixed | 1c303434 | test_settings_changed_while_waiting showed active.json written after the settings edit. Check before publishing runtime data and again before project settings. |
| F7 | Temporary file after failed flush | yes | hardening | fixed | 1c303434 | An injected fsync error left a draft on both providers. Clean drafts on any write failure. |
| F8 | Local Git options and file identity | yes | hardening | fixed | 1c303434 | The previous reader selected the last URL. Check all URLs, disable fsmonitor, check the manifest directory and launcher, use one journal lstat. Test a repeated URL. |
| F9 | Lifecycle boundary coverage | yes | completeness | fixed | 1c303434 | Add disabled declarations, private modes, changed launcher, opposite provider, sync, missing file and forwarded exit 2 cases. |
| F10 | Interpreter and private path guidance | yes | completeness | fixed | 1c303434 | Export DVT_PYTHON on the site. Preview now names the launcher, active state, journal and trace root separately. |
