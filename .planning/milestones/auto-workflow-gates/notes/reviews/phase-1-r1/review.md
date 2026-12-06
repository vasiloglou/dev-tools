I've reviewed the phase-1 diff (`fb35f01` → `cc63948`) against the brief. My verdict is **changes requested**: the rewritten PR paragraph drops two safety rules, and the resume rule is ambiguous enough that two agents could act in opposite ways.

All 11 file hashes match the brief, and `git diff fb35f01 cc63948` hashes to the same value as `diff.patch`, so I read the bytes the brief names. This was a read-only review: I edited and created nothing.

## Findings

**F1 — blocking.** `skills/milestone/process-milestone/SKILL.md:137-139` (and the plugin copy at :141-143).
- **What's wrong:** the old text said "never push directly to main or merge without explicit owner authorization". The new text says only "Push, open or update a PR only when the owner authorized that action for this scope." The words "push directly to main" now appear nowhere under `skills/milestone/` (grep). Merge is still forbidden in auto mode (line 59, "…or PR merge"), but in manual mode the skill no longer says anything about merging.
- **What someone would see:** in a project that takes this shared skill, a manual run whose owner authorized "push" has nothing telling it not to push to `main`, and nothing in the skill stops a manual merge. The rewrite was meant to make external actions depend on the intake, but it removed a guard that applies in every mode. The spec's case "Manual invocation: preserve existing owner gates" fails for this guard.
- **Reproduced by reading only.** Fix: keep "never push directly to main or merge without explicit owner authorization" next to the new sentence.

**F2 — hardening.** `skills/milestone/process-phase/SKILL.md:89-92`.
- **What's wrong:** on resume the agent should "use the latest applicable decision traceable to the owner's authorization", but "Unverified notes cannot grant permission". The only place the decision is stored is `notes/auto-intake.md`, which the agent writes itself. Nothing says what makes that file verified: a commit, a quote of the owner, or something else.
- **What someone would see:** a reader who treats the file as an unverified note resumes every time with only local actions allowed, and drops reviewers the owner chose. That breaks the spec's case "Direct phase, then nested or resumed phase: reuse…". A reader who trusts the file lets an agent-written note grant permission. Both readings fit the text.
- **Reproduced by reading only.** Fix: name what counts as verification, for example the file's entry quoting the owner's instruction, committed at or before the delegated ruling.

**F3 — hardening.** `skills/milestone/process-phase/SKILL.md:98-100`.
- **What's wrong:** an unmet prerequisite or a gate that still fails goes "in a working status note", but no path or format is given anywhere (grep, allowing for the line wrap). Meanwhile `process-milestone` builds its readiness table "from records" (:82-86), and this note is not a record.
- **What someone would see:** after a hand-off or resume, the blocked-gate report can't be found reliably. The next session may run the failing gate again, or miss that the phase is blocked.
- **Reproduced by reading only.** Fix: name the file, for example `notes/phase-N-status.md`, or point to the hand-off note.

**F4 — hardening.** The `coders` paragraph at `process-phase/SKILL.md:10-16`, repeated at `process-milestone/SKILL.md:10-16`.
- **What's wrong:** in auto mode with no maintenance choice, no answer stamp is written. That's correct, but the retained sentence "A nested phase uses the same answer stamp" now points to a stamp that doesn't exist.
- **What someone would see:** `coders_tool.py:619-655` returns early only when a stamp exists, so every nested phase and every resume runs `<tool> --version` and `npm view …` again and gets exit 3 again. These network probes repeat silently on each phase.
- **Also:** the probe sits at "start of work", which comes before the intake's "before any external action".
- **Reproduced by reading the code;** I did not run the probe.

**F5 — hardening.** `skills/milestone/process-phase/references/agent-delegation.md:25-31` (unchanged text).
- **What's wrong:** it still says the go-ahead for helper agents "is asked once, when the phase is invoked … `auto=true` delegates approval rulings, not this spend." In an auto milestone that means one question per nested phase. The intake's catch-all "including prompts in linked references" (`SKILL.md:96`) overrides it, so the reference and the skill now disagree.
- **Read only.** Fix: add one clause there pointing to the auto intake.

**F6 — completeness.** `docs/milestone.html:25-31`.
- **What's wrong:** the bullet "It does not skip a required review, invent a result, authorize paid calls, publish, or merge" was removed. The skill still enforces all of these (`process-milestone:57-59`, `process-phase:124-126`).
- **What someone would see:** the public page now invites the owner to "choose any external actions you want" and no longer says that merging and publishing stay with them.

**F7 — style (no observable consequence).**
- The retained heading `## Step 1 — The spec note, then STOP` (`process-phase:162`) still says STOP unconditionally.
- Step 2 item 3 still requires "an owner mark" (:224), where auto mode needs the delegated mark.
- `milestone-record-format.md:18` still says "a separate stop is owed" when a gate exits non-zero.
- Each is covered by line 121 or the intake's override, but a reader landing on that text alone sees an unconditional stop.

## Scenario walkthrough (read against the installed text)

| Scenario | Result |
|---|---|
| Fresh auto run, Claude selected | Holds: one intake (`process-milestone:46-47`), phases inherit it, delegated rulings, the chosen reviewer used within its limits, PR only if authorized. |
| Fresh auto run, local only, reviewer required | Holds: gate reported blocked, independent work continues (`process-milestone:105-106`, `process-phase:98-100`). Where the report goes is F3. |
| No choices made yet | Holds: at most one bundled intake with a local-only option; nothing granted while unanswered; omitted optional actions stay off. |
| Direct phase, then nested | Holds: a direct-phase intake ends with that phase; a wider invocation gets its own intake. Matches the spec's final amendments. |
| Resume, including legacy resume | Ambiguous (F2). |
| Coder maintenance due, no choice | No fabricated stamp: holds. Repeated probing: F4. |
| Manual run | Phase gates hold (table rows 1–2, :121, :235). The push and merge guards regress (F1). |
| Required gate fails | Holds: diagnose, retry in scope, record left pending, no approval prompt. The reference text conflicts (F7). |
| Owner revokes | Holds: honoured immediately and appended to the intake file (:88-89). |

## Refactoring assessment

- **Good reuse:** the intake has one home (`process-phase#auto-intake`), `process-milestone` links to it, and the plugin builder delivers both copies.
- **Duplicated now:** the intake's last paragraph (:95-102) repeats :121-127 ("technical refusal… continue independent… report unmet prerequisite"). Merging them into one paragraph loses nothing. `process-milestone:57-59` repeats the same list of things auto does not authorize.
- **Duplicated before this change:** the `coders` start-of-work paragraph appears word for word in both skills and has now grown by three lines. It could live in one place.
- **Nothing to remove** beyond these merges.

## What I checked and found true

- The patch and every file in the brief match their hashes.
- `python3 devtools/build_plugins.py --check` exited 0.
- `uv run --no-project --with pytest python -m pytest tests/test_plugins.py tests/test_coders.py -q` exited 0 (129 passed).
- The anchor `#auto-intake` matches the heading `## Auto intake`, and the plugin copy uses the same relative link.
- The intake text is identical in the source and plugin copies.
- Both plugin versions are bumped to 0.1.52.
- **Code fitted to its examples:** the change adds or edits no code, regular expressions, splits or matchers; it is prose, a version string and an HTML paragraph. I tried no matcher because none exists.

## What I could not check

- I did not run the full test suite; the spec schedules it at milestone close.
- I did not run `reach_gate.py phase` or `check.py --staged`; those are the driver's gates.
- I did not run the `coders` probe live, because it makes network calls; F4 comes from reading the code.
- The scenarios were walked by reading only. No agent was run under these skills.

The full review text below ends with the brief's required last line.

VERDICT: CHANGES_REQUESTED
