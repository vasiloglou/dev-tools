# Measured implementation · 2026-12-15

This supplements the [original intake](../auto-intake.md) at 0371be43. Preserve those exact delegation bytes for the [spec gate](../phase-1-gate.md).

The desktop prompt remained in the original checkout. Codex CLI reported two trusted hooks there and none in this linked checkout. Arming alone produced no verified turn here. The owner gave these instructions in order.

> Start the measured Codex driver in the milestone worktree

> Use the measured controller for this milestone

Use the installed dvtm 0.2.45 controller in this worktree with Codex CLI 0.177.4, the current account, hooks and apps disabled for the child process, and no settings changes or extra spend. Limit the milestone to 20 launches including qualification and recovery, each at most 30 minutes. Keep the controller ledger, native trace references, usage observations and gaps private. An entry check is required before writing and a matching completion check before credit.

A no-edit qualification finished with status `qualified`. The controller checks the current turn before each write. The driver supplies edits as a patch through the controller's file writer. The supervisor checks the allowed paths, applies those bytes after measured completion, runs generation commands and sends tests to beast-3. This arrangement confers no publication authority. The six independent Gemini rounds retain their separate limits.
