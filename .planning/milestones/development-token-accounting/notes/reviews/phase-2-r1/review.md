I've finished the checks. All nine file hashes match the brief, so I read the bytes it names. Plan mode was on, so I wrote no files and created no fixtures. I tested the suspect code by importing the module and calling its functions directly on synthetic values, with bytecode writing turned off. I did not open the existing `FINDINGS.md`, `review.md` or `review.log` in the round folder.

## 1. Findings

**F1: Claude sessions started from a subdirectory are skipped, and nothing records the gap.** `skills/coders/scripts/usage_accounting.py:84-86`
- **What's wrong:** Claude Code files a transcript under `projects/<encoded launch directory>`. The importer only looks in the folders for the exact worktree roots and mapped directories. A session started in `/work/project/skills` lives in `projects/-work-project-skills`, which is never opened.
- **Consequence:** That session's tokens are missing from the totals, and no coverage counter goes up. For comparison, the row-level scope check does accept that directory (`scope("/work/project/skills", …)` returns `worktree`, line 69), and a Codex session started there is counted. So the two source families get different scopes, and the "preserves coverage" part of C1 fails.
- **Reproduce:** run the importer with a Claude transcript at `projects/<encode(repo/skills)>/t.jsonl` whose `cwd` is `repo/skills`. It reports 0 observations. A Codex rollout with the same `cwd` reports 1.
- **Evidence:** I ran the folder computation and `scope()` in memory (above). I did not build the file fixture.

**F2: Work from an unrelated repository inside the worktree counts as this project's work.** `usage_accounting.py:69`
- **What's wrong:** Scope is decided with `recorded.is_relative_to(root)` and nothing else. A separate Git checkout under the worktree, such as a gitignored scratch clone or a submodule, is classified as `worktree`.
- **Consequence:** That checkout's Codex and Claude usage lands in the report. This contradicts "prevents unrelated work from entering the report". The tests only cover an unrelated checkout next to the project, which is handled correctly: `scope("/work/project2", …)` returns `None`.
- **Reproduce (ran):** `scope("/work/project/scratch/other-repo", {Path("/work/project")}, {})` returns `"worktree"`. It should return `None`, or the code should at least check that the directory's Git top level is one of this project's worktrees.

**F3: Re-running the import on a later day changes the snapshot and fails the retry.** `usage_accounting.py:325`
- **What's wrong:** `capture_date` is taken from the clock (`datetime.now()`) and is part of the snapshot bytes and therefore of `snapshot_sha256`.
- **Consequence:** The spec says repeated import gives the same report and snapshot bytes, and that a retry is accepted only if the bytes are identical. With unchanged sources, a re-run on another day:
  - exits 1 with "snapshot already exists with different evidence" (line 372) when given the same `--snapshot` path;
  - otherwise produces a different `snapshot_sha256`, so the pinned holdout digest `45b426a6…` cannot be reproduced after its capture day.
- **Why the tests miss it:** they run both imports on the same day.
- **Reproduce (ran):** I called `build_snapshot` on this repository twice, with the module's `datetime.now` patched to a later date the second time. The bytes differed (`c40a31828cf9` vs `3f283e1aba26`).

**F4 (low; I read this but did not run it): the coverage counters count raw rows and file copies, not distinct observations.** Lines 118-119, 143-144, 131, 134 and 236.
- **What's wrong:** Every row in every file increments these counters before deduplication.
- **Consequence:**
  - One unsupported Codex response stored in both `sessions/` and `archived_sessions/` adds 2 to `unsupported_source`.
  - A Claude message split across several content-block rows adds one per row.
  - So the holdout's `unsupported_source: 1098` cannot be compared with `observations: 905`, which is deduplicated.

**F5 (low; ran): some legitimate model names are reported as `unknown`.** `usage_accounting.py:20,165`
- **What's wrong:** The model-name pattern rejects names containing `:` or `/`.
- **Consequence:** `us.anthropic.claude-sonnet-4-5-20250929-v1:0` and `openai/gpt-6.2` both become model `None` with basis `unknown`, so per-model attribution is lost. This only matters if such names appear in the traces, which I could not confirm for these writer versions.

**Style (no input breaks it):**
- `model != "synthetic"` at line 165 is a branch on one literal name. The value Claude Code actually writes, `<synthetic>`, is already rejected by the pattern, while `synthetic-v2` is accepted. Nothing observable goes wrong.
- The test fixture builds its folder name with the same regular expression the importer uses (test line 88), so the test cannot catch a wrong encoding.

## 2. What I checked and found true

- **Packet check:** `./check-packet` verified the digests and passed all 4 tests.
- **Holdout arithmetic:** the totals equal the sum of the per-model rows for every token bucket, and the 905 observations add up.
- **Matchers I probed:**
  - `MODEL`: 7 names, results above.
  - `wanted_time`: `Z`, nanosecond fraction, a `-02:00` offset that crosses midnight (correctly excluded), a space separator, and a timestamp with no time zone (correctly rejected).
  - `counter`: `True`, `3.0` and `-1` are rejected.
  - `select_evidence`: with an identical copy and a copy that changes one field, the message is quarantined and both counters are visible.
  - Sibling-checkout scope: correctly excluded.
- **Read and judged sound:**
  - Worktree discovery uses Git's NUL-separated porcelain output, which is the right parser.
  - Symbolic links are refused through `O_NOFOLLOW` and a resolve check.
  - Historical mappings require the commit to be an ancestor of HEAD and the file digest to match.
  - Exact copies are counted once, using a set of fingerprints.
  - The snapshot is written with exclusive create plus a byte comparison, and its directory must be private.
  - Claude output stays unknown, and a nonzero Codex cache write is marked unsupported.
  - The review inventory records whether each run was tracked or local-only, which harness ran it, its outcome and whether it was ephemeral.
  - `PLUGIN_VERSION` was bumped and the docs section was added.

## 3. What I could not check

- **Built plugin copies:** `plugins/` is not in the packet, so I couldn't confirm the spec's rebuild or byte-for-byte rule.
- **Real trace formats:** I couldn't confirm the Codex 0.174.0-alpha.17 and Claude Code 2.1.334 formats against real traces, including how Claude encodes long or non-ASCII paths into folder names. The private pilot sources are out of scope.
- **Review join semantics:** `review_tool.py` is not in the packet, so I couldn't compare the inventory's reading of `state` and `argv` with it.
- **End-to-end file fixtures for F1 and F4:** these need files on disk, which plan mode and the brief's read-only rule didn't allow.
- **Plan file and plan approval:** the Write and ExitPlanMode tools weren't available in this session, so I gave this report here instead of writing a plan file.

VERDICT: CHANGES_REQUESTED
