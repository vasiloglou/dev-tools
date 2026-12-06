I approve the delta. It introduces no concrete blocker; I found one hardening item and two style notes, none of which leads to an action the owner didn't authorize. I only read and ran checks; nothing was edited.

**Bytes:** all 11 file hashes in the brief match. `git diff 53bf350 HEAD` is byte-identical to `phase-1-r3/diff.patch`, and HEAD is `5460d7b5144…`. The working tree's only change is the untracked `phase-1-r3/` folder.

The delta to shipped files is small:
- **Both copies of `process-phase/SKILL.md`, `## Auto intake`:** the opening now says what makes a run a resume. "Before a fresh auto run, resolve…" is replaced by "An existing intake for that scope, or evidence the scoped run already started, makes this a resume. Use the resume rule below even in a new chat. For a fresh scope, take intake once."
- **`docs/milestone.html`, one line:** in a new chat that cannot verify earlier external choices, work resumes local-only, and the owner can restate those choices to restore them.
- **Everything else:** review artifacts and `close-sweep.md`.

## 1. Findings

**F1 — hardening (fails closed, not a blocker). The phrase "evidence the scoped run already started" can also cover earlier manual work.**
- **Where:** `skills/milestone/process-phase/SKILL.md:81-82`, with the same text at `plugins/dvt-milestone/skills/process-phase/SKILL.md:83-84`.
- **What's wrong:** the clause doesn't say "auto run". Take a milestone whose phase 1 was run manually (`auto=false`), so it has phase records but no `notes/auto-intake.md`. The owner then invokes `process-milestone M auto=true` for the first time. Under the new text this can read as a resume, not a fresh scope.
- **What someone would see:**
  - The resume rule finds no verifiable prior external choice, so the run goes local-only.
  - The owner is not offered the bundled intake.
  - Any required review gate is reported blocked.
- **Why it isn't a blocker:** nothing unauthorized happens. The fix is the remedy the docs now state: restate the choices ("Only a new owner instruction can expand the grant"; `docs/milestone.html:82`). The cost is a lost prompt and a blocked gate the owner has to notice, not a security or authorization gap.
- **Reproduced:** by reading only; no agent was run under the skill.
- **Suggested wording:** "evidence that an auto run for that scope already started", or say outright that earlier manual activity does not make it a resume.

**F2 — style.** The new line uses a curly apostrophe ("owner’s"), while most of the file uses ASCII ("owner's" at lines 16–17 and in the next paragraph). Line 94 already used the curly form before this delta. No observable consequence.

**F3 — style.** "Use the resume rule below even in a new chat" points to a rule that is never named; the reader has to find the "On handoff or resume…" sentence (lines 93–97). It is clear enough in context. No observable consequence.

## 2. What I checked and found true

- **The new wording settles round 2's F1 second part (fresh versus resume).** An existing `notes/auto-intake.md` for the scope now makes the run a resume. A new chat follows the resume rule rather than taking a second intake, so the ambiguity round 2 named is gone.
- **The fallback still works:** with no verifiable prior choice the run continues local-only, and an agent-written note or a commit alone grants nothing.
- **Scope boundaries are unchanged and still consistent:**
  - A milestone intake covers its nested phases.
  - A direct phase intake ends with that phase.
  - A new, wider invocation gets its own intake, so a direct phase-1 intake followed by `process-milestone … auto=true` stays fresh.
  - This matches `process-milestone/SKILL.md:48` ("complete the auto intake once for the named milestone").
- **The docs line matches the skill:** a new chat goes local-only, restating restores the choices, and "including on resume" for workflow gates is unchanged.
- **This milestone's own intake:** `notes/auto-intake.md` is the record a new-chat resume would find. Under the new text that resume goes local-only and reports the close review blocked until the owner restates the Claude grant. That is consistent with `close-sweep.md`'s closing paragraph.
- **Source and plugin copies:** the `## Auto intake` sections are identical (`diff` was empty).
- **Gates:**
  - `python3 devtools/build_plugins.py --check` exited 0.
  - `uv run --no-project --with pytest python -m pytest -p no:cacheprovider tests/test_plugins.py -q` exited 0 (26 passed).
  - `devtools/PLUGIN_VERSION` reads 0.1.52, already bumped earlier in this milestone, so this change needs no further bump.
- **`close-sweep.md`:** consistent with the shipped text on every row I compared (delegation, reviewer authorization, revocation, the local-only fallback, release 0.1.52 kept local). The shared-reference note matches round 2's F2 deferral.
- **Code fitted to its examples:** the delta adds no code, regular expression, split, slice or matcher; it is prose, one HTML line and review artifacts. There was no matcher to try.

## 3. What I could not check

- I didn't run the full suite; the spec schedules it for the local close.
- I didn't run the driver's own gates (`reach_gate.py`, `check.py --staged`).
- The fresh-versus-resume scenarios, including F1's manual-then-auto case, were walked by reading only. No agent was run under the shipped skill.

VERDICT: APPROVE
