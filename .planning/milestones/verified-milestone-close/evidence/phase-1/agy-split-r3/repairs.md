# Phase 1 repairs following the second split review

The owner authorized supervised Codex turns for the [second review](../agy-split-r2/README.md), starting with normalized line endings, focused regressions only on beast-3, local commits and another split agy review. IDs below refer to the second review.

| ID | Disposition | Evidence |
|---|---|---|
| F3 and F201 | Fixed | For archived milestones, check disk size against batched Git blob sizes on both workspace observations. Check raw bytes for attributes that can preserve length while transforming content. Compare archived symlinks by target bytes without following them. Keep the existing proof limits. |
| F1 | Fixed for the reported cases | Recognize decision and sweep fields in corrections, including structured payloads in fences. A mention of dvt-close in prose has no authority. |
| F2 | Fixed for the reported classification errors | Inspect structured evidence in external citations. An ordinary build-verification.json no longer decides the contract. A cited demo-sweep.yaml with a question sweep requires native proof. The automatic evidence-directory rule applies to the candidate milestone. |
| F202 | Fixed | Remove the successful command gate from the original close with each of the two ruling exit forms. |
| F203 | Fixed | Use a JSON-quoted citation containing an escaped newline with a valid quoted-path control. |
| F101 | Fixed | Withhold on bare carriage returns in records and ambiguous backtick fence openers. The earlier conservative treatment of ambiguous hash-prefixed questions remains intentional. |
| F102 | Fixed for unmatched fences | Parse the full historical intake before taking its last visible decision. The native decision_note rule still requires a terminal grant at each revision. Two different terminal decisions cannot bind the same intake revision. |
| F103 | Fixed | Compare effective plan policy at the reviewed revision and approval. Exercise equivalent defaults, a weakened panel policy and a timeout change. |
| F104 | Fixed for irrelevant historical settings | Load settings blobs at the selected revisions. Exercise an old removed symlink, directory and oversized file and refusal when the invalid revision is selected. Retain the protected endpoint comparisons in line with phase_verification.py. |

## Focused regressions on beast-3

The checkout started at f5b062d3 with Python 3.11.18. The three completed Codex implementation turns each had a usage recheck exit of 0. The supervisor compared Git blob IDs for all seven changed product, test and plugin files on both machines. The source reader and both generated copies have blob bf73356a10b311f94c3ce3c69ef2cfe8c8829ad3.

- The initial selection of close_review_r2 or close_review_native exited 1 with 11 failures and 10 successes in 12.80 seconds. Both line-ending fixtures established clean cached and unstaged Git comparisons and different raw disk and HEAD bytes before the hook incorrectly emitted completion. The other failures covered archived links, correction decisions and prose, two external citations, two question boundaries, a fenced grant and an irrelevant earlier settings link.
- The intermediate workspace and record selection exited 0 with 32 cases in 50.99 seconds. The separate native work followed.
- The final focused command included both native provider cases. No full suite ran.

```sh
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_workflow_routing_hooks.py tests/test_tools.py -k 'close_review or close_limits_evidence or close_limits_total_bytes or close_history_workspace or close_history_interrupted_lookup or close_evidence_native_signals or (close_history_ancestry and shallow) or close_evidence_paths or close_evidence_corrections or verified_native_close' --tb=short
```

The final selection exited 0 with 91 cases and 1,339 deselected in 351.31 seconds. The tested revision is added2f2. The commit attribution check exited 0. This focused verification leaves the earlier native gate status unchanged.
