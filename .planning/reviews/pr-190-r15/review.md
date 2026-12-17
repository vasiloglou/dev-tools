### Findings

**F1 — Numbered headings containing explicit finding IDs silently erase and renumber the explicit ID instead of rejecting mixed formats**
- **Paths & lines:**
  - `skills/milestone/process-phase/scripts/review_tool.py`: lines 3060–3065 (`numbered_findings`), lines 3606–3616 (`plan_rows`)
  - `skills/phase/process-phase/scripts/review_tool.py`: lines 3060–3065 (`numbered_findings`), lines 3606–3616 (`plan_rows`)
  - Contract in `docs/milestone.html`: lines 918–920 ("Mixing numbered headings and explicit finding IDs in one answer leaves the review unresolved.")
- **Concrete input:**
  ```markdown
  ## Findings

  ### 1. F2: Missing validation

  VERDICT: CHANGES_REQUESTED
  ```
  (Or `## Findings\n\n### 1. F1: First\n### 2. F1a: Follow-up\n\nVERDICT: CHANGES_REQUESTED\n`.)
- **Actual outcome (inferred):** `numbered_findings()` matches `1.` via `re.match(r"([0-9]+)\.[ \t]+\S", title)` without inspecting the remainder of `title` for an explicit `F[0-9]+[a-z]?` label, appends `"1"` to `numbers`, and adds the heading's line index to `headings`. `plan_rows()` then blanks every line in `headings` before calling `declarations()`, so `declarations()` never sees `F2` (or `F1a`) and returns `[]`. `plan_rows()` reports no format error and maps the finding to `F1` (or `F1`, `F2`), accepting a ledger that ignores `F2` and rejecting a ledger that faithfully records `F2` or `F1a`.
- **Expected outcome:** Detect explicit finding IDs inside numbered heading titles (e.g., reject them in `numbered_findings()` or avoid blanking lines containing an explicit ID) so `plan_rows()` rejects the review as mixed-format (`use one finding format and consecutive unique numbers starting at 1`).

**F2 — Space-plus-tab indented code lines can become Setext headings in `numbered_findings`, prematurely closing `Findings` and dropping subsequent findings**
- **Paths & lines:**
  - `skills/milestone/process-phase/scripts/review_tool.py`: line 3050 (inconsistent with `_review_lines` line 2953)
  - `skills/phase/process-phase/scripts/review_tool.py`: line 3050 (inconsistent with `_review_lines` line 2953)
- **Concrete input:**
  ```markdown
  ## Findings

  ### 1. First defect

    	x = 1
  ---

  ### 2. Second defect

  VERDICT: CHANGES_REQUESTED
  ```
  (Line 4 begins with two spaces followed by a literal tab: `"  \tx = 1"`.)
- **Actual outcome (inferred):** `_review_lines()` expands tabs with `raw.expandtabs(4)` (line 2953, giving `indent = 4`, an indented code block), but yields the unexpanded `raw` with `block = False`. `numbered_findings()` line 3050 checks `not line.startswith(("    ", "\t"))` on unexpanded `raw`, which evaluates `True` for `" \t"`, `"  \t"`, and `"   \t"`, setting `previous = ("x = 1", 4)`. The following `---` matches `underline` at `index - 1`, sets `level = 2 <= section`, resets `section = None`, and silently drops `### 2. Second defect`. `check_ledger` therefore accepts a ledger missing `F2`.
- **Expected outcome:** Check `not line.expandtabs(4).startswith("    ")` on line 3050 (matching `_review_lines`) so space+tab indented code blocks cannot take a Setext underline, `---` remains a thematic break, and `### 2. Second defect` is recorded as `F2`.

**F3 (minor) — `process-roadmap` frontmatter `argument-hint` omits `status` and `resume`**
- **Paths & lines:** `skills/milestone/process-roadmap/SKILL.md`: line 4 vs. lines 45–51; `pr.json` (`body`).
- **Concrete input:** User views the skill's `argument-hint`: `NAME [preview | run workers=N] [select=SLUG,...]`.
- **Actual outcome (inferred):** The hint omits the `status` and `resume` modes that `SKILL.md` lines 45–51 and `pr.json` advertise for both plugins.
- **Expected outcome:** Update `argument-hint` to include `status` and `resume` (e.g., `NAME [preview | status | run workers=N | resume] [select=SLUG,...]`).

---

### What Was Verified (Static Inference Only — No Code Executed)

- **Plugin delivery & inventory consistency:** Verified by static inspection across `devtools/build_plugins.py`, `devtools/plugin_inventory.json`, `devtools/plugin_parity.py`, `devtools/ci_local.sh`, `devtools/release_plugins.py`, `tests/fixtures/plugin-parity/cells.json`, `tests/test_plugins.py`, `tests/test_plugin_parity.py`, `tests/test_release_plugins.py`, and `plugins.sha256`:
  - All 8 `skills/process-roadmap/` assets are registered in `build_plugins.py` (`WORKFLOWS`, `SKILLS`, `shipped()`, `union_controls()`), `plugin_inventory.json` (197 → 205 shared; 206 total paths), `plugin_parity.py` (`ADDITIONS`, `MODES["milestone"]`, workflow guard check, 57 → 60 probes), and `cells.json` (24 features, 145 documents, 47 observations).
  - SHA-256 pins for `devtools/plugin_parity.py` (`2d74183e...`) and `tests/fixtures/plugin-parity/cells.json` (`c23ddd8b...`) agree across `ci_local.sh`, `release_plugins.py`, and `plugin_parity.py`.
  - Document hashes in `cells.json` for `skills/process-roadmap/{SKILL.md,agents/openai.yaml,references/preview.md,references/dispatch.md,examples/derivation-backends.json}` and `skills/process-milestone/SKILL.md` match `plugins.sha256` for both `dvtm` and `dvtp`.
  - Both copies of `review_tool.py` (`skills/milestone/...` and `skills/phase/...`) have identical diffs (`73172817..c372e43e`) and all four built plugin copies share hash `908fc172...` in `plugins.sha256`.
- **Documentation & sync examples:** Checked `README.md`, `docs/milestone.html`, `docs/coders.html`, `skills/milestone/process-milestone/SKILL.md`, `skills/milestone/process-roadmap/SKILL.md`, `skills/milestone/process-roadmap/agents/openai.yaml`, and `examples/milestone-project.devtools.toml` (`declined = ["skills/milestone/process-roadmap"]`). Relative links, CLI preview/status/run/resume usage, and the six-milestone walkthrough align with the test cases in `test_plugins.py`, `test_sync.py`, `test_dispatch_delivery.py`, and `test_process_roadmap_dispatch.py` (aside from F3).
- **Review parser boundaries:** Traced `_review_lines`, `declarations`, `numbered_findings`, and `plan_rows` on bold headings, closing `#`, Setext underlines after paragraphs/lists/quotes/thematic breaks, nested lists, and fences inside lists; all covered test cases behave as asserted except F1 and F2.

---

### What Could Not Be Checked

- **No execution:** No tests, parity probes, build scripts, or SHA-256 computations were run; all findings and verifications are static inference from the supplied text.
- **Omitted files (covered by other packets or generated):**
  - Implementation and reference files under `skills/milestone/process-roadmap/{scripts/{roadmap,dispatch,worker}.py,references/{preview,dispatch}.md,examples/derivation-backends.json}`, `tests/test_process_roadmap.py`, and `milestone_execution.py` (so `pr.json` runtime claims about parallel execution, worktrees, reservations, contract invalidation, and resumption could only be checked against the test expectations in `test_process_roadmap_dispatch.py` and `test_dispatch_delivery.py`, not the product implementation).
  - Unpatched portions of `devtools/plugin_parity.py` (including how `.claude-plugin/plugin.json` is normalized before hashing—its hashes in `cells.json` differ from raw file hashes in `plugins.sha256` after the `0.2.71` → `0.2.74` bump, which could not be verified without the hashing helper) and `review_tool.py` (whether any caller besides `plan_rows` calls `declarations()`).
  - External verification claims in `pr.json` (beast-3 test runs, GitHub Actions run `49998796513`, and close record `006-close.md`).
  - Actual file bytes of `devtools/plugin_parity.py` and `tests/fixtures/plugin-parity/cells.json` to independently recompute their pinned SHA-256 digests.

---

### Truncation Check

- **Truncated:** No. Every supplied file in the packet (`pr.json`, `issue.md`, `delivery.patch`, `plugins.sha256`, `reader-context.txt`) ends cleanly at a complete logical boundary (with generated/other-packet files intentionally omitted as stated in the prompt).
- **Last supplied non-empty line (in `reader-context.txt`):**
  `    return numbers`

VERDICT: CHANGES_REQUESTED
