### Findings

- **F201 (Material — Workspace byte check bypass on archived milestones)**
  - **Where:** `skills/workflow-routing/scripts/prompt.py:1366-1368, 1388-1400` (`_close_workspace`).
  - **Counterexample:** Commit an earlier milestone file `.planning/milestones/earlier/notes/0.md` with LF bytes (`b"Note 0\n"`) and a valid `003-close.md` under `demo/`. Enable `core.autocrlf=true` in Git config or add `*.md text` (or `*.md ident`) in `.gitattributes`, then rewrite `.planning/milestones/earlier/notes/0.md` on disk with CRLF (`b"Note 0\r\n"`).
  - **Expected vs Actual:** History & workspace §2–3 treats every change under `milestones/` as an event and requires unchanged tracked bytes on disk, so completion must be omitted. Because `_close_workspace` delegates non-target milestones (`archives`) to `git diff-files` while only neutralizing `filter.*.{clean,process,required}` (not `core.autocrlf` or `.gitattributes` conversions), `git diff-files --quiet` normalizes CRLF to LF, exits `0`, and emits completion.

- **F202 (Material — Missing regression coverage for ruling-only close records)**
  - **Where:** `tests/test_workflow_routing_hooks.py:1093-1103` (`test_close_review_single_ruling_gate`) and `1161-1209` (`test_close_evidence_record`).
  - **Counterexample:** A `003-close.md` containing only `ruling: owner approved <plan> sha256 <digest>` (`exit: "n/a -- ruling"` or `exit: 0`) and no separate successful command exit gate.
  - **Expected vs Actual:** Close evidence §Record format requires both a successful exit gate and a separate ruling gate. `test_close_review_single_ruling_gate` only tests a correction record (`004-close-records.md`), and `test_close_evidence_record` only mutates exit codes (`exit`, `ruling-exit`) or moves the ruling into prose (`prose-only`, keeping `CHECK_GATE`). No test removes `CHECK_GATE` from `003-close.md`, leaving ruling-only close records uncovered.

- **F203 (False confidence — `newline` path test fails YAML syntax instead of path validation)**
  - **Where:** `tests/test_workflow_routing_hooks.py:913-915` (`citations`) and `1646-1650` (`test_close_evidence_paths`, `form == "newline"`).
  - **Counterexample:** `citations()` interpolates `Path("audit/value\nsecond-line")` unquoted into YAML frontmatter (`- path: audit/value\nsecond-line`).
  - **Expected vs Actual:** Testing rejection of an embedded newline in a cited path requires a valid YAML-quoted string (`"audit/value\nsecond-line"`). As written, `second-line` at column 0 produces malformed YAML, so the test passes via frontmatter parse failure before path validation is exercised.

### Verified

- **Routing, opt-in, guards, and bounds (`skills/workflow-routing/scripts/prompt.py:1-77, 123-337, 1401-1887`):** `provider_active`, `opt_in`, `event_root`, `context`, `roadmap_gate`, `milestone_gate`, `write_guard`, and `main` preserve prior routing/guard authority, pin and recheck `HEAD`, enforce the 2048-byte envelope limit and 1.75s/1.6s/8 MiB/256-file budgets, and pass `--literal-pathspecs` in `_CloseBudget`.
- **Regression coverage (`tests/test_workflow_routing_hooks.py`, `tests/test_workflow_routing_guard.py`):** Verified shallow-history (`--depth=3` retaining the close and its parent), graft, prior/intervening merge, wrong cited ruling target (`test_close_review_ruling_on_wrong_cited_target`), single-ruling correction gate, 511/512 commit, 256/257 file, and 8 MiB boundaries, interrupted lookups, latency checks, and write-guard parity (`test_historical_close_preserves_guard`).

### Could Not Check

- Omitted `skills/workflow-routing/scripts/prompt.py` sections (`_close_history`, `_close_evidence`, `_close_record`, `_ordinary_gate`, `_close_tree`, `_native_text`) and other repository files (such as setup/sync/upgrade tests).
- Runtime test execution (static review only) and native proof details (out of scope).

END-176-routing-4aea14b7a7
VERDICT: CHANGES_REQUESTED
