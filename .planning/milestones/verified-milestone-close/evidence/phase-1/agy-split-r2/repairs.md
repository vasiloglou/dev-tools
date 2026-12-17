# Phase 1 repairs after the first split review

The owner authorized supervised repairs, focused regressions on beast-3, local commits and a repeat split agy review. The [first review](../agy-split/README.md) remains unchanged. The ledger below uses that review’s IDs.

| Finding | Disposition | Evidence |
|---|---|---|
| F4 | Fixed | Count the candidate milestone and its cited proof against the existing ceilings. Check staged, untracked and unstaged changes across milestones twice. The two archive controls cover 257 files and 33 × 128 KiB. The 256/257 proof boundary and aggregate output limit remain in force. |
| F1 | Hardened | The staged symlink and move already worked on beast-3. Retain ambiguous raw paths as unsupported changes so a duplicate unrelated path cannot discard a valid candidate. Moving the correction itself still suppresses completion. |
| F2, F103 | Fixed | Hash each external citation. Distinguish native evidence from ordinary Python, binary, Nix and documentation files. Each new positive has a bad digest control. |
| F3 | Fixed | A correction can mention verification.json or close-ruling.md in prose. Structured declarations still suppress completion. |
| F101 | Hardened | The native parser shares this ambiguity. The reader withholds completion on an ambiguous question boundary such as #176 or a nested heading. The native engine is unchanged. |
| F102 | Fixed | Read the terminal delegation at the relevant approval, check the spec receipt digest and require the intake to remain append-only thereafter. The Git fixture includes a truncation followed by restoration. |
| F104 | Fixed | Select settings from the relevant review revision. Exercise changed and deleted settings, a mismatched model and a historical symlink. |
| F201 | Rejected | The shared Git runner supplies --literal-pathspecs. The repeat routing packet includes the runner. |
| F202 | Fixed | A depth-three clone retains the close and its parent tree. The full history control still reports completion. |
| F203 | Fixed | Replace only the sole correction gate command with a ruling while retaining exit 0. |
| F204 | Fixed | Keep both cited digests valid and bind only the ruling to the wrong file. |

## Focused regressions

The beast-3 checkout started at acb620b7. The supervisor used Python 3.11.18 and sent only the focused changes and plugin builds. No full suite ran. Three completed Codex implementation journals rechecked with exit 0. A configuration mismatch stopped one attempt before edits. A fresh qualification preceded the final turn.

- The first selection of close_review and shallow ancestry exited 1 with eight failures and seven successes. Both archive controls, four external citations and two correction explanations reproduced the defects.
- After the workspace and classification repairs, the 26 selected review, workspace, interrupted lookup and limit cases exited 0 in 25.76 seconds.
- The five new native cases against the intermediate build exited 1. Three demonstrated dropped questions. Two stopped at a missing helper constant and provide coverage of the repair only. The delegation and settings contradictions were confirmed by inspecting the old reader against milestone_state.py and phase_verification.py.
- The final selection below ran on beast-3. The seven product, test and generated file Git object IDs matched the local files. The source reader and both installed copies shared blob b3914a4ea62df29c62183d1b78ac982c4012f725.

```sh
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_workflow_routing_hooks.py tests/test_tools.py -k 'close_review or close_limits_evidence or close_limits_total_bytes or close_history_workspace or close_history_interrupted_lookup or close_evidence_native_signals or (close_history_ancestry and shallow) or close_evidence_paths or verified_native_close' --tb=short
```

The final selection exited 0 with 57 cases and 1,351 deselected in 274.11 seconds. The tested implementation is 8fffe96f. These checks cover the repairs only. The earlier phase results and native approval status remain separate.
