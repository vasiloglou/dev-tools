### Findings

- **F201 — Unescaped pathspecs in `_close_workspace` break legal paths with Git glob/magic characters** (`skills/workflow-routing/scripts/prompt.py:1275-1276, 1301, 1320-1324`)
  `_close_workspace` passes `names = list(map(str, paths))` directly to `git ls-files ... -- *names` without `:(literal)` (unlike `commit_file` at `:1472`).
  **Reproducer:** Commit a valid close citing a regular file `audit/check[1].txt`, or configure `--planning-dir "plans[1]"` or `:plans`.
  **Expected vs Actual:** Expected: `ls-files` matches the literal path and emits completion. Actual: Git interprets `[1]` as a glob (matching `audit/check1.txt`, not `audit/check[1].txt`) or `:` as pathspec magic; `seen` omits the file (`tree.keys() != seen` at `:1301`) or `git` errors, silently withholding completion. Conversely, a cited `audit/a?b.txt` can match an unrelated untracked `audit/axb.txt` and falsely reject.

- **F202 — False confidence: `test_close_history_ancestry[shallow]` truncates `C3`'s parent** (`tests/test_workflow_routing_hooks.py:1260-1265`)
  `advance_tree(repo, 1)` adds maintenance commit `M1` above `C3` (`003-close.md`), then `git clone --depth=2` keeps only `M1` and `C3`, leaving `C3` with zero parents (`C2` is truncated away).
  **Expected vs Actual:** Expected: Keep `C3` and its sole parent `C2` (`--depth=3`, or `--depth=2` without `advance_tree`) so rejection proves the shallow-repository guard. Actual: `C3` has no parent in `shallow`, so single-parent/parent-diff validation already rejects it even if shallow detection were removed.

- **F203 — False confidence: `test_close_evidence_corrections[ruling]` appends a second gate, bypassing `_ordinary_gate`** (`tests/test_workflow_routing_hooks.py:936-940, 1162-1164`; `skills/workflow-routing/scripts/prompt.py:1315-1316`)
  `corrected()` already writes `CHECK_GATE` under `gates:`. Replacing `"evidence:\n"` appends the ruling gate after `CHECK_GATE`, yielding 2 gates.
  **Expected vs Actual:** Expected: Replace `CHECK_GATE` with a single ruling gate so `not _ordinary_gate(*gates[0])` is exercised. Actual: `_close_continuity` short-circuits on `len(gates) != 1` (`:1315`); a broken `_ordinary_gate` accepting ruling gates would still pass.

- **F204 — False confidence: `test_close_evidence_record[artifact]` fails on missing citation/digest mismatch instead of canonical-plan binding** (`tests/test_workflow_routing_hooks.py:920-925, 1064, 1086`)
  `close_text(repo)` cites only `CLOSE_PLAN` with `CLOSE_PLAN`'s SHA-256. Replacing `approved <CLOSE_PLAN>` with `approved <AUDIT>` leaves `AUDIT` uncited in `evidence:` while keeping `CLOSE_PLAN`'s digest in the ruling.
  **Expected vs Actual:** Expected: Cite `AUDIT` with its own valid SHA-256 in both `evidence:` and the ruling to isolate canonical-plan binding (`notes/<id>-plan.md`). Actual: Rejection already occurs due to missing citation / digest mismatch.

### Verified
- `context()`, `opt_in()`, `provider_active()`, `write_guard()`, `roadmap_gate()`, `milestone_gate()`, and `main()` (`skills/workflow-routing/scripts/prompt.py:1344-1789`): guard and roadmap/phase routing authority are preserved; `GIT_*` env vars are scrubbed with `GIT_OPTIONAL_LOCKS=0`, `GIT_NO_REPLACE_OBJECTS=1`, `GIT_NO_LAZY_FETCH=1`; 1.75s timer and 2048-byte envelope limit are enforced.
- `test_verified_close_resume`, `test_close_limits_*`, `test_close_history_interrupted_lookup`, `test_close_latency_*`, and `test_historical_close_preserves_guard` (`tests/test_workflow_routing_guard.py:663-702`) check dual-client parity, budget/envelope boundaries, race rechecks, latency bounds, and guard parity.

### Could not check
- Omitted sections of `skills/workflow-routing/scripts/prompt.py` (lines 78–122 and 281–1269), including `_close_history`, `_close_evidence`, `_close_tree`, `_close_record`, `_ordinary_gate`, and `_CloseBudget`.
- Helper definitions outside the supplied diff hunks and native-proof / install-upgrade coverage outside this packet.

END-176-routing-33c0218b22
VERDICT: CHANGES_REQUESTED
