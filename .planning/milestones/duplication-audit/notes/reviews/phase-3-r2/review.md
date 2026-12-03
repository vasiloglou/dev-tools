**Verdict: approve.** F1–F8 hold up, and I found no blocking regression. Both checks the brief named passed (`-k "parallel_wave_needs or gap_wave_then_legacy"`: 2 passed). All 27 SHA-256 values match the brief, so I reviewed the exact bytes it names. I edited nothing. Pytest made its own scratch repositories under the system temp folder.

## Findings

**F1 — hardening. A legacy wave after an adopted wave may only change its plans' listed files, and that list is narrower than its original approved scope.** Found by reading; not run, because the brief limits running to the two named tests.
- **Where:** `phase_tool.py:2721` in `wave_boundary` builds the allowed list from the task `files` only. `wave_unchanged` at `:2706–2709` then refuses any other path outside `.planning/`.
- **What it leaves out:** the shared paths the plan check treats as everyone's (`phase_tool.py:1523`): the generated component index folders (`modules/`, `external/`), `capabilities_target` and `SETTINGS["shared_files"]`.
- **Input:** an unchanged legacy plan in wave 3, after an adopted wave 2, adds a module. Following `implement.md:66`, it lists `src/x/new.py` and the component catalog. Regenerating the index also rewrites `<index>/modules/x.md`.
- **Consequence:** `advance --to implemented` reports `dedup: phase branch moved after reviewed integration`. That is a hard problem, so a DEC can't override it. The only way out is rewriting or reverting the phase branch. `test_gap_wave_then_legacy…` adds `work3.py` without touching the index, so it doesn't reach this case.
- **Fix:** add `index_paths()` folders, `capabilities_target` and `SETTINGS["shared_files"]` to the allowed list.

**F2 — hardening. Committing the branch registration in STATE breaks the next wave.** Found by reading; not run.
- **Where:** `wave_unchanged` (`:2706–2709`) accepts only `.planning/` paths under `NN-EVIDENCE/` or named `NN-MM-SUMMARY.md`. `.planning/STATE.md` is neither.
- **Why it's easy to hit:** `implement.md:21` says to register each integration and track branch before dispatch, which edits STATE, and says those edits "can remain pending during acceptance." That suggests the supervisor commits them later. It also says to commit approved inputs first.
- **Input:** wave 1 is accepted at C1. The supervisor registers the wave 2 tracks, commits `STATE.md`, then runs `wave-start NN 2`.
- **Consequence:** `wave_previous` → `wave_boundary(C1, head)` refuses with "phase branch moved after reviewed integration". The same refusal hits the implemented gate. A revert gets you out, because the check compares the net diff.
- **Fix:** either allow registration-only diffs of STATE between waves (as `wave_apply` already does), or have the reference say plainly that registrations stay uncommitted until the phase is implemented.

**F3 — style.** `wave_apply` (`:2788`) strips registrations from STATE with `re.sub(r"^registered_branches:.*\n", …)` over frontmatter. `parse_frontmatter` already reads that frontmatter. I found no breaking input: `update_frontmatter` writes the value as one line of JSON.

## What I checked and found true

- **F1 (branch ownership):** the reference now says to register the integration and track branches. `wave_apply` allows a dirty STATE only when the only difference from the base is the `registered_branches` line and the candidate leaves STATE unchanged. Because STATE matches at both commits, `switch --detach` carries the edit across. The parallel test registers `track1`, `track2` and the integration branch, keeps them, and reaches `implemented` with exit 0.
- **F2 (adopted gap then legacy):**
  - `wave-start` for a legacy wave after an adopted one runs `wave_previous`, then publishes `legacy.json`, which pins the base and plan list.
  - `wave_boundary` walks each recorded legacy wave between the adopted waves, and allows only that wave's plan files after its recorded base.
  - Walking through it by hand: adopted, then legacy, then adopted works, and so does adopted followed by two legacy waves. A legacy wave before the first adopted one needs no record and gets none.
  - The test exits 0.
- **F3:** all of `NN-EVIDENCE/` and the SUMMARY files may change between waves. Changes to `dedup/` inside the candidate are still refused (`wave_audits`, `:2645–2650`).
- **F4:**
  - `wave_apply` checks the checkout, the dirty files and the fast-forward before it switches the checkout or publishes the pending record.
  - The pending record is keyed `integrations/<tip>.json`, so a retry with a repaired candidate doesn't collide.
  - `wave-start` checks "already admitted at another base" before it creates any branch.
- **F5 (rejected):** this matches the brief: the owner supplies the approval revision. `dedup_init` now also accepts `plan_approved`.
- **F6:** the new tests cover the producer refusal (no admission is published), a moved phase or integration ref, recovery after the compare-and-swap by deleting `accepted.json`, and an adopted gap wave followed by a legacy wave.
- **`dedup_dependency` change:** `plan_order` keyed by id agrees with the `plans` dict keyed by id at `:1222`.
- **Copies:** the source and plugin copies of `phase_tool.py` are byte-identical (same SHA-256).
- **Standing check (code fitted to its examples):**
  - The SUMMARY regex in `wave_audits`/`wave_unchanged`, tried with `01.1-02-SUMMARY.md`: `re.escape` handles it.
  - `consumer.rsplit("-",1)[0]` and `owner.split("-")[0]`, tried with `01.1-02`: both give `01.1`.
  - `--track` uses `partition("=")`: fine.
  - `audit_answer` is the reviewer-answer regex moved unchanged out of `audit_check`.
  - None broke.

## Refactoring assessment

The new code is about 300 lines of dense, mostly single-letter helpers inside a single 3,900-line file. Worth doing later, but none of it changes gate behaviour:
- Paths allowed between waves are decided in two places (`wave_audits`, `wave_unchanged`), and both copy the SUMMARY regex. One `phase_owned_evidence(path)` helper would do.
- The legacy plan list is recomputed in `cmd_wave`, `wave_boundary` and `wave_layout`.
- `cmd_wave` mixes three commands; it could split into start-legacy, start-adopted and accept.
- The non-Python branch of `wave_producers` re-reads `review.md` without its hash check. That's safe only because `wave_previous` runs first (r1's F8 style point, still deferred).

## What I could not check

- I didn't build fixtures for F1 or F2, because the brief limits running to the two named tests. Both come from reading the code.
- I didn't run `build_plugins.py --check` or the full suite; the brief rules out broad runs.

VERDICT: APPROVE
