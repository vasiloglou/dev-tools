# Review: phase-1-r1 (wave-index-proof)

**Nothing was executed against the product: this round is a reading, and F1 in particular is a prediction.** The session is read-only (plan mode), and the project rule sends focused checks to `beast-3`, which does not hold this uncommitted tree. The only code run was one in-memory evaluation of the new pattern at `milestone_execution.py:458`.

**Independence caveat.** `run.json` records `reviewer: claude`, the work sits on a `claude/…` branch, and the plan (§8) names `--reviewer agy`. The brief's premise of a different tool may not hold; the owner should decide whether this round counts.

All 32 SHA-256 values in the brief match the files I read.

**Answer to the question.** I could not refute either claim. I found no path that admits an invalid proof through a live `wave-audit`, `wave-review` or `wave-accept`, and no input an earlier installation accepted that now replays differently. The verdict rests on F1 to F4, which concern reach, wording and evidence.

## 1. Findings

**F1. The milestone repair only reaches edits that leave every generated page byte-identical.**
- Where: `skills/phase/process-phase/scripts/milestone_execution.py:488` (exemption), `:449-451` (check on every combined candidate), `skills/components/scripts/components_index.py:3861-3864` (`stale_output`).
- What is wrong: the exemption covers `verification.json` alone, but `workflow-check` also refuses a tree whose generated pages are stale. Module pages carry each definition's line number; this diff's own `.devtools/components/modules/skills.md` changed 377 lines for about 45 lines of code.
- Why the tests miss it: the fixtures only change `return 1` to `return 42` (`tests/test_tools.py:9255`, `tests/test_wave_index_proof.py:47`), so no page moves.
- Consequence: a two-track wave whose edit moves a definition cannot reach exit 0. If the supervisor regenerates the pages, the audit refuses with `SCOPE`, `outside allowlist: <docs_dir>/modules/….md`. If not, no proof can be published. Declaring the page in one track only helps when no other track's source shares it.
- Reproduce (predicted): in `test_parallel_wave_lands_its_refreshed_proof`, call `offline_wave(p, 1, texts={"first": "X = 1\ndef first():\n    return 1\n"})`. That is one added line, inside the budget. Spec §5 expects exit 0.
- Note: D3 ruled out `graph.md` "and other generated pages", but the spec never says module pages move on almost every real edit. Obligation "defect 2" (§3) is met for the fixture's kind of edit only.

**F2. The refusal message gives the wrong recovery for most causes.**
- Where: `milestone_execution.py:458-461`.
- What is wrong: the text "refresh its proof in this commit" is appended to every cause. It fits `stale_proof` and `missing_proof`, the only causes T4 asserts.
- Input the tests lack: a combined candidate adding `src/read.js`, the fixture this diff removed from `test_execution_r1_non_python_coverage`.
- Returned: `components_index.py exited 2 on <sha>: component index unsupported_source, refresh its proof in this commit`.
- Should return: the index's own recovery from the same JSON, `Resolve unsupported_source at src/read.js, then retry reader/phase-01`.
- Same misdirection for `stale_output`, `unassigned`, `starter_with_source`, `route_conflict` and `missing_reader`. The verdict (exit code) is unaffected.
- Evidence: cause and recovery strings computed in memory from `index_result` and `wire`; the full message was read, not run.

**F3. The spec's GND-first line says "No new rule", but three public decisions change.**
- Where: `phase-1-spec.md:54`; consumers at `milestone_execution.py:488`, `:427` and `:449`, and `phase_tool.py:3410`.
- Changed decisions, each with an input:
  - Undeclared `verification.json` in a combined candidate: `SCOPE` before, admitted now.
  - Combined candidate with a non-current index (the `src/read.js` fixture): exit 0 before, `PROJECT_CHECK` now.
  - Proof changed in a recorded legacy roadmap wave: exit 1 before, exit 0 now.
- Consequence: the project mode is `incremental` (`.devtools/gnd-adoption.json`), and `rules.md:336-341` counts a policy encoded in a helper or data. No rule was added under `.devtools/gnd-decisions/`. The earlier `reliable-delivery` phase-3 spec did name its one new decision.
- Either declare the decisions or have the owner rule that this is procedural. I did not run `phase_tool.py adoption`.

**F4. No executable evidence for "waves accepted earlier still replay".**
- Where: `tests/test_wave_index_proof.py:100-105`; spec T6 (`phase-1-spec.md:138`).
- What is wrong: the automated half replays a wave the new script itself accepted, with `workflow-check` disabled. The half that answers the question, accepting with the old script and replaying with the new, is "once, by hand" and left no artifact in the tree.
- Consequence: a later edit to `inspect`, `packet` or `project_checks` that changes an old packet's bytes would pass every test here.
- My reading says replay is preserved today (section 2); that is not a regression test.

**F5 (style). A second reader for the index's JSON reply.**
- Where: `milestone_execution.py:458`, against `roadmap_hold` at `phase_tool.py:1436-1455`, which already parses and validates the same reply.
- No breaking input from the real producer: the pattern read all five causes I tried correctly, including a catalogue name containing `"cause":"forged`. It returns nothing for `"cause" : "x"` or a line break after the colon, which `wire` never emits. Parsing the reply would also fix F2.

## 2. Checked and found true (by reading unless noted)

- **Live admission.** The exemption applies to `combined` only, to one exact path, and only when no chosen track declared it. `wave-audit`, `wave-review` and `wave-accept` all pass `run=True` (`:960-965`), so `workflow-check` runs on the materialised candidate.
- **The judge.** `workflow-check` exits 0 only for `verified`, which requires the proof bytes to equal a regeneration from the tree (`components_index.py:3880-3882`). A forged digest, stale source, missing file or a missing case is refused.
- **Fail-closed edges.** A symlink or gitlink at the proof path is `UNSAFE_PATH` in `materialize`. A `docs_dir` of `docs/components/` or `./docs/components` never matches the exemption, and `safe_index_path` already refuses both.
- **Tracks and boundary.** Both are untouched: an undeclared proof in a track is `SCOPE`, and a proof-only commit between waves is `BAD_EXECUTION`.
- **Replay.** With `run=False`, `project_checks` returns the same list as before, `added` and `files` are computed from the unfiltered diff, and the scope and packet comparisons are only looser. Any packet the old script accepted yields the same bytes.
- **Replay is content-blind for the proof**, as the spec says. A hand-written acceptance would skip the judge, as it already skips `changed` and `rules`; `require_current_index` at the next `wave-start`, `verify`, `attest` or `complete` still runs.
- **Roadmap.** `INDEX_FILES` feeds only `index_paths`, hence `check --plans`, `check --scope` and the legacy-wave `permitted` list (`phase_tool.py:7273`). No recorded digest depends on it. The name is admitted at the boundary with any content, like `rules.json` and `graph.md` today; `advance`, `activate` and `complete` judge it. A later `wave-start` does not.
- **Tests failing for their stated reason.** T3, T4 (message is a substring check, so `stale_proof` and `missing_proof` distinguish the new check from `changed`), T5 and T7 can. In T2, `stale`, `forged` and `product` would also pass at the baseline; only `refreshed` exercises the roadmap line.
- **Other matchers tried.** `"workflow-check" in args` and `path != proof` are exact comparisons. `index + name` reuses the existing `index_paths`.
- **Reuse.** No new judge and no second materialiser: `project_checks`, `materialize` and `workflow-check` are reused. The plugin copies match their sources and `phase_tool.sha256` holds the script's hash.

## 3. Could not check

- Any test run, including T1 to T7 and the spec's before-and-after comparison of `test_execution_*`. By reading, the existing cases that add a new `src/*.py` already fail at `changed` on the baseline, so D2 should not newly break them.
- F1's reproduction.
- Whether this repository's refreshed `.devtools/components/verification.json` is current for the working tree.
- Whether an uncached `workflow-check` on a repository this size fits the 120-second timeout. `TimeoutExpired` is not caught; it would fail closed with a traceback.
- Whether routing resolves the same in the disposable tree for a project with local-only routing state.

VERDICT: CHANGES_REQUESTED
