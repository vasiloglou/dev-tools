# Findings ledger: phase-5-r1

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
| F1 | The measured Gemini invocation differed from the existing recipe | yes | completeness | fixed | cf12a9e | Compared argv and flags with Implement. The prove note specifies auto_edit, skip-trust, stream-json, no model option, and the limit of that evidence. |
| F2 | The prove record omitted argv, isolated Qwen configuration and inner timeout semantics | yes | completeness | fixed | cf12a9e | Compared the local runner with the recorded commands. Qwen's local --help confirms exit 55 on its wall-time limit. |
| F3 | A model-specific Kimi example was documented after only a default-model prove | yes | hardening | fixed | cf12a9e | Compared the measured argv and Kimi --help. The recipe now covers the measured default and states the remaining proof needed for a named model. |
| F4 | Duplicate selection handling and invalid model suffixes change old configured behavior | yes | hardening | fixed | cf12a9e | Disposable old/new CLI fixtures reproduced shared-account capacity 2 then 1 and malformed selectors exiting 0 then 1. The phase spec and user guidance now describe the migration. |
| F5 | The finished test file has a different digest from its gate pin | yes | completeness | fixed | cf12a9e | Rehashed the gated blob and verified the current test file starts with all its original bytes. The spec records both hashes, the appended cases and the updated roster assertion. |
| S1 | Kimi has no npm update command | yes | completeness | rejected | | Checked the package map and the installed native Kimi CLI. An npm update command would identify the wrong distribution. |
| S2 | The elapsed time includes scope and test gates | yes | completeness | fixed | cf12a9e | Compared the timer boundaries with the prove table. The heading and measurement note now specify the interval. |

The independent CHANGES_REQUESTED opinion covers 32f610d and the originally supplied prove note. The five findings and two style observations were reproduced. The proposed reason for the Gemini timeout was not established. Its transcript showed a failed fetch and retry. Complete provider transcripts remain local.
