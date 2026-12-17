# Local close ruling · 2026-12-16

Delegated (auto=true) approved local close of gnd-first-mvp-first on the reviewed branch with the recorded focused recoveries and residuals.

This is the delegated ruling under the [owner's intake](auto-intake.md). The [review](reviews/close-r1/review.md) requested changes. The [ledger](reviews/close-r1/FINDINGS.md) and [recovery evidence](close/recovery.md) resolve F1–F4. The reviewer did not issue another opinion. Accept the full run's exit 1 at cbe059ed with all affected failures and errors recovered separately and the 913-case reconciliation. Retain load sensitivity, platform and live skips, and the lack of a green full run on the final tree. The approved scope ends before integration with the later main, merge, publication or release. No native completion is claimed.

## Integration boundary

The [published PR](https://github.com/vasiloglou/dev-tools/pull/169) remains at a9648259. Local gates used the original target and merge base 31a88c74. During the run [PR #170](https://github.com/vasiloglou/dev-tools/pull/170) moved main to 0d47df77. A read-only three-way comparison with git merge-file -p found overlaps requiring resolution in .devtools/components/COMPONENTS.md, .devtools/reach-evidence.json, devtools/PLUGIN_VERSION, devtools/ci_local.sh and devtools/release_plugins.py. Generated files need regeneration on integration. The owner retains branch integration and publication. Before publishing, reconcile the new CI and parity work, regenerate the paired packages and index, refresh the replay evidence and run the affected checks against the current target. No merge or change of target was performed here.

## Evidence on ad0a99ca86ce636d5f887229da7213fb5add223d

The digest binds the following ordered SHA-256 list, with two spaces before each repository-relative path and an LF after each row.

    a7527e64ccae225edc496e9cc16658bb584702d68fc6ea59791d8add994bd9ed  .planning/milestones/gnd-first-mvp-first/001-plan.md
    6d7c98b1d0c3721b0e745aa760c52e4e1b6115c5b5303d62457110f6e5684c68  .planning/milestones/gnd-first-mvp-first/002-plan.md
    d4e70091938f830b3267f3b1bf2bf8964b03fda2bd561070e1fbaa4bd70bb91a  .planning/milestones/gnd-first-mvp-first/003-phase-1.md
    5c65387e0f09a6e0a0f222ef1ecc7848505fc049d87ac7b9232dcf48d3b9f852  .planning/milestones/gnd-first-mvp-first/004-phase-2.md
    3c5c95d8443e69da537933b73a7b02b78fa2a74cc3435c822aee7413d75eb267  .planning/milestones/gnd-first-mvp-first/005-phase-3.md
    84bdc48faa95efda2cd3434d592cb9636afc34b2a150d6ccdd3911be91b99366  .planning/milestones/gnd-first-mvp-first/006-phase-4.md
    f72cdd68104c80e4a3aa7e2feb7b6f37bc854624f346af35d7b4198473c02c60  .planning/milestones/gnd-first-mvp-first/007-phase-5.md
    f0ba5321333a6028f720570d19641dc85b7ac695d67184f9af55db2d1e0ade1e  .planning/milestones/gnd-first-mvp-first/008-phase-5.md
    07c65f68b1b69d250bda35ef7705f21c6f492000b513425f26cf37fd6f8cee9a  .planning/milestones/gnd-first-mvp-first/notes/auto-intake.md
    e70864defe71623957dffea08c08953955c1a9610d75326562dcbe65c67fe227  .planning/milestones/gnd-first-mvp-first/notes/close-scheduling.md
    fb30f5458862bb053ea9406b5e40ca1188082ab033f958428cb6b2b6f2259760  .planning/milestones/gnd-first-mvp-first/notes/close-verification.md
    331cf54693d621c04601ca0f40956245ca5278a7d79395aa56fed2df2c5675cd  .planning/milestones/gnd-first-mvp-first/notes/close/affected.tsv
    53fcc20ca0ae653bcb7c30a00ab242cdd1cbe5ce86813a927df33de9f228c3e6  .planning/milestones/gnd-first-mvp-first/notes/close/exceptions.tsv
    f4a848a9c332baa50d1dbc99a34a7e7d8114794c0f610fdb43e44809202db713  .planning/milestones/gnd-first-mvp-first/notes/close/project-evidence.patch
    3a1e943d76f4223ffe1b5104ee80b4a545d8843cd36d78964823b5efbc8907e5  .planning/milestones/gnd-first-mvp-first/notes/close/recovery.md
    3a56709cea6fb8b60bd3cea7fae453aa469a3689d0e38758f927030b231c505c  .planning/milestones/gnd-first-mvp-first/notes/close/repair-inventory.tsv
    cb48fdb7349622c7b8751fd885bc7bd1b0f0d01dd999aad920022cde0261c577  .planning/milestones/gnd-first-mvp-first/notes/close/selected.txt
    115ca3cc1385b109f4f23334cfd58a11abdfd34b01037e2d002cfcde4e161fa8  .planning/milestones/gnd-first-mvp-first/notes/reviews/close-r1/BRIEF.md
    454ed2a3f45e48b238ca001b9e0a4fd0bd4d020e17d3a6612c1ec2213e06690f  .planning/milestones/gnd-first-mvp-first/notes/reviews/close-r1/FINDINGS.md
    3f50ba6a8e36c02a3f5dffe0745a75cb40e121c1cf41a761c5dede83d2e3bcc5  .planning/milestones/gnd-first-mvp-first/notes/reviews/close-r1/brief.json
    ff67f3f8056eeea717095cdf28e9cd98e5fc02c64ec32bd72c328fdce92d93ed  .planning/milestones/gnd-first-mvp-first/notes/reviews/close-r1/review.md
    ee25d6ccda407d5bd0727677492c5a6ccbce25b84af5ec15da1b12e44046c9e1  .planning/milestones/gnd-first-mvp-first/notes/reviews/close-r1/run.json

dvt-decision {"project":"e8a08fc66fcb11b91cdd3c46d2256863f9997e4a","planning_dir":".planning","milestone":"gnd-first-mvp-first","scope":"close","plan_sha256":"df4ea39f9d01c3dfe4cb73ab40a8765dc32853fdb838a1f1b69976388cee09b6","evidence_sha256":"55a2b6f9d38df45437395dc7e414932043a30e8ef0f53d8a12ac359e1855f335","decision":"delegated (auto=true) approved","delegation_sha256":"e125f9c6f39d02510c935e45d5172c4fd3008fd4263a9a281d21b689bae0a07d"}
