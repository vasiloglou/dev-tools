I have reviewed the provided patch against the specification and the issues identified in the prior review. 

The repaired admission check effectively resolves the defect:
1. **Omitted receipts**: In `wave_gap_receipts`, if a required search receipt is absent in both Git trees, `wave_evidence_blob(pl.root, current, path)` returns `None`. This immediately triggers `dedup_require(data is not None, f"missing committed search receipt: {path}")`, raising a `ValueError` that safely aborts and blocks the wave (yielding the expected `WAVE_BLOCKED` exit state).
2. **Unchanged receipts**: If an existing receipt perfectly matches the approval and was not modified during the interval (`path not in changed`), the validation passes and bypasses adding the path to the `allowed` set. This is structurally correct because `wave_unchanged` only demands exemption for files that actually appear in the `changed` diff. 
3. **Approved gap waves**: The `wave_approved_plan_additions` function now strictly verifies that additions map back to valid `plan-sets` manifests, enforcing correct hashes and manifest growth. Validations for new gap-wave receipts, alongside `VERIFICATION.md` and `DISCUSSION-LOG.md` append checks, are securely restricted to legitimate plan additions.

I found no remaining defects. The implementation correctly handles both boundary commits, honors custom receipt directories via `plan_index_settings`, and applies robust exception handling for missing, modified, or malformed inputs.

VERDICT: APPROVE