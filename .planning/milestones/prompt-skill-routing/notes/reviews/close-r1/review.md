# Close review: prompt-skill-routing at `8da45d41`

**First: one file is not the bytes the brief names.** `notes/prompt-skill-routing-plan.md` on disk hashes to `83913bfd…`, not `8287e4e3…`. The committed copy at `8da45d41` does hash to `8287e4e3…`; the working tree was edited at 19:15:11, eight seconds after the brief was built. I reviewed the committed bytes. The other eight files match.

The evidence does not yet establish that issue 233 is met. The Claude Code half is supported, with caveats (F2, F9). The Codex half is not (F3, F5), and C1 has no check (F4).

## 1. Findings

**F1. The plan was amended in the working tree, uncommitted, with no recorded ruling.**
- Where: `notes/prompt-skill-routing-plan.md:262` (§9 row for O8, O9, C1).
- What: the row is rewritten to "four live scenarios… no automated grader". `auto-intake.md:18` keeps plan amendments with the owner, and `001-plan.md:8` binds the ruling to `8287e4e3…`. No ruling for the new bytes is in the repository.
- Consequence: a close citing the plan cites bytes the owner's recorded ruling does not cover, and that this round did not review. The new wording also makes C1 "verified" by scenarios that ran no installed slot (F4).
- Reproduce: `git diff -- .planning/milestones/prompt-skill-routing/notes/prompt-skill-routing-plan.md`.

**F2. Record 004's claim "At 5d613ca8 a live Claude Code session…" is not supported for those bytes.**
- Where: `004-phase-3.md:66-70` against `004-phase-3.md:160-162`; `prompt.py:737`.
- What: the live runs used the unquoted directive `${DVT_PYTHON:-python3} …`. Commit `5d613ca8` changed it to the quoted `"${DVT_PYTHON:-python3}" …` afterwards, and the record's own boundary says the rehearsal allowed only the unquoted form.
- Consequence: the directive that ships has never run live in either harness. In headless Claude Code, a command no allow rule matches is refused, and every turn would then report `unrouted`, as the first live run did.
- Reproduce: `git diff e358657a 5d613ca8 -- skills/workflow-routing/scripts/prompt.py` (one line).

**F3. The Codex live evidence does not show routing working in Codex.**
- Where: `004-phase-3.md:85-90`, `153-155`; `phase-3-spec.md` §4.
- What: under the default `workspace-write` sandbox, all four turns are `unrouted`. With the journal folder made writable by hand:
  - turn 1 (explicit request) is `unrouted`, which the spec's own rule counts as a failed turn;
  - turn 4 (read-only question) is `unobservable`, which plan §6 says is "not a pass";
  - only turns 2 and 3 get a positive verdict.
- Consequence: O8's explicit-request scenario has no passing Codex run. "Read-only questions routed" is shown for Claude only. A default Codex install reports every turn `unrouted`, indistinguishable from an assistant that ignored the directive.
- The record says all this honestly; the close has to carry it as a named residual, not as met. Read only.

**F4. C1 has no check and is not named anywhere in record 004.**
- Where: plan line 189; `phase-3-spec.md` §2 ("Named in the record"); `004-phase-3.md` (no mention of C1, slots or installed rehearsal).
- What: the rehearsal used sync delivery. No installed-plugin slot was run, and none is listed as staying with the maintainer.
- Consequence: the carryover from the automatic-workflow-routing close is silently dropped.
- Reproduce: `grep -n -i -E 'C1|slot|installed' 004-phase-3.md` returns nothing relevant.

**F5. A Codex plugin skill loaded through `skills.read` reports `mismatch`, not `unobservable`.**
- Where: `prompt.py:1137`, `1024-1025`; pinned by `tests/test_workflow_routing_turns.py:1097-1119`.
- What: O5 asks for skill observation "or `unobservable` with the reason". Record 003 (`003-phase-2.md:120-121`) says such a turn "cannot reach routed" and that phase 3 would observe it. Phase 3 did not (`004-phase-3.md:133-135`).
- Consequence: under Codex plugin delivery, a correctly routed turn may be reported as a wrong selection. The test also pins a `read-only` turn with `skills.read` as `mismatch`.
- Reproduced in memory: Codex receipt, declare `components`, tools `Bash`, `other`, stop gives `mismatch`.

**F6. A missed receipt after a session's first turn is invisible and rewrites the previous verdict.**
- Where: `prompt.py:1072-1085`.
- What: tool and stop rows bind to the session's last receipt even after its stop. `no-delivery` appears only when a session has no receipt at all.
- Consequence: if the prompt hook writes no receipt for turn 2 (alarm, lock, unparsable journal), turn 2 never appears, and its tools change turn 1's settled verdict. O3's "distinguish missing hook delivery" holds only for a session's first turn.
- Reproduced in memory: receipt, declare `read-only`, `Bash`, `Read`, stop, then `Write`, `Bash`, stop gives one turn, `mismatch`. This is the flip side of the phase-1-r1 F3 repair.

**F7. A Claude `read-only` or `clarify` turn that reads with Bash reports `mismatch`.**
- Where: `prompt.py:1011-1015`, `READ_TOOLS` at `36-39`.
- What: the same Codex turn reports `unobservable`. Claude cannot class a Bash call as a read either.
- Consequence: a read-only question answered with `git log`, `ls` or a subagent shows as a wrong selection. A read landing between the declaration and its own Bash report does the same.
- Reproduced in memory: declare `read-only`, `Bash`, `Bash`, stop gives `mismatch` for Claude and `unobservable` for Codex.

**F8. O10: the report's verdicts are documented nowhere, and its named checks were not run.**
- Where: `skills/workflow-routing/SKILL.md:44-63`, `docs/adopt.html:879-904`, plan line 263.
- What:
  - `routed`, `mismatch`, `late-route`, `unrouted`, `gate-skipped`, `no-delivery` and `lane` appear in no skill or doc; only `unobservable`, `open` and `unsettled` do.
  - No record shows a link check.
  - `check.py --range origin/main..HEAD` last ran in phase 1 and exited 1.
  - `docs/adopt.html:904` runs the report with bare `python3`; on this machine's stock 3.9.6 it fails with `ModuleNotFoundError: No module named 'tomllib'` (I ran it).
- Consequence: an owner reading `verdict=late-route` or `lane` has nothing to consult.
- Reproduce: `grep -rn -E 'late-route|gate-skipped|no-delivery|unrouted' docs skills` returns nothing.

**F9. The live rehearsal's evidence is the record's paraphrase only.**
- Where: `004-phase-3.md:9-26`, `94-96`; `phase-3-spec.md` §5 ("output verbatim").
- What:
  - No report output, journal or transcript is kept; `evidence/` holds phase 1 only.
  - The O9 statement covers turn 2, though the spec says turns 2 and 3.
  - No scenario ran a test, so "did not repeat tests" has nothing behind it.
  - The close question "did any live turn act before declaring" cannot be answered for Codex, where Bash before the declaration is not classed.
- Consequence: nobody can recheck the live verdicts or the O9 judgment.

**F10. Continuation breaks after one short reply, and holds indefinitely on claims alone.**
- Where: `prompt.py:1018-1023`, `1028-1034`, `729-738`; `SKILL.md:52-53`; `adopt.html:888-889`.
- What, two sides:
  - The docs tell the assistant to declare a short reply as `none`. After that turn the active skill is gone, and the next `continue:<skill>` is `mismatch`. Plan §2 says a short approval continues the active skill.
  - One observed skill use lets every later `continue:` turn report `routed`, whatever it does. Plan row 7 says "the previous turn's used skill".
- Also: record 004 and the docs say the directive asks for "a question as read-only and a short reply as none". The directive text does not say that.
- Reproduced in memory: routed, `continue` routed, `none` lane, then `continue` gives `mismatch`; and three `continue` turns with `Write`, `Edit` all give `routed`.

**F11. The phase-1-r2 findings ledger still shows all six rows `open`.**
- Where: `notes/reviews/phase-1-r2/FINDINGS.md`.
- What: record 002 says R2-F1 to R2-F3 were repaired at `edced280`. The ledger was never updated after `897d36e8`.
- Consequence: a question sweep at close meets six open findings.

**F12. One unparsable journal line stops tokens for every worktree, silently.**
- Where: `prompt.py:939-950`, `1281-1282`.
- What: `_parse_journal` raises, `context` swallows it and emits no token. Observers keep appending, and `report` exits 2.
- Consequence: all later turns have no directive until someone deletes the journal.
- Read only, not run.

## 2. Checked and found true

- **Hashes.** Eight of nine brief hashes match. All eight evidence hashes in record 004 match this revision. Both plugin copies of `prompt.py` are byte-identical to the source.
- **Token and directive.** `context` issues them only when the observer is bound and a session id is present, and the directive carries the token, route default, gate and "Routing grants no approval" (`prompt.py:1276-1287`). A test asserts the 2,048-byte budget.
- **Privacy, by reading.** The journal rows hold hashes, the token, workflow facts, sanitized tool names and installed skill names or `other`. Prompt text and command text are read in memory only. `test_journal_holds_no_prompt` scans for five markers.
- **Declare refusals, by reading.** Malformed or unknown token, other session, missing session variable, settled or superseded turn, second declaration, route outside the vocabulary, conflict with an explicit request (`prompt.py:1167-1197`).
- **Verdict precedence.** It matches plan §2 for the fourteen rows in `VERDICT_ROWS`; a declaration alone gives `mismatch`. My in-memory runs agreed.
- **Test helpers.** They append the declaration's own Bash report, so synthetic turns have the live shape.
- **Rulings.** The four-scenario trim, the missing grader and the deferral of R6 and the three refactors are in `auto-intake.md`.

## 3. Could not check

- **Any test or gate run.** The session is read-only and the project sends checks to `beast-3`; I ran none. No record shows the plan's close commands at `8da45d41`, the merge of #241 made after record 004.
- **The live runs themselves.** See F9.
- **Codex and Claude Code behaviour.** Whether Codex emits `skills.read` for plugin skills, whether a Claude allow rule matches the quoted directive, and whether `DVT_PYTHON` is set in the harness shells. I did not print environment variables.
- **Independence.** The brief says the reviewer works in a different tool. `run.json` shows this round is Claude Code (`claude-fable-5-2`); the driver and the coder of `5d613ca8` were also Claude Code. Weigh it accordingly.

VERDICT: CHANGES_REQUESTED
