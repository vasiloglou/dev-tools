No hash in the brief's table differs: all 52 files match, and HEAD is `e48ea3a9c9c8`. I wrote nothing in the repository; reproductions ran against a copied `plugins/dvtm` (one also `plugins/dvtp`) in self-deleting temp projects.

Line numbers are in `skills/phase/process-phase/scripts/milestone_state.py`; the four generated copies are byte-identical.

## 1. Findings

**F1 (blocking, C3). A predecessor with no approval is accepted as a discharged dependency, and the successor starts.** Lines 358–365 and 302–337.
- **What is wrong:** `coverage()` checks a dependency only through `phase_record()`, which never runs `approvals()` or `checkpoint()` for it. The predecessor needs no ruling, no plan binding, no receipt history and no valid checkpoint chain.
- **Reproduce:** commit a `phase-1-approval.json` holding only the unit fields, `format`, `spec_sha256`, `decision` and `requirements`. Add a hand-written `phase-1-progress.json` (`action: start`, no `head` or `previous`), no ruling file, then an output and `002-phase-1.md`. Give phase-2 a proper receipt with `dependencies: {"phase-1": <record sha>}`.
- **Observed:** `status` and `complete` for phase-1 exited 1 with `BAD_APPROVAL: missing committed …/phase-1-ruling.md`. `check` for phase-2 exited 0 (`ready`), and `start` exited 0 (`active`) and wrote `phase-2-progress.json`. Same result from dvtp with `--harness claude` through `process-roadmap-phase`.

**F2 (blocking, C1). `complete` refuses the phase record shape the same plugin tells authors to write.** Lines 198–232, refusal at 224.
- **What is wrong:** `references/review-and-record.md` (shipped in both plugins) says every phase record carries `gate` and exactly one of `slow_gate` or `slow_cadence`, and shows `note:` under `gate`. The parser has no branch for these.
- **Reproduce:** take the healthy fixture record and add a `slow_cadence:` block with `command`, `trigger` and `reason` before `evidence:`.
- **Observed:** `complete` exited 1 with `BAD_RECORD: invalid gate or duplicate command field`; it should report `complete`. Adding `output:` and `note:` under `gate` gives the same refusal.
- **In this repository:** `002-phase-1.md`, `003-phase-2.md` and `004-phase-3.md` of this milestone are each refused at their `slow_cadence:` line. Only 15 of the 176 numbered records under `.planning/milestones` parse. The test fixture omits the field, so the tests cannot see this.

**F3 (completeness, C1). One non-zero exit anywhere in the record blocks completion.** Line 323.
- **What is wrong:** the check requires exit 0 for every gate in the record, not only the selected commands. The record format requires a red run to appear in the front matter.
- **Reproduce:** a `gates:` list with the selected command at `exit: 1` and then again at `exit: 0`.
- **Observed:** `complete` exited 1 with `BAD_RECORD: need the active approved phase and every selected command with exit 0`. All three phase records of this milestone carry `exit: 1` entries.

**F4 (completeness, C1). A legitimately completed phase stops verifying after any plan amendment or `PROJECT.md` edit, and cannot be repaired.** Lines 371–376, 446–449, 502–504.
- **Reproduce:** complete phase-1 (`complete` exited 0), then commit an amended plan with a new `003-plan.md` ("owner amended").
- **Observed:** `complete` for phase-1 exited 1 with `BAD_APPROVAL: wrong unit or stale plan, spec or ruling`. Renewing the receipt with `previous`, as the skill instructs, gives `BAD_RECORD: completion requires a single record after an active checkpoint`, and makes phase-1 unusable as a dependency (`changed phase evidence`). Without the renewal, phase-2 `check` citing that record exited 0, so the two paths disagree about the same unit. Editing `PROJECT.md` after completion gives the same `BAD_APPROVAL`.

**F5 (completeness, C1). After a phase's branch reaches the base by a merge commit or a squash, its record can no longer be cited.** Lines 326 and 430–434.
- **Reproduce:** complete phase-1 on `topic/work`, merge into `main`, branch `topic/next`, approve phase-2 citing phase-1.
- **Observed:** with `--ff-only`, `check` exited 0. With `--no-ff` or `--squash`, it exited 1 with `BAD_RECORD: commit the active checkpoint before the record`. The skill says to keep first-parent history intact, but not that a pull-request merge ends verification.

**F6 (hardening). The delegation and ruling checks are substring tests over prose.** Lines 376 and 384.
- **Reproduce:** `auto-intake.md` reading "The owner declined auto=true for this milestone." and a ruling reading "REFUSED. The owner does not approve … SHA-256 <spec sha>", with a receipt saying `delegated (auto=true) approved`.
- **Observed:** `status` exited 0 (`ready`) and `start` exited 0 (`active`). It should refuse or not claim to check the grant.

**F7 (hardening). A requirement's command only has to be a substring of the spec.** Lines 352–353.
- **Reproduce:** spec gate `git rev-parse --is-inside-work-tree`, receipt requirement `"git"`, record gate `git` at exit 0.
- **Observed:** `check` exited 0 and `complete` exited 0 (`complete`). The skill says "an exact command in the spec".

**F8 (hardening). A checkout with `core.autocrlf=true` is refused everywhere.** Lines 157–162.
- **Reproduce:** set the option and re-checkout the files.
- **Observed:** `git status` is clean, and `setup` exited 1 with `UNCOMMITTED: commit or restore plans/PROJECT.md`.

**F9 (hardening, simulated). A kill between `os.link` and the temp unlink leaves the unit refusing with no hint.** Lines 157 and 480–485.
- **Reproduce:** I did not kill the process; I hard-linked the committed checkpoint to `notes/.progress-abc123`.
- **Observed:** `status` exited 1 with `UNSAFE_PATH: expected a single ordinary file`. The message does not name the leftover file.

**Style (no consequence beyond a refusal the skill partly documents).** The parser also refuses:
- a single-quoted YAML command (five real records use one);
- a trailing `# comment` after `station:`, as the format's own example has;
- `evidence:` listed before `gate:`;
- a project-specific front-matter field;
- a fenced output block that quotes a `## Boundary` line.

`safe()` refuses the legal file names `run[1].log`, `10:30.log` and `what?.txt`.

## 2. Checked and found true

- The author's cases: `tests/test_tools.py -k progress` reported 30 passed, exit 0. `devtools/build_plugins.py --check` exited 0.
- **C2 held against my attempts:**
  - Reader's checkpoint copied into writer gave `BAD_PROGRESS`, and reader stayed `active`.
  - Reader's record copied into writer gave `BAD_RECORD`, and reader still completed.
  - `--name Reader` and `--name READER` on this case-insensitive volume gave `UNCOMMITTED` with no file changed.
- **A stale token is refused:** an old token after an unrelated commit gave `STALE`.
- **Prior workflow compatibility:** in a roadmap project with no routing receipt, `milestone status` exited 1 with `WORKFLOW: ambiguous phase and milestone histories`, and roadmap `status` still exited 0.
- **Generated guidance:** in both plugins the three skills carry the command, and the `#native-milestone-progress` links point at a file that has the section.
- **Read only:** the `branch_facts` split into `local_branch_tips` and `scan_branch_paths` preserves the earlier order and behaviour.
- **Matchers tried:**
  - `record_fields`, with the inputs in F2, F3 and the style list. A CRLF record and a column-0 `# ` line inside a fence were accepted.
  - The ID token pattern: `O55.3`, `REQ-1.`, `R1/R6` and `D-1` matched. `Plan §4`, `§9` and `Ω1` did not, which matches the documented grammar.
  - `command in spec` (F7).
  - The two prose substring tests (F6).
  - `safe()`, with the names in the style list.
  - `PHASE`, `NAME`, `RECORD` and `SHA` are flat-token grammars with no breaking input found.

## 3. Could not check

- **Races:** a refusal in `publish()` after the ontology confirm (lines 530–535) would leave an admission recorded for a start that did not happen. I only read this path.
- **Not run:** `tests/test_phase_branches.py`, `tests/test_ontology_admission.py`, `tests/test_plugins.py`, and the component index, reach and commit-check gates of spec §8.
- **Not available here:** Windows, a shallow or multi-root repository, and real Codex or Claude Code plugin invocation.

VERDICT: CHANGES_REQUESTED
