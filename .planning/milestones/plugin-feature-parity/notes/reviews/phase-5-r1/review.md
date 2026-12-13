# Review: phase-5-r1

All 60 SHA-256 values in the brief match the files on disk. I ran nothing that writes: this session is read-only, so the evidence is the source plus in-memory probes (Python 3.11.15, pytest 9.2.0, `python3 -B`). Each finding says which parts ran.

## 1. Findings

**F1. A green (or red) run can pass on working-tree state the proof does not bind.** `skills/phase/process-phase/scripts/milestone_tests.py:90-133, 199-218, 368-377`
- **What is wrong:** `snapshot()` checks cleanliness only under the selected roots (the unit directory, fixtures, goldens, config files and the approval's `paths`). `execute()` then runs pytest on the whole working tree, and the proof records `head` as if the run were of that commit.
- **Consequence:** with `paths: ["src/reader.py"]`, an untracked `src/extra.py` (or an uncommitted edit to any tracked file outside `paths`) can make the tests pass. If only the note is committed, `verify` and `complete` exit 0 for a commit whose tree cannot pass. This breaks C2 for the commonest slip, a file never added.
- **Ran:** `snapshot()` on this checkout accepted `{phase-5-spec.md}` and `{phase-5-spec.md, phase-5-ruling.md}` as clean while `git status` listed untracked siblings; it refused only when the root was the containing directory.
- **Read only:** no tree-wide check exists on the path (`observe`, `perform`, `execute`).
- **Reproduce:** in `LockedUnit`, after `initial()`, commit `src/reader.py` as `from src.extra import answer`, leave `src/extra.py` (`answer = 42`) untracked, run `green --run-pytest`, commit only `phase-1-green.json`, then `verify`, record and `complete`.

**F2. Shared frozen files make a lock permanent for a recorded unit and couple units to each other.** `milestone_tests.py:209-211, 315-319, 334-335`; `milestone_state.py:752-754, 772`
- **What is wrong:** every lock includes `pyproject.toml`, `pytest.ini`, `tox.ini`, `setup.cfg`, every ancestor `conftest.py`, `phase_selection.py` and `.devtools/phase_tool.settings.json`. After the record, `complete()` requires all of them byte-identical at the current head, and test actions are refused once a unit is recorded.
- **Consequence (a):** after a locked phase completes, a dependency bump in `pyproject.toml`, a new `tests/conftest.py`, a settings change, or a later phase updating a declared golden or shared fixture returns `LOCK_DRIFT` on `status` and `complete` for that phase and every phase depending on it. The only way out is to revert the file. The roadmap workflow allows a DEC re-lock of a completed phase; this one does not.
- **Consequence (b):** a re-lock in unit A that touches a shared file drifts unit B's lock, so C3's "just the affected unit" holds only for unit-private files. `test_acceptance_two_units_and_human_relock` changes only A's own test.
- **Consequence (c):** two units active on one topic must each declare the other's goldens (the test's own comment says so), so B's golden change drifts A.
- **Read only.** Reproduce: after `a.record()` and `complete`, commit a new `pyproject.toml` and run `status`.

**F3. Git-ignored bytecode caches count as untracked acceptance inputs.** `milestone_tests.py:111-124`
- **Ran:** `snapshot(checkout, HEAD, {"tests"}, live=True)` on this checkout returned `UNCOMMITTED untracked acceptance input: tests/__pycache__/test_ontology_admission.cpython-311-pytest-9.2.0.pyc`; `git check-ignore` confirms the path is ignored.
- **Consequence:** the guidance says to run `pytest --milestone NAME/phase-N` directly for diagnostics and after completion. That writes `__pycache__` into the unit directory and product paths, after which `red`, `green`, `check-lock`, and `status`/`complete` of a completed unit are refused until the caches are deleted.
- **Why the tests miss it:** every fixture sets `PYTHONDONTWRITEBYTECODE=1` (`tests/test_tools.py:5941-5942` and the new selector test).
- **Existing helper:** the roadmap side's `hashable()` already skips these (`phase_tool.py:231-232, 1038`). The process-phase guide does mention "generated caches", so this is hardening.

**F4. The roadmap lock check now applies retroactively to existing locks.** `phase_tool.py:1109-1124, 3917`
- **What is wrong:** `check_testlock` re-enumerates `fixture_sources` from the filesystem, and a plain `check` runs it for every phase, completed ones included.
- **Consequence:** the guide puts test data under a shared `tests/fixtures/` tree. A project where an earlier phase locked a directory and a later phase added a file there gets `fixture added after lock` on the old phase after upgrading. Untracked files such as `.DS_Store` count too. The spec says to keep existing roadmap refusal behaviour.
- **Evidence:** the message is shown by `test_acceptance_roadmap_inventory`; the retroactive case is read only.

**F5. `milestones/` under the acceptance root is reserved in every project.** `skills/phase/pytest/phase_selection.py:65-66`
- **Ran:** in a plain run the hook returned ignore=True for `tests/acceptance/milestones/test_api.py`.
- **Consequence:** a roadmap-only project with such a directory silently loses those tests from plain `pytest`; before this change they always ran. Completed milestone tests never rejoin the plain suite either, which is documented.

**F6. The spec declaration matcher is fitted to the unindented example.** `milestone_state.py:609`
- **Ran:** `- dvt-acceptance {…}`, `> dvt-acceptance {…}` and the backticked form are not counted. If the receipt also omits the field, the gate is silently off; it should have returned `BAD_ACCEPTANCE`.
- **Ran:** a prose line starting `dvt-acceptance is optional for this phase.` is counted and refuses with `BAD_ACCEPTANCE` in a spec that selects no gate.
- The indented and tab-separated forms fail closed.

**F7. Guidance and observer disagree on a valid red (fails closed).** `milestone_tests.py:47`
- Only an exact `AssertionError` counts. The phase-tests "right red" of an ImportError inside the test is refused as `unexpected exception` (read only).
- A failing `unittest.TestCase` cannot go red. **Ran:** hook order is observer before the unittest plugin, and a simulated report gave `calls: None`, `errors: ['unexpected call outcome']`.
- The milestone section of the guide says neither.

**F8. Trust boundary: nothing in a proof comes from the run.** `milestone_tests.py:230-236, 248`
- `phase-N-red.json` and `phase-N-green.json` are a deterministic function of committed state, and `check_proof` recomputes the same bytes. A hand-computed note committed on the right parent passes `verify` and `complete` with pytest never run, and completion never executes tests.
- Likewise, "owner approved" is a committed string, and a local history rewrite removes lock history.
- Read only. This needs deliberate fabrication and is for the owner to accept or not.

**Style.** `Acceptance.decision` (`milestone_tests.py:255`) re-parses the last `dvt-decision` line that `decision_note` already parses.

## 2. Checked and found true

- **Selector (ran):**
  - `--milestone reader/phase-1` ignores `phase-10`, `writer/phase-1`, `Reader/phase-1`, a sibling `helpers.py` and `tests/unit`.
  - The unit grammar refused `reader/phase-1\n`, `phase-10000`, `phase-0`, `re.ader/…` and `-x/…`.
  - Read only: a named sibling path is deselected, not run.
- **Observer (read, cross-checked with `test_acceptance_bad_runs`):**
  - Refused: empty selection, collection error, deselection, skip, xfail/xpass, setup or teardown failure, a wrong message, a guard that fails, a red that passes, and `addopts` of `--collect-only`, `-k`, `--deselect`.
  - The rootdir and both ini values must equal the unit's.
  - Trailing output after the marker fails JSON parsing, so the `rpartition` matcher fails closed.
- **Proofs (read):**
  - Each binds unit, approval, checkpoint, head and lock digest.
  - The note's commit must sit on the recorded head with identical inputs at parent, commit and checked revision.
  - A foreign unit's note or lock is refused.
  - A re-lock stales the old green.
- **Lock history (read):**
  - Every lock is re-verified at its own parent.
  - Deletion gives `BAD_LOCK` and a second `lock` gives `LOCK_EXISTS`.
  - A re-lock needs an `owner approved` ruling and one unused DEC row bound to unit, previous lock and red, preserved at commit, record and head.
  - Any amendment changes the approval digest and forces a human re-lock.
  - The opt-in cannot be dropped by amendment.
- **Goldens (read):** an undeclared change under `golden_dir` since the base is refused while active; declared goldens are in the lock.
- **Completion (read):** all four notes must be cited and unchanged after landing; dependents replay the prerequisite.
- **Roadmap (read):** the phase-ID check, the legacy path without `fixture_sources`, and symlink refusal behave as the test states.
- **Generated copies:** the plugin copies of the three scripts and the selector carry the same digests as their sources.

## 3. Could not check

- The spec §8 commands, the test suite, and end-to-end reproductions of F1, F2 and F4: each needs a disposable project, which this read-only session may not create.
- pytest versions other than 9.2.0, Windows, and xdist or other third-party plugins.
- `build_plugins.py --check`, the component index, the reach gate, and the rendered HTML pages.

VERDICT: CHANGES_REQUESTED
