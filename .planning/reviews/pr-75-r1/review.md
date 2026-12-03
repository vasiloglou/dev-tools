I reviewed PR #75 and am requesting changes. One defect blocks: once a phase is under the new audit, a mid-phase test re-lock or decision record leaves it with no way forward. I found that by reading the code, not by running it. Plan mode was on, so I didn't run the test suite or anything that writes files. The only things I ran were in-memory calls to the new functions with inputs the tests don't have.

The brief's file hashes all match and the checkout is at `64d4145`, so I read the bytes the brief names.

## 1. Findings

**F1 (blocking product defect, found by reading): a test re-lock or decision record during an adopted phase blocks the phase for good.**
- **Where:** `skills/phase/process-phase/scripts/phase_tool.py:2664` (`wave_audits`), `:2701` (`wave_unchanged`), `:2862` (`--restart`).
- **What's wrong:** `implement.md:241-245` still describes re-locking mid-implementation: a decision record in `.planning/DECISIONS.md`, then `testlock --write --relock`, which rewrites `.planning/phases/NN-*/NN-TESTLOCK.json`, then a separate commit. Neither file is an `NN-EVIDENCE/` file or an `NN-MM-SUMMARY.md`.
  - On the integration branch, `wave-accept` refuses with "candidate modifies supervisor-owned planning input".
  - On the phase branch, `wave-accept` refuses with "phase branch moved before acceptance". `wave-start --restart` then refuses with "cannot restart across unreviewed phase changes", because `wave_unchanged` only allows evidence, summary and branch-registration edits.
  - After a wave is accepted, the same commit makes the next `wave-start` fail ("broken wave admission sequence"). It also makes `advance --to implemented` fail ("phase branch moved after reviewed integration").
  - These are hard problems, so a decision-record override can't waive them.
- **Consequence:** an owner-approved re-lock or oracle correction during implementation leaves the phase unable to accept the wave or reach `implemented`. The batched oracle-correction decision records hit the same wall.
- **Reproduce:** in the test fixture `admitted_project`, after `wave-start 01 1`, commit a decision row plus `testlock --write --relock`. Put it on the integration branch and run `wave-accept`, or on `main` and run `wave-accept` and then `--restart`. I didn't run this.

**F2 (completeness gap against issue #74 and claim C2, reproduced in memory): Python changes that add no new `def` or `class` get no review at all.**
- **Where:** `phase_tool.py:2347` (`audit_definitions`), `:2444`, `:2550`.
- **What's wrong:** for Python, the inventory only lists definitions whose count went up. With an empty inventory, `check --dedup` returns `rows=0` and never calls a model.
- **Inputs I ran:** each started from a base of `def run(q, i): return canonical_submit(q, i)`.
  - Rewriting `run` to loop and append by hand: candidate definitions `{'run': [1]}`, inventory `[]`.
  - Adding a module-level `submit = lambda q, i: q.append(i)`: inventory `[]`.
  - Adding `submit2 = functools.partial(list.append)`: inventory `[]`.
- **Consequence:** the issue's own example, a re-coded submit loop, gets through without review if it's written inside an existing function or as an assignment. This fits owner ruling 4's mechanical-coverage rule, but C2's "checks what each candidate actually adds" overstates what the audit covers.

**F3 (hardening, found by reading): the audit can only be done by the other tool, with no fallback.**
- **Where:** `phase_tool.py:2560`. The check requires `run.reviewer` to be the opposite of the driver (Claude Code if Codex drove, Codex if Claude Code drove).
- **Consequence:** before this change the phase workflow had no mandatory independent review. Now a project with only one of the two tools can't get any wave past `wave-accept` once its inventory is non-empty. That includes any changed non-Python product file, such as `README.md`, `pyproject.toml` or `docs/*`. Issue #74 asks for a fresh reviewer, not specifically the other tool. I couldn't run this without both command-line tools.

**F4 (hardening, found by reading): projects that copy the phase skill in with `sync.py` break silently when they upgrade.**
- **Where:** `phase_tool.py:2413`, `devtools/sync.py:715`.
- **What's wrong:** `review_tool.py` ships only under `skills/milestone/`, and only the example config gained a `[[sync]]` line for it. For an existing adopter that takes nothing from `skills/milestone`, `sync.py`'s unit report says nothing about it (`:715`).
- **Consequence:** every new phase becomes adopted at `tests_approved`, but `dedup-audit` then stops with "install the independent review helper". It stops even when the inventory is empty, because the helper check runs before inventory. The phase can't reach `implemented`.

**F5 (minor product defect, reproduced):** `dedup_path` (`phase_tool.py:1007`) rejects legal repository paths that contain `:`. `dedup_path("docs/a:b.md")` raised "invalid repository path". Any wave that changes such a file can't produce an audit packet.

**Style (no breaking input):**
- The reviewer-response matcher `audit_answer` (`:2522`) rejects a ```` ```JSON ```` fence, an indented fence, and a response with two fences. I ran all three. It fails loudly, and the instructions do ask for one lowercase fence.
- The `capability:` row matcher accepts only a `- ` bullet and is case-sensitive, unlike the neighbouring reuse fields, which ignore case. A `* capability:` or `Capability:` row fails loudly as missing evidence.

**Record-keeping observation (not a defect):** `test_from_gsd` now expects "dedup: no plans in adopted phase" as a hard problem that an override can't waive. This matches amendment item F4 and owner ruling 3.

## 2. Checked and found true
- **C1 (true):** plan rows are checked against the revision pinned at `tests_approved`. Python candidate lines must point at a definition. Changed plans in a gap re-entry get their own base. Future producers must be transitive prerequisites in an earlier wave.
- **C3 (true, apart from the F1 deadlock):**
  - The phase branch moves only by a single atomic compare-and-swap (`git update-ref` verifies both the integration branch and the old head).
  - Parallel waves need an audit per plan plus a combined audit.
  - Each track's audit packet must stay within its own plan's files.
  - `implemented` re-checks every accepted wave.
- **C4 (true):** the pending record is written before the ref moves. A retry with the same candidate finishes acceptance, and `--restart` refuses once the candidate is installed.
- Plugin and synced copies of `phase_tool.py` are byte-identical.

## 3. Not checked
- I didn't run pytest or a build: plan mode forbids writes, and the brief requires read-only work.
- I didn't do a live reviewer run (it needs both command-line tools).
- I didn't run F1 and F4 end to end; both come from reading the code paths.

VERDICT: CHANGES_REQUESTED

I wrote the same summary to the plan file, `~/.claude/plans/read-users-nikolaosvasiloglou-resilient-tulip-of-28279684-f74a-4c28-a9fd-58c2dbb5ecdb.md`. The plan-mode exit tool wasn't available, so the session is still in plan mode. Nothing was posted to the pull request.
