# Findings ledger: pr-242-r1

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
| F1 | The generated plugins' commit-checks SKILL.md rewrites the example project copy `scripts/components_index.py` to `${CLAUDE_PLUGIN_ROOT}/skills/components/scripts/components_index.py`, so the shipped text says to delete the plugin's own reader | yes | blocking | fixed | pending commit | At ca0030ef: `skills/commit-checks/SKILL.md:576` reads `scripts/components_index.py`; `plugins/dvtm/skills/commit-checks/SKILL.md:578` reads `${CLAUDE_PLUGIN_ROOT}/skills/components/scripts/components_index.py`. Wording the example so the builder's path rewrite does not match it also re-pins cells.json and the parity digests. Fixed: the source now says a `components_index.py` in the project's `scripts` folder, which the build's path rewrite does not match; plugins regenerated, cells.json, CASE_SHA256 and the parity digests in ci_local.sh and release_plugins.py re-pinned. Regression test: `test_upgrade_advice_names_the_project_copy_in_both_plugins` |
| F2 | `held_reader` skips the reader whenever INDEX is sync-mapped or the name is a receipt key, so a workflow project with a mapped reader and a different unlisted `script_path` copy is not refused | no | hardening | rejected | | `held_reader` returns False for `mapped={INDEX: ...}` with any writer (line 153, by reading). Not checked: whether `locations()` can pick an unlisted `script_path` writer while INDEX is mapped, and whether the reader holds there. Rejected: the case cannot occur. `locations()` consults `script_path` only when INDEX is not selected (check.py, `if INDEX not in selected and ...`), and a sync entry whose source is INDEX always selects it, so the writer is the mapped copy. Pinned by `test_mapped_reader_wins_over_an_unlisted_script_path`, which passed before any change to `held_reader` |
| F3 | `held_reader` crashes on a malformed `.devtools-receipt.json` before checking whether the writer is the delivered reader | yes | hardening | fixed | pending commit | At ca0030ef, called directly with writer = delivered: `{"files": null}` gives TypeError, `[]` AttributeError, `{` JSONDecodeError. Not checked whether enable reaches it with such a receipt or fails earlier. Fixed: `held_reader` settles `writer == delivered`, a sync-mapped INDEX and a missing writer before it reads the receipt, and a receipt that is not an object with a files object raises ValueError naming `.devtools-receipt.json`, with no reader run and the copy untouched. Through enable such a receipt already stops earlier, in `locations()`. Regression test: `test_held_reader_survives_a_malformed_receipt`, red before the fix with the reported TypeError |
| F4 | No test for the sync-mapped or receipt-listed copy that claim 2 says is left alone | yes | completeness | fixed | pending commit | The diff adds only `test_enable_refuses_project_reader_the_release_holds` and `test_enable_keeps_project_reader_without_a_workflow`. Fixed: `test_held_reader_leaves_a_listed_copy_alone` shows, in a workflow project where the unlisted copy is held, that a sync-mapped copy and a receipt-listed copy return False without the reader being run or the copy being changed. `test_synced_mapped_index_trial` already covers enable end to end with a sync-mapped reader |
