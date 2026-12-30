# Findings ledger: pr-321-r1

One row per finding the review returned, under the reviewer's own id. Fill every cell:

- Reproduced: yes or no. A finding is believed only once it is reproduced against the bytes.
- Class: blocking, hardening or completeness, assigned here, not by the reviewer
  (review-convergence.md).
- Disposition: fixed, deferred, rejected or open.
- Repaired at: for a fixed finding, the commit or tag that holds the repaired bytes. Those
  bytes are unreviewed until a later round reads them; `review_tool.py status` says which.
- Notes: the regression test for a fixed finding, the target for a deferred one, the reason
  for a rejected one.

If the review returned no findings, replace the table with the line: No findings.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | Hosted GND installation was skipped | yes | completeness | rejected | — | Run 52241583689 executed Phase checks only, as designed. Hosted GND installation is unverified. The owner requested focused checks on beast-3. There GND 0.8.0 with synth installed under Python 3.14.10, the revision matched, search examples and commit range replay exited 0. No change to automatic CI required. |
| F2 | A current manifest alone cannot prove fresh compilation | yes | completeness | rejected | — | Closed the evidence gap directly. In a disposable checkout at 06200d91 on beast-3, invalidated the revision, rebuilt with pinned GND 0.8.0, and ran git diff --exit-code and build_plugins.py --check. Both exited 0. The manifest SHA-256 was 5cfbe482e7e531a3fc645928308ef2f709f67385a008c7fbfc2c590423e4c0e9. Both tables matched. |
| F3 | Published dvtm 0.3.9 reports the older tested GND revision | yes | hardening | rejected | — | The released checker reported mismatch and ok=true on beast-3. The proposed checker reported match and ok=true. Both staged checks exited 0. These are accurate results for two intentionally different releases. Pointing the marketplace at unpublished 0.3.10 would not meet the stated upgrade goal. |
| F4 | Older version labels in simulated distributions | yes | completeness | rejected | — | tests/test_toolchain.py uses synthetic version metadata to exercise provenance, with the selected commit read from toolchain.json. These labels do not select an installation. The focused toolchain cases exited 0. |
