I reviewed the close as read-only and ran no tests. I find one defect I would fix before the close ruling (F1). The rest are hardening, completeness or style.

All 15 SHA-256 values match the brief, at HEAD `1905e2787da5`. `git apply --check -R -p1` of `close-code-delta.patch` against the working tree succeeds, so the patch's "final" side matches the files as they stand. Its "reviewed" side matches `phase-3-r2/diff.patch`: those bytes contain `strip_registration` and none of `wave_attempt`, `--restart`, `wave_registration_only` or the new brief wording.

## 1. Findings

**F1. A restart of the first adopted wave abandons a reviewed acceptance and doesn't check how the branch moved** (`skills/phase/process-phase/scripts/phase_tool.py:2851-2856`, with `wave_previous` at `:2746`)
- **What is wrong:** `--restart` checks only that the latest attempt has an `admitted.json` and no `accepted.json`. The only check on phase-branch movement is the `wave_boundary` call inside `wave_previous`, and it runs only when an earlier adopted wave exists (`last is not None`). For the first adopted wave nothing compares the new head with the old admission's base, and nothing looks at the attempt's pending `integrations/<tip>.json`.
- **Consequence 1:** an acceptance is interrupted after the compare-and-swap at `:2819` but before `accepted.json` is published at `:2900`. The wave is then "unaccepted" and "its phase head moved", which is the exact case `implement.md:22` sends to `--restart`. The restart succeeds and records a new admission whose base is the already-installed candidate. The plan audit is then stale. Its only remedy is a new audit from candidate to candidate, which is empty, and acceptance succeeds on it. `advance --to implemented` then checks only that latest attempt. The wave's real product change stays on the branch, but the binding accepted evidence records an empty review. The reviewed attempt is orphaned. Before this delta that state was a dead end, and the only exit was "retry with the same inputs".
- **Consequence 2:** a product commit made directly on the phase branch after admission is absorbed the same way. The test at `tests/test_tools.py:4447` uses an empty commit, but a non-empty one would pass identically. For later waves, `wave_boundary` refuses product movement, so the gap is specific to the first adopted wave.
- **Reproduce (from reading, not run):** in `test_solo_wave_refuses_early_dispatch_and_fast_forwards_exact_candidate`, right after `accepted.unlink()` (`:4350`, with `main` still attached), run `phase(project,"wave-start","01","1","--restart")`. I expect exit 0 and a new `retries/1/admitted.json` with `base == candidate`. It should refuse.
- **Fix:** before restarting, refuse when the latest attempt has `integrations/<head>.json`, and tell the user to retry `wave-accept`. Also require `wave_unchanged(pl, nn, previous_admission["base"], head)`, which allows only evidence, SUMMARY and registration-only movement. Add a regression test for each refusal.

**F2. Hardening: audit evidence is bound to the current wording of the reviewer brief** (`phase_tool.py:2553-2554`, reached on every frozen re-check through `wave_previous` at `:2742`)
- **What is wrong:** `audit_check` re-renders the brief with whichever `review_tool.brief_text` is installed and requires `BRIEF.md` to equal it.
- **Consequence:** any change to the brief wording invalidates every accepted wave of an in-flight phase after a plugin upgrade. `wave-start` of the next wave and `advance --to implemented` would fail with "brief does not bind these reviewer inputs". This delta's own edit at `review_tool.py:412` is such a change.
- **Not reachable today:** nothing is released, and `notes/rehearsal/BRIEF.md` already carries the new text, so this does not block the close. Possible fixes: verify against the recorded `brief_sha256`, or version the brief template.

**F3. Completeness: the close-r1 ledger is premature and uncommitted** (`close-r1/FINDINGS.md:18`)
- F1 there is marked "fixed at 1905e27", but its repair is this round (close-r2), which isn't recorded yet. Its own note says so.
- `close-r1/` and `close-r2/` are both untracked (`git status` shows `??`), so `1905e27` doesn't contain the ledger whose rows cite it.
- The close record should commit both rounds and mark close-r1 F1 as fixed only by reference to close-r2.

**F4. Style: a duplicated list.** The new `permitted` list at `phase_tool.py:2725-2727` repeats the shared-paths list at `:1523` (index files and folders, `capabilities_target`, `shared_files`). No observable consequence. Extracting one helper would avoid the two lists drifting apart, which matters in a duplication-audit milestone.

**F5. Style: `--restart` edge behaviour.**
- On the legacy path (`:2835-2841`) `--restart` is accepted and silently ignored.
- Each repeated `--restart` creates a new attempt and a new integration branch, so it is not idempotent.
- No wrong state results. The docs could say to run it once.

**F6. Completeness: missing tests.**
- Nothing tests that a STATE.md edit other than `registered_branches` (for example `phase_status`) between the accepted candidate and head is refused by `wave_unchanged`.
- Nothing tests a restart of an accepted wave, or a restart during an interrupted acceptance (F1).

## 2. Checked and found true

- **Generated copies:**
  - Both plugin `review_tool.py` copies and the plugin `phase_tool.py` are byte-identical to their sources.
  - The plugin `implement.md` differs only by the expected path rewrites, and the wave paragraph is identical.
  - `python3 devtools/build_plugins.py --check` exited 0.
  - `.devtools/components/modules/skills.md` lists `wave_attempt` (2635) and `wave_registration_only` (2686) at their current lines.
- **Restart mechanics:**
  - The latest attempt is chosen only among folders that have an `admitted.json`.
  - An interrupted restart re-runs into the same `retries/N` and finds its integration branch already at head.
  - The `-rN` suffix keeps branch names unique.
  - Plain `wave-start` stays idempotent after a restart.
  - An accepted wave cannot be restarted.
  - Accepting uses the latest attempt, so an older attempt can't be accepted later.
  - For waves after the first, `wave_boundary` refuses product movement before a restart.
- **Detached recovery** (`:2888-2895`): it reattaches only when HEAD is detached at exactly the recorded tip and the pending record matches. Otherwise it requires the registered checkout. That is stricter than the reviewed bytes, which didn't look at the checkout at all. The test change at `:4351-4353` exercises this.
- **`wave_registration_only`:** it requires frontmatter on both sides, identical bodies, and identical frontmatter apart from `registered_branches:` lines, which are single-line JSON. Replacing the old regex with it in `wave_apply` is equivalent or stricter. Allowing it in `wave_unchanged` is exercised by `:4403`.
- **Restricted reviewer brief:** the new wording removes a contradiction. The packet sits under `.planning`, and the old text also forbade reading planning records. The rehearsal `BRIEF.md` carries the new text, which matches the claim that the live audit was replayed.
- **Wider legacy scope:** legacy waves may now also change component-index outputs, `CAPABILITIES.md` and `shared_files`. This looks intended, and `:4505-4509` covers it.
- **Committed product changes:** the only product change after `8dd8273` is `tests/test_from_gsd.py`, the verification fix in `94591ff`. It now expects both problems and checks that the dedup one is hard.
- **Delegated rulings:** the phase-2 and phase-3 spec SHA-256 values in `delegated-rulings.md` match the bytes at `0fa598c` and `8dd8273`.
- **close-r1 repairs:**
  - F2: the question sweep now disposes phase-1-r2 F4, phase-2-r1 F9 and phase-3-r1 F8.
  - F3: the review count is stated.
  - F5: the fixed rows in the phase ledgers name resolvable commits.
  - F6: the exact `-k` selections are in `close-review.md`.

## 3. Not checked

- No tests were run, because of plan mode and the brief's instruction not to run another suite. F1's reproduction is predicted from reading the code, not executed.
- I didn't look at the final platform matrix results or the contents of `005-verification.md` and its evidence transcripts beyond their references.
- Plan-r2's deferred blocking rows are outside this question. I assumed plan-r3 resolved them and did not verify that.

Besides the platform matrix still running, F1 is the only blocker I see, and it is small to fix and test.

VERDICT: CHANGES_REQUESTED
