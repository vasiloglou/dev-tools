# Phase 1 third split agy review

**Changes requested.** The owner requested this repeat after the [second review repairs and focused regressions](repairs.md). The reviewed diff is d0d8f97a through added2f2. This is static review evidence for #176. It leaves the prior reviews and formal native approval status unchanged.

| Part | Input bytes | Verdict | IDs |
|---|---:|---|---|
| [History](history.md) | 56,288 | Changes requested | F1–F3 |
| [Native proof](native.md) | 83,302 | Changes requested | F101–F104 |
| [Routing](routing.md) | 116,554 | Changes requested | F201–F202 |
| [Delivery](delivery.md) | 38,026 | Approve | None |

One agy reviewer evaluated four independent packets with a 24-minute CLI timeout and a 26-minute supervisor limit. The last response arrived after 11 minutes 6 seconds. All four commands exited 0. The [manifest](manifest.json) binds the base, tip, helper and 15 source hashes. The standing challenge, claims and contract came from the earlier compact packet. The source and diffs came from Git at the reviewed tip. The packets cover all 2,024 reader lines and each of the other 14 diffs once. Rebuilding the packets reproduced the recorded hashes. Each verbatim reply matched its response hash, end marker and terminal verdict.

## Findings ledger

IDs are local to this review. Assessments below use static inspection at added2f2. Open items need reproduction or a scope decision before further changes. Line references without a filename refer to skills/workflow-routing/scripts/prompt.py.

| ID | Class | Disposition | Assessment |
|---|---|---|---|
| F1 | blocking | open | Lines 668–688 recognize plain decision fields but miss forms such as dvt-decision followed by a colon. Distinguish actual structured declarations from quotes and examples. |
| F2 | blocking | open | Lines 691–729 can miss a ruling with a YAML comment or list prefix. A generic attestation key or illustrative declaration alone does not establish a milestone decision. |
| F3 | hardening | open | Lines 1451–1476 treat explicitly unset conversion attributes as enabled. This can trigger an unnecessary file read. Retain the plan’s per-file limit when a read really is necessary. |
| F101 | hardening | open in part | Investigate unrelated post-close creation of previously absent settings. Reject the suggested policy changes for older rounds and plan approval. phase_verification.py lines 282–289 explicitly use an earlier round’s reviewed revision. review_tool.py PlanHistory.history requires equality of the latest plan policy and approval policy. |
| F102 | hardening | open | Check explicit revocations appended before close and the timing of any cited intake digest. Native decision_note uses the terminal decision at the approval revision. Earlier decisions for other scopes are expected. |
| F103 | blocking | open | Lines 768–777 do not trim a trailing tab on a closing fence. Test visibility of declarations between two blocks. Refusing ambiguous inline spans is currently conservative. |
| F104 | hardening | open | Check ambiguous question boundaries. The column-zero and title-prefix rules also appear in milestone_state.py lines 552–574. The examples do not establish a divergence from native section parsing. |
| F201 | blocking | open | Lines 248 and 1680–1694 decode the current commit before historical lookup. A decoding error can skip completion for an unrelated maintenance commit. |
| F202 | completeness | open | The CRLF controls cover changed byte length. Add same-length ordinary and transformed edits to isolate both archive comparison paths. |

The routing review confirmed the normalized CRLF, ruling-only and escaped-newline controls. No additional product edits followed this review.
