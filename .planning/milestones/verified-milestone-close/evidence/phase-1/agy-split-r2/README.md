# Phase 1 split diff review after repairs

**Changes requested.** The owner asked for this repeat after the [repairs and focused regressions](repairs.md). This independent static review compares d0d8f97a with 8fffe96f for #176. It neither issues native approval nor replaces the earlier review history.

| Part | Input bytes | Result | IDs in this review |
|---|---:|---|---|
| [History](history.md) | 50,514 | Changes requested | F1–F3 |
| [Native proof](native.md) | 77,787 | Changes requested | F101–F104 |
| [Routing](routing.md) | 104,169 | Changes requested | F201–F203 |
| [Delivery](delivery.md) | 38,026 | Approve | None |

One agy reviewer received four separate requests. The [manifest](manifest.json) pins the tip, base, helper, command, model selection and 15 source digests. The previous compact packet supplied the claims, contract and challenge. The reader and all other diffs were regenerated from Git. The ranges cover all 1,887 reader lines and the 14 other source diffs appear once each. The CLI limit was 24 minutes and the supervisor limit was 26. The last request finished in 9 minutes 50 seconds. All four requests exited 0, returned a terminal verdict and included their distinct end markers. Packet and response hashes were rechecked. The Markdown responses are verbatim.

## Findings ledger

IDs restart for this review. Open findings are pending repair or further investigation. Static inspection of skills/workflow-routing/scripts/prompt.py at 8fffe96f informs the dispositions below. Only the Git normalization check was exercised separately.

| ID | Class | Disposition | Assessment |
|---|---|---|---|
| F1 | blocking | open | Lines 626–654 and 1411–1416 distinguish filename mentions but can still reject incidental marker text or miss an unfenced decision field. Separate explicit decisions from examples and prose. |
| F2 | blocking | open | Lines 657–670 still infer authority from broad filenames and JSON keys, and can miss a cited demo-sweep.yaml. The contract specifically names the candidate milestone’s evidence directory. |
| F3 | blocking | open | Lines 1364–1400 reject archived links before separating proof from history. The normalized disk-byte gap also appears as F201. |
| F101 | blocking | open | Lines 509 and 699–747 leave bare carriage returns and ambiguous backtick openers to investigate. Withholding on #176 is deliberate when the engine could drop a question. |
| F102 | hardening | open | Lines 885–890 use the final line as milestone_state.py decision_note does. Check unmatched fences. The proposed two simultaneous terminal decisions are incompatible with that native rule. |
| F103 | blocking | open | PlanHistory.history in review_tool.py requires the latest draft policy to match approval. The reader checks only approval settings. Checking only the reviewed revision would also be insufficient. |
| F104 | hardening | open | Lines 865–874 inspect earlier deleted settings links outside the review interval. The endpoint comparison itself follows phase_verification.py lines 390–400. No divergence established for intermediate policy changes. |
| F201 | blocking | open | Duplicate of the normalization portion of F3. See the focused Git check below. |
| F202 | completeness | open | A ruling-only original close deserves its own negative control. The new ruling-only test covers corrections. The reader already requires two or more gates on an original close. |
| F203 | completeness | open | Add an escaped newline in a quoted path to reach the decoded control-character check independently of header parsing. |

### Focused Git check on beast-3

In a disposable repository, commit an LF-terminated Note 0 under an earlier milestone with core.autocrlf false. Set core.autocrlf true and rewrite the line with CRLF. The first diff-files check detected dirt. After git add of that path, diff-index --cached --quiet HEAD and the reader’s diff-files --quiet command both exited 0. The raw disk blob was 9ceb96b3e0351cf70bf3f76c3c539150da2be357 and HEAD retained e243b3836cc429545ce164c5d649c619e885564c. This demonstrates the Git comparison gap after normalization. The hook was not run in this isolated check.
