### Concrete Regressions

F1. `_review_lines()` fails to close fenced code blocks inside nested lists when the fence column reaches `top_level_content + 4`, silently dropping subsequent explicit findings.
- **File and lines**: `skills/milestone/process-phase/scripts/review_tool.py:2850-2878` (specifically lines 2862–2877; also exported to all four `review_tool.py` plugin copies listed in `.planning/reviews/pr-179-r4-inputs/inventory.json`).
- **Input**:
  ```markdown
  - Blocking
    - F1. First bug
      - Reproduction:
        ```sh
        cmd
        ```
    - F2. Second bug
  VERDICT: CHANGES_REQUESTED
  ```
  (The same failure occurs with 4-space nested bullets under a top-level bullet, or a nested two-digit numbered item such as `  10. F10. First` followed by a 6-space fence and `  11. F11. Second` under `- Blocking`.)
- **Expected**: Per CommonMark, the closing ```` ``` ```` at column 6 is at relative indent 0 of the nested list item and closes the fenced code block. `declarations()` should return `["F1", "F2"]` (as it did before PR #179, consistent with the claim that explicit finding IDs still work).
- **Observed**: `_review_lines()` only updates `content` on column-0 lines (`if line and not indent:`, lines 2875–2877). `- Blocking` sets `content = 2`; the nested items `  - F1. First bug` (indent 2) and `    - Reproduction:` (indent 4) leave `content = 2`. Opening ```` ```sh ```` at indent 6 satisfies `content and indent >= content`, so `base` is set to `2` (lines 2870–2871). On the closing ```` ``` ```` at indent 6, `indent < base + 4` evaluates `6 < 6` (`False`, line 2863), leaving `fence` open. The sibling finding `  - F2. Second bug` (indent 2) then satisfies `indent >= base` (`2 >= 2`, line 2862) and is silently skipped until `VERDICT: CHANGES_REQUESTED` dedents to column 0. `declarations()` returns `["F1"]`, omitting `F2` (and if all declared findings follow such a fence under `VERDICT: APPROVE`, a `No findings.` ledger passes validation).

### Hypothetical Concerns / Design Edge Cases

- **Additional unchanged phase specs under `--compact-kimi-phase` + native verifier**: `skills/milestone/process-phase/references/review-tool.md:148-150` instructs users to repeat `--file` for additional phase specs in those notes, and `kimi_phase_inputs()` (`review_tool.py:587-611`) permits multiple `phase-N-spec.md` files. In `skills/phase/process-phase/scripts/phase_verification.py:303-308`, `review_round()` requires `{f["path"]: f for f in files} == inventory` built from `self.review_inputs()`. Because `test_native_kimi_compact_phase_packet` does not invoke `phase_verification.py` and the full body of `review_inputs()` / `self.files` is not in the packet, it is unverified whether a compact Kimi phase round with an extra unchanged `--file notes/phase-2-spec.md` would be refused as `BAD_REVIEW`.
- **Stale `content` across a top-level fenced code block**: In `_review_lines()` (`review_tool.py:2869-2877`), a column-0 fenced code block immediately after a top-level list item exits via `continue` without resetting `content = 0`. A subsequent indented code block at `indent >= content + 4` containing a fence marker would inherit the stale `base = content` rather than `indent` (a secondary symptom of the same `content`-tracking mechanism as F1).
- **Non-plan callers of `declarations()`**: `declarations()` now raises `ValueError` for ambiguous numbered findings. `plan_rows()` (`review_tool.py:3454-3458`) and `phase_verification.findings()` (`phase_verification.py:139-142`) catch `ValueError`; other callers in `review_tool.py` (such as non-plan `cmd_status`, if it calls `declarations()`) were not included in `context.txt`.

### What I Verified

- **Narrow numbered finding contract (`review_tool.py:2880-2917`, `3451-3502`; `phase_verification.py:137-164`)**:
  - Verified sequential column-0 `1. **Title**` / `1. __Title__` declarations map to `F1..Fn` per seat in both `plan_rows()` (used by `check_ledger`/`plan_ledger`) and `phase_verification.findings()`.
  - Mentally tested legal and malformed inputs beyond fixtures: leading zeros (`01. **T**`), signed ordinals (`+1. **T**`, `-1. **T**`), missing space (`1.**T**`), wrong delimiter (`1) **T**`), empty/punctuation-only/asterisk-only bold (`1. ****`, `1. ** * **`), wrapped titles (`1. **A\nB**`), gaps (`1.` -> `3.`), restarts (`1.` -> `1.`), duplicates (`2.` -> `2.`), mixed explicit + numbered (`F1.` + `1. **T**`, `1. **T**` + `| F1 | hardening |`), competing top-level lists (`- item`, `2. plain`, `2.`), thematic breaks (`---`, `- - -`, `* * *`, `___`), plain numbered steps with explicit IDs or empty approvals, indented sub-items (`   1. **Fix**`, `   - Note`), `1. ***Bold italic***`, inline code spans with `` `F9` `` at column 0, and non-list prose (`3.x`, `2**31`, `0 **errors**`). All behave as documented except for F1 in `_review_lines()`.
- **Compact Kimi phase packets (`review_tool.py:464-465`, `555-611`, `671-673`, `914`, `977-1050`, `1362`, `3735-3736`)**:
  - Verified `cmd_brief` validates `--subject phase`, renders `brief_text()` (invoking `kimi_phase_inputs()`) before creating `out` or writing `diff.patch`, and records `kimi_phase_specs`.
  - Verified `kimi_phase_inputs()` enforces clean milestone phase rounds (`dirty is False`, `base_commit`, no `pr`/`left_out`/`notes`, `milestones/<m>/notes/reviews/phase-N-rK` layout, required `phase-N-spec.md` and valid sibling phase spec filenames, non-gitlink files present).
  - Verified `bound_packet(..., reviewer="kimi")` checks `BRIEF.md` parity, pinned 40/64-hex commit OIDs, exact path inventory against `git diff --no-renames --name-status -z base head` (handling renames consistently with `cmd_brief`'s `-M` diff because `--no-renames` splits renames into `D` + `A`), deleted-file parity and secret check, and `diff.patch` SHA-256 against `review_diff(root, base, head)`.
  - Verified `review_packet()` still reads, verifies SHA-256, checks secret rules, and validates UTF-8/non-NUL for every file (including digest-only files), omitting `"text"` only for non-`full` paths when `reviewer == "kimi"`, while non-Kimi reviewers receive full file text.
- **Native Kimi phase and close verification (`phase_verification.py:166-185`, `253-270`, `314-343`; `review_tool.py:3083-3100`)**:
  - Verified `single_review()` binds completed Kimi runs (`state == "done"`, `exit == 0`) to `brief_sha256`, `packet_brief_sha256`, and `review_sha256`/`sanitized_sha256`, delegates transport/model/observed-model/high-effort/argv/stdout validation to `plan_run()`, enforces `settings["reviewer"] in ("auto", name)`, and credits `final_reviewer` across rounds.
  - Verified `review_round()` preserves the panel gate when `panel` is required, rejects non-Kimi/non-peer single-reviewer settings, enforces `db.tree(settings_at, SETTINGS) == db.tree(self.rev, SETTINGS)` for Kimi rounds, and maps `plan_run()` `Stop` exceptions to `Refusal(REVIEW, ...)`.
- **Plugin version, parity hashes, and close artifacts**:
  - Verified `devtools/PLUGIN_VERSION`, `plugins/dvtm/.claude-plugin/plugin.json`, and `plugins/dvtp/.claude-plugin/plugin.json` are all bumped from `0.2.56` to `0.2.60`.
  - Verified `devtools/ci_local.sh`, `devtools/plugin_parity.py`, `devtools/release_plugins.py`, `tests/fixtures/plugin-parity/cells.json`, and `inventory.json` agree on updated `plugin_parity.py`, `cells.json`, and `review-tool.md` SHA-256 digests, and `inventory.json` records matching digests across all 12 plugin exports.
  - Verified `.planning/milestones/numbered-findings/notes/close-ruling.md` and `.planning/milestones/numbered-findings/evidence/close/attestation.json` agree on `plan_sha256`/`approval_sha256`, `attestation_sha256`, `revision` (`1fd4b22f787f1f7ba82df8e5154dbd60f02f333a`), and `dvt-decision` metadata, and that the embedded `agy.patch` hunks are syntactically well-formed and scope AGY acceptance to `close=True`.

### What I Could Not Check / Limitations

- **No code execution or live Git verification**: Could not run `pytest`, `devtools/ci_local.sh parity`, or the `close-ruling.md` replay command (`phase_tool.py milestone close`), nor independently compute SHA-256 digests of repository files, plugin exports, `agy.patch`, or the patched `phase_verification.py` at `1fd4b22f787f1f7ba82df8e5154dbd60f02f333a`. Therefore, Claim 7 (that the retained close replay returned `closed` on the updated branch) and live test passage could not be independently confirmed from the packet alone.
- **Omitted files and functions**: Could not inspect non-plan callers of `declarations()` (e.g., `cmd_status` in `review_tool.py`), the full implementation of `Verification.review_inputs()`, `Verification.status()`, and `policy_base` checks in `phase_verification.py`, `.claude-plugin/marketplace.json`, or the underlying close evidence files referenced by `attestation.json`.
- **Last file reached & truncation**: Reached the final file in the packet, `.planning/milestones/numbered-findings/evidence/close/attestation.json` (all 5 packet files read in full; no truncation observed).

VERDICT: CHANGES_REQUESTED
