# Phase 1 review observations

The replacement review examined a6a26792 through the compact packet described in [review authority](review-authority.md). Gemini 4 Neon High returned the last evidence marker and six findings. It confirmed the GND alternatives, inventory check, absence of command evaluation, distinct planning and execution decisions, and omission controls by inspection. The reviewer had no execution tools or full source files beyond the patch. Run observations below come from beast-3.

## F5 and F6

The CLI constructs Planning using find_root, which resolves both the explicit and inferred roots before the check. Passing a symlink to the checked-out root to the installed find_root returned the real directory for both packages. The claimed public alias failure could not be reproduced.

For F6, supply both failed verdicts in the same report. Use an empty list of offending facts for prerequisite_supported and one outcome for outcome_inventory_complete. The existing findings reader substitutes a single null binding when a failed rule has no offending facts. Both findings survived in both copies. No missing endpoint can be inferred from a null binding. This is a limitation of a malformed report, and the check still refuses it.

The first inspection ran under this project's provider selection and stopped at the dvtp checker with exit 2. Repeating it outside the host project in an isolated temporary directory exited 0 and returned these observations.

```text
dvtp alias root resolved True
dvtp findings [('prerequisite_supported', None), ('outcome_inventory_complete', {'outcome': 'list'})]
dvtm alias root resolved True
dvtm findings [('prerequisite_supported', None), ('outcome_inventory_complete', {'outcome': 'list'})]
```

## F1 to F4

The new examples used the identical product bytes as a6a26792 after the packet commit d8dfc7a1. The installed completion check found 32 observations on the repair turn. Apply its test section first. On beast-3 with the pinned runtime, first run the following selection. It exited 1.

```text
$ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k 'gnd_first_core_review and ((dvtm and not claude) or two_failures)' --tb=short
6 failed, 2 passed, 990 deselected in 21.83s
```

- F1. The milestone approval introduced on a merge refused an exact constraint inherited from its second parent. The converse roadmap test collapsed the ruling into the approval commit and still started a wave. Check prior bytes at any parent of the actual approval. Check the current committed bytes on a proposal. A root commit cannot inherit a prior ruling.
- F2. Both duplicate fields and a colon after the marker returned BAD_PROGRESS. A prose mention also stopped setup. The claimed crash did not occur. Use the shared declaration classifier and report BAD_PREREQUISITE for bad inputs in a plan or a preceding ruling.
- F3. The gap proposal returned CHECK_FAILED with “prototype: approved prerequisite selection changed”. Permit proposals only when re-planning the current phase. Retained evidence still governs execution. Exercise a different current phase, removal, reapproval and a stale selection.
- F4. The original wildcard assertion on an edited plan stopped at UNCOMMITTED. It never reached the committed deletion check. The tightened T1 and T4 tests exposed the missing coverage, including a fresh ruling after selection removal. No new product defect was reproduced here. The committed refusal and the earlier worktree refusal both behaved correctly on the pre-repair product. The tests also require the exact unsupported edge and stale asset reasons.

```text
$ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k 'gnd_first_core and (T1-edges or T4) and dvtm and codex' --tb=short
4 passed, 994 deselected in 50.77s
```

After applying the product section and rendering both packages again, the first command above exited 0.

```text
8 passed, 990 deselected in 35.85s
```

The protocol expectations and the marker at the end of the packet bind the original review. No reviewer has seen the subsequent repair. No further independent round is authorized.
