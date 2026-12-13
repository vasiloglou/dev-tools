# Findings ledger for phase-7-r1

Reviewed 0c56f40b. This ledger records the coordinator’s dispositions. The reviewer has given no separate opinion on subsequent changes.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | Committed verification blocks retry | yes | blocking | fixed | 8aca9496 | forward_retry and panel_retry exercise a new review and attestation after an earlier committed refusal. |
| F2 | Raw patch mismatch | yes | blocking | fixed | 8aca9496 | raw_patch covers CRLF and non-UTF-8 bytes. The review and verification paths now share raw diff capture. |
| F3 | Finding references mistaken for declarations | yes | hardening | fixed | 8aca9496 | declarations accepts prose references and repeated matching verdicts while checking declared findings. |
| F4 | Private review log obstructs completion | yes | blocking | fixed | 8aca9496 | private_log reproduces UNCOMMITTED. Phase and close diagnostics no longer create this log beside evidence. |
| F5 | Product links refused | yes | blocking | fixed | 8aca9496 | product_links covers approved symlinks and Git links through briefing and verification. Evidence paths still require regular files. |
| F6 | Record output blocks and notes rejected | yes | blocking | fixed | 8aca9496 | record_blocks verifies multiline values and optional slow gate notes through both plugins. |
| F7 | Unverified public replay | yes | blocking | fixed | 8aca9496 | public_replay, roadmap_historical_findings and public_anchor reject manipulated review, settings and safety evidence. Public consistency cannot authenticate a private observation. |
| F8 | A prior commit can claim a later repair | yes | blocking | fixed | 8aca9496 | repair_history and public_replay require the repair to follow the reviewed revision and belong to the tested history. |
| F9 | Collection-only variants | yes | hardening | fixed | 8aca9496 | collection_aliases rejects alternate spellings and quoted or chained collection commands at input and record validation. |
| F10 | Unapproved review policy introduction | yes | blocking | fixed | 8aca9496 | review_policy_introduction and public_replay refuse a new policy where the trusted baseline supplied none. |

The phase-7 observation note gives the paired pre-repair run. All selected modules exited 0 at 8aca9496. Two style observations remain constraints on authoring. Keep a single distinct dvt-close declaration and copy the refactoring reason as written. No failure was reproduced for the optional style suggestions during these gates.
