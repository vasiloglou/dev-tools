# Phase 2 evaluation

Run each tuning source as `app.py` with entry `app:entry` and compare against `tuning-answers.json`. The expected label is specific to the named rule. The JSON rule models `json.JSONDecodeError` from a recognized `json.loads` call. Byte decoding and `UnicodeDecodeError` remain runtime regression coverage from Phase 1. The temporary publication rule models names from `NamedTemporaryFile(delete=False)`, explicitly passed to a publisher, cleaned or transferred.

Historical controls use files extracted with `git show REV:PATH`. Fixture path and rule identify the subject:

| Source and entry | Rule | Baseline 0dd174e50b1c579e3f7db61429f16511613d39e7 | Repair ccfb31defb19b6ab5235ca8f0015d1d237e599e0 |
|---|---|---|---|
| devtools/sync.py, sync:cmd_check | escaping-json-decode | Find the receipt-read path via the original read_json call in cmd_check | The direct receipt-read path via read_receipt is handled. Journal or other paths may still produce findings. |
| skills/commit-checks/scripts/reach_gate.py, reach_gate:main | temporary-publication-leak | Find the temporary report path | Recognize guarded cleanup of the report name after failures. |

The independent reviewer authors the replacement held-back partition. Preserve its answer key and source digests, but withhold those files from the implementation worktree until the checker is pinned. The discarded first draft appears only in the historical review.
