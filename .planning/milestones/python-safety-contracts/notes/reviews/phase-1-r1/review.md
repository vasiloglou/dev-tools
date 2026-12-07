I've reviewed Phase 1 and the verdict is APPROVE. One sync command can still be made to crash on a corrupt receipt, but only with input sync never writes. I couldn't record anything (plan mode is on), so the review is below.

**File hashes:** all 22 files the brief names matched their SHA-256 when I checked. `plan-r6/review.md` is an empty file.

**The tree changed while I worked.** At 23:46–23:48 something else (probably the authoring Codex session) committed `d81d73d docs(plan): approve reviewed Pages phase amendment` and staged the Phase 1 files. It also changed `.devtools/components/COMPONENTS.md` and `.devtools/reach-evidence.json`, and added `notes/phase-1-reach-report.json`. I didn't stage or commit anything, so check that this was intended. I re-checked afterwards: `sync.py`, `reach_gate.py` and `adopt.html` still match the brief, so the findings below are about the bytes the brief names.

## 1. Findings

**F1 (hardening, not blocking): a deeply nested broken receipt still crashes `sync check`.** `devtools/sync.py:209-216`
- **What's wrong:** `read_receipt` only catches bad JSON syntax and bad UTF-8. A receipt nested deep enough makes the JSON parser run out of stack instead, and that error isn't caught.
- **What you see:** a `RecursionError` traceback and exit 1, the old behaviour. The command is mistaken for one that found drift.
- **How to reproduce (I ran it):** write `'[' * 200000` to `.devtools-receipt.json`, then run `python3.13 devtools/sync.py check --project P --receipt-only`.
- **Why it doesn't block:** a receipt written by sync is about three levels deep, so cutting it short or flipping bytes can't produce this. Catching that error in `read_receipt` too would close it.

**F2 (pre-existing, deferred by the spec): wrong-shaped but valid JSON still escapes or is misread.**
- `{"files":[]}` → `AttributeError` traceback, exit 1.
- `null` and `[]` → reported as "not found; run apply first", exit 2.
- The spec's "Deferred from this phase" section names exactly these cases (and its D3 leaves receipt schema checks out), so they don't count against C1.

**F3 (outside Phase 1's scope; I read the code but didn't run it): other commands read the same receipt with no error handling.**
- `skills/phase/process-phase/scripts/phase_tool.py:1271`
- `skills/dev-handoff/scripts/handoff.py:987`
- `skills/phase/process-phase/scripts/codex_gate.py:34`
- `skills/commit-checks/scripts/check.py:32`
- `skills/components/scripts/components_index.py:1567`
- `devtools/from_gsd.py:905`

The spec limits Phase 1 to `sync.py` commands. Still, on the literal question "can a corrupt receipt escape from a public command", the answer outside `sync.py` is probably yes. Some of these callers may catch the error as a `ValueError` higher up; I didn't follow each one.

**F4 (test coverage, no observable consequence):**
- S4 runs `apply` only with `--dry-run`. By reading the code, a real `apply` also reads the receipt (`sync.py:517`) before its first write (`:542`), so it's safe today, just untested.
- R2 doesn't simulate a failure when the temporary file is closed. The `finally` block still covers that case.

**F5 (wording):** `docs/adopt.html:235` says "A failed replacement preserves the previous output." That's true of the file. In phase mode, though, the report Git ref has already moved forward (`reach_gate.py:215-218`) before the file is written. The spec hands that risk to Phase 4, but the page doesn't mention it.

## 2. What I checked and found true

- **C1 holds for both failure paths.**
  - **S1–S4:** the 13 locked cases (S1–R4) exit 0.
  - **Command-line probes:** I ran `sync check --receipt-only` on several broken receipts. A truncated receipt gives exit 2 with the path and "invalid JSON in sync receipt" and no traceback; the receipt is left byte for byte. A UTF-8 byte-order mark gives the same exit 2 with the invalid-JSON message. A UTF-16 receipt gives exit 2 with the invalid-UTF-8 message.
  - **Every receipt read goes through the new reader:** I grepped for `read_json` callers. All five receipt reads in `sync.py` now use `read_receipt`. The journal and settings readers still use plain `read_json`, as the spec intends.
  - **`unit_marks`:** it now reads the receipt outside the `try/except SyncError`. `unit_report` raises no `SyncError`, so the only change is that a receipt error now surfaces, which is the intent. `main` turns `SyncError` into exit 2.
- **Report publication (R1–R4)**, with the real `pr` command on a repository with no policy:

| Output given | Exit | Result |
|---|---|---|
| New file | 0 | Report written at mode 0600, nothing else in the folder |
| Dangling symlink | 0 | Symlink replaced by a 0600 file (normal `os.replace` behaviour) |
| Path whose parent is a regular file | 2 | Nothing left behind |
| Empty directory | 2 | Directory kept, no temporary file |
| Read-only parent | 2 | Previous report bytes kept |

  - The cleanup runs in a `finally` block, so any exception (writing, closing or replacing, and even Ctrl-C) removes the temporary file. Only the name this run created is removed.
  - The three copies of `reach_gate.py` (source, `dvtm`, `dvtp`) are identical.
- **Gates (exit codes):**
  - `python3 devtools/build_plugins.py --check` exited 0.
  - `components_index.py --check --strict` printed nothing. My pipeline captured `tail`'s exit code rather than the check's, so I can't say it exited 0.
  - The full focused suite (`tests/test_sync.py` plus `tests/test_reach_gate.py`) exited 1: 148 passed, 9 failed. All 9 failures are older tests, and every error line reads `No module named 'gnd'`. GND isn't installed on this machine, so I put them down to the environment, not the change.
- **Standing check (code fitted to its examples):** the change adds no regular expression, string split or literal branch. The only "matcher" is the set of exceptions `read_receipt` catches. I tried it on a truncated receipt, invalid UTF-8, a UTF-8 byte-order mark, UTF-16 and deep nesting; only deep nesting broke it (F1).

## 3. What I could not check

- The 9 GND-dependent tests in `test_reach_gate.py`, because GND isn't installed here.
- The pre-fix red runs. I didn't rebuild the old source; I relied on `phase-1-baseline.md` for them.
- F3's callers were read, not run.
- Behaviour on Windows and Linux; I ran everything on macOS only.
- The plan amendment, which the brief puts out of scope.

VERDICT: APPROVE
