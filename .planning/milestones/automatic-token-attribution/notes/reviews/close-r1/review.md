# Close review: automatic-token-attribution (close-r1)

Static review only, using Read, Grep and Glob. I did not compute the SHA-256 values in the brief or run anything; the driver owns hashes and gates.

## 1. Findings

No finding shows a wrong result on a supported path. All three are completeness items.

**F1.** Completeness (compatibility, restoration). The matrix never has a 0.3.10 writer write to a journal that holds a saved marker under a manual assignment.
- **Where:** `tests/test_usage_capture.py:3066-3070` and `:3124-3141`. In the `old-marker` case the old hook returns before any write; in `old-manual` there is no marker.
- **Why it matters:** `restore` depends on that marker surviving (`skills/coders/scripts/usage_capture.py:781-782`, `:809`, `:828`), and a manual `arm` leaves it in place (`:582-590`). This is the plan's stale-launcher fallback meeting phase 3.
- **Impact if a 0.3.10 hook or `arm` write drops the top-level `automatic` key:** `restore` exits 1 with "restore requires a prior automatic marker" and later ordinary turns keep implementation credit, which is PR finding F3 again.
- **Likelihood:** not shown to fail. The current pair round-trips the whole state (`usage_accounting.py:425-438`, `usage_capture.py:84-88`). I could not read the 245bee81 bytes.
- **Reproduction on beast-3, per package and harness:**
  1. Candidate `arm --auto`.
  2. Candidate `arm --milestone fixture --phase phase-9 --role implementation`.
  3. One measured submit and stop through the 245bee81 pair.
  4. Assert `state["automatic"][key]` is unchanged.
  5. Candidate `restore --completed <run id>` exits 0 and the next candidate turn has role `unknown`.
  6. Repeat with a 245bee81 manual `arm` in place of step 2.

**F2.** Completeness (sweep accuracy, no behavioural consequence).
- `evidence/close/verification.json:71` says the owner amendment is in `notes/phase-1-first-replay.md`. That note holds the failing run, the refuted premise and an open question (lines 28-38), not a ruling.
- The owner's words are at `notes/auto-intake.md:17`; the amended expectation is at `notes/phase-1-spec.md:54,57` and `notes/phase-1-ruling.md:7`. A close record copied from the sweep would cite a file with no ruling in it.
- Plan line 134 asks for a transition matrix at close. The answer at `verification.json:65` is prose, though the thirteen scenarios at `tests/test_usage_capture.py:2805-2808` already supply the rows.
- Plan line 20 approves eight decisions; `SCOPE_RULES` holds nine (`usage_capture.py:148`, `renew_activation`). It came from the phase-3 r1 F2 repair and was read in r2, but the close record should name the delta.
- Reproduction: read the cited lines.

**F3.** Completeness (close evidence). Several checks have no recorded exit anywhere in the milestone folder.
- **Pending post-record checks:** `002-phase-1.md:237-242`, `004-phase-2.md:142` and `005-phase-3.md:161` each leave `coders_tool.py check --base …` and `components_index.py changed --strict --base …` pending.
- **Slow gate:** `verification.json:46-50` carries the parity command with trigger "at close" but no exit. The last recorded parity run is at 97cc056c.
- **Integration checks:** plan line 126 requires build check, export comparison, strict index, range replay and cumulative reach with "exact commands and exits". None is recorded for the integrated head.
- **Impact:** the close record cannot say "exited 0" for these, and a missing coder credit or stale index would first appear in the PR checks.
- **Reproduction:** run those commands at efe2319b on beast-3 and record the exits.

## 2. Checked and found true

- **Eight exit criteria:** `verification.json` records exit 0 for all eight plan selectors, and each count matches the parametrization I read: routing 4, compatibility 28, restoration 52, branch 4, planning 26, model 8, guidance 1, reviews 4. None is empty.
- **Owner amendment:** `tests/test_usage_capture.py:2741` asserts Codex output `known 5, unknown_rows 0` and Claude `known 0, unknown_rows 1`, with 30 fresh and 10 cached for both. `compatibility_report` (`:3036-3040`) keeps Claude output unknown.
- **Routing and planning:**
  - An exact command never falls through to the branch (`usage_capture.py:453-475`).
  - Other workflow requests earn project only (`:455-458`).
  - The branch comes from `symbolic-ref` only, so a tag cannot change it (`:477-480`).
  - Approval identity is filtered before progress (`:419-429`).
  - Any error yields project only (`:507`).
  - The names accepted are a subset of the reader's label pattern, so a named turn cannot poison a replay.
- **Legacy marker fallback:**
  - Manual takes precedence; the 3702285b null form reads as automatic without being moved; an invalid binding confers nothing (`:542-553`).
  - Only `arm` migrates (`:579-590`).
  - The raw old-on-null collision is kept as a refusal control (`tests/test_usage_capture.py:3099-3122`).
  - The guidance states the omission gap.
- **Restored assignments:**
  - `restore` works under the private lock and reuses `check_phase` with the governed or legacy final mode (`:769-830`).
  - It requires a matching earlier marker, a current activation, a verified observation, the latest driver and no open driver. It deletes only the manual key.
  - Refusals leave the journal byte-identical (`tests/test_usage_capture.py:2840-2843`).
  - After restore the old proof refuses, including after re-arm (`:2935-2944`).
  - Launch and delegated readers still resolve through retained runs (`usage_capture.py:1333-1336`, `usage_accounting.py:1021-1025`).
- **Optional review intent:**
  - `capture_review` requires an explicit manual review assignment for the matching project (`usage_capture.py:2011-2020`).
  - Automatic-only, null, marker and implementation-only states raise before the reviewer starts.
  - `review_tool.py:1105-1117` then runs the reviewer plainly with `setup_unavailable`; the scoped route refuses.
  - The `intent` fact is the constant `"review"`, as the sweep already says.
- **No implementation authority from automatic runs:** `check_phase` needs a manual implementation binding (`:708-712`), and driver observations count only `explicit_binding` rows.
- **Sweep coverage:** every open question in 002, 004 and 005 and the three `dvt-close` questions appears with an answer, or a deferral or residual with an owner. The cost arithmetic (323 + 266 + 356 + 89 = 1034) holds.
- **Guidance claim:** the "15 files" claim holds; the terminal and separate-review-journal text is in exactly 15 non-test files, and no test pins it, as the deferral says.
- **Installed copies:** both carry the same `SCOPE_RULES` lines as the source, and both plugins are at 0.3.14.
- **Record numbering:** the gap from 002 to 004 is explained at `004-phase-2.md:52`.

## 3. Not checked

- The six SHA-256 values, and every gate, parity, GND and build result; these are recorded exits I read, not runs I made.
- The bytes at 245bee81 and 3702285b (see F1).
- The diff from b3a56bb4 to efe2319b. `verification.json` names b3a56bb4 as head while the brief names efe2319b; the driver should confirm that commit touches only `.planning/`.
- The phase-3 attestation tested 97cc056c; whether f71b2c52 and b3a56bb4 changed product bytes after the last reviewed revision is likewise for the driver to confirm.
- Full byte equality of the installed copies, and equality of the model with `SCOPE_RULES`, beyond the lines I searched for.
- Live hook delivery, private journals and controller state, which are out of scope by the plan and held as an owner residual.
- The untracked `.planning/reviews/pr-322-r1/` directory.

VERDICT: APPROVE
