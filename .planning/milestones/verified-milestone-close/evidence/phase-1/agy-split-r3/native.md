### Findings

- **F101 — Multi-round settings bypass, O1 break on post-close settings, and over-strict plan equality** (`skills/workflow-routing/scripts/prompt.py:1026-1027, 1050-1067, 1109-1116, 1358-1359`)
  - **Multi-round bypass (false positive):** For non-latest rounds (`i < number`, `latest=False`), `review()` sets `policy = reviewed` and appends `(run, reviewer, reviewed, reviewed)`, so `review_commands()` compares `entries[reviewed]` to itself while `verify()` checks `.devtools/review_tool.settings.json` only at `(parent, base, policy)`. *Reproducer:* In a 2-round phase/close review, add `{"claude_model": "haiku"}` at `r1`'s `reviewed` commit, run `r1` with `haiku`, then delete it before `tested`/`parent`. *Expected:* reject tampered policy. *Actual:* accepted.
  - **Post-close settings edit (false negative / O1):** `review_commands()` unconditionally adds `_REVIEW_SETTINGS` to `self.required` (line 1050) even when absent at C3, and lines 1358–1359 reject any later commit touching it. *Reproducer:* Add `.devtools/review_tool.settings.json` in unrelated maintenance after a valid native close. *Expected:* retain completion. *Actual:* completion dropped.
  - **Irrelevant plan settings (false negative):** For `plan-r1`, line 1066 requires full-dict equality between `reviewed` and `001-plan.md`, rejecting unrelated edits (e.g., `timeout_minutes` or `kimi_model` for a `claude` review).

- **F102 — Historical delegation ignores prior/later `dvt-decision` lines in `auto-intake.md`** (`skills/workflow-routing/scripts/prompt.py:783-788, 949-967, 981-982`)
  - `_declaration(..., historical=True)` (line 784) slices `lines[-1:]`, ignoring earlier contradictory/refused `dvt-decision` lines, and `preserve_intake()` (lines 955–967) checks only byte-prefix append without parsing later revisions. *Reproducer:* Append a `dvt-decision` with `"decision": "owner revoked"` to `notes/auto-intake.md` after plan/phase approval and before close. *Expected:* reject revoked delegation. *Actual:* accepted. Conversely, if a parallel post-MVP phase appends to `auto-intake.md` before an earlier phase record commits, line 982 checks `refs[auto-intake.md]` against `intake_bytes(at)` and falsely rejects.

- **F103 — Fence parser mishandles trailing tabs and inline triple-backtick spans** (`skills/workflow-routing/scripts/prompt.py:648, 653-654, 768-777`)
  - `_native_lines` (line 768) uses `marker.rstrip(" ").strip(fence[0])` (unlike `_native_text` line 648's `rstrip()`), leaving a legal closing fence ```` ```\t ```` open: a single block fails line 777 (false negative), and a second block inverts visibility so an unfenced `dvt-execution`/`dvt-prerequisites` line can be hidden (false positive).
  - Lines 653–654 and 773–774 reject legal inline triple-backtick code spans at line start (e.g., ```` ```git status``` confirms clean ````; not a fence per CommonMark §4.5). *Expected:* parse as visible text. *Actual:* raises `ValueError`, dropping completion.

- **F104 — Section matching and question boundaries mishandle legal headings and `#` lines** (`skills/workflow-routing/scripts/prompt.py:797-817`)
  - Line 808 matches `line == s or line.startswith(s + " ")`: a legal peer heading `## Boundary notes` after `## Boundary` collides and fails line 810 (false negative), while `## Open questions (none)` matches `## Open questions`.
  - Lines 804–807 only inspect column-0 `#`: a valid 1–3 space indented peer heading (`  ## Notes`) fails to end `## Open questions` (absorbing prose into `questions`), whereas `## ##` matches `^#{1,2}[ \t]+\S` and silently drops subsequent questions.

### Verified
- Audited supplied `prompt.py` slices (lines 1–77, 281–337, 491–1433, 1566–1577, 1989–1992) covering record-format fallback gating, native close commit rules, `dvt-close`/`dvt-mvp`/sweep validation, attestation/decision bindings, and the `tests/test_tools.py` native comparison diff (lines 11488–11642).

### Could not check
- Omitted sections of `prompt.py` (`_close_history`, `_close_continuity`, `LOOKUP_ERRORS`, hook dispatch), `phase_verification.py`, and test execution (static review only).

END-176-native-b7632c8104
VERDICT: CHANGES_REQUESTED
