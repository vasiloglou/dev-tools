# mvp-first-planning · automatic processing

## 2026-12-13 · Intake

The owner invoked `@dvtm:process-milestone mvp-first-planning auto=true` in the project conversation. Delegation applies to all five phases and close. The owner approved the revised plan separately (001-plan.md). Use the released dvtm 0.2.14 workflow. See phase-1-gate.md for the first delegated ruling.

Local work only pending external choices. Prior authorization for one independent plan review was consumed by plan-r1. Requested Claude Code read-only review of scoped specs, diffs, tests and close evidence through the project helper (claude-fable-5-2, high, one initial and at most one focused repair round per phase and at close, stop when clear). The independent review gates remain pending. No optional reviewers, stream controller, pushes, posts, releases or merges.

## 2026-12-13 · Phase 1 entry pending

Workflow routing resolved milestone and phase-01 admission exited 0. The released coders usage_capture.py arm for the linked worktree, milestone mvp-first-planning and phase-1 exited 0. The entry check with harness codex and private driver session exited 1 requesting a fresh prompt. The active chat started in the main checkout. Its trusted submit and stop hooks reference absent dvtm 0.1.87. No local hook file was present in the linked checkout. Capture setup requested separately for this worktree only.

Resume in the linked worktree on a fresh prompt with one trusted producer and the same private journal. Require entry check exit 0 before implementation, then matching completed check exit 0 with observed usage after the turn. Keep run identifiers private. No phase completion claimed.

## 2026-12-13 · Owner authorization and capture setup

The owner replied “approved for both, fix the capture hooks and run the required Claude Code reviews. continue mvp-first-planning auto=true” to both scoped intake proposals in this conversation. This supersedes the pending choices above. Use the configured read-only Claude Code helper for the scoped phase diffs and close evidence, including relevant specs and tests. Limit each phase and close to one initial review and at most one focused repair review, stopping when clear. The reviewer lookup for driver codex exited 0 and selected claude-fable-5-2. Retain high effort ceiling. No new plan or optional spec round. The phase 1 diff awaits implementation.

Installed only the approved worktree-local .codex/hooks.json pair for UserPromptSubmit and Stop. Both commands use Python 3.13, released dvtm 0.2.14, harness codex, the private default journal and local Codex sessions trace root. Leave this file untracked. Verified JSON, executable and command arguments with hook --help, exit 0. The main checkout remains unchanged. No controller authorized.

Re-armed with usage_capture.py arm --repo "$PWD" --milestone mvp-first-planning --phase phase-1 --journal <private-journal> in the linked checkout, exit 0. The matching check --harness codex --session <private-session> exited 1 requesting a fresh driver prompt. This turn began before installation in a different checkout. Owner must review and trust the linked pair in Codex and submit from that worktree. Require entry and completed checks as above. No implementation or review dispatch yet.

## 2026-12-13 · Resume check

The next prompt still ran from the main checkout on codex/rename-dvt-plugins. Milestone routing and all six bound input hashes verified. The phase-1 entry check exited 1 and the scoped run listing returned zero runs for this driver. The binding remains armed. Codex has hooks enabled and trust entries for the obsolete main pair only. Both linked commands resolve to the installed observer. Resume from codex/mvp-first-planning after reviewing the linked definitions in the client. Avoid re-arming or duplicating observers. No phase implementation or independent diff review yet.

## 2026-12-13 · Resumed on the approved phase 1 inputs

The owner renewed `auto=true` in the resume request, named the linked worktree and wrote “I authorize the capture hooks and required Claude Code reviews.” The existing limits apply. The reviewer lookup for Codex selected claude-fable-5-2. No phase review has run.

The six SHA-256 checks from [the phase ruling](phase-1-gate.md) and the six from [the plan gate](../001-plan.md) exited 0. The retained patch reconstructed the original plan review input at `2252a0ee5f13fe66794539d3638a243959c80f11634113a2bbf02433fd501dc2`. Review status exited 1 for the four rows awaiting a repair commit and the revised plan without a new opinion. The owner approved the revised bytes separately.

| Phase | Requires | Ruling | Verification, review and record | Next action |
|---|---|---|---|---|
| 1 | Approved plan | Delegated spec in 44ba0b73 | C1–C2 pending | Verify capture entry, then run the red cases |
| 2 | 1 | Pending | C3 pending | Retain the listing example for roadmap tests |
| 3 | 2 | Pending | C4–C5 pending | Bound plan review |
| 4 | 3 | Pending | C6 pending | Check gate-critical premises |
| 5 | 4 | Pending | C7–C8 pending | Compare scope growth and cost |

Phase admission reused the existing start and exited 0. The [readiness check](phase-1/readiness-initial.json) and [reachability start](phase-1/reach-start.json) against origin/main exited 0. The start file matches its retained Git blob. Keep it for phase verification.

**Capture entry remains pending.** This session started on codex/rename-dvt-plugins. Attaching the linked checkout did not change the submit event. In the linked checkout, `usage_capture.py check --repo WORKTREE --milestone mvp-first-planning --phase phase-1 --journal PRIVATE --harness codex --session REDACTED` exited 1 requesting a fresh driver prompt. The same command with `--runs` exited 0 with an empty list. Both local hook commands resolved and their help check exited 0. Only the obsolete original checkout pair had client trust entries. No new observer was installed.

For native capture, open Codex in the linked worktree, review the 0.2.14 submit and stop definitions, and submit a fresh prompt there. Require entry exit 0 and the matching completed check with observed implementation usage before advancing. Keep the worktree hook file untracked and out of the review brief. The helper enumerates untracked files. A command-local Git excludes file retaining the usual ignores and adding only `/.codex/hooks.json` removed just that file from the list in a dry check.

### Pre-implementation baseline at 44ba0b73

The product and test trees match f1b498de. Recheck changed inputs after implementation. The following checks used Python 3.11. For the GND checks, `uv run --offline --no-project --python 3.11 --with 'get-nick-done[synth] @ git+https://github.com/vasiloglou/gnd-public@391db8dea8f0fd488d1e07fce7fae34d3579bb52'` supplied the pinned tool from cache.

| Command | Exit | Observation |
|---|---:|---|
| `python devtools/build_plugins.py --check` and the same check with `--parity-base "$(git merge-base origin/main HEAD)"` | 0 each | Installed files match the sources and preserve exports. |
| `python devtools/release_plugins.py status` | 0 | No changes since 0.2.14. |
| `python plugins/dvtm/skills/components/scripts/components_index.py --check --strict` | 0 | Index current. |
| `python plugins/dvtm/skills/components/scripts/components_index.py changed --base origin/main --strict` | 2, then 0 | GND absent from PATH at first. With the pin, no findings. |
| `python skills/commit-checks/scripts/check.py --range origin/main..HEAD` | 0 | No missing reachability obligations. Project rules unconfigured and phase branch checker absent. |
| `bash devtools/ci_local.sh parity` | 0 | 8 solo, 12 dual, 176 paths, 42 executable pairs, 0 skipped. Digest `2ae939d2b758ef4c14ebb850d4fd5182db8e7c0ab82836ac58c0647ead5dd36b`. |
| `uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k 'progress_native_journey or verified_native or progress_cross_project_and_plan_gate'` | 0 | 30 tests completed, 595 deselected in 1005.30 seconds. |

## 2026-12-14 · Baseline complete, phase 1 entry pending

After the focused tests the worktree still matched 44ba0b73 for all tracked files. All 12 approval and evidence digests matched again. Capture entry exited 1 and the scoped listing exited 0 with zero runs for this session. No phase implementation, new review or commit occurred. The existing native pair remains armed. A supervised App Server driver requires an explicit new choice. The separate request for local milestone commits remains pending. No permission follows from either request alone.

## 2026-12-14 · Supervised driver and local commits through close

The owner replied “Approved for both. I authorize the supervised Codex driver and local milestone commits through close. Continue mvp-first-planning auto=true.” This supersedes the two pending decisions above for this milestone. Retain the approved plan and phase 1 ruling.

Run one supervised Codex implementation driver at a time in the linked milestone worktree using the existing sign-in and Codex App Server over stdio. Disable native hooks for that process alone. Use the real submit and terminal events, the driver's own local trace and the existing private journal. Check each implementation turn at entry and after completion. Verify observed usage before advancing. Keep the controller, traces and identifiers outside Git. The coordinator retains gates, reviews and records.

Local milestone commits on codex/mvp-first-planning include the plan, phase work, evidence and close. Retain the existing Claude Code limits. No push, posting, merge, release tag or optional review.

## 2026-12-14 · Reviewer changed by the owner

While the first supervised turn was testing the original plugins, the owner instructed “use gemini-4-neon from now on instead of claude for reviews, claude has reached limit”. Use the installed helper with `--reviewer agy` for every remaining phase and close review. The configured model lookup for Codex returned `gemini-4-neon-high`, transport `agy`, and the stock settings check exited 0 with CLI 1.5.30 installed. Retain the high effort ceiling, one initial round and at most one focused repair round per phase and at close. Stop when clear. Only the brief's verified text goes to the read-only packet reviewer. Keep the existing plan review unchanged. No phase or close review ran before this amendment. The driver and commit authorization remains in force.
