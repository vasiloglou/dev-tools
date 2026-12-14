### Findings

- **F1** (`skills/milestone/process-phase/scripts/review_tool.py:2867-2869`, plus plugin copies): `plan_answers` hardcodes `Path(next(iter(blobs))).parts[-2:] == ("notes", "plan.md")` to detect informal plans (literal-path branch).
  - Counterexample 1: an informal plan at `notes/draft.md` or `plan.md` evaluates `informal == False`, passes `superseded=ReviewedPlan(brief["head"])`, and skips the live-subject check.
  - Counterexample 2: repairing and committing `notes/plan.md` for `plan-r2` (or a native milestone plan at `<m>/notes/plan.md`) replays `plan-r1` with `superseded=None`, raising `PanelRefusal("stale_subject")` against the updated file on disk.

- **F2** (`skills/milestone/process-phase/scripts/review_tool.py:2687-2694`, plus plugin copies): `declarations` skips repeated references only for an exact `| F1 | <class> |` after a declaration or `` `F1` <word> ``.
  - Counterexample 1: `"| F1 | blocking |\n- **F1.** Missing check"` returns `["F1", "F1"]` instead of `["F1"]` (false duplicate error) because `summary` runs before `declared` is populated.
  - Counterexample 2: `"- **F1.** Missing check\n`F1` (see above) fails."` returns `["F1", "F1"]` instead of `["F1"]` because `(` fails ``^\s*`F1`\s+\w``.

- **F3** (`skills/milestone/process-phase/scripts/review_tool.py:2802`, plus plugin copies): `plan_obligations` uses unanchored `re.findall(r"REQ-[A-Z]+-\d+", value.partition("#")[0])`.
  - Counterexample: `"---\nrequirements:\n  - REQ-CORE-001-EXTRA\n  - XREQ-CORE-002\n---\n"` returns `{"REQ-CORE-001", "REQ-CORE-002"}` instead of `{}`; unsupported IDs are truncated into valid IDs rather than rejected.

### Verified

- Sync across `skills/` and `plugins/dvtm`/`dvtp` diffs for `review_tool.py`, `phase_tool.py`, docs, and pin alignment across `ci_local.sh`, `plugin_parity.py`, and `release_plugins.py`.
- `load_runtime_settings`/`PlanHistory.draft` Git-blob overlay and `PlanHistory.roadmap_ruling` regular-file + clean-status checks.
- Matchers checked: `declarations` regex/filters (spaced dashes `### F1 — ...`, `| F1 | blocking |` before `- **F1.**`, `` `F1` (see above) ``); `plan_obligations` loop/regex (blank lines, `#` comments, `REQ-CORE-001-EXTRA`, `XREQ-CORE-002`); `plan_answers` path check (`notes/draft.md`, `notes/plan.md` r2).

### Could Not Check

- Packet truncated after `repair-red.patch` (~3.99 MB omitted): could not inspect `phase_tool.parse_plan`, `split_row`, `plan_dispatch`, `PlanHistory.__init__` `root` normalization, `panel_subject`, SHA-256 pins, or execute tests.

VERDICT: CHANGES_REQUESTED
