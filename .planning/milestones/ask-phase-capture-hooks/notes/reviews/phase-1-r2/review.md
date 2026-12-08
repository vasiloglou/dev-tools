# Review: phase-1-r2 (ask-phase-capture-hooks)

All 31 SHA-256 values in the brief match the files on disk, so I read the bytes the brief names.

The four r1 findings are repaired in the 0.1.82 product bytes, and I found no blocker in the skills, generated plugins or site. One record defect in this diff should be fixed before the phase commit (F1); F2 and F3 are small.

I kept this read-only: no network, no git writes, and no tests or synthetic replay, since those write temp files. `git status --short` listed 26 entries before and after, and `git diff HEAD` hashed the same.

## 1. Findings

### F1. The plan-r2 ledger marks ten rows "Repaired at `0fd67a3`", a commit that is no longer on this branch

- **Where:** `.planning/milestones/ask-phase-capture-hooks/notes/reviews/plan-r2/FINDINGS.md:18-27` and `:31`.
- **What is wrong:** the rebase onto `origin/main` replaced `0fd67a3` with `4227dac`. `0fd67a3` is not an ancestor of `HEAD`; it is held only by the local `refs/devtools/retained/ask-phase-capture-hooks-plan` and `refs/stash`, and no remote-tracking ref for this branch exists.
- **Consequence:** on any other clone or machine, `review_tool.py status` on this milestone's rounds prints "Repaired at '0fd67a3' is not a commit or tag here" for F1 to F10 and exits 1 (`skills/milestone/process-phase/scripts/review_tool.py:2459-2460`). Here it resolves only because of the local retained ref.
- **Reproduce:**
  - `git merge-base --is-ancestor 0fd67a3 HEAD` exits 1.
  - `git for-each-ref --contains 0fd67a3` lists only the two local refs.
  - `git show 0fd67a3 | git patch-id --stable` and the same for `4227dac` print the same patch id, and the plan, spec, `001-plan.md` and this ledger are the same blobs in both commits. `4227dac` therefore holds the repaired bytes.
- **Related prose, no tool consequence:** `phase-1-ruling.md:3`, `phase-1-spec.md:7` and `:110`, and `auto-intake.md:31` name `0fd67a3` too. The spec is bound by the ruling's digest, so the phase record is the place to state the mapping to `4227dac`.

### F2. The dvtp coders copy points to a capture decision that dvtp does not ship

- **Where:** `skills/coders/SKILL.md:69`, generated at `plugins/dvtp/skills/coders/SKILL.md:71`.
- **What is wrong:** the paragraph ends "The full phase capture decision lives in `process-phase` in the milestone workflow." dvtp ships its own `process-phase` with no capture text.
- **Consequence:** a dvtp-only reader who follows the pointer opens the wrong skill and finds nothing. The consent rule itself is now in the paragraph (see section 2), so this is a dangling pointer and not a missing rule. What stays dvtm-only is the diagnose-first step and the list of what the proposal must name.
- **Reproduce:** `grep -ci capture plugins/dvtp/skills/process-phase/SKILL.md` prints `0`.

### F3. The spec's V7 gate still names the pre-rebase base

- **Where:** `.planning/milestones/ask-phase-capture-hooks/notes/phase-1-spec.md:90` (`changed --base 425b570 --strict`).
- **Consequence:** `git diff --name-only 425b570 2e40466` lists 154 files that `main` changed, so the gate as written would check `main`'s own work as part of this phase. Read only; I could not run the gate (no GND on PATH).
- **Suggested handling:** the spec bytes are digest-bound, so the phase record should name the base it actually used (`2e40466`).

### Style, no gate consequence

- Both new receipts record `head` `0fd67a3`, so the index's own rule (`components_index.py:1605-1611`) treats them as not eligible. No decision cites them, and seven older receipts are in the same state.
- `README.md:7` still says implementation awaits a submit event. This is r1's F5, deferred to the phase record.

## 2. What I checked and found true

- **Base and version (r1 F1):**
  - Local `refs/remotes/origin/main` is `2e40466`, which is `HEAD`'s only parent and the merge base, so nothing can conflict against the tracked ref.
  - `origin/main:devtools/PLUGIN_VERSION` is `0.1.81`; the candidate is `0.1.82` in `devtools/PLUGIN_VERSION` and both `plugin.json` files.
  - `git grep 0.1.81` finds nothing outside `.planning`.
  - `diff.patch` equals `git diff HEAD` minus the two receipts and `reach-start.json`, which I read whole.
- **Reach start:** `reach-start.json` still names `425b570` and `0fd67a3`, which is by design. Its bytes equal the blob at its `refs/devtools/reach-start/` anchor, `0fd67a3` descends from `425b570`, and `local_base` in `reach_changes.py` carries a start forward across a rebase.
- **Generated parity:** `python3.12 -B devtools/build_plugins.py --check` exited 0. The dvtm and dvtp coders copies differ only in the plugin name line.
- **Controller consent (r1 F2):** the sentence "without another owner decision" is gone. Every controller statement in the three authored skills, their generated copies and the three site pages now requires explicit owner approval for this scope before use or launch, including in auto mode. Later turns under the same approval are the only launches allowed without asking again (`skills/milestone/process-milestone/SKILL.md:135-138`, `skills/milestone/process-phase/SKILL.md:34`, `:38`, `:40`, `:42`, `:272`).
- **dvtp coders (r1 F3):** `plugins/dvtp/skills/coders/SKILL.md:71` states the rule directly: ask before changing client settings or launching a controller, including in auto mode; honor matching prior approval; offer Skip setup. `usage_capture.py` ships in dvtp.
- **Scenario G (r1 F4):**
  - From `plugins/dvtm/skills/process-phase/SKILL.md:44` and `:46`: keep completion pending, diagnose, record the completed turn with unavailable usage as a gap, correct the source, then re-verify in a fresh measured turn whose completed check exits 0.
  - Step 6, `docs/token-accounting.html` and the dvtp coders copy say the same, and `capture-workflow-cases.md` row G agrees.
  - Against the tool, by reading `skills/coders/scripts/usage_capture.py`: a repeated `Stop` for a completed run returns without change (`:225-231`). A new submit starts a new run. The completed check looks only at the named run (`:121-134`), so the old gap does not block the new one.
- **Hook template:** the JSON block parses and is identical in all three coders copies and `docs/coders.html`. Its flags match the `hook` subcommand.
- **Site:** `id="capture-usage-by-phase"` exists and both inbound links point to it.
- **Tests:** no test pins any phrase the diff removed (grep over `tests`).
- **Standing check (code fitted to its examples):** the diff changes no code, test or fixture, so there is no new or changed matcher. I tried none.

## 3. What I could not check, and why

- **V8 and V9 on the 0.1.82 bytes, and a live replay of G:** these write temp files, which the brief's authorization excludes. The G recovery above is from reading the code, not from a run.
- **Whether `origin/main` has moved on the remote, and whether a `plugins-v0.1.82` tag exists there:** no network.
- **V7 gates:** `changed --strict` and `check.py --staged` need GND, which is not on PATH. `reach_gate.py phase` writes a report. `components_index.py --check --strict` writes a cache.
- **V6:** `evidence/capture-checks.json` shows three runs with entry 0, completed 0 and 39, 8 and 9 observations. The journal is private, so I cannot tie them to this phase's turns. The file holds no arm exit or commands, and does not say which run produced the 0.1.82 regeneration.
- **Native hook firing in either client, and the private capture settings:** not opened.

Still to do before acceptance, outside the product bytes: the r1 ledger rows F1 to F4 are "open" and need a commit to name, and the gates above need a run at base `2e40466`.

VERDICT: CHANGES_REQUESTED
