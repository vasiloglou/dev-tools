# Phase 2 findings

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | Caller-provided preimages could discard local edits or refuse a clean older unit | yes | blocking | fixed | 003-phase-2 | Publication compares each destination to the immutable preparation revision. A changed policy refuses before any companion is written. |
| F2 | Group execute bits vary with the clone's umask | yes | blocking | fixed | 003-phase-2 | The test uses a 0750 pre-commit file. Git tracks the owner-execute bit. |
| F3 | Unrelated CLI range switches could block adoption | yes | blocking | fixed | 003-phase-2 | The semver range fixture now coexists with managed PR checks. |
| F4 | Workflow scan order and symlinked spelling of project root affected results | yes | hardening | fixed | 003-phase-2 | Inspect every workflow in sorted order and resolve the checkout root before path checks. |

Two repair controls exited nonzero before the change. After repair the upgrade and install files reported 21 passing tests. Review opinion applies to the round's recorded bytes.
