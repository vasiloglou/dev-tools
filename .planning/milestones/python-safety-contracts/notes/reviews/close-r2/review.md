I ran close-r2 read-only at HEAD `6a44943684db`. My verdict is **APPROVE**: the local close can proceed once the two runs still in progress (the affected regression selection and the branch range) exit 0. All 13 files in the brief match their SHA-256, and I changed nothing in the repository. Plan mode only lets me write the plan file, so the review is in `~/.claude/plans/read-users-nikolaosvasiloglou-codex-work-cryptic-oasis.md`, not in `close-r2/review.md`, which is still empty.

## 1. Findings

**F1 (completeness): an outdated reachability report is still committed and points at a commit a fresh clone won't have.**
- `notes/close-reach-report.json` was added in `6a44943` and names head `6b9c214`. That commit is kept only by the local ref `refs/devtools/close-backup/python-safety-contracts`.
- `close-sweep.md:22` and `close-integration.md:9` link only the final report and never say this file is outdated.
- **What someone would see:** in a clone of the pushed branch, `git cat-file -e 6b9c214` fails. The notes folder holds two reports that both say "enforced, 2 obligations, 0 missing", and one of them names a commit that doesn't exist there.
- **Fix:** in the close record or the sweep, name the file as round 1's input, replaced by `close-final-reach-report.json`.

**F2 (hardening): no test shows the six new digests still refuse a modified file.**
- The digests widen an allowlist used in two places: overwriting installed files at `reach_adopt.py:150`, and trusting the base verifier at `reach_adopt.py:262`.
- No test checks either refusal message ("differs from release" or "base verifier differs from trusted release"). The control cited in `close-integration.md:7` is the invalid-backfill refusal, which is a different path.
- From reading the code, the check is still exact: the file's SHA-256 must be in the list, or its bytes must equal the previous release's. I did not confirm this by running anything.
- **Fix (can be deferred):** add one test that changes a single byte of an old installed file and expects exit code 2.

## 2. What I checked and found true

- **Round 1, F1 – fixed.**
  - The final report's head `5a1ef36` is an ancestor of HEAD.
  - The commits after it change only planning notes, so that report covers the product files at HEAD.
  - I ran `reach_gate.py pr --target origin/main` myself with the pinned GND: "2 obligations, 0 missing", exit 0.
- **Round 1, F2 – fixed.**
  - The four committed helper scripts are byte-identical to the originals in `/private/tmp`.
  - The guide replay (the C6 demonstration) exited 0 with the same results the record cites.
  - The close-artifacts check verified 98 bindings and exited 0. The link check verified 145 references and exited 0.
- **Round 1, F3 – fixed.** The Phase 5 round 1 `run.json` keeps both the original digest (matching the bytes at `5257df0`) and the sanitized one (matching the current file). The sweep discloses the change.
- **The six digests:** each one matches a file in all three releases (`plugins-v0.1.53`, `plugins-v0.1.54`, `plugins-v0.1.58`), in both plugin layouts. Each current file differs from its old version, so every digest is needed. The diff adds only these six, the source and both generated copies match, and `reach_adopt.py` is unchanged.
- **Upgrade tests after the version bump:** with the pinned GND at HEAD, the six supported-release upgrades plus the invalid-backfill refusal gave 7 passed. That covers HEAD after the final metadata bump, not only the state before it. Without GND, all 7 fail with `No module named 'gnd'`, the same environment failure 005 records.
- **Other checks:** the packaging check (`build_plugins.py --check`) exited 0, `42c3df4` is an ancestor of HEAD, and both plugins are at version 0.1.63.

## 3. What I could not check

- The full affected regression selection and the branch range run, because they are still running.
- Whether upstream `main` has moved past `42c3df4`. I didn't fetch, to keep the review read-only.
- The viewport preview script and its screenshots. I didn't run them.
- The refusal path in F2, which I checked only by reading.

VERDICT: APPROVE
