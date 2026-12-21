# Plan review for #248

Claude Code (`claude-fable-5-2`, high) requested changes to the [draft](../../parallel-roadmap-phases-plan.md) at `a2378ad1c580aeb466348247b3098bbfc4c28576`. The [answer](review.md) applies only to that commit. Reproduction below compares the proposed contract with the cited sources on that revision. Product tests await the phase owner gates.

## Planning measurements

On beast-3 the released phase tool's planning status for both phases exited 0 with `ok=true`. At the draft commit the initial and current values matched and no previous distinct version existed. Both specs are absent as intended. No growth warnings. The prerequisite check exited 0 after restoring complete main history on the remote. The initial shallow checkout exited 1 with HISTORY.

| Item | Words | Gates | Obligations | Initial SHA-256 |
|---|---:|---:|---:|---|
| Plan | 2381 | 4 | 6 | 79f36075e421405e40b981549e183cf1c30ab3bdd8553ba2a94680b088ab62a5 |
| Phase 1 | 65 | 0 | 2 | 1ef4c279d4666104511823448208b2284a8ebaee45007f7563f1e248bcdd5176 |
| Phase 2 | 105 | 0 | 4 | 0b8d44fe08e5e9d05a19ee256b6116bbe7759951b489661b122d559a716aad60 |

## Findings

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes | Seat | Action | Obligation | Target | Why now | Prior repair |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| F1 | One commit per unit | yes | blocking | open | — | dispatch.py:856 and worker.py:325 require a direct parent. phase_verification.py:487 and 750–762 separate tested, evidence and completion revisions. | claude | add | O5 | G3 | Intermediate commits must survive recovery. | none |
| F2 | Shared metadata blocks siblings | yes | blocking | open | — | dispatch.py:613–625 checks all paths against owners and writer pins. Its work_paths audit also refuses omissions. phase_tool.py:8391 writes shared state at completion. | claude | add | O3 | G2 | Concurrent workers need distinct local and published scopes. | none |
| F3 | Dependent review base | yes | blocking | open | — | phase_verification.py:116–123 and 506 bind the protected merge base. At 17.3 that base predates 17.2. governed.py:453 compares from the selected base. | claude | add | O3 | G2 | Preserve protected coverage and identify the worker delta. | none |
| F4 | Stale completed phase | yes | blocking | open | — | phase_tool.py:223 and 8221 have no reactivation from complete. phase_verification.py:722 and 750 require unique evidence history. | claude | add | O5 | G3 | A hold needs a testable outcome. | none |
| F5 | Proof of ordinary completion | yes | blocking | open | — | phase_tool.py:8344 returns no verifier without a selection. The templates give 16.5 no attestation or output list. | claude | add | O1 | G1 | Define the proof that makes a prerequisite usable. | none |
| F6 | Run identity | yes | blocking | open | — | roadmap.py:986 and 997 take NAME for resume. dispatch.py:1327 and 1337 read by name and require slug syntax, which excludes 17.1. | claude | add | O5 | G3 | Recovery must distinguish authorized selections. | none |
| F7 | Reservation encoding | yes | hardening | open | — | milestone_execution.py:93–102 rejects dots and additional unit formats. roadmap.py:781 treats unreadable ownership as unavailable. | claude | add | O3 | G2 | Keep older reservation readers operational. | none |
| F8 | Dependency and dispatch readiness | yes | blocking | open | — | phase_tool.py:241–248 first requires plans at plan approval. A fresh planning template alone supplies no write scopes. | claude | add | O1 | G1 | The first result must have an unambiguous expected answer. | none |

## Style note

The released reader identifies F1–F8 as formal findings. It treats the reviewer’s separate F9 (style) wording as prose. The first ledger included this note in the formal table and the reader reported an unexpected ID. The original local commits through 8004afcb are retained on codex/parallel-roadmap-phases-initial-ledger. This table keeps the ID, disposition and correction beside the eight findings. The answer and its digest are unchanged.

| Reviewer ID | Finding | Reproduced | Class | Disposition | Repaired at | Notes | Seat | Action | Obligation | Target | Why now | Prior repair |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| F9 | Inventory path | yes | style | open | — | The draft names only the basename. The tracked inventory is devtools/plugin_inventory.json. | claude | add | O6 | §5 | Make the delivery reference directly usable. | none |
