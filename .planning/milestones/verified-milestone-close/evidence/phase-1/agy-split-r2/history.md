### Findings

- **F1 (Correction prose accepts structured decisions/altered sources and rejects legal prose)** — `skills/workflow-routing/scripts/prompt.py` lines 626–654 (`_native_text`), 1411–1416 (`_close_continuity`).
  - *Reproducer A (false negative):* `milestones/demo/004-close-records.md` with valid frontmatter/commit and a body containing a fenced JSON block (`{"decision": "reopen", "question_sweep": []}`) or unfenced `decision: revoked` referencing `milestones/demo/evidence/close/verification.json`.
    - *Expected:* Rejected (extra structured decision, revocation, or altered residual source); completion omitted.
    - *Actual:* `_native_text` skips fenced blocks (lines 636–644), sets `check_references=False` for `*-close-records.md` (lines 630–631), and ignores unquoted `decision:` (line 650), so `_close_continuity` accepts it.
  - *Reproducer B (false positive):* Valid correction (after a record-format or native close) whose explanatory body states `"Clarified gate note for dvt-close."` or `"Sweep: unchanged from 003-close.md."`
    - *Expected:* Accepted ("Prose has no decision semantics").
    - *Actual:* `_native_text` matches `dvt-close` (line 645) or `Sweep:` (line 650), causing lines 1414–1415 to reject the correction and drop completion.

- **F2 (External citation native-signal heuristics both reject ordinary artifacts and miss native signals)** — `skills/workflow-routing/scripts/prompt.py` lines 617–623 (`_structured_decision`), 657–670 (`_external_native_signal`), 1317–1318 (`_close_evidence`).
  - *Reproducer A (false positive):* Valid record-format close citing an ordinary external file such as `docs/verification.md`, `reports/build-verification.json`, or `config/policy.json` containing `"decision": "allow"`.
    - *Expected:* Record-format completion emitted (`residuals.count == "unknown"`).
    - *Actual:* `_external_native_signal` returns `True` (lines 661–666), routing to `_native_close` (line 1324), which fails without fallback and drops completion.
  - *Reproducer B (false negative):* Close citing `docs/demo-sweep.yaml` (`question_sweep:`), `docs/demo-spec.md` (unfenced `dvt-close`, filename lacks `plan`), or `milestones/other/evidence/phase-1/receipt.md`.
    - *Expected:* Native proof required; no record-format fallback.
    - *Actual:* `_external_native_signal` ignores directory components (`evidence/`), skips `.yaml` outside its narrow prefix regex (lines 661–663), and skips `.md` without `_native_path`/`plan` (lines 667–669), returning `False`.

- **F3 (Unrelated milestones in workspace check: CRLF/attribute bypass and historical symlink rejection)** — `skills/workflow-routing/scripts/prompt.py` lines 1364–1368, 1388–1400 (`_close_workspace`).
  - *Reproducer A:* With `core.autocrlf=true` (or `.gitattributes` `text`/`ident`), modify a tracked LF file in an unrelated milestone (`.planning/milestones/old/001-phase-1.md`) to CRLF on disk.
    - *Expected:* Unstaged tracked-byte change under `milestones/` omits completion.
    - *Actual:* `archives` uses `git diff-files` (lines 1398–1400) disabling only `filter.*` (lines 1390–1397), not `core.autocrlf`/attributes; `diff-files --quiet` exits 0 and emits completion.
  - *Reproducer B:* An untouched earlier milestone `.planning/milestones/old/notes/ref` is a committed symlink (`120000`).
    - *Expected:* Clean `demo` close emits completion.
    - *Actual:* Line 1364 (`mode not in _REGULAR`) executes before the `archives` branch (line 1366), rejecting completion.

### Verified
- Git traversal (`_close_edges`, `_close_history`, lines 358–434): pins HEAD, rejects shallow/grafted repos, disables replacements/lazy-fetch/fsmonitor/commitGraph, walks ≤512 single-parent commits through close (allowing earlier merges), and tracks both rename endpoints plus rename+type-change collisions.
- Staged renames/type changes (`_close_workspace`, lines 1352–1387): `diff-index --cached --no-renames` covers `milestones/`; `ls-files -v --stage --others` plus `tree` equality catches staged renames, deletions, mode/type changes, and hidden index flags on M and external citations.
- Proof limits, races & record format (`_CloseBudget` lines 281–335, `_close_evidence` lines 1281–1338, `_close_continuity` lines 1403–1426, `context` lines 1536–1570): 256-file cap excludes `archives`, 8 MiB/time limits enforced, double workspace + HEAD recheck before emit, record-format ruling/gate/plan binding and `my plans` paths verified.

### Not Checked
- Omitted lines of `prompt.py` (123–240, 683–1269, 1441–1523, 1573–1851: `_native_close`, `opt_in`, `write_guard`, `LOOKUP_ERRORS`, `_REVIEW_SETTINGS`), plugin install/sync/upgrade wiring, and tests.

END-176-history-1d9342a5e6
VERDICT: CHANGES_REQUESTED
