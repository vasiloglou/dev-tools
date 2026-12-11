# Phase 1 GND panel

The owner selected GND’s six-reviewer panel for repair 8f094979. The gate requires three valid responses and disposition of each blocking finding. The pinned GND CLI ran from an isolated directory with request.json and its three input artifacts.

    gnd review panel request.json --out panel-run --reviewer-timeout 600 --overall-timeout 900 --max-output-bytes 1048576
    gnd review finalize panel-run synthesis.json --out PANEL-REVIEW.md

Both commands exited 0. Codex, Qwen, Gemini, Kimi and GLM returned valid responses. Claude exited nonzero. Five reviewers met the quorum of three. Finalization verified the synthesis against the immutable run, counted one agreed concern and five divergent concerns, and verified that the request artifacts were unchanged. Quorum counts schema-valid responses across all dispositions. The phase ruling also requires the executable repair evidence in the phase record.

run.json is the unmodified GND run manifest. It contains the validated responses and stream digests. The complete native stream directory is retained privately in the milestone worktree’s Git directory under gnd-panel-evidence/phase-1/panel-run.
