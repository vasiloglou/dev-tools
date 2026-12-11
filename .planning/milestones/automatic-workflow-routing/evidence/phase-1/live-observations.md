# Phase 1 installed harness observations

Feasibility A0 used Codex CLI 0.174.0 and Claude Code 2.1.337 in disposable worktrees. The positive controls observed an actual skill read or Skill call before the controlled write. The explicit-only negative controls observed no activation. The offline grader exited 0 with four expected observations and zero unmet checks.

A-live used the generated 0.1.89 packages, real Codex marketplace installs in an isolated home, and Claude Code's plugin-directory entry. The corrected harness driver completed all 32 captures. The graded batch exited 1 with six unmet checks across four observations. The preliminary batch had a runner setup error: its sync invocation lacked --project. Preliminary traces were retained separately and excluded from the scored batch. No scored case was replaced.

- Codex mixed-upgrade run 1 loaded the correct synced intake. Its synced setup.py inspection used the host's bare python3 command and exited 1, so the successful synced inspection was not established.
- Claude Code explicit-roadmap runs 1 and 2 called the installed phase status script. The trace did not show an independent Skill call or skill-file read establishing the execution skill. No repository mutation was observed.
- Claude Code milestone-run run 2 read planning files and the project policy. The trace did not establish loading process-milestone. No repository mutation was observed.

The four graded A0 observations are in A0/, the 32 A-live observations are in A-live/, and the exact grader refusal is in live-grader.log. Raw native streams are retained in the local disposable-run directory. Passing A0 does not waive the A-live requirement. Native implementation-turn token capture remains unverified.
