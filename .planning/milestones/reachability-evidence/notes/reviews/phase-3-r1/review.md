I'm requesting changes: the phase 3 workflow integration shouldn't ship yet. A phase that turns reachability evidence on can't complete through the normal command, even though the first run is supposed to be advisory. I traced every finding by reading the code and ran nothing (no tests, no fixtures, no gate), because plan mode was on.

All 40 SHA-256 values in the brief match the files on disk. The same review is saved at `~/.claude/plans/read-users-nikolaosvasiloglou-codex-work-curious-crab.md`.

## Findings

**F1 — blocking.** `skills/commit-checks/scripts/reach_gate.py:136-138`, together with `phase_tool.py` (`advance_locked`, `phase_reach_evidence`).
- **What goes wrong:** if a phase starts before the policy exists, nothing records the phase start (`begin` only runs when the policy is already enabled). When that phase adds and stages `.devtools/reachability.json`, `complete` runs the gate in its trial mode. The gate still raises "missing phase start; restore the recorded begin artifact" and exits 2, and `complete` refuses with REACH_EVIDENCE.
- **Why it matters:** this breaks spec P4, which says a new policy runs as an advisory trial. The suggested fix is impossible: that start record never existed. Running `begin` by hand now records the current HEAD as the start, which silently loses the phase's own history.
- **Second case:** the same dead end hits a phase whose upstream turned the policy on mid-phase. Refusing there matches P2, but the remedy text is still wrong.
- **To reproduce:** in a phase project at not_started with no policy, advance; add and stage the policy; advance to verified; run `complete`. Expect REACH_EVIDENCE and exit 2.

**F2 — completeness, and C1 is partly false.** `tests/test_reach_gate.py`.
- The fixture commits the policy on main before branching, so no test ever runs the trial path: not the PR command, not phase close, and not `check.py`'s head-only branch.
- `test_normal_entry_points` sets the phase straight to verified and creates the start record by calling `reach_gate.py begin` directly. The automatic begin on phase entry is never run.
- So the normal commands are tested for closing a phase and for `check.py --range`, but not for starting one.

**F3 — hardening.** `reach_gate.py:51` (`phase_tip`).
- **Too loose:** untracked files are refused only if they end in `.py`. An untracked data file under `runtime_inputs` (say `skills/x/data.json`, read by a root) is neither captured nor refused, which breaks the spec's "captured explicitly or refused". The phase gate passes on a tree without it. Adding the file later changes every obligation ID, so the PR then refuses.
- **Too strict:** any unstaged tracked change refuses, including the STATE.md that phase_tool's own advance writes, and the message doesn't name the files.

**F4 — completeness.** `phase_tool.py` `phase_reach_evidence` throws away the gate's report when it passes. "Retain the comparison" (P2) and the SKILL's "retain its investigation report" aren't met when phase_tool runs the check automatically.

**F5 — hardening.** `reach_evidence.py` `Snapshot.runtime_copy`.
- A symlink under `runtime_inputs` that points to a directory or to an unselected file (e.g. `skills/shared -> ../common`) makes verification exit 2, which fails the PR even in trial mode.
- dev-tools' one link (`skills/phase/process-phase/scripts/review_tool.py`) points to a selected file, so this repository is fine.

**F6 — hardening.** `reach_gate.py:147-149`. Deleting code that exists at the merge base shows up in both the cumulative and the phase-local comparison, with different IDs. The evidence file then needs two rows, each with a replay, for the same deletion. `local_removals` isn't documented anywhere.

**F7 — hardening / trust.**
- Locally, phase_tool runs the working-tree copy of `reach_gate.py`, and that copy decides what to pin to base. Editing it bypasses the phase gate.
- CI does pin to base, but on `pull_request` the workflow file itself comes from the PR branch, so a PR can edit the step that switches to the base runner. Branch protection and the owner's review are the only guard.

## Checked and found true
- **Per-commit checks are kept:** `check.py` combines the cumulative result with the per-commit loop using `max()`.
- **Enforced mode uses base bytes:** the policy, `evidence_path` and the verifier all come from the merge base. The test where the head loosens the threshold and replaces the verifier with one that raises shows this.
- **CI switch is right:** CI moves to the base worktree runner only when the merge base has the policy, and both workflows use `fetch-depth: 0`.
- **Bad anchors are refused:** several merge bases, a changed phase target and a missing start record are all refused. `local_base` carries the start forward correctly across an upstream merge or rebase.
- **The dev-tools setup looks right on paper:** `build_plugins.py --check` reads only the policy's runtime inputs plus Python sources. It exits 0 with empty stdout when nothing is stale, and the probe supports `argv` for script roots.
- **Code fitted to its examples — matchers tried:**

| Matcher | Input tried | Result |
|---|---|---|
| `blob()` path guard | `a..b/f`, `./x` | correct |
| `runtime_path` (`is_relative_to`) | `skills_extra/x` against `skills` | correctly excluded |
| `ls-tree -z` header split | — | covers git's whole output format |
| `phase_tip` `.endswith(".py")` | untracked runtime data file | breaks (F3) |
| `"skills/commit-checks"` literal in `sync` | — | style only; the default location is tried first |

- **Plugin copies match:** the generated copies have the same hashes as their sources.

## Not checked
- None of the tests ran, so C1's fixtures are unverified.
- I didn't run the real dev-tools trial: whether `build --check` passes on both snapshots, and whether the 3 committed evidence rows cover the actual cumulative obligations. Running it needs either a scratch clone or writing a tree object into this repository's `.git`.
- I didn't check GND judging or the timing measurements.

VERDICT: CHANGES_REQUESTED
