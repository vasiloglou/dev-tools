# Component scope approvals

2026-12-23. The owner approved, for this milestone, adding a new `scope.json` digest to this clone's
approvals when the `devtools/ci_local.sh` row is the sole change and only its pinned hashes moved. Any
other change returns to the owner. The owner also asked the driver to append the final digest once to
the repository variable `DEVTOOLS_COMPONENT_SCOPE_APPROVAL` before the pull request opens, keeping every
existing entry. The owner removes the old digest after the merge.

| Digest | Reason |
|---|---|
| b3954906f245da0e6aed055feb38e3b8f644e744dc3d21588f88041e1bb8c2fa | Phase 1 adds the submit probe to the paired capture case |
