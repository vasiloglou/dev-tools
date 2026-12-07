I found three defects at head `45180ac`, so I'm requesting changes. The worst one breaks upgrades from 0.1.54, the last published release. Both hashes named in the brief match, and the three copies of each changed script (`skills/`, `plugins/dvtm`, `plugins/dvtp`) are byte-identical. The PR's 27 usage tests pass on Python 3.12. I worked only in a temporary scratch directory, which I've deleted; the repository is unchanged.

## 1. Findings

**F1: Upgrading from 0.1.54 is refused unless the user passes an extra flag.**
- **Where:** `skills/commit-checks/references/upgrade-prior.json:26-28` and both plugin copies.
- **What's wrong:** The fix registers the old review helper's digest (`674070eb…`). It doesn't register the 0.1.54 `.claude-plugin/plugin.json` digests (`1957040a…` for dvtm, `63440cc9…` for dvtp). The 0.1.54 release did register the 0.1.53 digests (`7741168c…`, `1f829025…`), and the bump to 0.1.57 changes `plugin.json`, so this step was missed.
- **What a user sees:** For a project installed from `plugins-v0.1.54`, `reach_upgrade.py enable` exits 2 with "`.devtools/commit-checks/plugin/.claude-plugin/plugin.json` differs from release; preserve and reconcile the local file". This happens with both dvtm and dvtp.
- **Why the tests miss it:** `tests/test_reach_upgrade.py:297` only starts from `plugins-v0.1.53`.
- **How I reproduced it:** In a temp project, I ran the 0.1.54 `install.py --root demo --prepare-manual`, committed, then ran the head plugin's `reach_upgrade.py enable --target <base> --root demo`.
  - At head, the run is refused at the `plugin.json` check.
  - With the base-commit plugin, or with head plus `--previous-release <0.1.54 plugin>`, it gets past that check. It then stops at a later step in my environment (see section 3).
  - Starting from 0.1.53, head also gets past the check.
- **Fix:** Add the two 0.1.54 `plugin.json` digests to the list.

**F2: A captured run that starts before the import window loses its in-window tokens, with no record.**
- **Where:** `usage_accounting.py:403-410`.
- **What's wrong:** Runs are filtered by `run["started"]` before their observations are filtered by their own timestamps.
- **What a user sees:** Take a phase-bound run that starts at `2026-12-05T23:59Z` and has an observation at `2026-12-06T00:01Z`. Importing the window 2026-12-06 to 2026-12-07 drops that observation, and `excluded_capture_runs` doesn't count it.
  - If only the journal is imported, the tokens disappear.
  - If history is also imported, the tokens show up unassigned instead of under their phase.
  - The same applies to reviews that span midnight UTC.
- **How I reproduced it:** I armed `m1`/`phase-1` in a temp repo and put two completed runs in the journal, one starting just before midnight and one at 10:00. The import reported `observations 1`, `assigned_by_phase {'phase-1': 1}`, `statuses {'completed': 1}`, and no issue for the lost run. It should have reported 2 observations, or at least counted the missing one.

**F3: On Python 3.9, `review_tool.py run --usage-journal` crashes instead of falling back.**
- **Where:** `review_tool.py:594-616` and `:633-638` (all three copies).
- **What's wrong:**
  - `usage_accounting.py:828` uses `list[str] | None`, which fails with a `TypeError` when the module is imported on 3.9.
  - `reviewer_command` only falls back when it gets `JournalSetupError`, and `watch()` only catches `TimeoutExpired`, `OSError` and `ValueError`.
  - `review_tool.py` itself still runs on 3.9 (`--help` works), and the skills invoke it as plain `python3`.
- **What a user sees:** With `--wait`, a traceback. In the background, the watcher dies silently. Either way the reviewer never starts, and `run.json` stays at `"state": "running"`, where you'd expect `usage_capture: "setup_unavailable"` and a normal review.
- **How I reproduced it:** On the macOS system Python 3.9.6 I loaded `plugins/dvtm/.../review_tool.py` and called `reviewer_command(..., journal=<path>, ...)`. The `TypeError` escaped.

**Style only (no observable defect found):**
- Unknown model names are replaced with an unsalted `sha256` prefix (`usage_accounting.py:204`), so a guessed name can be checked against the hash.
- Unrelated to this PR, `review_tool.py:578` has a precedence slip. When the reviewer is Claude and a Codex model is configured, `run.json` records the Codex model.

## 2. What I checked and found true

- **Pricing:** The arithmetic works. The example card reproduces $0.000429 + $0.0005825, the decimal precision allowance is enough, and reasoning tokens are counted once.
- **Claim C2 only holds for hand-made inputs.** No code path in the PR sets `tier`, Claude transcript rows have no output count, and every adapter leaves `provider` empty for Claude rows. So no imported or captured row can actually be priced today. `docs/coders.html:95` and `007-close.md:98` both say so, which is why I'm not counting it as a finding.
- **Duplicates and overlaps:** Repeated rows are counted once, rows with conflicting identities are dropped, and conflicting bindings fall back to project scope. Historical rows that overlap captured ones are suppressed, both by row id and by the review run's time span. Comparing timestamps as text is safe for these formats (with and without fractional seconds).
- **Privacy:**
  - Journals and snapshots must be private (mode 0600/0700, no symlinks, outside the worktrees). Journal writes are atomic.
  - The reviewer's output is buffered in the journal's private directory.
  - Session, run, worktree and project identifiers are stored as digests.
  - The replay validator rejects unknown fields and issue names.
- **Upgrade repair:** `674070eb…` really is the released review helper, at both delivered paths in 0.1.51 through 0.1.54.
- **Matchers I tried, with inputs the fixtures lack:**
  - `MODEL` regex:
    - matches `gpt-5.1-codex-max`, `o4-mini`, `codex-mini-latest` and `claude-opus-4.8`;
    - `claude-opus-4-8[1m]`, `Claude-Opus-4-8` and the Bedrock id `anthropic.claude-3-5-sonnet-20241022-v2:0` don't match, so they are aliased, which is safe for privacy.
  - Claude project-folder encoding: `/Users/a/my_repo.v2` becomes `-Users-a-my-repo-v2`, and `/Users/a/café repo` becomes `-Users-a-caf--repo`. Both look right.
  - Review run-file patterns (`PurePosixPath.match`) match the real milestone and PR layouts.
  - `wanted_time` accepts a timestamp ending in `Z`.
  - `review_argv` always finds its `--` separator or Codex `exec` slot, because both come from `command()`.

## 3. What I could not check

- **Real trace formats:** the actual Codex `token_usage_record` and `token_count` records, and Claude 2.1.334 transcripts or `modelUsage` key spellings such as a `[1m]` suffix. That needs real traces.
- **Claude Code's folder naming:** how it names project folders for paths over 200 characters or with characters outside the Basic Multilingual Plane (e.g. emoji). That needs Claude Code's source.
- **Native hook payloads and live review streams:** these would need authenticated live runs.
- **The upgrade's final step:** every run, including the base and 0.1.53 baselines, stopped at the reachability analyzer with "No module named 'gnd'", which isn't installed here. So F1 is shown at the `plugin.json` check, not as a full successful upgrade afterwards.
- **The full test suite and Python 3.14:** pytest isn't installed for the system Python. I ran only the PR's three usage test files, through uv on Python 3.12.

VERDICT: CHANGES_REQUESTED
