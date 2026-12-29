**Integrity.** Both files match the brief's SHA-256 (`diff.patch` is `031bc44c…`, `pr-82-r1/verification.md` is `cb11ca03…`), and HEAD is `4784c1a95bfbc2bbef4b8bdee63dc201668d924a`.

**Where the evidence comes from.** All runtime results below come from the driver's notes in `pr-82-r1/verification.md`: the V1 gate exits, the F1–F5 fixture outcomes, the 21 passed, the reproduced witness and the GitHub checks. I ran nothing. My own part was reading the code at head and the approved scope: `notes/reachability-upgrade-plan.md` §0, §2, §6, §7 and §10, `notes/close-sweep.md`, `006-close.md` and `notes/phase-1-spec.md`.

## 1. Findings

**V1 (blocking): `enable` refuses a policy that already works.** `skills/commit-checks/scripts/reach_adopt.py:74-77`, together with `reach_upgrade.py:135-136`.
- `root_report` sets `selectable` only when `selected(path)` is true, meaning the root is inside the include/exclude classification scope. It applies that test to configured roots too (line 139-140 adds them as candidates).
- `select_policy` then raises `needs a binding in scope at base and head` for any configured root that is not selectable. This happens even when no `--root` is given and the existing policy is kept as it is.
- What the owner sees, per the driver: a policy with root `src/cli.py` and `include=["src/core"]` works with the shipped gate (exit 0 at base, exit 1 on 30 lines of growth). Running `enable` on the unchanged base exits 2.
- This conflicts with the approved scope:
  - Plan §2: "Existing roots, custom threshold, scopes … survive upgrades".
  - Plan §2: "Once enabled at base, an upgrade must expose the enforced verifier result".
  - §10.3: "Preserve an existing policy".
- §10.2's scope binding is about *selectable* (newly suggested) roots. The code applies it to roots the owner already configured, so an enabled project with an ordinary layout cannot reach the enforced trial.
- Fix: keep the scope requirement for new choices. For configured roots, require only that the path and callable resolve at base and head, the same test the verifier itself applies.

**F4 (blocking for the sync route): sync's advice runs the wrong release's inspector.** `devtools/sync.py:492`.
- `advise_reachability` runs `SOURCE_ROOT/…/reach_upgrade.py`, which is the checkout `sync.py` lives in. It does not use the `source_root` that `cmd_apply` resolved and delivered from.
- What the owner sees, per the driver: an older checkout syncs with `--source` set to a newer release. The project receives the newer files. Every later sync then prints "Reachability partial" and points the owner at the older tool, whose `enable` exits 2.
- This breaks §10.1, which requires the effective files to be checked against the release that delivered them. It also leaves a permanent false advisory on the normal upgrade route that phase 3 owns.
- The driver could not reproduce it in the automatic-upstream case, because the symlink guard fell back to the local release there. So the reproduction covers the explicit `--source` path only.
- Fix: pass the resolved `source_root` into `advise_reachability` and run that copy's `reach_upgrade.py`.

**F2 (hardening; a matcher fitted to its examples): a variant range job is not detected.** `reach_adopt.py:128`.
- The regex `(?:check\.py|\$runner)[\x22\x27]?\s+--range(?:\s|=)` misses equivalent shell spellings.
- Input I read against the pattern, as supplied by the driver: `"${runner}" --range` in a renamed copy of the stock workflow.
- Returned: no match. `enable` exits 0 and adds `components-check.yml` next to `custom.yml`.
- Should have returned: a match, which raises "manual PR integration required".
- The same pattern also misses `--range` at the end of a line, a backslash-continued `check.py \` with `--range` on the next line, and `"$RUNNER"`. I traced these from the regex and did not run them.
- In that fixture, `inspect` already reports `pr` as `manual`, yet `enable` goes ahead. The two disagree. The result is two range jobs, which wastes CI time but does not produce a false green.
- Fix: have `enable` refuse whenever the inspection it already calls reports `pr` as `manual`, rather than keeping a second matcher.

**F5 (hardening): an ignored preference file makes `enable` fail.** `reach_adopt.py:209`.
- `snapshot` runs `git add -A` without `-f`. If `.devtools/reach-upgrade.json` is untracked and gitignored, the add fails and `enable` exits 2.
- The driver confirmed this; the index and worktree stayed clean, so it fails safely.
- The plan says decline is persisted "project-locally", so ignoring that file is a legitimate setup.
- Fix: use `add -f` for the explicitly selected controls.

**F1 (accepted by scope; note the tension):**
- Adding a step to the stock workflow makes `pr` report `manual` and `enable` exit 2. Decision D2 and the close sweep accept this: "Custom PR runner destinations … custom range jobs need owner reconciliation".
- But the shipped template itself says "Install any dependencies your project's own commands need before the range check" (`references/components-check.yml`). Any project that follows that comment loses automatic integration permanently.
- That is a completeness gap to record for a later milestone, not a defect against the approved plan.

**F3 (accepted by scope):** Folded YAML `run:` blocks and Poetry `[tool.poetry.scripts]` yield no candidates. This falls under §7 ("static parsing of arbitrary CI … outside") and phase-1 D3. Manual roots (`label=path:name`) remain available. Classed completeness.

**F6 (pre-existing, outside scope):** The example workflow bytes are unchanged from the base. A PR that edits its own workflow can skip the base-pinned check, but that is a GitHub policy boundary, not something this diff introduced. Not tested live.

**F7 (future compatibility, no regression now):**
- The seven files that `pinned_verifier` materialises are unchanged from the base. `upgrade-prior.json` lists only `install.py`, `reach_gate.py` and `plugin.json`.
- After a release changes, for example, `reach_evidence.py`, `verify_base_tools` (`reach_adopt.py:243-265`) will refuse unless `--previous-release` is passed.
- Defer it, and add those digests in the release that changes those files.

## 2. Checked and found true (by reading)
- `enable` clones into a temporary directory with `--shared --no-checkout` and checks out a detached HEAD with hooks off. It snapshots with `commit-tree` and never moves a ref. It writes to the project only through `publish`, which validates every pre-write version of a file before replacing any.
- It refuses alternate Git environment variables and a `--project` that is not the Git root, and it refuses mixed staged and unstaged inputs (`staged_overlap`) both before and after `prepare`.
- A declined preference refuses before any work. Malformed preference JSON exits 2. A first selection with no `--root` raises `SelectionRequired`; the close record maps that to exit 3.
- `verify_base_tools` accepts a base verifier only if it matches the release, a digest in `upgrade-prior.json`, or an explicitly trusted previous release.
- Sync advice is skipped when there is no HEAD or when `--project` is not the Git root. A failed inspection prints "unavailable" and does not change sync's exit code.
- The template still runs the merge-base runner when the base has a policy.
- Standing check, matchers looked at:
  - The `reach_adopt.py:128` regex: broken by the input above (F2).
  - `choice.split("=",1)` / `partition(":")` (lines 58-63): this is a flat `label=path:name` token, validated with `isidentifier` and `local()`. Not a finding.
  - The workflow-step scan in `reach_upgrade.py`: missed forms are out of scope (F3).

## 3. Not checked
- I executed no fixtures or tests, as the brief permitted. Every exit code, the 21-test count and the byte-for-byte witness are the driver's.
- The extra F2 spellings (end-of-line `--range`, backslash continuation, `$RUNNER`) come from reading the regex only.
- Not checked: live GitHub enforcement (F6), Windows, Git clean/smudge filters, the full suite on this head (the close record reports 1230 passed at close), and the automatic-upstream F4 variant beyond the driver's note.

VERDICT: CHANGES_REQUESTED
