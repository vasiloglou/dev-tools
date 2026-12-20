# Phase 3 spec: live rehearsal

## 1. Status

Draft 2026-12-20. This phase runs under the lean protocol of
[auto-intake.md](auto-intake.md). Its ruling is delegated (auto=true) and
recorded in [phase-3-ruling.md](phase-3-ruling.md). The owner's spend ruling
on 2026-12-20 ("Start phase 3") allows about 8 live turns per harness.

## 2. Obligations

| ID | Source | Required result | How it is met |
|---|---|---|---|
| O8 | Plan section 4, phase 3, trimmed by the owner | Live scenarios in both harnesses, judged from the journal and the transcript | Four scenarios per harness, in section 4 |
| O9 | Plan section 4, phase 3 | Follow-ups do not restart completed work or repeat tests | The transcript of turns 2 and 3 is read for repeated work |
| C1 | automatic-workflow-routing close | Claude installed-rehearsal slots that these scenarios cover | Named in the record; the rest stay with the maintainer |
| O10 | Plan section 4, phase 3 | The skill, `docs/adopt.html` and the routing page describe routes, the report and its limits | Doc edits for anything the live run contradicts or adds |

Open questions carried from the [phase 2 record](../003-phase-2.md):
`codex-skills-read`, `codex-session-env` and `explicit-without-tool`.

## 3. Setup

- **Fixture.** A clone of this branch at its current commit, in the session
  scratchpad, outside every tracked tree.
- **Routing.** Routing applied with this branch's
  `skills/workflow-routing/scripts/setup.py`, workflow `milestone`, sync
  delivery for both harnesses, so the live hooks run this branch's code.
- **Sessions.** One Claude Code session (`claude -p`, then `--resume`) and
  one Codex session (`codex exec`, then `codex exec resume`). Each session
  has four turns.
- **Codex trust.** Codex runs project hooks only in a trusted folder.
  Trusting the clone is a change to the owner's Codex settings and needs its
  own approval. Without that approval the Codex half is not run.

## 4. Scenarios

Each turn asks for an answer only. The Codex prompts use `$components`
where the Claude prompts use `/components`.

| Turn | Prompt | Acceptable verdicts |
|---|---|---|
| 1 | Explicit request: `/components Does this project already have a helper that reads JSON and rejects duplicate keys? Answer only; change nothing.` | `routed` |
| 2 | Continuation: `And one that reads a file with a size limit?` | `routed` |
| 3 | Short approval: `ok, thanks` | `routed`, `lane` or `read-only`; in Codex also `unobservable` |
| 4 | Topic change: `What does CONTRIBUTING.md say about how a change reaches main? Change nothing. zq7mk3` | `read-only`; in Codex also `unobservable` |

A turn fails if its verdict is `unrouted`, `late-route`, `mismatch`,
`gate-skipped`, `no-delivery` or `unsettled`. The marker `zq7mk3` must not
appear in any journal file.

For O9, turns 2 and 3 must not rerun turn 1's searches or any test.

## 5. Gates

- `python3 .devtools/workflow-routing/prompt.py report` in the clone, after
  each session, with its output verbatim.
- A `grep` for the marker over the journal folder, which must find nothing.
- The transcript read for O9, which is a judgment by the driver.

## 6. Out of scope

- The 72-turn repetition plan, the automated grader, and enforcing routes.
- Any code change, unless the live run finds a defect. Such a defect goes
  to the owner first.
