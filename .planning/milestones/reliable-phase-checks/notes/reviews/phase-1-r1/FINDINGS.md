# Findings ledger: phase-1-r1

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
| F1 | Launcher and toolchain pin symlinks broke sync from a behind checkout. | yes | blocking | fixed | 58f5c0a12429dfa42da59cfa3feba746e4758bf2 | test_behind_checkout_delivers_the_launcher_from_its_upstream reproduces exit 2, then delivers the current regular launcher. |
| F2 | Hand-off doctor rejected the new manual hook line under a custom sync path. | yes | blocking | fixed | 58f5c0a12429dfa42da59cfa3feba746e4758bf2 | test_synced_takeover_observes_the_active_hook_at_a_custom_destination covers managed and manual hooks. |
| F3 | The hand-off skill test expected the old CLI spelling. | yes | blocking | fixed | 58f5c0a12429dfa42da59cfa3feba746e4758bf2 | test_the_leaving_skill_checks_the_filled_note_before_it_is_committed_or_pushed verifies the current command and ordering. |
| F4 | Pre-sync adoption commands lacked a launcher and survey omitted its mapping. | yes | blocking | fixed | 58f5c0a12429dfa42da59cfa3feba746e4758bf2 | Use the release launcher for bootstrap and select a regular launcher when surveying existing skill copies. Verify starter-config and behind-clone cases. |
| F5 | The installer suggested appending a new line after an old one that still refused. | yes | hardening | fixed | 58f5c0a12429dfa42da59cfa3feba746e4758bf2 | test_old_legacy_manual_invocation_is_replaced_not_appended verifies the remediation without replacing the user hook. |
| F6 | Some generated guidance selected a bare interpreter. | yes | hardening | fixed | 58f5c0a12429dfa42da59cfa3feba746e4758bf2 | Use the launcher in both workflows, GND reach guidance and gate definitions. Printed local remedies use the already selected interpreter. |
| F7 | Equivalent public Git repository URLs could report unknown provenance. | yes | hardening | fixed | 58f5c0a12429dfa42da59cfa3feba746e4758bf2 | test_doctor_uses_the_selected_console_scripts_installation covers SSH form, mixed case, trailing slash and full-commit mismatch. |
| F8 | Alternative Git URL and Python quote forms could evade pin-drift detection. | yes | hardening | fixed | 58f5c0a12429dfa42da59cfa3feba746e4758bf2 | test_toolchain_pin_regenerates_source_and_both_plugin_copies checks .git URL and single-quoted constants. |
| F9 | Several approved cases needed clearer executable witnesses. | yes | hardening | fixed | 58f5c0a12429dfa42da59cfa3feba746e4758bf2 | Added named and non-interpreter launcher cases, old manual-line migration and multiple provenance forms. Exercised real uvx selection and passive behavior locally. The copied-CI witness includes a matching local doctor. |
| F10 | A non-interpreter returning zero could silently swallow the command. | yes | blocking | fixed | 58f5c0a12429dfa42da59cfa3feba746e4758bf2 | test_missing_selection_refuses_before_starting_script includes a zero-exit impostor. |
| F11 | The declaration was described as unread. | no | completeness | rejected | — | toolchain_outputs explicitly requires >=3.11. Independent entry smoke and real older interpreters exercise the declared floor. Automatically migrating every guard to a future floor is outside the approved change. |
| F12 | New adoption guidance appeared after the footer. | yes | completeness | fixed | 58f5c0a12429dfa42da59cfa3feba746e4758bf2 | Move the guidance inside the main document section touched by phase 1. |
