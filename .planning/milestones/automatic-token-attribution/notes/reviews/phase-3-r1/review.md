**Review of phase 3 (`33ee4de0..7e6703fe`): changes requested**

Static read only: nothing was executed and no hashes were computed, so every reproduction below is for the driver on beast-3. Line numbers are in `skills/coders/scripts/usage_capture.py`; both plugin copies carry the same hash in the brief.

## Findings

F1. Blocking for §5: `restore` refuses once any hooked prompt follows the measured run in the armed checkout, and the guide puts such prompts first (`restore`, lines 780–799).
- **What is wrong:** a later prompt in the armed worktree opens a run with role `implementation` (hook, line 1008). `restore` counts every implementation run in the worktree, across sessions and harnesses, so that prompt makes `open_drivers` "present" while it is open and `latest_driver` "stale" for good once it stops.
- **Why the guide hits it:** the installed text says to finish attestation and record acceptance first, then run restore. `skills/milestone/process-phase/SKILL.md:129-142` runs attest, the record commit and `complete` after the driver stops. `skills/commit-checks/SKILL.md:659` says an administrative prompt can attest the completed run.
- **Consequence:** restore exits 1 with "cannot restore automatic reporting for this driver run", the guide says stop, and the checkout stays in implementation mode. That is the original F3 symptom, plus extra implementation rows. The one message does not say which of six conditions failed.
- **Test gap:** the "stale" scenario asserts this refusal for another harness, but no scenario shows a release after an accepted administrative prompt.
- **Reproduction:**
  1. In `test_automatic_reporting_restoration[governed]`, after `turn("measured")` and the receipt seeding, send `hook("UserPromptSubmit", "admin", session)`.
  2. `check --completed` exits 0, and the governed check accepts because peers without `governed` do not block (lines 746–748).
  3. `restore` exits 1. Send the admin Stop; `restore` still exits 1.
  4. Expected under plan §9 "restoration": release, last role unknown.
- **Related limit:** a retained open row from an exited client (`skills/coders/SKILL.md:62`) blocks restore the same way, with no closing route.

F2. Hardening: `arm` decides activation identity by whether a marker key exists, outside the model (lines 570–574).
- **What is wrong:** with any `automatic[key]` entry, a role change mints a new activation; without one, the activation survives. No rule in `SCOPE_RULES` or the model declares this, and the marker is not validated.
- **Consequence:** the same manual commands give different `check` results depending on an earlier `arm --auto`. It collides with D2: the optional reviewer runs with `cwd=root` (`review_tool.py:1103`), so measuring it in the same journal means `arm --role review` on the implementation checkout. Re-arming implementation then makes the measured run fail `check --completed` and `restore`; the proof is lost with no warning in the guidance.
- **Reproduction:**
  1. `arm --auto`, then arm implementation, run a measured turn R, `arm --role review`, arm implementation again.
  2. `check --completed R` exits 1 ("no matching driver run for this activation").
  3. Repeat without the first `arm --auto`: it exits 0.

F3. Hardening: `restore` picks the completion mode from the run row, a second decision owner (line 783).
- **What is wrong:** `final` is "governed" only if the row has a `governed` key. The existing owners decide from `.devtools/governed-completion.json` (`worker.py:292`, `phase_verification.py:82`), and `governed.py:648` always uses governed.
- **Consequence:** in a governed project, a completed, observed, latest run that was never admitted passes as legacy, and restore releases the override for a run the governed final check refuses.
- **Reproduction:** in the `governed_restoration` fixture, arm and measure a turn without `enter`, then run `restore`. Expected exit 1; by reading, exit 0 and the worktree entry is deleted.

F4. Style, no observable consequence: four modelled conditions cannot take their refusing value when evaluated.
- `completion` (line 797): `check_phase` raises before it can be "unobserved".
- `activation` (line 796): the candidate filter at lines 713–716 already requires it.
- `assignment` (line 795): only a hand-edited journal reaches "invalid".
- `intent` (line 1988): a constant.
- Deleting any of them from `SCOPE_RULES` changes no CLI outcome, the same shape as phase 2 F3. Only `saved_opt_in` and `review_assignment` have a reversal control in the tests.

## Checked and found true

- **Model and table:** `SCOPE_RULES` matches the two new model operations condition for condition (6 and 3), and both are consumed through `scope_verdicts`.
- **`check` stays read-only:** `restore` runs under `private_lock`, removes only `worktrees[key]`, and leaves runs and the marker untouched.
- **Refusals in `restore`:** a manual-only checkout, a marker for another project, a marker not older than the assignment, a replaced run, an intervening assignment, a failed or interrupted run and a second restore all refuse without writing.
- **`capture_review`:** the missing-journal pre-check creates no directory or lock; a refusal raises inside the transaction, so nothing is written. `review_tool.py:1105-1117` turns the setup error into `setup_unavailable` and still runs the plain reviewer, so the answer is preserved.
- **Phase 2 F2 regression:** it is present as the "null" case (old pair at `3702285b` arms, then `setup_unavailable` with the driver journal byte-identical) for both plugins and both reviewers. The original `start_run` guard is now shadowed by the new one, so the outcome is doubly guarded.
- **Guidance:** the restore paragraph is in all 15 expected files (source, both plugins, four site pages) and the old "restore `arm --auto`" sentence is gone. In the roadmap `verify.md` the placeholder `--milestone NAME --phase phase-N` differs from that file's own `roadmap.NN` / `phase-MAJOR` convention (style).
- **Standing check:** the product change adds no regex, split or second matcher; it reuses `binding_kind`. `reverse_scope_reading` in the tests replaces source text but asserts exactly one match, so a reformatted table fails loudly. The `guide.index` order check is test-only.

## Could not check

- SHA-256 of the listed files, all test exits, GND 0.8.0 generation and installed-table equality, plugin build and parity, and the reach and component-index regeneration: nothing was executed. `.devtools/reach-evidence.json` was read only through the diff, not relied on beyond that.
- F1 to F3 are derived by reading only.
- Live hook delivery: no claim, as the brief says.
- I did not open the `review.md` and `FINDINGS.md` already in this round's folder, to keep this opinion independent.

VERDICT: CHANGES_REQUESTED
