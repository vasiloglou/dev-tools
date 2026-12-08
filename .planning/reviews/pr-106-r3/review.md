# Review: PR #106 at `dca2dc7` (round 3)

Both brief files match their SHA-256 and `HEAD` is `dca2dc7ee81b9907a3a694c89e35e9341a7f26f1`. I edited nothing and wrote no plan file, because the brief is a read-only review. Gate replays ran in memory with the journal patched out. The unit tests wrote only their own self-cleaning temp folders. Real traces were read for versions, counters and timestamps only.

Both blocking findings from round two are resolved, and I found nothing blocking on this head. Four non-blocking findings follow; F2 needs the owner's ruling.

## 1. Findings

**F1 (hardening, standing check). The version pattern is narrower than the version grammar the clients use.**
- Where: `skills/coders/scripts/usage_accounting.py:568`, used at `:153` and `:178`.
- What is wrong: `VERSION` accepts three numeric parts and an optional lowercase pre-release. It refuses build metadata, uppercase and a hyphen inside the pre-release, all legal in semver.
- Reproduce: call `claude_observation` and `codex_observation` with valid counters and these versions:

  | Version | Returned | Should return |
  |---|---|---|
  | `0.175.0-alpha.1+build.5` | refused, `unsupported_source` | observation |
  | `2.2.0+20261207` | refused, `unsupported_source` | observation |
  | `1.0.0-rc-1` | refused, `unsupported_source` | observation |
  | `2.2.0-Beta.1` | refused, `unsupported_source` | observation |

- Consequence: a client that ships such a version string fails the completed check with `unsupported_source`, which is the round-two failure again.
- Caveat: no client on this machine writes one. All 23 Claude versions and 5 Codex versions in the local traces match the pattern.
- The same pattern gates replay at `:609` and `:656`, so a wider one has to change in all three places.
- The only refused version in the tests is the literal `unversioned` (`tests/test_usage_capture.py:124`).

**F2 (completeness, read only). The phase record was edited after its commit.**
- Where: `.planning/milestones/enforce-phase-token-tracking/002-phase-1.md:34-40`.
- Rule: `skills/milestone/process-phase/references/milestone-record-format.md:47` says a record is never edited after its commit and a correction is a new numbered record.
- Evidence: the record's SHA-256 is `e3ea5126…` at `5b2f8b4` and `a7c795ac…` at head. The repair commit appended two sections.
- The appended sections name no gate command and no exit for the repair. The record still says "Product version 0.1.75" while head builds 0.1.76.
- Consequence: a citation of the record by its first digest no longer verifies, and the repair has no gates on record.

**F3 (style). The wording still points to a supported-writer list that no longer exists.**
- `skills/coders/scripts/usage_capture.py:133` prints "Verify the stop hook, trace root and supported writer version", including for a run that is merely still open.
- `docs/coders.html:85` and `:108`, `docs/milestone.html:317`, `docs/token-accounting.html:140` and the record's Boundary section still say unsupported writers block or stay unmeasured.

**F4 (style, residue of round two's F2, read only). Two sentences still read as "auto runs straight through".**
- `skills/milestone/process-phase/SKILL.md:396` still says "This step has no STOP". Line `:352` and the step 6 table row now put the completed check first, so the gate wins.
- `docs/milestone.html:76` says auto "keeps going through the phases" and does not mention the prompt after arming and the one after the measured turn.
- No stream controller ships; the product only describes how to wire one (`docs/coders.html:89-90`).

## 2. Checked and found true

- **C1 on real traces.** Arm, submit hook, entry check, Stop hook, then `check --completed`:

  | Real trace | Result |
  |---|---|
  | Claude 2.1.335 (round two's refused case) | exit 0, 856 observations, output unknown |
  | Claude 2.1.337 | exit 0, 10 observations, output unknown |
  | Codex 0.174.0 | exit 0, 1 observation |
  | Codex 0.174.0-alpha.17 | exit 0, 44 observations |

  The Codex 0.174.0 trace's folder is not a Git worktree, so `git_owner` and `scope` were stood in for in memory.
- **Every local version.** With scope patched to admit all projects, the adapter read 1,509 Claude files (2.1.233 to 2.1.337) and 372 Codex rollouts (0.171.0-alpha.13.2 to 0.174.0). It returned zero `unsupported_source` and zero `invalid_usage`.
- **Source version.** Each observation carries its own row's version, and replay accepts every version import accepts.
- **Regression test.** `test_versioned_current_writer_rows_retain_usage_and_replay` runs import and `report` replay. Its 2.1.335 input is refused by the round-two code at `4b05f43`.
- **C2 mechanics.**
  - Arming inside a turn, then the entry check: exit 1, `start a fresh driver prompt after arming`.
  - Entry check on the next prompt: exit 0.
  - `--completed` inside the measured turn: exit 1.
  - Arming phase-2 inside phase-1's turn: phase-2 entry exits 1 until the next prompt.
  - Arming phase-2 before phase-1's completed check: phase-1's run can no longer be verified, as `process-phase/SKILL.md:36` warns.
- **C2 text.** Of round two's four places, `:261`, `:132` and the step table are rewritten. `process-milestone/SKILL.md:133-138` agrees. No reference file under `process-phase/references/` tells auto mode to continue without the boundary.
- **Gates.**
  - `unittest` on `tests.test_usage_capture`, `tests.test_usage_accounting` and `tests.test_usage_reporting`: 40 tests, OK.
  - `build_plugins.py --check`: exited 0.
  - `coders_tool.py check --base d87dd09`: exited 0, 2 commits checked, 0 refused.
  - `components_index.py changed --base d87dd09 --strict`: exited 0; its `require_search` rule did not run, because GND is not installed here.
  - The three copies of both scripts are byte-identical, and both plugins are at 0.1.76.
- **Matchers tried (standing check).**
  - `VERSION` on `cli_version` and `version`:
    - accepted: `2.1.335`, `0.174.0`, `0.171.0-alpha.13.2`, `0.0.1`, `999.0.0`;
    - refused: the four in F1, `0.175`, `v0.175.0`, a trailing space, a trailing newline, Arabic-Indic digits, `unversioned`, `None`, the integer `2`.
  - Activation match in `check_phase`: the arm and phase-switch sequences above.
  - `same_phase` in `arm`: re-arming the same phase keeps the activation, and a phase switch drops it.

## 3. Not checked

- A live hook on any client, including whether Claude Desktop fires submit and stop hooks and whether the last row is flushed before Stop.
- An interactive Codex 0.174.0 session: only the one `codex exec` trace exists here.
- Round two's F3 (early Stop): open in the ledger and not re-run.
- `tests/test_plugins.py`, the full suite, the reach gate and `check.py --range`.
- The rendered docs pages.

VERDICT: APPROVE
