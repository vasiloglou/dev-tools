I recommend approving the plan at the owner plan gate. All 12 findings from the previous review round are fixed in the files. Three smaller issues remain, and one of them (F1) changes a concrete exit code.

**File check.** All three SHA-256 values match the brief. The milestone folder is still untracked, so commit `314499028d90` doesn't contain these files: `git ls-files` lists 0 of them. The plan now says the drafts are identified by their digests, not by that commit, so this is no longer misleading.

## 1. Findings

**F1. The plan gives two different exit codes when a registered test is skipped or its fixture changes.** Plan lines 38, 42, 61 and 62, and §9 row 4.
- **What is wrong:**
  - §2 Verify says a skipped or uncollected test is unverified, which means exit 2.
  - §2's exit rules say an unapproved weakening exits 1, and that when both happen the result is 2.
  - C4 requires an "attempted test weakening" to exit 1, and §9 row 4 lists "change the test to skip" as one such weakening.
  - If the verifier runs the candidate's test file, a skip produces both results, so it exits 2 and C4 fails.
  - C3's "changed fixture" has the same problem. It could exit 1 (an unapproved change to an accepted fixture). It could also exit 0 or 2 ("changed fixtures invalidate old evidence; a fresh successful run exits 0…").
- **Consequence:** Two people implementing phase 3 or 4 could return 1 or 2 for the same skip-injected test. Both would follow the plan, and only one would meet C4.
- **Fix:** Add one sentence to §2 saying the verifier runs the base-pinned version of the case, so a skip or fixture edit in the candidate counts as an establishable weakening (exit 1), not as unverified. The phase-3 spec gate could settle it instead.
- **Reproduce:** By reading only.

**F2. Nothing says who may write a checkpoint that a later run inherits.** Plan lines 39 and 107, and `verification-selection.md:105-110`.
- **What is wrong:**
  - Checkpoints are committed on the branch, so the coder can write them.
  - §10 allows a result to be inherited when its effective inputs are unchanged.
  - The existing inheritance rule checks inputs and digests but not who produced the evidence.
  - The previous round's F5 made candidate-only approval grants worthless. Nothing equivalent covers candidate-written results.
- **Consequence:** An agent could commit a checkpoint recording a pass, with the correct input digests, for a case that actually fails. The verifier could inherit that result and exit 0 without running the case. §6 row 2 names exactly this threat: an agent changing the code and the evidence together.
- **Fix:** In the phase-4 spec, say that the PR or phase verifier reruns any selected case whose only evidence is a checkpoint from the candidate branch. A checkpoint should only be shown when a session resumes.
- **Reproduce:** By reading only.

**F3. Phase 1 only requires S1 and R1 to fail on the old code, so R2 can never fail.** Spec lines 69 and 73.
- **What is wrong:** R2 is the only check that the temp file is removed when a write fails before replacement. It uses an injected error. If the patch targets the wrong name, the error never fires, and R2 is green on both the old code and the repair.
- **Consequence:** The cleanup-before-replace part of D2 could ship unexercised. Pinning the test file digests doesn't catch this, because the test was never effective in the first place.
- **Fix:** Also require S2 and both R2 variants to fail on the old code with the expected reason. Reading the current code, both should: the old code gives a UnicodeDecodeError traceback and leaves the temp file behind.
- **Reproduce:** By reading only (`reach_gate.py:220-222`).

## 2. What I checked and found true

| Previous finding | How it is resolved now |
|---|---|
| F1 | Plan line 3 and spec line 7 now separate the source revision from the draft digests. |
| F2 | Spec lines 73 and 92 require node IDs, one red case per run for S1 and R1 with stated reasons, pinned test digests and `notes/phase-1-baseline.md`. |
| F3 | C3 and C4 now name their outcomes, apart from F1 above. |
| F4 | Plan line 39 adds a committed, append-only checkpoint, and C4 checks it. |
| F5 | Plan line 40 requires a protected record in the target branch, limited to exact digests and used once. A grant that exists only on the candidate branch exits 1. |
| F6 | C2 now has separate thresholds for tuning cases (4/4, 0/4, 2 unresolved) and held-back cases (2/2, 0/2). §9 binds the digests before tuning. |
| F7 | C5 now has a 2 s deadline, a 10 s watchdog, a reaping check, 20-job batches with stated object-count bounds, and paired timing medians. |
| F8 | `e8a08fc` is a real commit. Its receipt has `source` and `files` but no `shipped`. S3 now runs `check --source`, which reaches `unit_report` (`sync.py:710-745`). |
| F9 | The spec's list of five receipt reads matches the code: `sync.py:229`, `507`, `570`, `984` (survey's `covered`) and `1106` (`unit_marks`). `compare` reaches the receipt through `compare_rows` → `plan()` (line 1295). The journal and settings readers are explicitly deferred. |
| F10 | The 0600 mode is pinned. The ref update before the file is written (`reach_gate.py:215-222`) is now a phase-4 test case. |
| F11 | The focused test command pins `--python 3.13`. |
| F12 | The error texts to assert are now given. |

Other things that hold:
- `sync.py` and `reach_gate.py` are unchanged between `314499028d90` and `origin/main` at `6849821`.
- `reach_gate.py` is on the installer's list of delivered files (`install.py:19`).
- `reach_adopt.atomic` calls `os.replace` before the file is closed and defaults to mode 0o644, so the spec is right to warn about both.
- Every relative link in the three files resolves, including the `#gates` and `#standing-design-rules` anchors.
- All four test files named in the spec exist.
- The review budget in plan §8 holds: r1 was the failed login, r2 the completed review, and r3 this review of the repaired draft.
- The phase gates can be implemented:
  - Phase 1 can be checked with existing tools.
  - Phases 2–5 each leave their exact public commands to a gated spec, and the plan says so.

## 3. What I could not check

- **Phase 1 cases:** I didn't run S1–S4 or R1–R4, because this session could not run commands that create files. The previous round already ran S1, R1 and R3 on the old code.
- **Phases 2–5:** their commands don't exist yet, so I checked them by reading only.
- **Full test suite:** I didn't run it.

F1 is a one-sentence fix that the owner could apply at the gate. F2 and F3 belong in the phase-4 and phase-1 specs, and none of the three changes the plan's structure.

VERDICT: APPROVE
