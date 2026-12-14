### Findings

#### F1 — Blocking incorrect behavior: Legacy pin tolerance rejects an unchanged pre-upgrade receipt when `PROJECT.md` lacks a trailing newline
- **Location**: `skills/phase/process-phase/scripts/milestone_state.py:847-855` (and identical copies in `plugins/dvtm/skills/process-phase/scripts/milestone_state.py:847-855`, `plugins/dvtm/skills/process-roadmap-phase/scripts/milestone_state.py:847-855`, `plugins/dvtp/skills/process-phase/scripts/milestone_state.py:847-855`, `plugins/dvtp/skills/process-roadmap-phase/scripts/milestone_state.py:847-855`).
- **Mechanism**: To admit an existing pre-pin approval receipt after `dvt-legacy-base` is added to `.planning/PROJECT.md`, `Milestone.approval_at()` strips the pin line with:
  ```python
  re.sub(rb"(?:\A|(?<=[\r\n]))dvt-legacy-base [^\r\n]*(?:\r\n?|\n|$)", b"", project) == old
  ```
  Because the regex only consumes the line ending *after* `dvt-legacy-base ...` and never accounts for the line break required *before* an appended pin line when `old` has no trailing newline, no appended pin line can ever reduce back to `old`.
- **Concrete counterexample** (also a standing-check finding):
  - Pre-upgrade commit `base` has a valid `.planning/PROJECT.md` without a trailing newline: `old = b"# Disposable project"`, an unmarked approved plan + `001-plan.md`, and an active `notes/phase-1-approval.json` binding `project_sha256 = sha256(old)`.
  - At upgrade commit `rev`, the owner appends the pin on its own line:
    `project = b'# Disposable project\ndvt-legacy-base {"commit":"<40-hex-base>"}\n'` (or without the final `\n`).
  - **Observed result (by trace)**: `re.sub(...)` returns `b"# Disposable project\n"`, which `!= old`, so `approval_at()` raises `Refusal("BAD_APPROVAL", "only the legacy pin may change the approved project")`.
  - **Expected result**: Retain the pre-upgrade approval receipt with `expected["project_sha256"] = digest(old)`. (Note: adding a standard Markdown blank line before the pin when `old` ends with `\n` is also refused for the same reason, though the no-trailing-newline case makes appending the pin on its own line impossible.)

#### F2 — Hardening: `declaration()` misclassifies legal Markdown prose and Markdown links as duplicate or malformed declarations
- **Location**: `skills/phase/process-phase/scripts/milestone_state.py:91-103` (and all four identical plugin copies at lines 91–103).
- **Mechanism**:
  ```python
  lines = [line for line in re.split(r"\r\n?|\n", data.decode())
           if (not prose and line.lstrip().startswith(label))
           or re.search(rf"(?<![\w-]){label}\b[\s*_:\"'`\x60=]*[\[\{{]", line)
           or re.fullmatch(rf"\s*{label}(?:\s+(?:null|true|false))?\s*", line)]
  ```
  Two issues affect legal Markdown plans, specs, and `PROJECT.md` files:
  1. When `prose=False` (used for `dvt-mvp`, `dvt-close`, and `dvt-legacy-base`), `line.lstrip().startswith(label)` has no word-boundary check and matches any wrapped prose line starting with `label` or a longer token sharing that prefix.
  2. For both `prose=False` and `prose=True`, `re.search(... [\s*_:"'\x60=]*[\[\{])` treats `[` after `label` (and optional backticks/spaces) as a JSON array declaration, colliding with ordinary Markdown links (`[text](url)`).
- **Concrete counterexamples** (standing-check findings):
  1. **Prefix/prose collision (`prose=False`)**: A valid plan with one legal `dvt-close {...}` and one legal `dvt-mvp {...}` also contains either a wrapped prose line `dvt-mvp is checked before phase-2.` or a line starting with `dvt-closed issues are tracked elsewhere.`.
     - **Observed result (by trace)**: `lines` has length 2, so `core_contract()` / `close_selection()` raises `Refusal("BAD_PLAN", "bind exactly one dvt-mvp line")` / `"bind exactly one dvt-close line"`. Likewise, a pre-pin `PROJECT.md` containing a wrapped line `dvt-legacy-base is not configured.` causes `declaration(..., optional=True)` to match that line and raise `Refusal("LEGACY", "invalid dvt-legacy-base: ...")` instead of returning `None`.
     - **Expected result**: Ignore non-declaration prose and prefix-only words; parse the single declaration line (or return `None` when optional and absent).
  2. **Markdown link collision (`prose=False` and `prose=True`)**: A valid plan or spec with one legal `dvt-mvp {...}` (or `dvt-acceptance {...}`) also includes ``See `dvt-mvp` [above](#core).`` (or `See dvt-acceptance [section 3](#acc).`).
     - **Observed result (by trace)**: `re.search` matches ``dvt-mvp` [`` (and `dvt-acceptance [`), giving `len(lines) == 2`, and raises `Refusal("BAD_PLAN", ...)` / `Refusal("BAD_ACCEPTANCE", ...)`.
     - **Expected result**: Ignore the Markdown link in prose and parse the single declaration line.

#### F3 — Hardening: `Milestone.prerequisites` carries dropped dependencies from superseded approvals into `Completion.prerequisites`
- **Location**: `skills/phase/process-phase/scripts/milestone_state.py:777-780` and `833-836` (and all four identical plugin copies).
- **Mechanism**: In `Milestone.coverage()`, `self.prerequisites.update(proofs)` mutates `self.prerequisites` cumulatively across every `approval_at()` call invoked while walking the approval history in `Milestone.state()`, and `Milestone.completion()` stores `self.prerequisites` directly in `Completion.prerequisites`. While retaining prior approvals' `artifacts` is needed for replay integrity, exporting superseded dependencies in `Completion.prerequisites` leaks dropped edges into downstream `verify_core()` checks.
- **Concrete counterexample** (subject to `Milestone.state()`'s full amendment-chain rules, which were truncated):
  - Plan v1 (`001-plan.md`) sets `dvt-close.phases = ["phase-1", "phase-2", "phase-3"]` and `dvt-mvp = mvp1` (`core: ["phase-1"]`). `phase-1` completes (`002-phase-1.md`, `proof_1.core == mvp1`).
  - `phase-2` is approved at commit `C2` citing `dependencies: {"phase-1": sha(002-phase-1.md)}` (`self.prerequisites` records `"phase-1": proof_1`).
  - Plan v2 (`003-plan.md`) amends to `mvp2` (`phases: ["phase-2", "phase-3"]`, `core: ["phase-2"]`), and `phase-2` is amended at `C4` with `dependencies: {}` and completes (`004-phase-2.md`). `proof_2.prerequisites` still contains `"phase-1": proof_1` from `C2`.
  - Plan v3 (`005-plan.md`) restores `mvp1` (`phases: ["phase-1", "phase-2", "phase-3"]`, `core: ["phase-1"]`). `phase-3` is approved with `dependencies: {"phase-2": sha(004-phase-2.md)}` (not citing `phase-1`, and `004-phase-2.md`'s final receipt has `dependencies: {}`).
  - **Observed result (by trace)**: `phase-3`'s `coverage()` runs `proofs.update(proof_2.prerequisites)`, injecting `"phase-1": proof_1`, so `verify_core(mvp1, "phase-3", ...)` accepts `phase-3` even though `phase-3 -> phase-2 -> {}` does not reach `phase-1`.
  - **Expected result**: Separate historical replay artifacts from the final approved receipt's active dependency proofs (`Completion.prerequisites` should only reflect the final approval's `proofs`), so `phase-3` is refused with `DEPENDENCY`.

#### F4 — Completeness (packet truncation): Attached Phase 1 spec, tests, and full source context were truncated from the supplied packet
- **Location**: Supplied packet truncated after 2,094,134 bytes mid-way through `skills/phase/process-phase/scripts/milestone_state.py` inside `.planning/milestones/mvp-first-planning/notes/reviews/phase-1-r1/diff.patch`.
- **Impact**: Neither the Phase 1 spec defining C1–C2 and O5 verbatim nor any test diffs (`tests/test_tools.py`, `tests/test_plugin_parity.py`, `tests/test_plugins.py`, `tests/fixtures/plugin-parity/cells.json`) nor the full surrounding source files were present for independent verification.

---

### What Holds (Verified from the Visible Diff)

1. **Core contract and dependency verification (`milestone_state.py:106-148`, `811-836`, `phase_verification.py:525-555`)**:
   - `core_contract()` enforces `dvt-mvp` schema (`version == 1` with `type(...) is int` rejecting `True`, nonempty stripped strings for `outcome`/`requirement`/`command`/`expected`/`checkpoint`, `run_command(command)`, `core` as a nonempty prefix of unique `dvt-close["phases"]`, and live-phase membership in `dvt-close["phases"]`).
   - `verify_core()` binds the exact `mvp["requirement"]` to `mvp["command"]` on `core[-1]`, walks `reversed(core[:core.index(phase)])` strictly along each prior phase's own `receipt["dependencies"]` (blocking missing-middle skips and non-chain dependencies), and requires additions (`phase not in core`) to reach a verified `core[-1]` proof with `terminal.core == mvp` (blocking amended-command reuse of stale proofs).
   - `phase_verification.py:close_check()` reuses `close_selection()`, enforces `contract["phases"][-1] == m.phase` (so core success alone cannot close a milestone with remaining required phases), and re-checks `proof.core == core` on the terminal core record.
   - `observe()` validates `milestone.binding(checkout.head, replay=True)` on recorded units and reports `legacy` accurately for `setup`, live, and replayed records (`milestone_state.py:1032-1048`).
2. **Legacy pin ancestry and immutability (`milestone_state.py:594-631`)**:
   - `legacy()` walks `PROJECT.md` history to verify the first committed full-length lowercase hex `dvt-legacy-base` commit ID is an ancestor of `parent(change)`, stays byte-identical thereafter (including refusing removal), enforces pre-pin `ancestor(rev, base)` and post-pin `ancestor(base, rev)`, and requires unchanged `(plan, latest plan record)` blobs at `base` (blocking new unmarked plans, edited plans, and stripped `dvt-mvp` declarations).
   - New legacy approvals must bind the current `PROJECT.md` digest; only an approval blob unchanged from `base` may use the pre-pin digest (modulo F1).
3. **Canonical installations, parity probes, and guidance**:
   - All four plugin copies of `milestone_state.py` match `skills/phase/process-phase/scripts/milestone_state.py` (git blob `0230fb28`); all four plugin copies of `phase_verification.py` match each other (`5253d28a`); `dvtm` and `dvtp` update the exact same 10 files (version `0.2.15`, milestone skills, `milestone-record-format.md`, and the two scripts) without modifying routing/alias `SKILL.md` files, permissions, or manifests beyond version.
   - `devtools/plugin_parity.py` adds unselected-phase `BAD_PLAN` and `legacy: False` checks to `milestone_setup()` (`lines 528-541`) and exercises both `first.coverage()` (pass) and `later.coverage()` (`DEPENDENCY` refusal) per isolated plugin in `Probes.milestone_state()` (`lines 953-973`), detecting a one-sided failure to require core proof. `devtools/ci_local.sh:42-43`, `devtools/release_plugins.py:196-197`, and `devtools/plugin_parity.py:94` agree on the updated `plugin_parity.py` and `cells.json` SHA-256 digests.
   - `start-milestone/SKILL.md`, `process-milestone/SKILL.md`, `process-milestone-phase/SKILL.md` (`skills/milestone/process-phase/SKILL.md`), `milestone-record-format.md`, and `docs/milestone.html` consistently defer detailed specs until plan review and plan ruling, preserve prior drafts, require proof checks on direct entry and resume, distinguish sync-only manual checks from native progress and owner judgment from test assertions, and describe recovery on a miss.

---

### Standing Check: Matchers Inspected and Inputs Tested (Analytically)

1. `declaration()` in `milestone_state.py:91-96` (`re.split(r"\r\n?|\n", ...)`, `line.lstrip().startswith(label)`, `re.search(rf"(?<![\w-]){label}\b[\s*_:\"'`\x60=]*[\[\{{]", line)`, `re.fullmatch(rf"\s*{label}(?:\s+(?:null|true|false))?\s*", line)`):
   - Tested with: Unicode line separators inside JSON strings (`\u2028`/`\u2029` — handled properly by `re.split`); CRLF/CR/LF line endings (handled); wrapped prose starting with `dvt-mvp ...` and `dvt-closed ...` (**broke -> F2**); Markdown link ``See `dvt-mvp` [above](#core)`` (**broke -> F2**); `dvt-acceptance "bad"` under `prose=True` (silently returns `None` rather than refusing — minor/pre-existing for `prose=True`, noted as style/hardening).
2. `re.sub(rb"(?:\A|(?<=[\r\n]))dvt-legacy-base [^\r\n]*(?:\r\n?|\n|$)", b"", project) == old` in `milestone_state.py:853`:
   - Tested with: LF trailing-newline `old` + appended pin (passes); CRLF `old` + appended pin (passes); no-trailing-newline `old = b"# Disposable project"` + appended `\ndvt-legacy-base {...}\n` (**broke -> F1**); blank-line-separated pin (fails -> noted in F1).
3. `re.search(rb"(?:\A|(?<=[\r\n]))dvt-legacy-base [^\r\n]*", data).group()` in `milestone_state.py:607`:
   - Tested with: start-of-file pin, LF/CRLF/CR-preceded pin, UTF-8 content elsewhere in `data` (safe after `declaration()` succeeds; rejects JSON whitespace edits to the pin line, matching pin-immutability intent).
4. `re.fullmatch(r"[0-9a-f]{%d}" % len(self.git.head), pin["commit"])` in `milestone_state.py:605`:
   - Tested with: 40-char SHA-1, 64-char SHA-256, short hash, uppercase hex, ref names (appropriate flat-token grammar; holds).
5. `re.fullmatch(r"[a-zA-Z0-9]+(?:[_.-][a-zA-Z0-9]+)*", mvp["requirement"])` in `milestone_state.py:123`:
   - Tested with: `LIST`, `REQ-1`, `R1.2`, `req_a-1`, `REQ--1`, `REQ:1` (flat-token grammar; could not compare against `coverage()`'s own requirement-key matcher due to truncation).

---

### Limits / What Could Not Be Checked

- **Truncated files** (`<truncated 2094134 bytes>`):
  - The attached Phase 1 spec (exact definitions of C1–C2 and O5).
  - The remainder of `diff.patch` after `skills/phase/process-phase/scripts/milestone_state.py:628`, including `skills/phase/process-phase/scripts/phase_verification.py` source diff, `tests/test_tools.py`, `tests/test_plugin_parity.py`, `tests/test_plugins.py`, `tests/fixtures/plugin-parity/cells.json`, and any `.claude-plugin/marketplace.json` or `.devtools/reach-evidence.json` changes.
  - Full unchanged context of `milestone_state.py` (`document`, `run_command`, `Checkout.history`, `Checkout.parent`, `Milestone.state`, `Milestone.completion`, `Milestone.coverage` top half, `run`), `phase_verification.py`, and `devtools/plugin_parity.py` (`exercise_route`, `route_observations`). In particular, merge-history edge cases in `Checkout.history`/`Checkout.parent` (used by `legacy()`) and `Milestone.state()`'s exact amendment rules (referenced in F3) could not be verified from source.
- **No execution**: Read-only packet review without running tests, `build_plugins.py`, `plugin_parity.py`, or independently recomputing SHA-256 hashes of `plugin_parity.py` and `cells.json`.

VERDICT: CHANGES_REQUESTED
