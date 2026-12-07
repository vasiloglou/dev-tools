I reviewed the plan, the phase-1 spec and the check catalogue as an independent reviewer and found 12 problems; my verdict is changes requested. I edited nothing in the repository. The only file I wrote is a short note in my own plans folder that records the verdict.

**File check.** All three SHA-256 values match the brief. But none of the three files is in commit `314499028d90` or in any commit: `git ls-files .planning/milestones/python-safety-contracts` lists 0 files and `git status` shows the folder as untracked (F1).

## 1. Findings

**F1. The reviewed files are not in the commit the brief names.** Brief line 13; spec line 7; plan line 27.
- **What is wrong:** The brief says "the files as they stand at `314499028d90`", and the spec gives the same commit as its provenance. The milestone folder is untracked, so that commit does not contain them.
- **Consequence:** A fresh checkout of that commit has no plan, spec or catalogue. That is exactly the restart case the milestone is about (plan §2 Resume, C4). The hashes pin the bytes, but no commit holds them.
- **Reproduce:** `git ls-files .planning/milestones/python-safety-contracts | wc -l` prints 0.

**F2. Phase 1's tests can change together with the fix, and nothing would show it.** Spec lines 73, 77 and 92.
- **What is wrong:**
  - The owner gate binds only `notes/phase-1-corpus/` and its answer file. The tests that actually run (`tests/test_sync.py`, `tests/test_reach_gate.py`) are not bound, and nothing ties them to the corpus answers.
  - The only check on the old code is "Run the newly named cases against the pre-fix source first, expected pytest exit 1." It runs at file level with no test IDs, so any single failing case satisfies it (for example S2). It cannot show that S1 and R1 failed "for the recorded reason".
  - "Reserve this result with its test bytes and source revision for phase 2" names no file to keep it in.
- **Consequence:** R1 cannot catch a weakened test.
  - I ran the real command on the current code: it already exits 2 and leaves `tmp1gju3vhk` (mode 0600) next to the directory. Only the check that no extra file is left catches the defect.
  - A coder who drops that check in the same commit as the fix gets R1 green on both the old and the new code, and the exit-1 check still passes because of S2.
  - A new session cannot find the reserved red result that phase 2 needs.
- **Fix:** Give the pytest test IDs (node IDs) for S1–S4 and R1–R4 and expect each one red on the old code with its failure text. Bind the digests of the test files at the gate. Name where the red result is kept.

**F3. C3 and C4 have no expected outcomes, and C4 contradicts §2.** Plan lines 61–62, 42, 39 and 95.
- **What is wrong:**
  - §2 says an unapproved weakening exits `1`. C4 only requires that a weakening, an expired waiver or a phase-local regression "remain visible".
  - C3 requires "an explicit result" for a missing case, a stale receipt, a changed fixture and a missing interpreter, but gives no result or exit code for any of them. §9 row 3 says "assert both disposition and exit" without giving the values.
  - A missing phase-start ref makes phase-local history "unverified", but the plan never says whether that exits 2. Today `reach_gate.py:178-179` refuses with exit 2.
- **Consequence:** A build that prints a warning and exits 0 on a weakened test passes C4 as written. Two people implementing it could choose different exits, and the phase check and the PR check could then disagree, against C4's own requirement that they agree.
- **Reproduce:** By reading only.

**F4. There is no home for mid-phase results, so "last verified revision" cannot be recovered.** Plan lines 39, 51 and 62.
- **What is wrong:**
  - §2 Resume promises that a new chat sees the "last verified revision, stale or missing evidence" without the hand-off note.
  - §3 keeps phase results "with the phase record". Under AGENTS.md, records are written at the end of a phase and never edited afterwards.
  - The plan names no committed path, ref or git note for results produced during the phase.
  - C4 lists "contract, decision, affected test and next command" but not the last verified revision or how stale results are detected.
- **Consequence:** A takeover from a fresh checkout mid-phase sees every case as missing evidence, or reruns everything. No acceptance case can tell an implementation that recovers results from one that silently reruns.

**F5. The verifier has no defined way to tell an owner-approved change from an unapproved one.** Plan lines 40, 42, 51 and 76.
- **What is wrong:** "An intentional change requires the existing owner amendment/review path," and exit `1` is reserved for an *unapproved* weakening. The plan does not say which file or ref proves the approval, where it must live (the trusted base, or the head the coder controls), or what stands in for it in a standalone PR "without a milestone folder".
- **Consequence:** If an approval file on the branch counts, the agent changing the test can write that file too. If it doesn't count, every legitimate amendment exits 1. The C4 scenario "legitimate owner amendment" (§9 row 4) has no defined pass condition.

**F6. C2's counts are mostly measured on the cases used for tuning.** Plan lines 60 and 94.
- **What is wrong:**
  - Per family there are 3 faulty, 3 legitimate and 1 unresolved case, and only 1 faulty plus 1 legitimate case per family is held back.
  - C2's "6/6, 0/6, 2/2" counts every case, so 10 of the 14 are tuning cases.
  - "Freeze expected answers before tuning" has no gate or digest behind it, and the "separate labelled corpus" has no named labeller or approval.
- **Consequence:** The same agent can write the labels and the analyser together and meet C2 by overfitting. The held-back cases (2 faulty, 2 legitimate) have no pass threshold of their own.

**F7. C5's two concrete checks have no pass or fail rule.** Plan lines 63, 97 and 99.
- **What is wrong:**
  - "Stalled" has no deadline.
  - "Growing vs bounded after warm-up" has no batch count, warm-up length or growth threshold.
  - "Added wall time" does not say what it is added to.
  - The 5 s and 30 s targets are explicitly not binding.
- **Consequence:** Any output meets C5, so the phase cannot fail.

**F8. S3's "supported older receipt" is undefined, and the command S3 uses would not show a problem anyway.** Spec line 66.
- **What is wrong:**
  - `sync.py` has no receipt version.
  - The only older format in history (commit `e8a08fc`, `sync.py` at that commit around line 205) lacks the `"shipped"` key that today's apply writes (`sync.py:539-543`).
  - The only code that treats the two formats differently is `unit_report` (`sync.py:741-745`), and `check --receipt-only` never calls it (`sync.py:589-590`).
- **Consequence:** S3 passes even if `read_receipt` breaks older receipts on the paths that compare with the source (`apply`, or `check` with a source).
- **Fix:** Name the `e8a08fc` receipt fixture and also run it through `apply --dry-run` or `check --source`.

**F9. The spec doesn't say which receipt reads get the new reader, and a broken journal still crashes.** Spec lines 44 and 84; `sync.py:229, 230, 507, 570, 984, 1106-1108`.
- **What is wrong:**
  - The receipt is read in five places. S1–S4 cover only `check` and `apply`.
  - `unit_marks` catches `SyncError` and returns `{}` (line 1107). Moving that read to the new reader makes `survey` silently drop its marks on a damaged receipt; it currently fails with a traceback. Leaving it alone means `survey` and `compare` still crash.
  - "Settings and journal readers retain their own error policies" is not true: they have none and call `read_json` directly. A truncated journal will still crash `apply` with a traceback after phase 1, and the Deferred section doesn't list it.
- **Reproduce:** By reading. I did run the related receipt cases (`uv`, Python 3.14.7):
  - Truncated receipt: exit 1 with a JSONDecodeError traceback.
  - Invalid UTF-8: UnicodeDecodeError traceback.
  - `{}` or `[]`: exit 2 with "not found", although the file exists.
  - `{"files":[]}`: AttributeError traceback.
  - The last three are schema errors that D3 defers; the misleading "not found" message is worth a line in the deferral.

**F10. Two side effects of report publication are not tested.** Spec lines 42 and 70; `reach_gate.py:214-222`; `reach_adopt.py:26`.
- **Permissions:** The spec says "existing report permissions" without giving them. Today's report is **0600** (I ran it: `-rw------- out/new.json`). `reach_adopt.atomic`, the pattern the spec says to reuse, defaults to `0o644`. R3 doesn't check the mode, so a silent change in permissions would go unnoticed.
- **Phase-mode ref:** In phase mode, `update-ref …/reach-report/` runs *before* the report is written. A failed write leaves that ref moved forward with no report behind it. The R cases cover only `pr`, although plan §0 requires a contract to name its side effects.

**F11 (minor). The interpreter is not pinned.** Spec line 77.
- **What is wrong:** `uv run --no-project --with pytest python` picked Python 3.14.7 here; the observations were made with 3.13.15. On this host `python3` is 3.9, and on 3.9 `sync.py` exits 1 with "needs Python 3.11 or newer".
- **Consequence:** On such a host, "S1 red on the old code" would be red for the wrong reason. The spec lists the interpreter as something that can invalidate results but doesn't pin it (for example with `--python 3.13`).

**F12 (style). Some expected outputs can't be checked as written.** Spec lines 44, 64 and 65.
- **What is wrong:** "A useful cause" and "stderr identifies the receipt and parse failure" don't give the text to assert.
- **Consequence:** Small, because F2's failure-text requirement would cover it.

## 2. What I checked and found true

- All the plan's and spec's links resolve, including both component-index receipts.
- The CI workflow uses `fetch-depth: 0`, so commits from history are available there.
- `SyncError` exits 2 by default. A missing receipt already exits 2, and drift exits 1, which is consistent with D1.
- The S1 baseline reproduces: exit 1 with a JSONDecodeError traceback, and the input is left unchanged.
- R1 reproduces in a throwaway repo: exit 2, the directory survives, and one temp file is left behind.
- R3 on a disabled policy exits 0 and writes `{"ok": true, "status": "disabled"}`.
- `reach_gate.py` is on the installer's list of delivered files (`install.py:19`).
- `.devtools/project.md` has seven standing rules, matching the plan, and the spec addresses all seven plus the plan's three.
- The existing tests in `test_reach_gate.py` build throwaway repos, so they don't depend on commit `e8a08fc`.
- The corpus-first approval instrument matches `process-phase` SKILL.md step 2.

## 3. What I could not check

- **Phases 2–5:** their commands don't exist yet, so I checked them by reading only.
- **R2 and R4:** I didn't run R2's injected failure or R4's installed copies.
- **Test suites:** I didn't run the full suite or the focused pytest command.
- **Other reviews:** I didn't read the plan-r1 review or the existing plan-r2 `review.md`, so this answer stays independent of them.
- **Origin branch:** I didn't check the spec's claim that both source files are identical on `origin/main` at `6849821`.

VERDICT: CHANGES_REQUESTED
