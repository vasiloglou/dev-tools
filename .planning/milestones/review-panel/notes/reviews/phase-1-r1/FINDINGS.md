# Phase 1 diff findings, round 1

One reviewer is one reviewer. Claude Fable 5.2 returned CHANGES_REQUESTED at high for canonical source/test diff 7059bb70607be75fe71b37ca6b781739667e1de3d756c7e54b4c808982eeec64.

| ID | Finding | Reproduced | Class | Disposition |
|---|---|---|---|---|
| B1 | Packet metadata or root can be detached | yes | blocking | fixed by matching the payload's contract/profile/inventory and binding the root in the round; rechecks also follow result validation and precede gate evidence |
| B2 | Internal preflight could accept non-registry qualification bytes | yes, subject-bound packet and valid synthetic grant at the internal choke point | blocking | fixed by requiring the exact registered fixture and rejecting a project root for both synthetic purposes |
| B3 | Coordinator commit can get ahead of its rollback witness | yes, injected witness-write failure after database commit | blocking | fixed by owner-authorized single-revision reconciliation bound to the exact predecessor witness, with a permanent init marker and rejection of rollback |
| B4 | Missing full gate and recovery cases | yes, inspected diff and fixture coverage | blocking | fixed by offline end-to-end project and single-reviewer checks, oversize/preactivation denial, stale binding and interrupted recovery cases |
| B5 | Conditional missing future-annotations import | no | blocking | rejected; the canonical helper already imports future annotations before the new types, and the minimum Python is still 3.11 |

Original red group exited 1 with three reproductions and one passing recovery case. The repaired offline panel group exited 0 with 15 passing cases. GLM keeps the correct empty backend on error responses, activation is invalidated on an incident or replacement, and the macOS wrapper refuses user-home ancestors as writable scratch. The remaining operational hardening and live adapter evidence are carried into the later phase inventory.
