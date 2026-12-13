# Review: phase-6-r1 (`0c2bbf7e` to `aed65b3cea9c`)

All 88 SHA-256 values in the brief match the files on disk, and the checkout is at `aed65b3cea9c`.

This session ran in plan mode, so I wrote nothing in the repository and no plan file. Probes ran from stdin against copies of the installed plugins in throwaway projects under the system temp directory, removed afterwards. `git status` is unchanged.

Line numbers below are in `skills/phase/process-phase/scripts/milestone_execution.py` unless another file is named. Its four generated copies carry the same hash.

## 1. Findings

### F1. The audit check demands a field the mandated question tells the reviewer to omit
- **Where:** line 392 gives every changed file a `<file>` row; lines 488–489 require a `definitions` list on every `<file>` row; lines 64–66 keep the question's sentence "For a non-Python <file> row also return definitions".
- **What is wrong:** for a `.py` file, a reviewer who follows the brief returns no `definitions` on the `<file>` row and is refused. The roadmap audit gives a new Python file a `<module>` row and reserves `<file>` for non-Python (`phase_tool.py:2692`, `2702`, `2871`).
- **Why the tests miss it:** the fixture `record_clean_fixture_review` (`tests/test_tools.py:5296`) stamps `definitions=[]` on every row.
- **Consequence:** a faithful independent audit of any wave that touches Python is refused, and the supervisor may not edit the independent answer.
- **Reproduce (both dvtm and dvtp):** one track writing `src/reader.py`; run `wave-start`, the offline worker and `wave-audit`. The inventory is `[src/reader.py <file>, src/reader.py reader]` for the track and for `combined`. Commit a review with `{id, verdict: ok, counterpart: null, search, reason}` per row and no `definitions`.
  - `wave-review` returns `BAD_AUDIT: missing or invalid independent audit finding`.
  - The same answer with `definitions: []` added to every row exits 0.

### F2. Replay of an accepted wave depends on the wording of the installed tool
- **Where:** line 450 compares the committed brief's question with `self.question`, built at line 64 from the installed `AUDIT_INSTRUCTIONS`; line 456 re-renders `BRIEF.md` with the installed `review_tool.brief_text`.
- **What is wrong:** the frontier re-runs this for every accepted wave on each `status`, `complete` and dependency check. The roadmap check accepts the earlier wording too (`phase_tool.py:2826`, `LEGACY_AUDIT_INSTRUCTIONS`), and that wording has already changed once (commit `0d2fc332`).
- **Consequence:** a release that rewords the audit question or the dedup brief makes every unit with an accepted wave, and every unit depending on one, refuse with `BAD_AUDIT`.
- **Reproduce (dvtm):** accept one wave; `status` exits 0. Then edit the installed copy:
  - "Explain each decision." to "Explain every decision." in `phase_tool.py`: `status` returns `BAD_AUDIT: need the exact audit brief and an independent reviewer`.
  - "# Independent duplication audit" to "# Independent duplicate audit" in `review_tool.py`: `status` returns `BAD_AUDIT: wrong audit brief`.
  - Restoring both files makes `status` exit 0 again.

### F3. A completed unit cannot be verified in any clone that lacks the private candidate refs
- **Where:** lines 373–376 resolve each track and combined candidate with `git rev-parse --verify`; reached at completion through lines 610, 540, 445 and 419.
- **What is wrong:** candidates are unreachable from the branch. The landing is a different commit, and the guidance keeps candidates under private local refs (`SKILL.md:231`, `implement.md:22`).
- **Consequence:** `complete` fails in CI, on a second machine or after the original clone is gone, and so does the approval of any dependent unit there.
- **Reproduce (dvtm):** accept one wave, write the record, `complete` exits 0. `git clone --no-local` the project and add a local `main`.
  - `complete` in the clone returns `HISTORY: cannot verify Git rev-parse in this checkout`.
  - After `git fetch origin 'refs/fixture/*:refs/fixture/*'`, `complete` exits 0.

### F4. A track that edits the rehearsed entry point is dispatched and can never be accepted
- **Where:** `validate` (lines 141–147) does not compare a track's paths with the paid entry's `paths`. The rehearsal request binds the file snapshot at the checked revision (lines 247–252), and the pending check recomputes it at HEAD (line 640, refusal at lines 259–261).
- **What is wrong:** the proof path is fixed and must stay byte-identical (line 601), so once the landing changes a rehearsed file no proof can match.
- **Consequence:** the dispatch is spent, the wave cannot be restarted, and an amendment is refused while it is pending (line 606).
- **Reproduce (dvtm):** `paid_entry_points.report.paths = ["src/reader.py"]`; one track with path `src/reader.py` and a `rehearsal` on `report`; commit the proof and its DEC.
  - `wave-start` returns `dispatch: true` and the worker writes.
  - Audit, review and DEC all exit 0; `status` before landing exits 0.
  - After landing the reviewed candidate, `status` and `wave-accept` both return `REHEARSAL: need one successful no-cost observation for these exact inputs and both modes`.

### F5. An amendment admits product commits that `wave-start` had refused
- **Where:** lines 505–508. With no accepted wave, the boundary starts at the last approval commit before the current start.
- **What is wrong:** an amendment moves that anchor past earlier commits. The ruling on the amended spec does not review them. After a first acceptance the anchor is the acceptance commit, so only the window before wave 1 is open.
- **Consequence:** an unadmitted product change ends up on the phase branch under an admitted wave with no track, audit or adoption decision.
- **Reproduce (dvtm):** approve and `start`; commit `unrelated.py`.
  - `wave-start` returns `BAD_EXECUTION: unadmitted changes between reviewed waves`.
  - Amend the spec with one added sentence (new ruling and approval), run `amend`: `wave-start` returns `dispatch: true` with `unrelated.py` still at HEAD.

### F6. An amendment that appends no wave leaves the unit impossible to complete
- **Where:** lines 643–644 require the approval of the last admitted wave (line 596) to equal the current approval.
- **What is wrong:** this may be intended, but `status` reports `active` with every wave accepted and gives no hint. The only exit is a new wave, and line 386 refuses an empty candidate, so a clarification forces a product change.
- **Reproduce (dvtm):** accept the only wave; amend the spec with one sentence; `amend`.
  - `status` exits 0.
  - With the record written, `complete` returns `BAD_EXECUTION: finish all waves under the latest approval`.

### F7. Deleting a finished unit's branch blocks wave actions for other units
- **Where:** lines 681–684. When HEAD lacks the other unit's acceptance file, the code reads it from `refs/heads/<its branch>`.
- **What is wrong:** a missing ref fails inside `git ls-tree`, and the message names neither the branch nor the reservation.
- **Reproduce (dvtm):** accept unit `reader` on `topic/work`; create unit `writer` on `topic/b` from `main`; `git branch -D topic/work`.
  - `writer` `wave-start` returns `HISTORY: cannot verify Git ls-tree in this checkout`.
  - Recreating the branch at the same commit gives `dispatch: true`.

### F8. Standing check: the declaration reader cuts a legal JSON line at a Unicode line separator
- **Where:** `milestone_state.py:641–647` finds the `dvt-execution` line with `spec.decode().splitlines()`, which also splits on U+2028, U+2029 and U+0085. JSON allows these raw inside a string. The `dvt-acceptance` reader at lines 632–639 has the same idiom and predates this diff.
- **Input:** `"request":{"prompt":"line one<U+2028>line two"}` in a rehearsal.
- **Returned:** with the character escaped, `status` exits 0 (`ready`). With the raw character and matching approval, `status` returns `BAD_EXECUTION: invalid JSON: Unterminated string starting at: line 1 column 299`.
- **Should return:** the same result as the escaped form. It fails closed.

### Style (no breaking input found)
- **S1.** `Execution.decision` (lines 193–201) is a second copy of the DEC-row matcher `Acceptance.dec_row` (`milestone_tests.py:463–472`).
- **S2.** The prefix test at line 248 repeats `covered` (`milestone_tests.py:214`), which the same object already loads as `helper_tests["covered"]`.
- **S3.** The question is made by `.replace()` on one sentence of the prompt (line 64). If that sentence is rewrapped the replace silently does nothing.

## 2. What I checked and found true

**Gates run**

| Command | Result |
|---|---|
| `pytest tests/test_tools.py -k execution` | exited 0, 60 passed (both installations) |
| `pytest tests/test_phase_round_checks.py` | exited 0, 9 passed |
| `pytest tests/test_phase_trials.py tests/test_phase_rehearsal.py` | exited 0, 33 passed |
| `pytest tests/test_coders.py` | exited 0, 109 passed |
| `devtools/build_plugins.py --check` | exited 0 |
| `components_index.py --no-cache --check --strict` | exited 0 |
| `components_index.py --no-cache changed --base 0c2bbf7e… --strict` | exited 0, 0 to fix |

**Claims**
- **C3, positive control (probe):** accept wave 1, append a gap wave by amendment, accept it, complete.
  - `wave-start 1` after the amendment returns `WAVE_ORDER`.
  - Worker writes are exactly `[(1, reader), (2, gap)]`.
  - `complete` exits 0 with both candidates.
- **C2, chain of custody (read):** I found no gap after the first acceptance; the one before wave 1 is F5.
  - The admission must be committed alone on the HEAD where `wave-start` ran.
  - Only planning files may change up to the landing's parent.
  - The landing must equal the reviewed combined candidate path for path.
  - The acceptance must be committed alone on the landing.
- **C2, adoption (read):** the adoption marker binds packet, proof files and answer. Trial adoption needs `--adopt` and changes the packet, so a DEC for one cannot serve the other.
- **C1, limits (read):**
  - Capacity counts trial tracks and other units' open reservations per tool and account.
  - Write actions are serialised by one lock in the Git common directory.
  - The trial cap counts declared trials through the current wave.
- **Lock gate (read):** a landing that changes a locked test file is refused at `wave-accept`, because the pending check re-runs the lock gate at HEAD (line 640).
- **Roadmap contract (read):** `codex_gate.scope_violations` keeps the glob behaviour for the roadmap gate; the round-check tests exited 0.

**Matchers tried for the standing check**
- **`overlaps`:**
  - `src/a.py` vs `src/a.py/x`: true.
  - `src/ab` vs `src/a`: false.
  - `.DevTools/x` vs `.devtools`: true.
  - NFC `café/x` vs NFD `café`: true.
  - `src` vs `src/a/b`: true.
  - `.devtools ` (trailing space) vs `.devtools`: false.
  - `a//b` vs `a`: true.
- **`scope_violations`:** literal mode with allow `src/*.py` and change `src/a.py` reports outside allowlist; glob mode allows it; 6 added against a budget of 5 is reported.
- **Declaration reader:** raw U+2028 (F8).
- **Audit answer shape:** F1.
- **Read only, no new input built:** the numstat parser (line 367), the `dvt-track` line matcher (line 379), the component-page pattern (line 133) and the DEC-row matcher.

## 3. What I could not check, and why
- **Live coders, paid trials and a real independent reviewer:** the brief forbids them. Every review answer here was written by a fixture or by my probe.
- **The required-panel branch (lines 457–466):** it needs coordinator state I did not build.
- **Actual peak concurrency:** the tool bounds admitted tracks and reservations and starts no process. The measured peaks of 1 and 2 come from the fixture's own thread pool.
- **F2 against a real release:** I simulated it by editing the installed copy in the throwaway project.
- **Other spec §8 gates:** I did not run `check.py --staged`, `reach_gate.py`, the `--parity-base` build check, `test_plugins.py`, `test_toolchain.py`, `test_own_index.py` or the full suite.
- **Probe coverage:** F2 to F8 were probed on dvtm only; all copies of the script are byte-identical.
- **Squash landings, linked worktrees and Windows line endings:** not exercised.

VERDICT: CHANGES_REQUESTED
