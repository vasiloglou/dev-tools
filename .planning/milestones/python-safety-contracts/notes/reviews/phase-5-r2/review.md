Verdict on Phase 5: approve. The evidence, denominators, direct-child limit, allocation limits and rollout are defensible enough for the Phase 6 guide to rely on. There are three small corrections to make and nothing blocking.

All 17 files match the hashes in the brief. The repair in bd1be89 changed only three documents: the README, `phase-5-natural.json` and the pilot summary. Round 1's `brief.json` lists the same hashes as today for `pilot.py`, `workloads.py` and `phase-5-pilot.json`. So round 1's F3 and F4 were answered by documenting the limits, not by changing code, and the timing data was not re-run.

## 1. Findings

**F1 (completeness, process).** `notes/reviews/phase-5-r1/FINDINGS.md:16-17` is still the empty template.
- **What's wrong:** none of round 1's F1–F6 has a row saying whether it was reproduced, how it is classed, what was done with it, or where it was repaired.
- **Consequence:** F3 and F4 were settled by documentation and the code was left as it was. A reader can only work that out by comparing hashes across `brief.json` files, and the phase record will have nothing to cite for those decisions.
- **Also missing:** `review-convergence.md` (§"The convergence ledger") asks for a round budget and a convergence table before a second round. Neither exists.
- **Reproduce:** read the file. Compare the hashes for `pilot.py`, `workloads.py` and `pilot.json` in the r1 `brief.json` with this brief.

**F2 (completeness, denominators).** `phase-5-pilot-summary.md:14` says "seeded outcomes were reviewed 2, confirmed 2, dismissed 0 and unresolved 0".
- **What's wrong:** there are four seeded outcomes, two regressions each run in trial and enforced mode (`phase-5-pilot.json`, `seeded_trial` and `seeded_required` for each project). The 2 counts regressions, not outcomes.
- **Also:** "reviewed" here means an assertion in `pilot.py:935-936`, not a person reviewing. These counts appear in no JSON and nothing generates them.
- **Consequence:** the Phase 6 guide could quote "2 reviewed" with nothing in the raw data behind it, and with the wrong unit. Say "2 seeded regressions, 4 outcomes, all as asserted by pilot.py", or record the counts in the JSON.

**F3 (completeness, rollout wording).** `phase-5-pilot-summary.md:20` says "Retain dev-tools' self-adoption as a pilot for this milestone."
- **What's wrong:** dev-tools has no committed `.devtools/python-safety.json` (`git ls-files` shows none). The adoption exists only in the throwaway clone made by `pilot.py:865`, and the README says "the developer checkout keeps its production state".
- **Consequence:** Phase 6 is told to "interpret the measured Phase 5 pilot". It could read this line as dev-tools running required replay on itself. Say that dev-tools has not adopted the policy and the pilot ran only in a disposable clone.

**F4 (style, no visible effect).** `phase-5-natural.json` is written by hand.
- No script produces it, and `command_seconds` was re-measured (0.092 → 0.09472) by a command that isn't recorded.
- The content is right, though, and round 1's F2 is substantively fixed. Reading `sync.py` at f6fef04, `cmd_apply` reaches `plan()` (line 240) before the dry-run check, and `plan()` calls `read_json` on `.devtools-sync.journal`. With the recorded fixture `{"files":` that raises the uncaught `JSONDecodeError`. `LICENSE` exists at f6fef04, and `sync.py` is unchanged through bd1be89.

**F5 (style, unchanged from round 1).** `workloads.py:1000-1002` has two code gaps that the README now discloses rather than fixes:
- After `kill()`, a second `wait(timeout=2)` that times out falls through to `Popen.__exit__`, which waits with no time limit. Only the outer 10-second watchdog in `pilot.py` and the test bounds it.
- The bounded test still checks only `isinstance(int)` on the bounded allocation deltas.

## 2. What I checked and found true

- **Medians:** recomputed all four from the five warm pairs. dev-tools: 0.032156 and 1.628868; independent: 0.028047 and 0.342565. They match the summary table. Each median uses exactly five pairs, with the initial pair kept separate.
- **Initial pair instead of a cold pair:** this was approved in advance in `phase-5-corpus/answers.md` ("Report one initial pair and five warm pairs"). The summary and README both disclose the warmed caches.
- **Field denominators:** all zero, with precision and median triage time `null`. The Phase 1 journal case is counted apart under `prior_known`. This fixes round 1's F1, and the 0.09 s figure is now labelled as command time.
- **Seeded results:** trial exits 0 with one violation; enforced exits 1 with one violation, for both projects. dev-tools selects 2 cases in trial and 1 when enforced, which fits: from the enabled base, only `sync.py` differs.
- **Runner identity:** `runner_sha256` matches the runner at f6fef04, the current source and both plugin copies.
- **Deadline workload (run):** the normal child exited 0; the stalled child was killed with -9 at 2.011 s.
- **Retention workload (run):** counts were `[60..140]` and `[20]*5` again. The byte deltas differ from the committed run (256…1108 against 616…1800), so the bytes are not reproducible values and should not be quoted as fixed.
- **Allocation limits:** an empty registry that keeps nothing gave deltas up to about 8 KB, and a registry that hides every job behind a 20-item queue still reported `[20]*5`. That confirms the README's two limits: the deltas include the measuring code, and references kept outside the registry need their own measurement.
- **Direct-child limit:** stated in both the README and the summary.
- **Static queries:** the "advisory" ruling cites Phase 2 correctly (10 tuning cases, 3/4 then 4/4 holdback, `007-phase-2.md:46`).
- **Phase 4 scenario:** the README's reproduction test exists (`tests/test_python_safety_workflow.py:27`).
- **Code fitted to its examples:**
  - `node.split("::", 1)[0]` on `tests/a.py::test[x::y]` gave `tests/a.py`, and on `tests/dir with space/t.py::T::test` gave `tests/dir with space/t.py`. Both are correct.
  - The `source_kind == "dev-tools"` branches and the `data.count(old) == 1` literal edits target the pilot's own fixed fixtures on purpose, and the assert fails loudly if the text drifts.
  - `"/" in python` would miss a relative Windows path; that is style only.
  - No regular expression reads structured text.

## 3. What I could not check

- I did not re-run `pilot.py`, the pytest file, or the natural-finding fixture. All three create repositories or temporary files, and this session is read-only. The timings are checked for internal consistency only, and the journal crash is confirmed by reading the code, not by running it.
- Commit hashes inside the throwaway repositories depend on when the run happened, so they can't be compared with a new run.

VERDICT: APPROVE
