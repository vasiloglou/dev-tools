# Public mapping dispositions

2026-12-07. The owner authorized one fresh Claude Code session for the four public mappings. Claude Fable 5.2 returned its review under session 51721763-c49f-4bbb-a81f-f7e5524be13e. Claude Code reported 76.704 seconds elapsed (1.28 minutes). This is agent review time. The command exited 0. The reviewer received the public packet, pinned excerpts and fact rows in brief.txt, with tools disabled. The independent label and blinded decision sessions remain separate.

| Proposal | Disposition | Effective assertion |
|---|---|---|
| M1 | Amend | sync.copies owns marker-based detection of other planning tools. |
| M2 | Accept | plugins.release owns advancing the plugin version. |
| R1 | Amend | migrate.from_gsd delegates marker-based detection of other planning tools to sync.copies. |
| R2 | Accept | plugins.release delegates plugin regeneration to plugins.build. |

Codex checked the packet, facts and source-file digests before sending the excerpts. The reviewer assessed those excerpts. Source inspection reproduced the scope correction: from_gsd.py line 645 checks planning files locally, and its wrapper at line 495 delegates the marker scan. A second use at line 919 places the result in the migration output under `elsewhere`; the reviewer's comment on the sole use shown was limited to the brief. The release bump writes the version at release_plugins.py line 140 and calls the build at line 141. The build path computes desired bytes and updates files. The two component_runs rows describe loads. The call sites support the delegation rulings.

The original proposals remain in mapping-review.md. Use the assertions above for the public pilot. The phase 1 sealed baseline is outstanding.

## Evidence SHA-256

- mapping-review.md — b777424afd8056319de742f1bd3911de0831530ec47c42da0ad3a824690cedbe
- brief.txt — e0e6abecec8aad52493d0f7ac034324034255238651e0bbab336feceb301eb6c
- review.md — 7553c4f8cdb2221b68d3b94e1a513040d2bb0bc6b2a2a918924fcdfbe58a3a06
- run.json — eb34a9c67b50a67e2f1ae45ab8daf16e5642ec7ab3d54335f5d797f150013e4f
