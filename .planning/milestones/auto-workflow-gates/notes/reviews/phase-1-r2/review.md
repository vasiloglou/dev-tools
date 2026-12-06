I reviewed the phase-1 diff (`fb35f01` → `53bf350`) against the r2 brief. **Verdict: approve.** The round-1 blocker is fixed, and nothing I found leads to an unauthorized action, a missing required hold, or a repeated prompt. Two hardening findings remain, and both fail closed.

All 17 file hashes in the brief match, and `git diff fb35f01 53bf350` hashes to the brief's `diff.patch` value (`4b48a571…`), so I read the bytes the brief names. The review was read-only: I edited nothing.

## Findings

**F1 — hardening (moderate release impact). Resume in a new session can never use the owner's earlier external-action choices.** `skills/milestone/process-phase/SKILL.md:91-95` (the plugin copy has the same text).
- **What's wrong:** on resume, a choice counts only if it can be checked against "the owner's message in the chat or an owner-authenticated handoff containing that message". Nothing in the repository makes a handoff "owner-authenticated": `skills/dev-handoff` and `skills/dev-takeover` have no such idea, and their notes are written by the agent. So in a new session the chat lacks the original message, the handoff can't qualify, and the rule falls through to "continue local-only".
- **What someone would see:** this milestone's own `notes/auto-intake.md` reads "Owner instruction in this chat: 'Use Claude and run through local milestone close.'" If you resume `process-milestone auto-workflow-gates auto=true` in a fresh session, the agent will:
  - treat the Claude grant as unverifiable and run local-only;
  - mark the required close review blocked;
  - not ask you, because resume doesn't re-run intake.
- **Spec impact:** the case "Direct phase, then nested or resumed phase — reuse … latest owner decision" holds only within one chat session.
- **It fails safe:** no unauthorized action happens. Restating the grant unblocks it, since "Only a new owner instruction can expand the grant". `docs/milestone.html` promises "including on resume" for workflow gates, but doesn't tell you that external choices must be restated after a session break.
- **Second problem:** "fresh auto run" (:80) is never defined against "resume" (:91). A new-session `… auto=true` on a milestone that already has `notes/auto-intake.md` fits both. Read as fresh, it offers a second bundled intake. Read as resume, it goes silently local-only.
- **Reproduced by reading only.** Fix: say what makes a source verifiable across sessions (or that none does, and the owner must restate), and say that an existing intake file makes a run a resume.

**F2 — hardening (low release impact). A linked reference still says the opposite of auto mode.** `skills/milestone/process-phase/references/agent-delegation.md:27-29` (unchanged).
- **What's wrong:** it still says "The go-ahead is asked once, when the phase is invoked … `auto=true` delegates approval rulings, not this spend." The intake clause "including prompts in linked references" (`SKILL.md:99`) overrides it.
- **What someone would see:** nothing, if the agent reads `SKILL.md` first. The risk is an agent that follows the step 0 link (`SKILL.md:159-162`) and acts on the reference alone: it would ask once per nested phase.
- **Status:** the r1 ledger (F5) kept this file deliberately. The conflict is settled by precedence, not by the reference's own words.
- **Read only.**

**F3 — style.** `process-phase/SKILL.md:13-14` and `process-milestone/SKILL.md:13-14`: "In auto mode on exit 3, follow the selected limits, otherwise keep the installed version…". In auto mode the probe only runs when maintenance was selected, so the "otherwise" branch can only mean "the selected limits don't cover this update". Saying that outright would remove the doubt. No observable consequence.

**F4 — style.** `milestone-record-format.md:18` still says "a separate stop is owed" when a selected gate exited non-zero. With auto, that stop becomes the status entry in `notes/auto-intake.md` and a completion record left pending. It is consistent in practice, but the reference doesn't say so.

## What I checked and found true

- **Manual guard (r1 F1):** fixed. `process-milestone/SKILL.md:139-142` says "In every mode, never push directly to main or merge without explicit owner authorization for that action", alongside the scoped push/PR rule. `docs/milestone.html:81` says auto alone gives no permission to publish or merge.
- **External scope:**
  - The intake (:80-86) needs explicit owner authorization; a project default only suggests an instrument.
  - An unanswered intake grants nothing, and omitted optional actions stay off.
  - Paid calls, publication and merge remain excluded (`process-milestone:59-61`, `process-phase:128-132`).
  - A missing required instrument after intake is reported as blocked (`process-milestone:107-108`).
- **Blocked-status home (r1 F3):** fixed. Status entries go in `notes/auto-intake.md`, naming the gate, the failure and the evidence needed, and are read on takeover.
- **Skipped coder maintenance (r1 F4):**
  - Intake is resolved before the probe, and the probe is skipped in auto mode unless maintenance was selected.
  - Nested phases reuse the choice and result, so the network probes no longer repeat per phase.
  - No owner answer stamp is fabricated.
  - Manual mode keeps the ask and the `--answered` stamp.
- **The no-repeat contract**, walked by reading the shipped text:

| Scenario | Result |
|---|---|
| Fresh auto run, Claude selected | Holds |
| Local-only, but a reviewer is required | Holds: the gate is reported blocked |
| No choice made yet | Holds: one bundled intake |
| Direct phase | Holds: it ends with that phase |
| Nested phase | Holds: it inherits the milestone's intake |
| Resume in the same session | Holds |
| Resume in a new session | Fails closed: see F1 |
| Legacy resume | Holds: local-only, as the spec says |
| Manual run | Holds: the stop rows (:50-51), :126 and :240 are kept |
| Required gate fails | Holds: a status entry, the record left pending, no prompt |
| Owner revokes | Holds: :91 |

- **Step headings and marks (r1 F7):** the Step 1 heading, the Step 2 opening, the owner-or-delegated mark (:229) and the closing rule (:240-241) are all scoped by mode.
- **Source and plugin copies:** the `## Auto intake` sections are identical once the path prefixes are normalized (`diff` was empty).
- **Delivery:** `python3 devtools/build_plugins.py --check` exited 0. Both manifests and `PLUGIN_VERSION` read 0.1.52.
- **Focused tests:** `uv run --no-project --with pytest python -m pytest -p no:cacheprovider tests/test_plugins.py tests/test_coders.py -q` exited 0 (129 passed).
- **Code fitted to its examples:** the diff adds or changes no code, regular expressions, splits or matchers. It is prose, version strings, one HTML paragraph and review artifacts, so there was no matcher to try.

## What I could not check

- I didn't run the full suite; the spec schedules it for the local close.
- I didn't run `reach_gate.py phase` or `check.py --staged`; those are the driver's gates.
- I didn't run the `coders` probe live, because it makes network calls.
- All scenarios were walked by reading only. No agent was run under the shipped skills, so how an agent actually resolves "fresh vs resume" (F1) is inferred from the text.

VERDICT: APPROVE
