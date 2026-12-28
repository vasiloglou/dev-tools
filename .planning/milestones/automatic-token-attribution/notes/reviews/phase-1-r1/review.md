# Review: automatic-token-attribution phase-1, round r1

All 27 SHA-256 digests in the brief match the files I read. The answer to the brief's question is yes: I reproduced one wrong-unit assignment (F1).

I ran no tests, gates or network calls and wrote no files. The reproductions below are in-memory calls (`python3 -B`, local) to `automatic_scope` and the two prompt matchers against this checkout on branch `codex/automatic-token-attribution`. I did not read the `review.md` or `FINDINGS.md` already in the round folder.

## 1. Findings

Line numbers are in `skills/coders/scripts/usage_capture.py` unless another file is named; the two plugin copies are byte-identical.

F1. Blocking — a named request with different letter case is credited to a unit that does not exist (lines 343–355).
- **What is wrong:** the named path builds `home = root / name` from the prompt and returns the prompt's spelling as the label. On a case-insensitive filesystem (this Mac; `is_dir()` is true for the upper-case path and `resolve()` keeps the typed case) every existence check succeeds for a wrongly cased name.
- **Reproduction:**
  - `automatic_scope(repo, "process-milestone AUTOMATIC-TOKEN-ATTRIBUTION")` returned `('AUTOMATIC-TOKEN-ATTRIBUTION', None)`.
  - `automatic_scope(repo, "/dvtm:process-milestone-phase 1 Automatic-Token-Attribution")` returned `('Automatic-Token-Attribution', 'phase-1')`.
  - Expected: `(None, None)`, or the real label `automatic-token-attribution`.
- **Consequence (read, not run):** `hook` freezes that label on the run (lines 773–774). The reader accepts upper case (`usage_accounting.py:1584`) and groups by exact string (`usage_accounting.py:1962–1981`). The report would show a second milestone and phase row, and the real unit's totals would be short.
- **Scope:** the prose path is not affected, because it takes names from `iterdir()`.

F2. Hardening — one character before an exact command turns it into prose, which then takes the branch's unit (lines 334–335, 162–167).
- **What is wrong:** `_WORKFLOW_REQUEST` is tested only at the first character after `strip()`, and `strip()` does not remove a BOM or a zero-width space.
- **Reproduction:**
  - On this branch, `` `/dvtm:process-milestone-phase 1 reliable-delivery` `` (in backticks) returned `('automatic-token-attribution', 'phase-1')`. It names a closed milestone, so expected `(None, None)`.
  - Matcher only: `"\ufeff/dvtp:process-milestone other"`, `"\u200b/dvtp:process-milestone other"`, `"“/dvtp:process-milestone other”"` and `"- process-milestone other"` all classify as prose.
- **Consequence:** this is the PR #322 F1 failure through another door, and the invisible-prefix cases cannot be seen by the person who pasted them.
- **Caveat:** the owner may rule the visible cases are prose under plan §2.

F3. Completeness — the guard is wider than "workflow request", so ordinary prose loses its branch credit (lines 162–167).
- **What is wrong:** `[a-z0-9_-]+:`, a leading `/`, and bare `coders` or `components` match everyday prompts. The tests exercise this branch of the pattern only with `alien:process-phase 2 other`.
- **Reproduction:** `"fix the failing test"` returned `('automatic-token-attribution', 'phase-1')`. These returned `(None, None)`:
  - `"Note: fix the failing test"`
  - `"components index is stale, please refresh"`
  - `"/Users/me/file.py fails, why?"`
- **Matcher only:** `"re: yesterday"`, `"https://x.test fails"` and `"review: the diff"` are also guarded.
- **Consequence:** under-attribution, not a wrong unit. The sentence added to both pages and both skills ("Ordinary prompts use current approvals on the checked-out branch") is not true for these prompts.

F4. Hardening — the command grammar is a second, wider matcher than the phase tool's (lines 156–160).
- **What is wrong:** the hook accepts phase numbers `[0-9]+[a-z]?` and names with dots up to 96 characters. `milestone_state.py:21–22` accepts `phase-([1-9][0-9]{0,3})([a-z]?)` and names without dots up to 64.
- **Reproduction:** `"process-phase 01 automatic-token-attribution"` returned `('automatic-token-attribution', None)`, while `"process-phase 1 …"` returned `phase-1`.
- **Consequence:** a request the workflow refuses earns milestone credit. By reading only, `process-phase 02 NAME` for a completed phase-2 would earn milestone credit where spec §6.2 says a completed target gets none.

F5. Completeness (GND-first) — several outcomes are decided in Python before or beside the model, against spec §4 "The sole decision owner is the model".
- **Named phase without a spec (D3):** milestone-only is decided at lines 353–354; `invocation_scope` has no spec signal.
- **Dead signals in `branch_eligible`:** `phase_record`, `branch` and `close_record` are pre-filtered by `continue` (lines 300–301, 307–308, 367). `request="prose"` and `command="supported"` are constants (lines 316, 347).
- **Consequence:** changing the model for these signals can only add a refusal. For example, with `phase_record: present` a completed phase's approval is still skipped.
- **Test gap:** `test_automatic_attribution_model` reverses one signal per operation, always toward refusal, so it cannot see this. Read only.

F6. Hardening — settings agreement is one-sided (lines 233–245). Read only.
- **What is wrong:** a synced phase tool whose companion settings file is absent contributes nothing to the agreement check. The tool itself then works in `.planning` (`phase_tool.py:105–114`, 176) and refuses project settings that name another directory (`phase_tool.py:1217–1221`).
- **Consequence:** the hook would resolve the project's directory where the tool reports a conflict, against D4.
- **Test gap:** the planning test covers the opposite case only.

F7. Hardening — unit identity omits `project` (line 309, and `progress_evidence`). Read only.
- **What is wrong:** `milestone_state.py:673` includes `project` in the unit. The hook compares only `planning_dir`, `milestone` and `phase`.
- **Consequence:** an approval and progress file carried over from another project, with matching digests and branch name, would be eligible here.

## 2. Checked and found true

**Decision owners**

| Public outcome | Model rule | Consumed at |
|---|---|---|
| Planning root | `planning_root` | line 260 |
| Named request | `invocation_scope` | line 346 |
| Branch context | `branch_eligible` | line 315 |
| Uniqueness | `attribute_milestone`, `attribute_phase` | line 148 |

`SCOPE_RULES` equals the model's five operations (compared in memory).

**Real input on this checkout**
- Prose resolves to `automatic-token-attribution/phase-1` from the real approval, the `amend` progress file and current plan and spec digests.
- `process-milestone review-providers` wins over the branch.
- `process-phase 1 reliable-delivery` (closed) gives none.
- `process-phase 2 automatic-token-attribution` (no spec) gives milestone only (D3).

**Rulings and contract**
- **D1:** the full `refs/heads/` ref is used (lines 357–360).
- **D2:** foreign approvals are filtered before progress is read (lines 304–310).
- **D5:** `claude_observation` leaves output unknown (`usage_accounting.py:203–204`), and the routing test asserts one unknown row for Claude and 5 known for Codex.
- **Freeze:** the scope is computed outside the lock and applied only if the binding is still automatic (lines 759–774). Stop rows take the run's frozen labels.
- **Driver limit:** `check_phase` refuses an automatic binding (lines 515–518).
- **Vocabulary:** progress actions and approval decisions match `milestone_state.py:26–28`. The record pattern matches real record names (52 `NNN-phase-1.md`, 55 `NNN-close.md`). Receipt name, `files`, `origin` and `settings` match `devtools/sync.py` and `components_index.py`.

**Matchers and inputs tried**
- `_SCOPE_COMMAND`, accepted:
  - tabs and repeated spaces
  - `process-milestone auto` and `auto auto`
  - phase `0` and `12345`
  - `other.`
  - a 96-character name
  - `DVTP:` — captured as a namespace, then refused by the namespace fact
- `_SCOPE_COMMAND`, rejected into the guard:
  - `2A`
  - `phase-phase-2`
  - a second line
  - a no-break space before `auto`
  - `Process-Milestone`
  - `dvtm::`
  - a double namespace
  - `auto=True` and `auto =true`
  - a 97-character name
- `_WORKFLOW_REQUEST`:
  - all 21 shipped skill names are guarded when bare
  - five agent names are not, but agents are not prompt invocations and the `@` form is guarded

**Packaging and records**
- The three script copies are identical.
- The fixture digests equal the two packaged `SKILL.md` files.
- The version is 0.3.12 with no stale 0.3.11 reference.
- The diff touches only approved paths.
- The approval, ruling, intake, spec and progress digests chain correctly.
- `notes/inputs` is unchanged since `62c6a444`.

**Reach evidence**
- 19 added rows, each with a disposition naming the test that carries the behaviour.
- Each states that its replay checks packaging only, as spec §8 requires.

## 3. Not checked

- **The five gates, `gnd validate`, the rule reversals, `build_plugins.py --check` and parity:** not run, because the brief forbids additional tests. Their exit codes are the first-replay note's claims, not mine.
- **Reach row keys:** not recomputed.
- **F1 end to end:** not carried through a journal and report (no file writes), and not tried on a case-sensitive filesystem.
- **F5, F6 and F7:** by reading only.
- **Live client payloads:** what Claude Code and Codex put in `prompt` for a typed slash or dollar command is not verified. The plan leaves live delivery unverified.
- **Plan versus amended spec:** the plan's `dvt-mvp` line still says 5 output tokens per package. The amended spec §8 controls, and the first-replay note defers the reconciliation to close.

VERDICT: CHANGES_REQUESTED
