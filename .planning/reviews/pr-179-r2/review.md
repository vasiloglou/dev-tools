### Supplied packet

I saw all 4 supplied files in full, with no truncation in any file:
1. `.planning/reviews/pr-179-inputs/changes.patch` (`02943fae326f83d2ef6d0a6419b8783c9a2b4fd629db186a8be85881611758b9`)
2. `.planning/reviews/pr-179-inputs/inventory.json` (`c4e03e815238bf63f103db329023ac1d9b30e181905f86d5b6dc7306660b5ff9`)
3. `.planning/milestones/numbered-findings/notes/close-ruling.md` (`fad1de8bd1a2e561e9145cd5f53fb3f147e1cbc808f86fe6957ff0f36c41abd6`)
4. `.planning/milestones/numbered-findings/evidence/close/attestation.json` (`5ba7efc492ad73762fca8e4864fb57e7e252e585e32d53ddc1920ebb6e9ebb97`) — last supplied file

### Findings

F1. `declarations()` treats non-list column-0 tokens like `3.x` or `1.py` as competing list items (and `2)**3` as a malformed bold finding) (`skills/milestone/process-phase/scripts/review_tool.py:2869-2878`)
- Line 2869 defines `ordinal = re.match(r"[+-]?\d+[.)](?!\d)[ \t]*", line)` with `[ \t]*` (zero or more spaces). Unlike the bullet check on line 2876 (`re.match(r"[-*+]\s+", line)`), `elif ordinal:` does not require whitespace or end-of-line after `.` or `)`.
- Concrete failing input (valid sequential numbered findings with continuation prose):
  ```markdown
  1. **Python compatibility gap**
  3.x rejects bytes on this path.
  2. **Missing guard**
  VERDICT: CHANGES_REQUESTED
  ```
  On line 2 (`3.x ...`), `ordinal` matches `"3."` (`(?!\d)` passes on `x`), sets `competing_list = True` at line 2878, and raises `ValueError("ambiguous numbered findings: competing list or explicit finding IDs")` at line 2892. The same false failure occurs for column-0 continuation lines starting with `0.x`, `1.py`, `2.md`, `1.e-5`, etc.
- Concrete failing input (explicit-ID review with wrapped math expression):
  ```markdown
  F1. Precedence bug
  2)**3 differs from (1 + 2)**3.
  VERDICT: CHANGES_REQUESTED
  ```
  On line 2, `ordinal` matches `"2)"`, `line.startswith(("**", "__"), 2)` is `True`, `title` is `None`, and line 2874 raises `ValueError("ambiguous numbered findings: expected 1. with a bold title")`.
- Fix: require Markdown list spacing (`[ \t]+|$`) before setting `competing_list = True` on `ordinal`, and avoid treating `)` followed by `**` with no whitespace as a numbered bold heading.

F2. `ValueError` from `declarations()` is only caught in `plan_rows()`, leaving non-plan callers in `phase_verification.py` and `review_tool.py` unhandled (`skills/milestone/process-phase/scripts/review_tool.py:2850-2893,3433-3437`; `skills/phase/process-phase/scripts/phase_verification.py:156-160,259-265`; `tests/test_review_tool.py:3418-3422`)
- Previously `declarations()` never raised `ValueError`. PR #179 adds `ValueError` raises to `declarations()`, wraps only `plan_rows()` (`review_tool.py:3433-3437`) in `try ... except ValueError`, and leaves `phase_verification.py`'s `findings()` and any non-plan callers in `review_tool.py` untouched.
- `test_verified_native_declarations` (`tests/test_review_tool.py:3418-3422`) verifies that native non-plan reviews call `declarations()` via `"1. **Missing row**"`, which returns `["F1"]` and does not trigger `ValueError`. It does not test an ambiguous input.
- Concrete failing input on a native phase or close review (`plan=False`):
  ```markdown
  2. **Missing row**
  VERDICT: APPROVE
  ```
  or:
  ```markdown
  1. **Missing row**
  2. Plain step
  VERDICT: APPROVE
  ```
  In `phase_verification.py`, `ValueError` raised inside `findings()` is not converted to `Refusal(FINDINGS, ...)`; it escapes to the catch-all `except Exception` in `Verification.review()` (`phase_verification.py:264-265`) and is misreported as `REVIEW` (`"verify installed review settings, brief, ledger and current panel evidence"`), losing both the `FINDINGS` error code and the ambiguity message. Likewise, if non-plan `check_ledger` / `cmd_status` in `review_tool.py` calls `declarations()` without catching `ValueError`, `review_tool.py status` will exit with an unhandled `ValueError` traceback rather than reporting a ledger problem.

F3. Fenced code blocks indented by 4 spaces inside numbered findings (standard CommonMark under `10.`) are not skipped by `declarations()` (`skills/milestone/process-phase/scripts/review_tool.py:2856-2865`; `skills/milestone/process-phase/references/review-tool.md:255-256`)
- Line 2856 matches fences only with ` {0,3}` leading spaces, while line 2864 strips arbitrary leading whitespace (`^\s*`) before matching explicit finding IDs.
- In CommonMark, a fenced code block inside item `10. **Title**` (a 4-character marker, directly relevant to the 12-item issue #178 format) is validly indented by 4 spaces to align with the item body.
- Concrete failing input:
  ```markdown
  10. **Bad ledger parsing**
      ```md
      F1. Example finding
      ```
  VERDICT: CHANGES_REQUESTED
  ```
  (Also reproduces on a 1-item list `1. **Title**` containing a 4-space-indented fenced block with `F9. Example`.) Because `    ```md` does not open `fence`, `    F1. Example finding` matches `label` (`F1`), appends to `labels`, and causes line 2892 to raise `ValueError("ambiguous numbered findings: competing list or explicit finding IDs")` — contradicting `review-tool.md:255-256` (*"Continuation prose, indented fixes and fenced examples consume no numbers"*).

### What I verified

- **Numbered findings logic (`skills/milestone/process-phase/scripts/review_tool.py:2850-2896,3433-3437`)**: Sequential top-level `1. **Title**` / `1. __Title__` declarations map to `F1..Fn`; column-0 thematic breaks (`- - -`, `* * *`, `---`, `***`, `___`) are ignored; column-0 backtick/tilde fences (0–3 spaces) skip inner lines; mixed explicit/implicit IDs, gaps, duplicates, restarts, non-dot delimiters, empty/wrapped bold titles, and competing top-level lists raise `ValueError` for plan reviews; plain numbered steps work with explicit IDs or empty approvals.
- **Compact Kimi phase packets (`skills/milestone/process-phase/scripts/review_tool.py:464-465,558-615,671-673,914,977-1041,1362,3714-3715`)**: `--compact-kimi-phase` enforces `--subject phase`, clean milestone phase round layout, named `phase-N-spec.md` files, and validates `brief_text` before creating the round directory. `bound_packet` verifies pinned commit OIDs, full `git diff --no-renames --name-status -z` inventory (`changed`, `deleted`, secret-deleted check), and exact `diff.patch` SHA-256 before `review_packet` verifies every file's on-disk bytes/UTF-8 and omits `"text"` only for non-`full` files when `reviewer == "kimi"`.
- **Native Kimi verifier (`skills/phase/process-phase/scripts/phase_verification.py:162-181,251-266,311-314,327-339`)**: `single_review` accepts `peer` or `"kimi"` when `settings["reviewer"] in ("auto", name)`, validates `state`, `exit` (rejecting `bool`), `brief_sha256`, `review_sha256`/`sanitized_sha256`, and `packet_brief_sha256`, delegates Kimi proof to `helper["plan_run"]`, enforces protected policy settings at `self.rev` for Kimi rounds, preserves `panel_policy == "required"` gating, and credits the final round's reviewer without mutating `peer` across rounds.
- **Parity, pins, versions, docs, and tests**:
  - `devtools/PLUGIN_VERSION` and both `plugins/dvtm/.claude-plugin/plugin.json` and `plugins/dvtp/.claude-plugin/plugin.json` are bumped `0.2.56` -> `0.2.58`.
  - SHA-256 pins for `devtools/plugin_parity.py` (`495c40cf...`) and `tests/fixtures/plugin-parity/cells.json` (`e7a6d29b...`) agree across `devtools/ci_local.sh`, `devtools/release_plugins.py`, and `devtools/plugin_parity.py`.
  - `inventory.json` lists matching SHA-256 digests across all 4 `review_tool.py`, 4 `phase_verification.py`, and 4 `review-tool.md` plugin exports, and the `review-tool.md` export digest (`a6040384...`) matches both entries in `tests/fixtures/plugin-parity/cells.json`. `inventory.json`'s `patch_sha256` matches the supplied `changes.patch` digest.
  - `docs/milestone.html`, `skills/milestone/process-phase/references/review-tool.md`, `plugins/dvtm/skills/process-phase/references/review-tool.md`, `.devtools/components/COMPONENTS.md`, and `.devtools/reach-evidence.json` are internally consistent with the implemented changes.
  - `close-ruling.md` and `attestation.json` agree on `project`, `plan_sha256`/`approval_sha256`, `attestation_sha256`, and `revision` (`1fd4b22f...`), and the embedded `agy.patch` hunks align with lines 162, 170, and 327 of `phase_verification.py`.

### What I could not check

- **Unchanged code outside diff hunks**: Non-plan callers of `declarations()` in `review_tool.py` (e.g., `check_ledger` when `plan_answers is None` and `cmd_status`), `findings()` lines `< 156` and `review_round()` lines `270-304` in `phase_verification.py` (including how `review_round()` validates a `--compact-kimi-phase` `brief.json`), `helper["plan_run"]`, `repo_root()`/`db.root` symlink resolution, and `review_diff()`.
- **End-to-end `--compact-kimi-phase` verification**: `test_native_kimi_compact_phase_packet` exercises `brief`/`bound_packet`/`packet_review`, while `test_native_kimi_phase_and_close_replay` does not use `--compact-kimi-phase`; I could not verify `attest`/`complete` against a compact Kimi phase round.
- **Omitted files and full-file hashes**: `devtools/plugin_inventory.json`, `.claude-plugin/marketplace.json`, historical milestone records, and independent SHA-256 recomputation of full committed files (`plugin_parity.py`, `cells.json`, and plugin exports).
- **Runtime execution**: Running `pytest`, `ci_local.sh parity`, `release_plugins.py`, or the `close-ruling.md` AGY close replay command against commits `1fd4b22f787f1f7ba82df8e5154dbd60f02f333a` and `d04e30f757f288efeb4f16ee45973999da123516`.

VERDICT: CHANGES_REQUESTED
