F1: `devtools/plugin_parity.py:1796-1806` (and `tests/test_plugin_parity.py:1609-1618`): The installed probe only checks `optional` and `pending` (by writing uncommitted `{}` to `01-DVT-VERIFICATION.json`). It never exercises `policy="required"` (`arrange_capture`/`check_entry`), `roadmap_selection(..., entry=True)`, or `governed.roadmap_capture`. Realistic case: a packaging or import defect in installed `dvtp`/`dvtm` `phase_verification.py` or `governed.py` that forces every required phase to `pending` still passes the isolated parity gate.

F2: `tests/test_tools.py:11356`: The `sitecustomize.py` audit hook checks `args[0] == os.environ['FIXTURE_JOURNAL']`. CPython's `open` audit event passes the raw `file` argument, so `Path(journal).read_text()` supplies a `PosixPath`; `PosixPath == str` is `False`, letting `pathlib` journal reads bypass the guard (especially on `noatime` mounts).

F3: `docs/phase.html:164`: States "Keep missing or stale entry pending", contradicting `skills/phase/process-phase/references/verify.md:80-81,86-87` (and plugin copies), where `verification: pending` denotes a matching fresh entry ready to `implement`, whereas missing or stale turns must stay `unverified` (`arrange_capture`).

F4: `skills/commit-checks/scripts/governed.py:254,297-301`: `roadmap_exception` (extracted from `Unit` and called by `roadmap_capture`) parses `DECISIONS.md` rows with `.split("|")` instead of existing `decision_cells`. On a legal GFM row with an escaped pipe before the hook marker (`| DEC-1 | 2026-01-01 | a \| <marker> | r | owner approved |`), `row[3]` truncates to `' a \\'`, falsely rejecting an owner-approved exception into `policy="pending"`.

Verified (static review of `diff.patch`):
- Passive state & privacy: `_usage_policy`/`_usage_status` (`skills/phase/process-phase/scripts/phase_tool.py:1142-1187`) read only committed repo inputs and `bool(os.environ.get("DVT_CURRENT_TURN"))`, always return `verification="unverified"`, suppress exception details into `pending`, and keep `usage` separate from `readiness.hook`.
- Policy validation, committed scope, preserved completion & compatibility: `retained()` rejects deleted policy inputs; `roadmap_selection(..., entry=False)` (`phase_verification.py:610-632`) preserves `phase_status == "verified"`; `--brief` and `--planning` stay unchanged; both `dvtp`/`dvtm` packages and synced `SETTINGS_FILE` paths are updated.
- Matchers checked statically: `phase_verification.py:626-627` `ls-tree -z` + `startswith(nn + "-")` (checked on Unicode `01-café` and inserted `01.1-gap` vs `01-scan` — sound); `governed.py:298` `.split("|")` (breaks on escaped pipes, reported above); `phase_tool.py:1159` delegates to `parse_roadmap`.

Could not check (truncated/absent from packet; no execution tool):
- Implementations of `target_base`, `native_adapter`, `decision_map`, `HOOK_MARKER`, `Planning`, and `plugins/dvtp|dvtm/skills/process-phase/SKILL.md`.
- Runtime execution of tests, parity probes, or sha256 checks.

VERDICT: CHANGES_REQUESTED
