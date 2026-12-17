### Findings

*(All findings below are derived from **static inspection / inference**; no code or tests were executed.)*

#### F1: ATX headings nested inside list items are parsed as top-level headings in `numbered_findings`
- **Paths & lines:**
  - `skills/milestone/process-phase/scripts/review_tool.py`: lines 3037–3043 (specifically line 3040 `if heading:`) and line 3054 (`if section and level <= section:`)
  - `skills/phase/process-phase/scripts/review_tool.py`: lines 3037–3043 and line 3054
  - (`reader-context.txt`: lines 90–96 and 107)
- **Cause:** `_review_lines(answer, headings=True)` computes `block` as `True` for lines nested inside list items (`columns[-1] > 0`) or list-item openers. `numbered_findings` checks `not block` before recording a Setext candidate on line 3050, so Setext headings inside list items are ignored, but line 3040 checks `if heading:` without checking `not block`. Because `heading` matches ` {0,3}(#{1,6})...`, any ATX heading indented 1–3 spaces inside a bullet (`- `, col 2) or ordered (`1. `, col 3) list item is treated as a top-level heading.
- **Repro input A (silently drops a real finding):**
  ```markdown
  ## Findings
  ### 1. First defect
  - Repro:
    ## Checks
  ### 2. Second defect
  VERDICT: CHANGES_REQUESTED
  ```
  - **Actual outcome (inferred):** Line 3 (`  ## Checks`) yields `block=True` (`columns=[0, 2]`), still matches `if heading:` with `level=2 <= section (2)`, and sets `section = None`. Line 4 (`### 2. Second defect`) is then skipped by `numbered_findings` (returns `["1"]`), and `declarations` ignores `### 2. Second defect` (no bold title and `candidate != line`). `plan_rows` records only `F1`, allowing a ledger that omits `F2` to pass `check_ledger` and rejecting a complete `F1`/`F2` ledger.
  - **Expected outcome:** `  ## Checks` is inside a list item (`block=True`), does not terminate `## Findings`, and `numbered_findings` returns `["1", "2"]` (`F1`, `F2`).
- **Repro input B (fabricates a finding from a list-nested heading):**
  ```markdown
  ## Findings
  ### 1. First defect
  - Example:
    ### 2. Nested heading inside list item
  VERDICT: CHANGES_REQUESTED
  ```
  (Same for `1. Example:\n   ### 2. Nested heading` at 3-space indent.)
  - **Actual outcome (inferred):** Line 3 matches `if heading:` with `level=3 == section + 1`, so `numbered_findings` returns `["1", "2"]` and demands a ledger entry for `F2` even though it is not a direct subheading of `## Findings`.
  - **Expected outcome:** Gate ATX heading recognition on `if heading and not block:`, returning only `["1"]`.

#### F2: Bold section names with punctuation immediately after bold text fail recognition, contradicting `docs/milestone.html`
- **Paths & lines:**
  - `docs/milestone.html`: lines 915–916 (`Section names and numbered titles may use bold emphasis, including punctuation immediately after the bold text.`)
  - `skills/milestone/process-phase/scripts/review_tool.py`: lines 3056–3059
  - `skills/phase/process-phase/scripts/review_tool.py`: lines 3056–3059
  - (`reader-context.txt`: lines 109–112)
- **Cause:** Line 3056 strips leading bold delimiters (`re.sub(r"^(\*\*|__)(.+?)\1(?!\w)", r"\2", title)`), preserving immediately-following punctuation (e.g. `**Findings**:` → `Findings:`, `**Findings**(Blocking)` → `Findings(Blocking)`). Line 3057 then applies `re.fullmatch(r"(?:(?:plan|contract|review) )?(?:findings|defects)(?: \(([^)]+)\))?", title, re.I)`, which rejects all trailing punctuation (such as `:`, `.`, `—`) and requires a space before `(`. As a result, no section name with punctuation immediately after bold text can match `label`.
- **Repro input:**
  ```markdown
  ## **Findings**:
  ### 1. Lost update
  VERDICT: CHANGES_REQUESTED
  ```
  - **Actual outcome (inferred):** `title` becomes `"Findings:"`, `label` is `None`, `section` remains `None`, and both `numbered_findings` and `declarations` return `[]`. `F1` is missed, causing `check_ledger` to fail against a valid `F1` ledger (or drop `F1` under `APPROVE` with `"No findings."`).
  - **Expected outcome:** Either allow the documented punctuation after bold section names in `label` (e.g., optional trailing `:`), or narrow `docs/milestone.html` lines 915–916 so punctuation immediately after bold text is claimed only for numbered titles.

#### F3: `process-roadmap` `argument-hint` omits `status` and `resume`
- **Paths & lines:**
  - `skills/milestone/process-roadmap/SKILL.md`: line 4 (`argument-hint: "NAME [preview | run workers=N] [select=SLUG,...]"`) vs line 45 (`Use NAME status [select=SLUG,...] ... Use NAME resume ...`)
- **Repro / discrepancy:** Invoking `/dvtm:process-roadmap` or `/dvtp:process-roadmap` displays only `preview` and `run workers=N` in the skill frontmatter `argument-hint`, omitting the `status` and `resume` subcommands documented on line 45 of `SKILL.md`, `README.md` line 226, and `docs/milestone.html` lines 80 and 84.
- **Expected outcome:** Include `status` and `resume` in `argument-hint`.

---

### Evaluation of PR Claims (`pr.json`) & What Was Verified (Static Inspection Only)

- **Dual-plugin delivery & invocation controls (`build_plugins.py`, `plugin_inventory.json`, `plugin_parity.py`, `cells.json`, `plugins.sha256`, `test_plugins.py`, `test_plugin_parity.py`):**
  - Verified statically that `process-roadmap` is registered in `WORKFLOWS` (as `"milestone"`), `SKILLS`, `shipped()` (including `agents/openai.yaml`), and `union_controls()`, with `disable-model-invocation: true` in `SKILL.md` and `allow_implicit_invocation: false` in `agents/openai.yaml`.
  - Verified count consistency across `ci_local.sh`, `release_plugins.py`, `plugin_parity.py`, `plugin_inventory.json`, `test_plugins.py`, `test_plugin_parity.py`, and `test_release_plugins.py`: +8 files (198→206 total paths, 197→205 shared inventory paths), +3 executable probes (57→60 pairs: `roadmap`, `dispatch`, `worker`), +1 feature (23→24), +5 documents (140→145), +3 observations (44→47).
  - Verified cross-file SHA-256 consistency between `ci_local.sh`, `release_plugins.py`, and `plugin_parity.py` for the pinned `plugin_parity.py` (`2d74183e...`) and `cells.json` (`c23ddd8b...`) digests.
  - Verified that all five `process-roadmap` document digests and `process-milestone/SKILL.md` digests in `cells.json` match `plugins.sha256` for both `dvtm` and `dvtp`, and that all four generated `review_tool.py` copies in `plugins.sha256` share the same digest (`06f78f84...`) matching the identical diffs to `skills/milestone/process-phase/scripts/review_tool.py` and `skills/phase/process-phase/scripts/review_tool.py`.
- **Documentation & walkthrough claims (`README.md`, `docs/milestone.html`, `docs/coders.html`, `examples/milestone-project.devtools.toml`, `skills/milestone/process-milestone/SKILL.md`, `skills/milestone/process-roadmap/SKILL.md`):**
  - Verified that `#roadmap-preview` exists in `docs/milestone.html` (line 61) and walks through the six-milestone example (failed PyRel gate, early entry into `rule-backends` after DuckDB completes, status inspection, and resumption after both backend decisions verify), consistent with `pr.json` and `issue.md`.
  - Verified that sync instructions across `SKILL.md`, `examples/milestone-project.devtools.toml`, `tests/test_sync.py`, and `tests/test_dispatch_delivery.py` align (minimal sync for preview; additional `coders` and `process-roadmap-phase/scripts` mapping for dispatch).
- **Test coverage in this packet (`test_process_roadmap_dispatch.py`, `test_dispatch_delivery.py`, `test_review_tool.py`, `test_sync.py`, `test_plugin_parity.py`, `test_plugins.py`):**
  - Verified statically that `test_process_roadmap_dispatch.py` exercises early DuckDB entry (`early_duckdb` across worker limits 1/2/3 and silence/unverified/evidence-only variants), contention (slot/milestone/account/path/case/unicode/native-wave/crash/corrupt/linked/simultaneous), shared-file handoff (`successor`), input verification and symlink/hardlink/substitution faults (`inputs`), and authority/stage/limit refusals (`authority`).
  - Verified statically that `test_dispatch_delivery.py` and `plugin_parity.py`'s `CloseFixture`/`Probes` cover isolated `dvtp`/`dvtm` dispatch, synced delivery, standalone refusal without filesystem mutation, and close-reconciliation gating.

---

### What Could Not Be Checked & Limitations

- **No execution:** Nothing was run. All behavior claims in `pr.json` (110 focused tests, plugin checks, component verification, CI phase checks, identical status output across both installed examples) could not be executed or independently observed.
- **Partitioned evidence:** The core implementation and contract files (`skills/milestone/process-roadmap/scripts/{roadmap,dispatch,worker}.py`, `references/{preview,dispatch}.md`, `examples/derivation-backends.json`, `milestone_execution.py`, `tests/test_process_roadmap.py`, and historical/close records) are in other packets or omitted, so runtime behavior, cycle rejection, status/resume logic, and contract-change recovery could not be audited here.
- **Unmodified surrounding context:** Full base files for `devtools/plugin_parity.py`, `tests/fixtures/plugin-parity/cells.json`, `skills/*/process-phase/scripts/review_tool.py`, and `tests/test_plugin_parity.py` were not supplied. Consequently:
  - The pinned post-patch SHA-256 values for `devtools/plugin_parity.py` and `tests/fixtures/plugin-parity/cells.json` could not be recomputed.
  - The difference between `.claude-plugin/plugin.json` digests in `cells.json` (`2ae6e6a1...` / `dc3a2e34...`) and `plugins.sha256` (`d5b47c01...` / `a7e461ad...`) after the `PLUGIN_VERSION` bump (`0.2.71` → `0.2.73`) could not be directly verified as version-field normalization in `plugin_parity.py`.
  - Other callers of `declarations()` or `plan_rows()` in `review_tool.py` outside the supplied hunks could not be checked.
- **Truncation status:** Not truncated. All five files in the packet JSON are complete.
- **Final supplied line:** From `.planning/reviews/pr-190-r10-inputs/reader-context.txt` (followed by trailing newlines):
  > `    return numbers`

VERDICT: CHANGES_REQUESTED
