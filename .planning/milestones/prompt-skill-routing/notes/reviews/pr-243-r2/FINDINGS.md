# Findings ledger: pr-243-r2

One row per finding the review returned, under the reviewer's own id. Fill every cell:

- Reproduced: yes or no. A finding is believed only once it is reproduced against the bytes.
- Class: blocking, hardening or completeness, assigned here, not by the reviewer
  (review-convergence.md).
- Disposition: fixed, deferred, rejected or open.
- Repaired at: for a fixed finding, the commit or tag that holds the repaired bytes. Those
  bytes are unreviewed until a later round reads them; `review_tool.py status` says which.
- Notes: the regression test for a fixed finding, the target for a deferred one, the reason
  for a rejected one.

If the review returned no findings, replace the table with the line: No findings.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | test_t1_setup_scope expects no Codex observer hooks | yes: beast-3, 4 failed (codex cases), 4 passed | blocking | fixed | PR 243 r2 fix commit | Expectation updated for both clients; 4 Codex cases failed before, 8 pass after. The same stale expectation in test_legacy_route_only_stays_usable (passes on main, failed on the PR) is updated too. test_t6_silence_never_arms_a_governed_turn fails on beast-3 on main as well: not this PR. |
| F2 | A Codex read-only turn that reads with Bash drops the active skill | yes, in memory: verdict unobservable, _active_skill None | blocking | fixed | PR 243 r2 fix commit | test_pr243_r2_f2_codex_read_only_keeps_active_skill red on 7b716b9c, green after. Coded by Claude: agy was refused a file read twice in headless mode. |
| F3 | Codex skill-read matcher misses line breaks and bash flag sets | yes, in memory: "set -e\ncat SKILL.md" -> None; "cat README.md\necho SKILL.md" -> components; "bash -ec" and "bash -euo pipefail -c" -> None | hardening | deferred | -- | Owner deferred (fixes chosen: F1, F2, F5, F6). Owner: maintainer. Target: follow-up issue. Standing check: fitted to single-line examples. |
| F4 | A compound Codex command with a skill read hides the other subcommands | yes, in memory: "git commit -m x && cat SKILL.md" -> components; Skill before declare gives routed | hardening | deferred | -- | Owner deferred. Owner: maintainer. Target: follow-up issue. Only the first skill read is kept. |
| F5 | Codex none or continue: then skills.read gives lane or routed, not unobservable | yes, in memory: none+other -> lane; continue+other -> routed | hardening | fixed | PR 243 r2 fix commit | test_pr243_r2_f5_codex_other_after_declare_is_unobservable red on 7b716b9c, green after; Claude none guard unchanged (lane). |
| F6 | context writes the receipt before the 2,048-byte budget check | yes, by reading context(): _record_receipt precedes the probe check | hardening | fixed | PR 243 r2 fix commit | Receipt written only when the longest directive fits; test_pr243_r2_f6_no_receipt_without_a_directive[1700] red on 7b716b9c, green after; [10] guard passes. |
| F7 | The launcher form is chosen without checking sync delivery | yes, by reading directive() | hardening | deferred | -- | Owner deferred. Owner: maintainer. Target: follow-up issue. A leftover executable .devtools/bin/dvt-python in a plugin-delivered repo is named. |
| F8 | effective_handlers: no check of an inherited observer when observer is off; launchers must list PostToolUse | not reproduced (read only) | hardening | deferred | -- | Owner deferred. Owner: maintainer. Target: follow-up issue. |
| F9 | Setup status joins "and" twice | yes, by reading | completeness | deferred | -- | Owner deferred. Style. |
