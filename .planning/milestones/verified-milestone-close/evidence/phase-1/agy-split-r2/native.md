### Findings

- **F101 (`skills/workflow-routing/scripts/prompt.py:509, 712-713, 741-747`) — Question-boundary and fence parsing drop questions/declarations and reject valid records.**
  1. `_native_lines` (712–713) opens a fence on any 0–3-space ```` ``` ```` even with backticks in the info string (unlike `_native_text:642`). **Reproducer:** Under `## Open questions` in `002-phase-1.md`, inline code ```` ```foo``` needs owner? ```` followed by ` ``` ` is consumed as a fence opener and closed by ` ``` `. **Expected:** Question enters the sweep (or fails as ambiguous). **Actual:** Question is dropped and an incomplete sweep passes; the same pattern in `plan.md`/`spec.md` hides unfenced `dvt-prerequisites`/`dvt-acceptance`/`dvt-execution`/`dvt-premises` from `_declaration:721`.
  2. `_close_record:509` ignores bare `\r` (unlike `_declaration:720`), while `_native_sections:745` matches `line.startswith(s + " ")`. **Reproducer:** `## Open questions \rWho archives?\n` in `002-phase-1.md`/`003-close.md` is treated as one heading line, dropping `Who archives?`. Also, lines 741/744 reject non-heading questions like `#176: Who archives?`, and 745/747 reject `## Boundary notes` after `## Boundary`.

- **F102 (`skills/workflow-routing/scripts/prompt.py:885-890, 918-919, 1072, 1246`) — `intake_grant` slices only the last line of `auto-intake.md`.**
  1. **False positive:** Lines 887–888 pass only `raw.rstrip().rsplit(b"\n", 1)[-1]` to `_decision`. **Reproducer:** `notes/auto-intake.md` has an unclosed ` ``` ` fence quoting a `dvt-decision` on the last line. **Expected:** Rejected as fenced/unclosed (like `close-delegation.md:1194`). **Actual:** `_decision` misses the fence and accepts the delegation.
  2. **False negative:** Line 1072 allows `added(plan_record) == approved`. Committing `001-plan.md` and delegated `phase-1-approval.json` together with both grants appended in `auto-intake.md` makes line 1246 inspect only the last line (`scope="spec"`) and reject the valid `scope="plan"` grant. Likewise, line 919 checks `intake_bytes(at)` rather than approval time when a parallel phase cites an earlier intake digest.

- **F103 (`skills/workflow-routing/scripts/prompt.py:963, 1252-1253`) — Plan review checks `_REVIEW_SETTINGS` at `at` instead of `reviewed`.**
  Line 1252 calls `proof.review("plan", ..., at)` with `latest=True`, so line 963 reads `.devtools/review_tool.settings.json` at `at` despite `reviewed < at` (1253) and no `verify()` call. **Expected:** Validate `plan-r1` against settings at `reviewed`. **Actual:** Weakening/deleting `panel_policy: "strict"` or model/effort at `at` falsely accepts a non-compliant `plan-r1`; legitimately updating settings between `reviewed` and `at` rejects a valid close.

- **F104 (`skills/workflow-routing/scripts/prompt.py:865, 871-874, 963, 1018-1024`) — `verify()` checks settings only at endpoints.**
  Line 1022 checks `entry(parent) == entry(base) == entry(policy)` without checking intermediate commits. **Reproducer:** In a `round = 2` phase/close, weaken `_REVIEW_SETTINGS` at `t1` (`base < t1 < tested`), run `r1` at `reviewed = t1` (`latest=False` checks `t1`), then revert before `parent` and run `r2`. **Expected:** Reject mid-interval policy tampering. **Actual:** Endpoints match and completion passes. Also, `load_history` (865, 871–874) scans from repo root, so an ancient deleted symlink/directory at `_REVIEW_SETTINGS` permanently breaks future closes.

### Verified
- Native signal gating (`_close_evidence`, `_native_path`, `_native_text`, `_external_native_signal`), close commit change-set bounds, decision/attestation bindings, `_native_sweep`, and `tests/test_tools.py` `test_verified_native_close` (0/1/3 residuals, malformed sweeps, negative approval/attestation/citation/grant cases, `004-close-records.md` correction parity).

### Could Not Check
- Omitted files/sections (`phase_verification.py`, `review_tool.py`, `_close_history`, `_close_continuity`, `LOOKUP_ERRORS`) and runtime test execution.

END-176-native-dd63d9b140
VERDICT: CHANGES_REQUESTED
