### Packet Status

- **Truncated:** No. All five supplied files in the packet are complete (within this scoped patch; the other two patches covering the remaining authored files, generated plugin file bodies, and historical records are omitted by design).
- **Final supplied line** (`.planning/milestones/parallel-milestones/evidence/close/example-status.txt`):
  > `rule-backends selected current=phase-1 last=- worker=? phases=wait,wait,wait verified=- waits=1:need-contract,1:need-duckdb,1:topic,1:live,2:after-1,3:after-2,3:need-pyrel,3:need-souffle next=verify-inputs`

---

### Findings

#### F1. Bold finding headings and bold section headings are mishandled (missed or double-counted)
- **File and line:**
  - `skills/milestone/process-phase/scripts/review_tool.py:2954-2959`, `:3503-3507`
  - `skills/phase/process-phase/scripts/review_tool.py:2954-2959`, `:3503-3507`
- **Concrete inputs:**
  1. Bold-wrapped number or bold section heading:
     ```markdown
     ### Findings
     #### 1. Missing lock
     #### **2. Missing flag**
     VERDICT: CHANGES_REQUESTED
     ```
     (or `### **Findings**\n#### 1. Missing lock\nVERDICT: CHANGES_REQUESTED\n`)
  2. Bold title with unbolded number under a findings section:
     ```markdown
     ### Review Findings
     #### 1. **Missing case**
     #### 2. **Missing flag**
     VERDICT: CHANGES_REQUESTED
     ```
- **Observable consequence:**
  1. Line 2954 (`re.fullmatch(r"(?:(?:plan|contract|review) )?(?:findings|defects)(?: \([^)]+\))?", title, re.I)`) and line 2957 (`re.match(r"([0-9]+)\.[ \t]+\S", title)`) do not strip Markdown bold markers (`**`). For input (1), `#### **2. Missing flag**` does not match `[0-9]+` at the start of `title`, so `numbered_findings()` returns only `["1"]`; `check_ledger` then accepts a triage ledger containing only `F1` and **silently drops finding #2**. For `### **Findings**`, `section` never opens and `numbered_findings()` returns `[]`, dropping all findings in that section.
  2. For input (2), line 2957 matches `1. **Missing case**` because `\S` matches `*`, returning `["1", "2"]` even though `docs/milestone.html:907` describes this path as plain headings. In `plan_rows:3504`, `if labels or ...:` unconditionally emits `"{seat}: use one finding format and consecutive unique numbers starting at 1"` whenever `declarations()` also populated `labels`. Since `devtools/plugin_parity.py:3680` shows `declarations()` parses `1. **Missing case**`, if `declarations()` strips leading `#` on headings (not visible in this diff), input (2) regresses from accepted to rejected as mixed formats and duplicates `F1`/`F2` in `labels`.

#### F2. Malformed or deeper-level numbered subheadings after a valid finding are silently dropped
- **File and line:**
  - `skills/milestone/process-phase/scripts/review_tool.py:2956-2959`
  - `skills/phase/process-phase/scripts/review_tool.py:2956-2959`
- **Concrete inputs:**
  ```markdown
  ## Findings
  ### 1. Lost update
  #### 2. Missing lock
  VERDICT: CHANGES_REQUESTED
  ```
  or
  ```markdown
  ## Findings
  ### 1. Lost update
  ### 2) Missing lock
  VERDICT: CHANGES_REQUESTED
  ```
  (same for `### 2.x Missing lock` or `### 2.Missing lock`), paired with a triage ledger containing only `F1`.
- **Observable consequence:** `numbered_findings()` ignores headings where `level != section + 1` or where `re.match(r"([0-9]+)\.[ \t]+\S", title)` returns `None`, so it returns `["1"]`. `plan_rows:3504` sees a consecutive sequence starting at `1` (`["F1"]`), and `check_ledger` passes with no errors while silently dropping the reviewer's second finding. This violates the ambiguity rule documented in `docs/milestone.html:905-906` and is missed by `tests/test_review_tool.py:3704-3711` (which only checks standalone `#### 1. Too deep` and `### 03. Malformed`).

#### F3. False matches and missed sections from incomplete Markdown heading and qualifier handling
- **File and line:**
  - `skills/milestone/process-phase/scripts/review_tool.py:2948-2959`
  - `skills/phase/process-phase/scripts/review_tool.py:2948-2959`
- **Concrete inputs:**
  1. Setext heading closing `Findings`:
     ```markdown
     ## Findings
     ### 1. Lost update

     Checks
     ------
     ### 2. Input verification
     VERDICT: CHANGES_REQUESTED
     ```
  2. Trailing ATX closing hashes:
     - `## Findings\n### 1. ###\nVERDICT: CHANGES_REQUESTED\n`
     - `## Findings ##\n### 1. Lost update\nVERDICT: CHANGES_REQUESTED\n`
  3. Empty/negative parenthetical qualifier:
     ```markdown
     ## Findings (None)
     ### 1. Verified invariants
     VERDICT: APPROVE
     ```
- **Observable consequence:**
  1. Line 2948 only recognizes ATX `#` headings, so the H2 Setext heading `Checks\n------` does not clear `section = 2`; `### 2. Input verification` is falsely matched as `F2`, causing `check_ledger` to fail a valid single-finding ledger with `["codex: missing F2"]` (or reject as non-consecutive if `Checks` begins at `### 1.`).
  2. Line 2951 does not strip optional closing ATX `#` sequences: `### 1. ###` leaves `title == "1. ###"`, which satisfies `\S` and falsely records `F1` for a blank heading, while `## Findings ##` leaves `title == "Findings ##"`, failing line 2954 and returning `[]`.
  3. Line 2954's `(?: \([^)]+\))?` matches `Findings (None)` / `Findings (0)`, so `### 1. Verified invariants` is falsely extracted as `F1` and `check_ledger` rejects a `No findings.` approval with `["codex: missing F1"]`.

#### F4. `plan_rows` extends `labels` with malformed or duplicate IDs after detecting numbering errors
- **File and line:**
  - `skills/milestone/process-phase/scripts/review_tool.py:3503-3506`
  - `skills/phase/process-phase/scripts/review_tool.py:3503-3506`
- **Concrete input:**
  ```markdown
  ## Findings
  ### 1. Lost update
  ### 03. Malformed
  VERDICT: CHANGES_REQUESTED
  ```
  with a triage ledger containing `F1`.
- **Observable consequence:** Line 3505 records `"{seat}: use one finding format and consecutive unique numbers starting at 1"`, and because line 3506 is not in an `else:` branch, `labels.extend(...)` still appends `"F03"` (or duplicates `"F1"` when mixed with explicit IDs), causing spurious follow-on diagnostics such as `"{seat}: missing F03"`.

#### F5. `process-roadmap` skill frontmatter `argument-hint` omits `status` and `resume`
- **File and line:** `skills/milestone/process-roadmap/SKILL.md:4` (compare `:45`, `README.md:227`, `docs/milestone.html:77-83`)
- **Concrete input:** Opening `/dvtm:process-roadmap` or `/dvtp:process-roadmap` command completion/hint in Claude Code or Codex.
- **Observable consequence:** The hint displays `NAME [preview | run workers=N] [select=SLUG,...]`, omitting the `status` and `resume` subcommands documented in the body and walkthrough.

---

### What Was Verified

- **Delivery & packaging wiring:** Verified `devtools/build_plugins.py` registers `process-roadmap` in `WORKFLOWS`, `SKILLS`, `shipped()` (`agents/openai.yaml`), and `union_controls()`; `devtools/plugin_inventory.json` adds all 8 `skills/process-roadmap/*` entries; `devtools/PLUGIN_VERSION` bumps `0.2.69` to `0.2.70`; `examples/milestone-project.devtools.toml` declines `skills/milestone/process-roadmap` by default with sync guidance.
- **Parity counts and hash consistency:** Verified `devtools/ci_local.sh`, `devtools/release_plugins.py`, `devtools/plugin_parity.py`, `tests/test_plugin_parity.py`, and `tests/test_release_plugins.py` agree on `206 paths`, `60 executable pairs`, `plugin_parity.py` SHA-256 (`51b7e10d...`), and `cells.json` SHA-256 (`9f97560d...`). Verified `tests/test_plugins.py` updates catalog counts (`21` skills, `205` shared paths, `7` executables) and workflow guards.
- **Cross-plugin hash parity (`plugins.sha256` vs `cells.json` and `delivery.md`):** Verified all 14 relative paths in `plugins.sha256` are symmetric between `plugins/dvtm/` and `plugins/dvtp/`; all shared `process-roadmap` scripts/docs/examples/yaml, both `review_tool.py` copies (`process-phase`, `process-milestone-phase`), and both `milestone_execution.py` copies (`process-phase`, `process-roadmap-phase`) have identical SHA-256 across both plugins; every updated document hash in `tests/fixtures/plugin-parity/cells.json` matches `plugins.sha256`.
- **Dispatch tests & parity probes:** Reviewed `tests/test_process_roadmap_dispatch.py`, `tests/test_dispatch_delivery.py`, `tests/test_sync.py`, and `CloseFixture`/`Probes.{roadmap,dispatch,worker,close_cases}` in `devtools/plugin_parity.py`: verified coverage of worker limits, early DuckDB unlocking `rule-backends` phases 1–2 while holding phase 3 on PyRel+Soufflé, contention (slots, accounts, paths, Unicode/case normalization, native wave locks, crash/corrupt/symlink books), successor exchanges, input-copy tampering/link defenses, revocation, isolated/synced delivery, and mutation tests for parity probes.
- **Docs & instructions:** Verified `README.md`, `docs/coders.html`, `docs/milestone.html`, `skills/milestone/process-milestone/SKILL.md`, and `skills/milestone/process-roadmap/SKILL.md` align on CLI invocation flags, relative links, `#roadmap-preview` anchor, and supervisor prerequisites (except F5).

---

### What Could Not Be Checked

- **Un-supplied implementation files:** `skills/milestone/process-roadmap/scripts/{roadmap,dispatch,worker}.py`, `references/{preview,dispatch}.md`, `examples/derivation-backends.json`, `milestone_execution.py`, and `tests/test_process_roadmap.py` (including how `test_process_roadmap_dispatch.py`'s non-`test_`-prefixed case functions are collected) are in the other scoped patches and were not reviewed here.
- **Un-supplied `review_tool.py` context:** The body of `declarations(answer)` and the rest of `plan_rows` were outside the diff hunks, so the exact overlap between `declarations()` and `numbered_findings()` on `#### 1. **Missing case**` (F1 part 2) could not be directly confirmed by reading `declarations()`.
- **Generated plugin copies and full-file hashes:** Full contents of `plugins/{dvtm,dvtp}/...`, `devtools/plugin_parity.py` (including whether `plugin.json` version normalization explains why `cells.json:412` did not change when `plugins.sha256` updated `plugin.json`, and how `probe_batches` isolates `chdir`/`redirect_stdout`), and the full `devtools/plugin_inventory.json` (e.g., confirming `process-roadmap-phase/scripts/review_tool.py` does not exist) were not supplied, nor were tests or `ci_local.sh` executed.

VERDICT: CHANGES_REQUESTED
