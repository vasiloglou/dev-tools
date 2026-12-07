I ran `./check-packet` and all 8 tests pass. All 12 file hashes match the brief, so I read the bytes it names. The repairs fix the five round-1 findings as each was written. But the F2 fix (checking the Git top level of the directory where a session ran) breaks a neighboring path: sessions run in a project subdirectory that no longer exists are now dropped, and nothing in the report shows it. So C1 does not hold.

Plan mode was on and neither the Write nor the ExitPlanMode tool was available, so I wrote no plan file and am giving the review here. Apart from `check-packet`, I created no files. I ran every probe in memory: I loaded the module with `python3.12 -I`, turned off bytecode writing, and fed `read_file` from in-memory bytes instead of files on disk. I used this packet's own repository as the worktree.

## 1. Findings

**F1 (blocking): sessions run in a since-deleted or renamed project subdirectory are dropped, and no coverage counter records it.** `skills/coders/scripts/usage_accounting.py:85`, `:213-214`, `:222-224`, `:258-261`
- **What's wrong:** `scope()` now also requires `git_owner(recorded) in roots`. `git_owner` runs `git -C <cwd> rev-parse --show-toplevel` against the filesystem as it is today. If the recorded directory no longer exists (a renamed `src/foo`, a deleted `build/` or scratch folder), Git fails, `git_owner` returns `None`, and scope returns `None`. None of these exclusion paths adds to `issues`.
- **The Claude case is worse.** The file-level check at `:222-224` drops the whole transcript if the first `cwd` it finds is out of scope. That includes later rows recorded at the project root.
- **Observable consequence:** project tokens disappear from `totals`, and `coverage.issues` and `matched_files` don't change. Before this repair, these sessions were counted. The coverage half of C1 fails, and because scope depends on today's filesystem, the totals can change if you re-run after moving directories.
- **Reproduce (ran):**
  - `scope(<repo>/skills)` returns `worktree`, but `scope(<repo>/build-old)` returns `None` (that directory does not exist).
  - Codex rollout with header `cwd=<repo>/build-old`: `matched=False`, 0 observations, `issues={}`. The same rollout with `cwd=<repo>/skills` gives 1 observation with fresh input 60.
  - Claude transcript with rows `[cwd=<repo>/build-old, cwd=<repo> (500 tokens)]`: 0 observations, `issues={}`. The 500 tokens recorded at the root are lost.
  - Claude transcript with rows `[cwd=<repo>, cwd=<repo>/build-old (500)]`: 1 observation. The second row is skipped silently.
- **Expected:** count these sessions as worktree scope (for example, walk up to the nearest existing parent before asking Git), or at minimum add a visible counter such as `unresolved_scope`.
- **Workaround:** a `--historical-map` entry that names the deleted directory, plus the file digest, does rescue them. But the report gives the user no signal that they need one.

**F2 (hardening): the F5 repair is fitted to the pilot's model names.** `usage_accounting.py:21-25`
- **What's wrong:** the `openai/` prefix is accepted only before `gpt-`, and `codex-auto-review` is a single literal name taken from the holdout.
- **Observable consequence:** these public model names become pseudonymous aliases: `openai/o3`, `codex-mini-latest`, `claude-sonnet-4-5@20250929` (Vertex form) and `anthropic/claude-sonnet-4-5`. So does `codex-auto-review-2`, while `codex-auto-review` is kept. Each alias is stable, so totals aren't affected, but the per-model label is hidden.
- **Reproduce (ran):** `normalized("codex", ("i","s","openai/o3",…))` returns `model='alias-f61f191f…'` with basis `pseudonymous_alias`, while `openai/gpt-…` is kept.

**Style (no input breaks it):**
- The `"synthetic"` literal at `:184` is a branch on one name; `synthetic-v2` becomes an alias.
- File-level counters (`unusable_header`, `snapshot_only`) count each copy in `sessions/` and `archived_sessions/` separately. The new `issue_units` sentence ("source failures") doesn't say this.

## 2. What I checked and found true

- **Packet check:** `./check-packet` verified the digests and ran 8 tests, all OK.
- **R1-F1 (subdirectory sessions):** the folder-prefix discovery finds the `-normal` folder. Without it, the test's observation count would be 0, so the test can fail. The test builds folder names with a separate `.replace` chain rather than the importer's own expression.
- **R1-F2 (nested checkout):** a nested foreign repository is excluded for both Claude and Codex. In-memory, a live subdirectory resolves to `worktree`.
- **R1-F3 (later-day retry):** `write_private` accepts an existing snapshot that differs only in `capture_date`, provided its bytes are canonical, and returns those bytes. The test rewrites the date to 2000-01-01, so it does exercise this path.
- **R1-F4 (counting units):** the `issue_units` label matches what the counters actually count.
- **R1-F5 (routed names):** `us.anthropic.claude-sonnet-4-5-20250929-v1:0` is preserved.
- **Holdout arithmetic:**
  - Per-model rows sum to `totals` in every bucket.
  - Observations sum to 905.
  - 39 + 11 ephemeral review launches equal the "Fifty" in the holdout note.
  - The 285 unknown output rows equal the Claude row count.
- **Matchers I probed:**
  - `MODEL`: 14 names (listed under F2).
  - Claude folder encoding (`[^A-Za-z0-9-]`): `é` written precomposed, `e` plus a combining accent, and an emoji. Results are under section 3.
  - `scope`: the root, a live subdirectory, a deleted subdirectory, and `.git/hooks`.
  - Claude prefix scan: transcripts whose first `cwd` row is in scope or out of scope.

## 3. What I could not check

- **How Claude Code encodes folder names** for symlinked paths (macOS `/tmp` vs `/private/tmp`), for very long paths, and for characters outside the Basic Multilingual Plane. Python turns the emoji into one `-`; a JavaScript encoder working on UTF-16 would likely produce two, and then the folder would never be found. I have no Claude Code 2.1.334 trace to confirm this, so it is a suspicion, not a finding.
- **Codex sessions that change directory mid-session:** Codex rows are scoped only by the header's `cwd`. If version 0.174.0-alpha.17 records later per-turn `cwd` changes, unrelated work could be counted. The packet has no example of that format.
- **Plugin rebuild byte-equality and `review_tool.py` semantics:** `plugins/` and the review tool aren't in the packet.

VERDICT: CHANGES_REQUESTED
