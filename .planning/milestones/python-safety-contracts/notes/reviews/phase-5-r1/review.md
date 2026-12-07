<!-- Edited by review_tool.py sanitize: 1 absolute path(s) replaced with <repo> or <home>. The reviewer's words are otherwise unchanged; run.json holds the SHA-256 of the original. -->
Verdict on the C5 phase diff: changes requested. Two findings need fixing before approval: the triage-time number for the natural finding, and the claim that the retention example counts live objects. All eight files matched the hashes in the brief. I ran nothing outside `/tmp` and did not run the full suite. The full review, with how to check each finding, is in `<home>/.claude/plans/read-users-nikolaosvasiloglou-codex-work-delightful-harp.md`.

## 1. Findings

- **F1 (blocking):** `phase-5-natural.json:26` and `phase-5-pilot-summary.md:15` report the natural finding as "reviewed and confirmed in 0.092 seconds".
  - That 0.09 s is how long `sync.py` took to run, not how long a reviewer took.
  - The spec (bullet 5) says triage time is reported only for reviewed field candidates, and otherwise left unavailable. This candidate was picked in advance and already known from Phase 1, so it is not one.
  - The seeded results also have no reviewed, confirmed, dismissed or unresolved counts in the summary.
  - Left as is, the Phase 6 guide would quote a 0.1 s triage cost.
- **F2 (completeness):** the natural finding can't be replayed from `phase-5-natural.json`.
  - Its command uses the placeholders `REPO` and `DISPOSABLE_FIXTURE`.
  - It doesn't record the project config file that `sync.py apply` reads its file mapping from.
  - Nothing in the change produces this JSON, and how `triage_seconds` was measured isn't written down.
- **F3 (hardening):** `workloads.py:17-30` kills only the direct child process; a process that child started keeps running. I reproduced it: the report said the child was killed (`timed_out: True`, return code -9) while `pgrep` still showed the process it started alive.
  - Adopters whose workers start their own processes would be left with orphans after a "reaped" result.
  - If the second wait also times out, the cleanup then waits with no time limit.
  - Fix: start the child in a new session and kill the whole process group, or state the limit in the README.
- **F4 (hardening):** the bounded registry's "retained" count is 20 by construction, because it is just `len()` of a `deque(maxlen=20)`.
  - I reproduced it: a `deque` subclass that also keeps every job in a hidden list still reported `[20]*5` while 140 objects were alive.
  - The allocation differences did catch that leak, but no test checks them; the test only asserts they are integers.
  - In the committed run the bounded allocation series also rises every observation (616 → 1800), and nothing explains it.
  - The README's phrase "live object counts" overstates what is measured.
- **F5 (completeness):** the rollout ruling cites no evidence from this phase for "keep both static queries advisory"; the pilot never ran them. "Ship … as selectable tests" mislabels what ships, which is two example scripts.
- **F6 (style, no visible effect):**
  - The warm pairs run enabled-first three times and disabled-first twice.
  - The "initial pair" for the two-case runs is not a cold run, though the plan asks for a named one.
  - The pilot calls the runner from the source tree rather than the installed entry point; the bytes are identical, so nothing changes.

## 2. What I checked and found true

- **Timing pairs:** both halves of each pair run the same `compare` command, on the same Python and host, against the same product edit. The only difference is whether the policy file exists.
- **Medians:** the median is taken over exactly five warm pairs, with the first pair kept separately. I recomputed all four by hand and they match the summary table.
- **Seeded runs:**
  - First trial: exit 0 with one violation.
  - Required run: exit 1 with one violation.
  - Both are asserted in the code and match the JSON.
- **Deadline workload:** I ran it. The normal child exited 0; the stalled child was killed at about 2.005 s with return code -9.
- **Retention workload:** I ran it three times, with the same counts every time.
- **Claims and references:**
  - The README and summary limit their claims to these workloads, this host and this interpreter.
  - The test IDs and the seeded diagnostic string they rely on all exist.
  - The recipe runs offline.
  - The runner's hash in the pilot JSON matches the source and both plugin copies.
- **Matchers tried for the standing check:**
  - `node.split("::", 1)` on `tests/a.py::test[x::y]` returned `tests/a.py`, which is correct.
  - The `source_kind == "dev-tools"` branches pick between the pilot's two fixed projects on purpose.
  - The `"/" in python` check would miss a relative Windows path; that is style only.
  - Nothing parses structured text with a regular expression.

## 3. What I could not check

- I did not rerun `pilot.py` or the pytest file, because this session was read-only and the pilot writes temporary repositories. The timings are checked only for internal consistency, not reproduced.
- I did not rebuild the natural fixture, because its config file isn't recorded (F2).
- The commit hashes in the throwaway repositories depend on when the run happened, so they can't be compared with a new run.

VERDICT: CHANGES_REQUESTED
