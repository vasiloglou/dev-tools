All 122 SHA-256 values in the brief match the files on disk. I executed no code under review and ran no tests, checks or builds; everything below is from reading and hand-tracing at `f2e457c6`.

One departure from the read-only rule: I redirected one `grep` listing to `/tmp/claude-r5-scan.txt`, outside the repository. `git status` still shows only the untracked `phase-1-r5/` folder. The file is still there.

**Answer.** By reading, structurally weakened or missing proof is refused in both workflows and both plugins, and all four r4 repairs are present. I found no blocker. Two hardening findings remain, both in code the last repair created, and both narrow.

## 1. Findings

### Hardening

**F1. An earlier approved ruling is silently dropped as the anchor when its review replay fails with any unlisted message.**
- Where:
  - `skills/phase/process-phase/scripts/milestone_state.py:882-899` and `:915-916` (same bytes in both plugins)
  - `skills/phase/process-phase/scripts/review_tool.py:3855`, `:3979-3985` and `:4250-4255`
- What: `reviewed_objective_ruling` classifies a replay failure by its message text. Three literal messages and one suffix re-raise; every other `PLAN_REVIEW` message means "this ruling was rejected", and the search moves on to a later ruling. The r4 code refused here.
- Inputs I tried that do not break it: the cases below fail closed, because `PlanHistory.history` (`review_tool.py:3991-4013`) revalidates every earlier round for the latest ruling too.
  - a panel seat generation change or hold (`route_unqualified`);
  - a re-initialised or missing coordinator (`round_incomplete`, `safety_state_unavailable`);
  - a changed reviewer argv or brief template.
- Input that does break it, by reading:
  1. Ruling 001 holds complete declaration D1, and its round-1 ledger cites a tag under `Repaired at`. Setup accepts.
  2. The tag later moves forward. Setup now refuses with "retain reviewed drafts, classifications and repairs in order".
  3. The round-1 ledger is corrected to cite the commit. That edit is legal, because only the classification columns are frozen.
  4. Ruling 002 keeps both clauses and the revision but changes `comparisons` from `live-overlap` to `live-effect`, with its own review.
- Returned: at ruling 001's gate the old ledger still resolves the moved tag, so 001 is skipped and setup returns `plan_approved` with the changed declaration.
- Should return: "restore the original approved objective declaration", as it does when the tag has not moved.
- Second consequence: with the declaration unchanged and its phase already started, the same skip gives a false "Assign the objective to an unstarted phase" at `:948-949`.
- Bound: ruling 002 still needs its own ruling and live review, and this repository's ledgers cite full commits. The ledger template allows "the commit or tag" (`review_tool.py:746`).
- Fix direction: skip only when the gate had no retained round, and refuse otherwise. Better, have `plan_approval` return a reason code instead of matching text.

**F2. A rejected ruling's clauses are kept only when its declaration line is plain, valid JSON.**
- Where: `milestone_state.py:850-869`.
- Failed invariant (r4 F4): a correction after a refused ruling keeps the original clauses and revision. The three tested inputs hold. Varying the input:
  - Ruling 001 writes `- dvt-objectives {…c1, c2…}`. Setup refuses with "bind exactly one unfenced dvt-objectives declaration".
  - Ruling 002 removes the `- ` and deletes clause `c2` and its outcome.
  - Returned, by reading: accepted, because `planning_rows` yields nothing for the decorated line and no field is retained.
  - Should return: "restore the original objective clause c2".
  - A trailing comma in the JSON gives the same result.
- Bound: nothing was accepted under 001, and 002 needs its own ruling and review. `_declaration_lines` already recognises the five decorations in `test_decorated_duplicate`, so the marker could be stripped before parsing.

### Style (no wrong approval found)

- **Anchor eligibility uses today's rule pack.** `milestone_state.py:917-922` judges an old declaration with the installed minima, so a future change to required observations would move the anchor without a diagnostic.
- **Receipt chain.** `approval_history` (`:1304-1305`) checks that a v3 receipt stays v3 but not that `objectives_sha256` is unchanged across amendments. It relies on the anchor alone.
- **Install wording.** `rules_check.py` has three forms, at `:995`, `:1100` and `:1220`.
- **Skill length.** The synced roadmap and coder guides are at 497 and 499 of the 500-line limit.
- **Rejected clause text is permanent.** `test_skipped_ruling_preserves_original_source[rewrite-clause]` pins that a typo in a refused ruling's clause cannot be corrected. The docs say so; the remedy waits for phase 3's scope change.
- **Carried from r3 and r4, unchanged in this diff.** The `missing_intervals` last-four-words match, the "phases 1-2" register row, the second `dvt-objectives` reader in `review_tool.py`, and the four verify forms that fail closed.

### Refactoring needs

- A reason code from the review replay in place of message matching (F1).
- One reader for attempted declarations, shared by `objective_source` and `objective_source_fields` (F2).
- One install-command constant in `rules_check.py`.
- The r3 list still stands: one historical-writer helper, one declaration reader, one receipt-format table, one decision-cell reader.

Both findings fall on text the previous repair created. By `review-convergence.md` that is the stop signal: discharge each with a test row, not another round.

## 2. Checked and found true

- **r4 F1.**
  - The missing-GND remedy holds only the pinned revision and install command, with no configured path (`rules_check.py:1220-1223`).
  - `cells.json:1127` holds the same text and `CASE_SHA256` equals the file's digest.
  - The probe asserts that neither the temporary directory nor `missing-gnd` appears (`plugin_parity.py:2921-2923`).
  - `milestone_setup` configures the offline judge.
- **r4 F2.** All three r4 inputs now recover: a completed-phase assignment, a missing or invalid `dvt-close`, and a ruling with no review. Each has a test in both plugins.
- **r4 F3.** `roadmap_source_decision` always requires `plans_sha256` over every `NN-*-PLAN.md`, from the first draft. The `reapproval` switch is gone, and every writer in `tests/` and `devtools/` produces the six-field note.
- **r4 F4.** The floor keeps the revision and each usable clause from every earlier ruling. Dropping, rewriting or renaming a clause, or changing the revision, refuses.
- **F5 ruling.** A required or selected review must validate. Manual confirmation is reached only with no review selected, none in history and no structured delegation for the phase. Migration and gap re-entry without a binding force review.
- **Gate and consumer.** `objective_covered` is judged through `judge_phase_facts` at setup, at v3 entry, at the anchor search and at the roadmap plan gate. An unavailable judge fails closed at each.
- **Historical compatibility.**
  - A v2 receipt replays only with a committed start, and `start` requires v3.
  - `governed.py` and `usage_capture.py` accept v3.
  - A legacy roadmap set finishes under its approval.
  - This milestone's own v2 phase-1 approval stays readable.
- **Generated copies and pins.** Scripts, rule pack and templates are byte-identical across `skills/` and both plugins. `phase_tool.sha256`, the evaluator hash in `gnd-decisions.json` and version 0.3.20 agree with the files, and the component index lists the six new methods.
- **Matchers tried by hand.**
  - The replay message set, with `route_unqualified`, `safety_state_unavailable`, the argv message and the ancestry message.
  - `objective_source_fields`, with decorated, trailing-comma, duplicated and fenced lines.
  - The register phase pattern, with "Phase 01", "phase 1.5" and "phases 1-2".

## 3. Could not check

- **Any execution.** F1 and F2 are from reading. Neither has a test.
- **Fixtures touched by the six-field note.** I traced about twenty roadmap approvals in `test_tools.py`, `test_governed_completion.py` and `test_objective_coverage.py` and found each re-confirmed after a plan edit. I did not trace all of them. The r4 ledger names two exit-0 selections; I saw no record of `test_spec_coverage` at `f2e457c6`.
- **Pinned GND.** Whether it accepts `source: "user-supplied"` and returns the expected binding counts.
- **`documents.json` internal pins and `build_plugins.py --check`.** Not recomputed and not run.
- **Panel replay after a seat generation change.** By reading, an old round stops being gate-bearing for every later ruling. That predates this phase and I did not pursue it.
- **Transcription and later phases.** Whether a declaration matches the owner's words, live evidence, scope changes and close.

VERDICT: APPROVE
