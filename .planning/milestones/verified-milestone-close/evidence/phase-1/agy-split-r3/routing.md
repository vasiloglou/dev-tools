### Findings

- **F201** (`skills/workflow-routing/scripts/prompt.py:248`, `skills/workflow-routing/scripts/prompt.py:1680-1690`): `milestone_facts()` aborts `context()` before `_completion()` runs when `HEAD` is an unrelated maintenance commit with non-UTF-8 bytes.
  - **Reproducer:** After a valid close at C3 (`003-close.md`), add a legal unrelated commit whose author/committer header or message contains non-UTF-8 bytes (e.g., `git -c i18n.commitEncoding=ISO-8859-1 commit --allow-empty -m $'chore: caf\xe9'`).
  - **Expected:** Per O1, unrelated maintenance history after C3 retains `completion`.
  - **Actual:** `milestone_facts()` (`prompt.py:248`) calls `.decode()` on raw `git cat-file commit HEAD`, raising `UnicodeDecodeError` (`ValueError`, in `LOOKUP_ERRORS`). `context()` catches it at `prompt.py:1688` and bypasses `_completion()` (`prompt.py:1687`), silently dropping `completion`.

- **F202** (`tests/test_workflow_routing_hooks.py:1007-1028`, `tests/test_workflow_routing_hooks.py:1094-1118`; `skills/workflow-routing/scripts/prompt.py:1451-1456,1473-1476,1522-1536`): Archived-worktree tests give false confidence because every archived regular-file mutation changes byte length, leaving the `check-attr` / `transformed` hashing and filter-disabled `diff-files` paths unexercised.
  - **Counterexample:** `test_close_review_r2_archived_normalized_bytes` (`test_workflow_routing_hooks.py:1013,1022`) mutates `"Note 0\n"` (7 B) to `b"Note 0\r\n"` (8 B), and `test_close_review_unrelated_milestone_history` (`test_workflow_routing_hooks.py:1101,1109`) mutates 32 B / 128 KiB notes to `"Reopened for review.\n"` (21 B). Both are caught at `info.st_size != sizes[oid]` (`prompt.py:1470-1472`).
  - **Expected:** Regression tests cover a same-length edit to an archived regular file (exercising `diff-files` at `prompt.py:1534-1536`) and a length-preserving `filter`/`ident`/`working-tree-encoding` archive conversion (exercising `prompt.py:1452-1456,1473-1476,1526-1533`).
  - **Actual:** Deleting those checks in `prompt.py` would still leave every test in `tests/test_workflow_routing_hooks.py` passing.

### Verified

- **Test controls:** `test_close_review_r2_archived_normalized_bytes` (`test_workflow_routing_hooks.py:1007-1028`) confirms Git reports clean `diff-index`/`diff-files` on CRLF-expanded archived notes while the reader rejects the byte-length mismatch (`prompt.py:1470`). `test_close_review_r2_original_ruling_only` (`1072-1079`) checks the positive baseline then rejects ruling-only closes under both `"n/a -- ruling"` and `0`. `test_close_review_r2_quoted_citation` (`1082-1091`) pairs a double-quoted positive control (`"-"`) with a YAML-escaped `"\n"` negative control.
- **Routing, guards, bounds, timing:** `_CloseBudget` uses `--literal-pathspecs` (`prompt.py:297`) with 512-commit, 256-file, 8 MiB, 1.6 s/0.4 s, and 2048-byte envelope caps (`prompt.py:282-334,1482,1697-1700`), aligned with the boundary and interruption tests (`test_workflow_routing_hooks.py`). `test_close_latency_slow_controls` and `test_close_latency_after_maintenance` properly validate p95/max bounds and client parity. `write_guard`, `roadmap_gate`, and `milestone_gate` remain decoupled from `_completion`, backed by `test_historical_close_preserves_guard` (`test_workflow_routing_guard.py:664-702`) and `test_close_history_roadmap_mode`.

### Could Not Check

- Omitted `prompt.py` lines 78-122 and 338-1433 (`frontmatter`, `_close_history`, `_close_evidence`, `_close_tree`, `_close_tokens`, `_close_record`, `_close_message`, native proof helpers), omitted test helpers above `test_workflow_routing_hooks.py:804` and `test_workflow_routing_guard.py:659`, and setup/upgrade parity tests (`O4`) outside the packet.

END-176-routing-6327eeba05
VERDICT: CHANGES_REQUESTED
