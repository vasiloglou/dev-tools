Both files match the SHA-256 values in the brief. The plan gives every proposal in issue 74 an owner. But the plan and spec rely on workflow events the phase tool doesn't have: a "Plan gate", "phase activation", "next-wave dispatch" and "an unstarted wave". So enforcement can't be shown yet, and several acceptance cases can't be written as stated. To stay independent, I didn't read the earlier `review.md` or `FINDINGS.md` in `plan-r1`. I made no edits.

## 1. Findings

**F1 (blocking): no command exists for "next-wave dispatch".**
- **Where:** plan lines 40, 66 and 73; `references/implement.md:20-23`, `:193`, `:201`.
- **What's wrong:** Waves run in order only because `implement.md` tells the agent to. `phase_tool.py`'s commands (lines 3012-3072) have no wave or dispatch command, and `coder_pool.py` only works out the coder pool. The coder-brief guard (`components_index.py brief --check --run`) only runs for projects that use coders, and the supervisor may edit a task itself (`implement.md:201`). Plan §10 leaves naming the dispatch surface to later specs.
- **Consequence:** For parallel waves, the §9 phase 3 case ("both entry points refuse the unresolved wave") has no command to run and no exit code to expect. A wave-2 coder can be started with no wave-1 audit, and nothing returns an error.
- **Reproduce:** `python3 skills/phase/process-phase/scripts/phase_tool.py -h` lists no such command. I only read the code for this.

**F2 (blocking): proposal 1 can be skipped through the delivered workflow.**
- **Where:** phase-1 spec line 44 ("the corresponding Plan gate"); `phase_tool.py:2182-2215`; `references/plan.md:100`.
- **What's wrong:** `advance --to plan_approved` never calls `check_doc_file` or `check_plan_reuse`. Running `check --plan` is only step 1 of the agent's instructions. The phase-1 cases (A-H) only exercise `check --plan`, and phase 3 gates `implemented` on audit evidence, not on plan evidence.
- **Consequence:** A plan that names only a component ID reaches `plan_approved` with exit 0 whenever nobody runs `check --plan`.
- **Reproduce:** Read `gate_problems`. Then, in a fixture, call `advance --to plan_approved` with a plan whose `## Reuse` has only `reuse: phase.state`.

**F3 (blocking): spec step 3 records the base "at phase activation", which the normal workflow never does.**
- **Where:** phase-1 spec line 42; `phase_tool.py:2443-2458` and `:2486-2490`.
- **What's wrong:** `activate` needs a `DEC-NNN` and exists to start a phase out of order. In normal flow, `complete` moves the next phase to `not_started` and nothing activates it. Phases already under way when a project upgrades have no recorded base either.
- **Consequence:** Step 3 says to "refuse other unavailable bases". So either every `check --plan` in a phase started the normal way exits 1, or the base is undefined. Cases C and H can't be built as written.

**F4 (blocking for upgrades): an "unstarted wave" can't be detected, and nothing says where the adoption marker lives.**
- **Where:** plan lines 46 and 73; spec D4 (line 53) and case G.
- **What's wrong:** `STATUSES` and the state file track phases, not waves. No record says a wave has started. D4 says the marker is kept "outside editable plan prose" but doesn't say where.
- **Consequence:** The upgrade test in §5 ("one open across an upgrade") and the second half of case G ("cannot opt out by deleting its rows") have no defined input or expected exit.

**F5 (blocking for parallel waves): the combined-wave check "before integration" contradicts how integration works.**
- **Where:** plan lines 40 and 73; `implement.md:21`.
- **What's wrong:** Track commits reach the phase branch by cherry-pick. The combined diff, which is where cross-track duplicates show up, only exists after those commits land on the phase branch. The plan doesn't define a temporary merge or merge-tree to audit beforehand.
- **Consequence:** Either cross-track duplicates are already committed on the phase branch, against issue 74's "before commit", or they can't be inspected. The phase 3 rehearsal can't name the diff it is meant to "proceed on".

**F6 (hardening): the inventory only sees Python.**
- **Where:** plan lines 39 and 73; `components_index.py:318` (`rglob('*.py')`) and `:460-517` (`ast`).
- **What's wrong:** P2.1's inventory of real additions can only find Python definitions. Spec step 1 refers to a "language inventory" that doesn't exist.
- **Consequence:** A TypeScript parallel path yields an empty inventory. Under the empty-inventory treatment in §10 it passes as a zero-addition check. Case C's "non-definition line" can only be decided for Python. The plan should say this limit and fail closed on languages it doesn't support.

**F7 (completeness): the first half of case G can't fail.**
- **Where:** spec line 67; plan line 64; `phase_tool.py:2046-2077`; `plan.md:28`.
- **What's wrong:** `check --all` never checks plans, so "historical aggregate check keeps its baseline exit" holds whatever phase 1 does.
- **Consequence:** Historical plans have no regression guard. The fix is to test `check --plan` on a plan from before adoption.

**F8 (hardening): the `capability:` row grammar is ambiguous.**
- **Where:** spec lines 41 and 43; plan line 73.
- **What's wrong:** The JSON row requires a positive integer `line`, but a `none` candidate (step 4, case E) has no line. The displayed form puts the line inside the candidate (`candidate path:line`), while the JSON form keeps it as a separate field.
- **Consequence:** Two authors can write different case E fixtures, and the expected exits don't settle which one is right.

**F9 (completeness, provenance): the reviewed files aren't in the named commit.**
- **Where:** brief line 13; spec lines 36-38.
- **What's wrong:** The brief says the files stand at `1e6c39f`, but both notes and all four cited receipts are untracked in the working tree. They are not in that commit.
- **Consequence:** `git ls-tree 1e6c39f` doesn't list any of them. The digests still pin the notes' bytes; the receipts are pinned by nothing.

## 2. Checked and found true

- Both SHA-256 values match, and HEAD is `1e6c39f7a276`.
- Issue 74's proposals 1 to 4 each map to a row in plan §1, and proposal 3's `advance --to implemented` requirement is carried in P3.1.
- `check_doc_file(root, path, rule, needs_tests)` and `check_plan_reuse(root, text, filename)` have the signatures the spec gives (`phase_tool.py:973`, `:989`).
- `parse_plan`'s field regex (line 1097) accepts `- **adds:** ...`. `wave` and `depends_on` are already parsed (1093-1111), and the same-wave file-overlap check exists (1213-1260).
- `merge_base(pl)` exists (line 1481).
- `review_tool.py` ships in the `dvt-phase` plugin (`build_plugins.py:73-74`).
- Receipts `ac70916…`, `4184fe86…`, `736470b8…` and `d914587e…` exist, are version 1, and hit the components the spec cites. `phase.state`, `components.index` and `review.rounds` exist in `.devtools/components/COMPONENTS.md`.
- Close record `held-by-checks/010-close.md` exists.
- The current `check --plan` tests are at `tests/test_tools.py:387-390` and `tests/test_search_requirement.py:255`.

## 3. Not checked

- I didn't run any tests or build fixtures. Every finding comes from reading the code, as the brief allows.
- I didn't check that a synced phase-only install receives `review_tool.py`. Only `examples/milestone-project.devtools.toml` configures it; the plan already makes this a phase 2 check.
- I didn't check that Claude Code and Codex resolve the same script paths.
- I didn't read the earlier `review.md` or `FINDINGS.md` in `plan-r1`, to stay independent.

VERDICT: CHANGES_REQUESTED
