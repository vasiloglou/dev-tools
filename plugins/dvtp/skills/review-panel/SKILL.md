---
name: review-panel
description: Review one pinned diff or named artifact with a seven-seat read-only panel and synthesize traceable agreement and disagreement.
---

> **Installed from the `dvtp` plugin.** This copy is shared by every project, so the project's own files live in the project: its rules for these skills in `.devtools/project.md`, and each script's settings in `.devtools/<script>.settings.json` (the same keys a synced copy keeps beside the script; a missing file means the defaults). The scripts are under `${CLAUDE_PLUGIN_ROOT}/skills/` and are run from the project root. `${CLAUDE_PLUGIN_ROOT}` is the plugin's folder, two levels above this file (`<plugin>/skills/<skill>/SKILL.md`): Claude Code fills it in, Codex leaves it empty, so under Codex write that folder's path in its place. The planning folder is `.planning`.

# Review Panel

Use this skill for a neutral second opinion over one pinned input. Choose Light for a short advisory review or Full for gate-bearing work. The roster is Codex, Claude, Kimi, GLM, Qwen Max, Antigravity CLI and DeepSeek. Each seat needs a coding assistant with a recorded version, read-only isolation and capped effort. GLM, Qwen and DeepSeek default to a direct chat API, so a project panel refuses them until the owner accepts a replacement CLI pin. See [which assistant answers](${CLAUDE_PLUGIN_ROOT}/skills/process-phase/references/review-tool.md#which-assistant-answers-for-a-seat). Every seat receives the same frozen authorized packet under the route's read-only controls and stays at high effort or lower.

The Antigravity seat is `agy` with route identity `https://antigravity.google`.
Both profiles pin `gemini-4-neon-high` and request high effort. Qualify this pin
before use, including when `agy` is an explicit CLI replacement for another seat.

## Run

1. Select the exact reviewed paths or diff and its refs. Freeze the subject and the requested output contract with the shared review helper. Record the profile and the different-harness gate-bearing seat for a governing review.
2. Obtain the owner's scoped packet grant before dispatch. Resolve each approved seat through the shared coordinator. Refuse when any seat fails initial preflight or the coordinator, packet, effort, transport or safety state is unavailable. Apply holds across profiles. A single-reviewer exception is separately authorized and is never panel coverage.
3. Use the coordinator's bounded panel runner. It starts at most three seats at once, with the gate-bearing seat in the first group. Keep one attempt per seat. By default all seven are primary. Only an explicit owner budget can hold seats in reserve for failed reviews in this same round.
4. Preserve the raw answers in the private coordinator and summarize only from admitted completed responses. Keep explicit disagreements distinct from missing or uncertain input.

Set `panel_minimum` in the project's review tool settings for a stricter quorum (3 to 7, default 3). Bind the minimum and any ordered alternates to the packet grant as described in the shared review helper. Preserve valid objections. An alternate cannot stand in for the independent gate seat. If the instrument cannot replace a failed seat before sealing, report that limitation and keep the round intact.

## Supply an independent gate answer

The local preparation and gate commands require a separately authorized
coordinator round produced by a qualified runner. Follow the shared [review helper](${CLAUDE_PLUGIN_ROOT}/skills/process-phase/references/review-tool.md)
in the milestone workflow. Prepare the canonical brief with `panel-prepare`.
After a Full round, use `panel-gate` from the same project and with the
same brief, pinned refs and approved digest. The driving harness determines
the independent gate seat. Use Light for advisory reviews.

For a selected plan review one Full panel consumes one round. Keep the
numbered plan folder and bind `panel-round.json` to the actual round ID and
packet SHA-256. Preserve each original Seat and Id in the ledger even when
the synthesis groups reports. Transport permission cannot extend the plan
budget. Keep the different-harness gate seat and all roster outcomes.

## Synthesize

Prepare a JSON array of comparisons, each with an `id`, a `claim`, and `citations`. Each citation names a `seat`, the answer's `sha256`, a verbatim `quote`, and `stance` of `support` or `refute`. Set `unresolved` on ambiguous groupings. Run the shared helper's local validation command:

```bash
python3 ${CLAUDE_PLUGIN_ROOT}/skills/process-phase/scripts/review_tool.py panel-synthesis --round-id ROUND --clusters CLAIMS.json
```

Resolve the script path relative to the installed skill directory. Configure the authoritative `panel_coordinator` in the project's review helper settings. The command reads that coordinator directly. Report transport successes, valid reviews, quorum and verdicts separately. The synthesis is advisory. A missing or held gate-bearing answer leaves the caller's gate pending. Never submit a review to an external service without the corresponding posting authorization.
