# Phase 1 split diff review

**Changes requested.** On December 17, 2026 the owner authorized a split agy retry with an increased timeout and no test reruns. This is independent static review evidence for #176. It leaves the failed Claude attempt, truncated phase-1-r2 packet and incomplete compact retry unchanged. It does not issue native approval or resolve D3.

| Part | Input bytes | Answer | Findings |
|---|---:|---|---|
| History and record format | 46,990 | [Changes requested](history.md) | F1–F4 |
| Native proof | 71,553 | [Changes requested](native.md) | F101–F104 |
| Routing and test coverage | 88,802 | [Changes requested](routing.md) | F201–F204 |
| Delivery and parity | 37,999 | [Approve](delivery.md) | None |

One reviewer is one reviewer. These four requests divide one diff. Each used the released helper’s sandbox profile and response validator with an explicit 24-minute CLI timeout instead of eight, and a 26-minute supervisor limit. All returned the requested gemini-4-neon-high model, a complete action-free response, the distinct end marker and a terminal verdict. The last request finished in 8 minutes 6 seconds. This is a separately assembled review, outside the native single-packet round protocol.

## Scope

[Manifest](manifest.json) and per-part JSON record the input boundaries, hashes, model and verdict. The [frozen compact packet](../agy-diff/packet.json) holds the original source and diffs from d0d8f97a to f22f0f59. All 15 file hashes matched that commit and the working tree. Each request included the same plan §2, claims and standing challenge. Inclusive reader ranges overlap and together cover all 1,789 lines. Each of the other 14 diffs appears once. Generated duplicates and prior review artifacts were excluded. The reviewer could not see other parts while assessing a given packet.

## Findings ledger

Static inspection only. All references to the reader below refer to skills/workflow-routing/scripts/prompt.py at f22f0f59. Open means pending investigation or repair. No runtime reproduction, product edits or test runs were made during this retry.

| ID | Class | Disposition | Source inspection |
|---|---|---|---|
| F1 | hardening | open | Lines 390–397 reject duplicate paths. Verify Git’s rename plus type-change output before accepting the proposed counterexample. The example also needs the symlink staged. |
| F2 | blocking | open | Lines 1240–1247 classify all cited blobs. An unrelated test_verification.py can force native proof. Distinguish ordinary artifacts from actual native signals while preserving conservative handling of unreadable evidence. |
| F3 | blocking | open | Lines 641–642 and 1316 match filenames in ordinary correction prose. Mentioning verification.json alone can hide the close. |
| F4 | blocking | open | Lines 1273 and 1320–1324 apply the 256-file check to the entire milestones subtree. Git tree metadata at f22f0f59 shows 4,496 files there totaling 86,485,381 bytes. Separate subtree change detection from proof files. Keep the aggregate byte limit on actual reads. |
| F101 | hardening | open | Lines 718–725 and milestone_state.py lines 552–574 both end a section on any leading hash. This is a shared question-omission risk, not a demonstrated divergence from native replay. |
| F102 | blocking | open | Lines 833, 1015–1018 and 1176–1180 require one unchanged intake to carry incompatible decisions. Compare historical decisions with milestone_state.py lines 843, 954–959 and 1073. |
| F103 | blocking | open | Same external classification issue as F2. Track the repair together. |
| F104 | hardening | open | Lines 900–904 pin historical review settings to close-time bytes. Confirm which changes between reviews the native verifier accepts. |
| F201 | hardening | rejected | The omitted shared runner at line 296 supplies --literal-pathspecs to Git, including ls-files. |
| F202 | completeness | open | The depth-two fixture at test_workflow_routing_hooks.py lines 1260–1264 omits the close parent. Preserve that edge to isolate the shallow check. |
| F203 | completeness | open | Lines 1161–1163 add a second gate. The count check short-circuits before _ordinary_gate. Add a single ruling-only correction case. |
| F204 | completeness | open | The cited plan stays valid and lines 1263–1265 compare the exact canonical ruling. The suggested additional internally consistent wrong-target case would strengthen coverage. The claimed earlier citation failure is unconfirmed. |
