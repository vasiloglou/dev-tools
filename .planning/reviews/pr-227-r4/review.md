### Findings

**F1 — A valid declared ID can still be impossible to cite at the plan gate.** At `skills/milestone/process-phase/scripts/review_tool.py:3541`, `declared_obligations` preserves the exact ID, as `phase_tool.obligation_map` does. But `split_row` strips the ledger cell at line 3241, and `plan_rows` compares the two strings at line 4052. To reproduce, change only the issue’s example ID from `"list"` to `"list "` and cite it in an `add` row. The declaration authorizes `"list "`, but the ledger supplies `"list"` regardless of how much space the author writes before the cell delimiter. Both `status` and native `milestone setup` therefore report `cite an authorized obligation`. The first classification cannot cite an ID the planning reader accepted. This result is from a source trace.

**F2 — A deeply nested non-string ID can still terminate `status`.** At `skills/milestone/process-phase/scripts/review_tool.py:3533`, JSON decoding happens before the repaired type check. A declaration with `defer: "later"` and an array ID nested beyond Python’s JSON recursion limit raises `RecursionError` during decoding. The handler at line 3542 catches only `ValueError`, and the `status` entry point lets `RecursionError` escape. The expected outcome under C2 is an empty declared-ID set and an ordinary ledger diagnostic. The shallow array and object cases from round 3 do reach the type check and are fixed. This result is also from a source trace.

### What I checked and found true

- All four SHA-256 digests matched the brief. The checkout was at `187ead95`, the supplied patch and the base-to-head diff had the same stable Git patch ID, and all six reviewer copies were byte-identical.
- For issue #226’s `add/list` case, I traced the column-one marker through JSON decoding, `PlanHistory.verify_rows`, and the first classification’s membership check. The base omitted `list`. The head includes it. An indented declaration contributes nothing, and a duplicate field invalidates the file’s declared IDs. The component receipt identifies `phase.state` as the contract owner and records why the standalone reviewer mirrors it.
- I traced the fence and numbered-row matchers with a four-tilde opener, a shorter three-tilde line, and `| O73 |` before the closing four tildes. The shorter line leaves the fence open, so `O73` contributes nothing. The roadmap filename matcher still routes `01-01-PLAN.md` to the frontmatter reader.
- The round-3 F3 repair holds for a recognized plan round. With `list` in the reviewed head and `O1` on disk, the digest selects the head. With neither copy matching, the diagnostic filter removes `cite an authorized obligation`, retains independent ledger problems, and adds `cannot verify obligations`. The previously deferred moved-draft case still skips this branch.

### What I could not check

SSH could not resolve `beast-3` inside the sandbox, and the approval request for an external SSH connection failed. I kept tests off this Mac. The findings and matcher variations above were therefore inspected rather than executed. The native repair test at `tests/test_tools.py:10535` still cites `O1`, so I could not independently confirm the end-to-end `milestone setup` checkpoint with `list`. The diff also contains no changed GND declaration against which to vary the authorization rule independently.

VERDICT: CHANGES_REQUESTED