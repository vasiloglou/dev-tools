# Findings ledger for the phase 1 diff

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | Optional local receipt blocks installed exporter | yes | blocking | fixed | 9e716a44 | The ignored and untracked receipt tests returned 3 at d1f50cac. Invalid files shape and a missing managed setting with a hidden receipt returned 0. Check the committed tree. Only committed receipts can require settings. A receipt with no files object is invalid per sync.read_receipt. |
| F2 | Parent segments in exporter paths | yes | blocking | fixed | 9e716a44 | Both forms in test_exporter_parent_segments returned 3 at d1f50cac. Require 0 for an ordinary internal and an external path. Keep 3 for the three symlink controls. |
| F3 | Root spelling in policy paths | no | hardening | rejected | — | Both disabled fixtures using ./ for mappings or an exclusion returned 3. relative_path checks the spelling against its canonical form. |
| F4 | Snapshot exception classification | no | hardening | rejected | — | The noncanonical locator is malformed and returned 3. A canonical overlong locator and a removed path each yielded a warning and exit 0. The verifier checks canonical spelling before producing its length diagnostic. Unknown errors must block. |

The three path probes used the synced ownership_repo fixture with policy/2. For advisory locator cases the mapping and the ruling were rebound after editing the evidence. For disabled cases the policy alone changed. The results below are from d1f50cac.

    excluded 3 invalid repository path: './'
    mappings 3 invalid repository path: './'
    bad locator 3 invalid repository path: './src/core.py'
    removed locator 0 new mapping has an unknown endpoint or stale evidence: core
    overlong locator 0 source locator exceeds file length: src/core.py
