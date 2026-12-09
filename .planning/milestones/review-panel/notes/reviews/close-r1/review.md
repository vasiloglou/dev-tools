# Close review: review-panel, amended synthetic scope

The close claim is close to supported, but it does not yet follow from the attached evidence. Three items block it as written. I reviewed only the attached text; records 004, the owner-gate note and the r2 review are cited by hash, so their contents are taken on description.

## Blocking

1. **The failed wider run was never rerun green.** The Phase 3 record says the wider affected-file run exited 1 and was replaced by a focused gate (66 passed, 374 deselected). The stated causes, the pre-repair settings and the missing pinned GND, are asserted, not shown. The close summary omits this failure entirely. Rerun the same wider command on the repaired source with pinned GND, or enumerate its failures and show each is covered by the 66.

2. **The retry seat identity is unreconciled.** The retry command is `verification full deepseek`, while the claim says the retried seat was Gemini Flash. Full 7/7 depends on the retry having run the refused seat. If `deepseek` is a seat ID now served by the native Gemini Flash route, the record must say so; otherwise the retry hit the wrong seat.

3. **The call ledger does not reconcile.** The close says "29/29 authorized starts" plus two Codex startup errors that did not reach inference. Record 005 says 29 calls were authorized and used, and neither record mentions the Codex errors or cites evidence for them. If 29 results exist, the two failed starts must be additional launches, so the close needs to state:
   - the launch count versus the inference count;
   - which authorization covered the relaunches;
   - an evidence path and hash for the startup errors.

## Must be stated, not necessarily blocking

- **Pending integration:** both records list main integration and merge checks as open, but the close's residual list omits them. Add them, or get the owner's explicit ruling that close precedes merge.
- **Tree binding:** nothing ties the reviewed `diff.patch`, the gate run and the close candidate to one commit. Confirm the "settings compatibility repair" is inside the r2-approved diff.
- **Repair coverage:** the `-k` filter visibly selects `synced_required_policy` but nothing obviously about PR freshness or gateway teardown. Name the tests among the 66 that cover repairs two and three.
- **Terminology:** the original Full result is called an "invalid final verdict" in the close and a "refusal" in both records. Pick the one record 004 supports, since a retry after a substantive verdict would be a different matter.

## What holds

- The scope limit is stated correctly: synthetic native CLI campaign only, no production activation, no project-review evidence.
- The retry is disclosed, was limited to one call on the same packet, and is retained separately from the original exit 1.
- The 28 + 1 arithmetic is consistent.
- "No reported tools" is accurately worded as a self-report.

VERDICT: REVISE
