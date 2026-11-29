I reviewed phase 4 (46a6835 to a1e70e5) and my verdict is **changes requested**. All 24 SHA-256 values match the brief.

The code behind P4.1 to P4.9 does what the plan says. The phase workflow guidance does not. A supervisor who follows `implement.md` §2.6 as written can end up with a task the close check refuses, with no documented way to make it pass (F1, F2).

I stayed read-only, as plan mode requires. I ran no pytest and built no throwaway Git repositories. I reproduced the findings by loading `coders_tool.py` in memory with a stubbed `git()` that returns fixed log output. I put a short summary in the plan file; the full review is below.

## 1. Findings

**F1 (blocking for the phase workflow).** Locations: `skills/phase/process-phase/references/implement.md:188`, against `skills/coders/scripts/coders_tool.py:770`.
- **What is wrong:** §2.6 still tells the supervisor to stamp its own edits with `stamp --tool TOOL --model MODEL`. The coders skill (`skills/coders/SKILL.md:67`) asks for "one author trailer per contributing coder". But the supervisor never writes a round row for its own edits: §2.3 asks for a row only for each coder round.
- **What `check_round_commits` does:** it requires the commit's set of coders to equal the coders of the kept rows, exactly.
- **What someone would see:** if the supervisor touches up a coder's kept work, the commit carries `Coded-By: codex/m` and `Coded-By: claude/opus`, and `check --phase-dir` exits 1 at close with `04-01-T1 requires one Task trailer and coders codex/m`.
- **The only ways to pass:**
  - leave the supervisor's trailer off, which breaks the attribution rule;
  - write a round row for work that never went through the scope gate, which no guidance describes.
- **Reproduced in memory:** one row (`codex/m`, round 1, accepted, kept) and one commit with the two Coded-By trailers above. Output: `[{'commit': 'phase', 'subject': '04-01-T1', 'why': '04-01-T1 requires one Task trailer and coders codex/m', ...}]`.
- **Fix:** either the guidance records a kept row for supervisor edits, or the check allows extra Coded-By trailers beyond the kept coders. The second weakens the P4.8 refusal only for the supervisor's own coder.

**F2 (blocking for the phase workflow).** Location: `skills/coders/scripts/coders_tool.py:764-765`.
- **What is wrong:** a task whose coder rounds were all discarded expects exactly 0 commits with its `Task:` trailer.
- **Scenario:** a coder fails and its round is discarded, then the supervisor finishes the task itself and commits it with the `stamp --task` trailer, as §2.6 instructs.
- **What someone would see:** the close check refuses with `1 commits for 04-01-T1, expected 0`.
- **Is it required?** P4.9 only asks to refuse a missing commit or a duplicate. Refusing a commit for a task with no kept rows goes beyond both the spec ("each task with kept primary work resolves to exactly one…") and the plan.
- **Reproduced in memory:** one row (`codex/m`, test-failed, discarded) and one commit with `Task: 04-01-T1` and `Coded-By: claude/opus`. Output is the refusal quoted above.

**F3 (style, no observable consequence in the documented workflow).** Location: `coders_tool.py`, `read_rounds`.
- A blank or trailing empty line in `coders-rounds.jsonl` makes every `report` and `check` exit 2.
- The tool never writes such a line, so this matters only after a hand edit or a merge.

## 2. What I checked and found true

**Claim C1:**
- Round identity is the key `(task, run, round)`, and a trial's run must be `trial/` plus its coder. A primary round 1 and two trial round 1s of the same task coexist. A trial of the same coder as the primary (`trial/codex/m`) gets its own key.
- `--replace` changes only the key it names.
- Trial rows cannot be kept, and the report and the check both ignore them.
- Writes take a lock in the Git common directory, so worktrees share it. Each write reads, updates and replaces the whole file atomically.

**The task join:**
- It reads all history reachable from HEAD, independently of `--base`.
- After a cherry-pick there is still exactly one reachable commit. The same holds with `cherry-pick -x`: I put the `(cherry picked from commit …)` line in the trailer block and the check still returned no refusals.
- A commit with two `Task:` trailers, or one naming only the second coder (P4.8), is refused. So are a missing commit and two reachable commits (P4.9).
- Attributes such as `; effort=high` are normalised before coders are compared.

**The report:**
- P4.2: a task accepted on round 2 by the same coder shows as 1 task, 2 rounds, rounds per task 2/1 and first-round acceptance 0/1.
- Only round 1's coder gets the first-round opportunity.
- Every rate carries its numerator and denominator, and an empty denominator prints `undefined`.
- A run's outcome is its highest-numbered round.
- With no ledger file there is no `rounds` key (P4.5).

**Validation (P4.4 and the schema):**
- An unknown version is named and the command exits 2.
- `round=True`, `added=1.0`, a coder with attributes and a task id containing a newline are all refused.
- Scope exit and outcome must agree (nonzero exit if and only if scope-refused).

**Standing check, matchers I tried:**
- `TASK_ID`: a flat-token grammar, used with `fullmatch`. I tried `"04-01-T1\n"` and it was refused.
- Trailer parsing reuses the existing `trailer_fields` reader under `trailer.separators=:`, so there is no second matcher.
- I found no pattern run over the tool's own rendered output.

**Copies and docs:**
- The three `coders_tool.py` copies are identical, and so are the two `codex_gate.py` copies.
- `build_plugins.py --check` exited 0.
- The `docs/coders.html` capture matches what `print_round_report` would print for its scenario (codex/m refused on round 1, claude/stuck accepted on round 2).

## 3. What I could not check

- I did not run pytest, the strict component-index check or `ci_local.sh`. Plan mode allows only read-only actions, and these write caches and temporary repositories.
- I did not test concurrent writes or run the join against real cherry-picks in a disposable Git repository, for the same reason. I checked those by reading and with the stubbed `git()`.

VERDICT: CHANGES_REQUESTED
