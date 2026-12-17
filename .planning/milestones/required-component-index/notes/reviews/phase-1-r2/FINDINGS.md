# Findings ledger for phase-1-r2

Antigravity with Gemini 4 Neon high inspected [the cumulative maintained diff](../../../evidence/phase-1/revised-input.patch) from the original phase base `899d574d` through `7404bc85`. The [answer](review.md) identified the last hunk and requested changes. Generated mirrors, the generated reviewer copy and project records were outside the packet. This was a static review. The reproductions below used beast-3.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | Parity mutation names an obsolete condition. | yes | blocking | fixed | 495de0b0 | Both mutations used to stop at a missing guard. They now remove the search check at workflow_entry and detect the resulting behavior in each plugin. |
| F2 | Invalid milestone targets report missing_reader. | no | hardening | rejected | — | Start with demo+1 exited 2 with reason “target must be a stable workflow ID”. The same grammar is checked in operate before start_hold, including whitespace and leading hyphens. |
| F3 | Pending milestone resume can admit without proof. | yes | blocking | fixed | 495de0b0 | Restoring the review while deleting verification.json previously admitted a pending start. Resume now exits 3 for missing proof and admits the same request once proof is restored. |
| F4 | Files at catalog directory paths are misclassified. | yes | blocking | fixed | 495de0b0 | A file at docs_dir returned Build, and files at modules or external could return Ready. Each now returns unsafe_path and exits 2. |
| F5 | An illegal search option can redirect error handling. | yes | hardening | fixed | 495de0b0 | A misplaced --root=… after search selected the wrong checkout’s error format. The outer parser now retains the selected root in both directions. |
| F6 | Incomplete child replies escape the fallback. | yes | hardening | fixed | 495de0b0 | Partial replies used to trigger INDEX_REQUIRED or CLEAN_REQUIRED. The roadmap now translates only complete holds and preserves malformed replies in ONTOLOGY_PENDING. |

## Independent gate observation

The first isolated replay loaded the checkout wrapper ahead of the adjacent snapshot module and left five of 25 cumulative obligations uncovered. Commit `495de0b0` loads the sibling first. Replay against `e218f4fb` and phase base `899d574d` exited 0 with all 26 cumulative and eight local obligations covered.

The [verification results](../../../evidence/phase-1/implementation.md) cover the repairs. The reviewer’s opinion applies to `7404bc85`.
