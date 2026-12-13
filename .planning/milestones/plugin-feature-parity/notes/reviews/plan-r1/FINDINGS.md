# Findings ledger · plan round 1

The reviewer requested changes. The owner authorized one review. The plan includes proposed repairs for F1–F7. They remain open for the owner gate and a commit that can identify the repaired bytes. No reviewed status transfers to the revisions. F8 concerns two artifacts completed during the review and outside its packet.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | One static alias cannot carry both invocation policies | yes | blocking | open | Pending D7 | Phase frontmatter and Codex metadata differ. Plan §2 separates canonical entries and tests legacy invocation and permission boundaries in §9. |
| F2 | Bundling scripts changes project behavior | yes | blocking | open | Pending phase 2 prerequisite | In a temporary empty Git project, copied dvtm coders_tool.py stamp --from-pool codex --model m1 exited 2. Adding only the dvtp coder_pool.py to the sibling path changed it to exit 0. Confirmed file-based tests in rules_check.py, check.py and tests/test_plugins.py. Plan §§3 and 9 require old and union fixture outcomes before the package change. |
| F3 | Behavioral checks absent from PR and release paths | yes | blocking | open | Pending §§5 and 9 | The PR job runs shipped_entry_inventory and freshness. cmd_tag checks stale outputs. Require a paired runner in the PR job, ci_local.sh and tag preflight with a one-cell negative control. |
| F4 | Release refusal exit is 2 | yes | hardening | open | Pending D6 | release_plugins.py main translates a nonnumeric build SystemExit to 2. Plan §9 and spec §8 separate the two exits. |
| F5 | Candidate can weaken its own inventory | yes | hardening | open | Pending §5 and phase 1 spec | gates.yml runs the head builder. The commit checker already uses a merge-base runner. Require the base inventory to detect paired deletion plus inventory edits. |
| F6 | Historical rehearsal has no plugin dimension | yes | hardening | open | Pending §§5 and 9 | Inspected all 80 rows of phase-4-cells.json. The new suite owns a different matrix. Preserve the older evidence. |
| F7 | Co-enabled plugins are ambiguous | yes | hardening | open | Pending D8 | reach_upgrade.py checks enabled dvtm before dvtp. Add 12 controls covering two bindings and absent binding in each workflow and client. |
| F8 | Status and spec were unavailable at initial review | yes | completeness | open | Pending planning commit | Both were pending when the brief was prepared. README.md and notes/phase-1-spec.md now exist. Their links and required sections were checked separately. |
