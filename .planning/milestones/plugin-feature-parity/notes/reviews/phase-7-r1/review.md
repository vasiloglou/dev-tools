All SHA-256 values in the brief match the files on disk. This session was read-only (plan permission mode), so I created no files and no disposable repository: reproductions below are in-memory runs of the changed functions against this checkout, or reading where marked.

Script paths are under `skills/phase/process-phase/scripts/` unless stated (the four plugin copies are byte-identical); `review_tool.py` is `skills/milestone/process-phase/scripts/review_tool.py`.

## 1. Findings

**F1. A second attempt cannot pass once `verification.json` is committed (C3 recovery).** `phase_verification.py:245-246, 264-267, 303, 342`; `review_tool.py:2635` and `1265`.
- **What is wrong:** three rules conflict.
  - The brief must list every file changed from base to the tested head (245-246, 264-267).
  - `verification.json` must differ after the tested head (342).
  - `review_tool.py status` must report `ok`, which requires every brief-listed file to be unchanged in the working tree (303). The panel path does the same at `review_tool.py:1265`.
- **Consequence:** the guidance says to commit `verification.json` with the round, then attest. If attest then refuses for something needing a product fix (a blocking finding, PYTHON_SAFETY, REACH_EVIDENCE, LOCK_DRIFT), the next tested head contains the old `verification.json`. Round 2 must list it, it must then be rewritten with the new head and round, and status reports it unreviewed. Every later round ends in `BAD_REVIEW`.
- **Only way out:** `git rm` the file before the new tested head, or rewrite history. Neither is documented. The tests recover only with `git reset --hard`.
- **Evidence:** the full sequence is from reading. I ran `review_tool.py status` on the committed `phase-6-r1` round: clean ledger, `ok: false`, 56 of 88 files "changed since … read".
- **Reproduce:** in `test_verified_native_review`, after the `FINDINGS` refusal, commit a product fix forward, write `phase-1-r2` with `fixture_round`, set `head` and `round: 2` in `verification.json`, commit, and attest.

**F2. The live patch comparison fails for any diff containing a CR or a non-UTF-8 byte.** `phase_verification.py:259-262`; `review_tool.py:277-279, 478`.
- **What is wrong:** `review_tool.py brief` captures `git diff` in text mode with `errors="replace"` and writes it with `write_text`. The gate compares `diff.patch` to raw bytes, and adds `--no-textconv`, which `brief` does not use.
- **Consequence:** a unit that touches a CRLF file or a Latin-1 file gets `BAD_REVIEW` "the reviewed patch differs from the tested diff" on every round. No recovery exists, because `brief` always writes the patch this way.
- **Evidence:** a text-mode capture of `+a\r\n+b\r\n` returned `'+a\n+b\n'`; the raw capture kept the CRs. Control: for this round the gate's own diff command equals `diff.patch` byte for byte (724505 bytes, no CR). The fixtures contain no CR.

**F3. `findings()` matches the reviewer's free text and refuses legitimate answers (standing check).** `phase_verification.py:144-148`.
- **What is wrong:** ledger ids must equal every `\bF[0-9]+\b` token anywhere in the answer, and exactly one line may be a verdict.
- **Evidence:** run with the real `review_tool` helpers and an in-memory ledger; each of these returned `FINDINGS`:

  | Answer | Ledger |
  |---|---|
  | "No findings. The F-one score is computed as before." (written as capital F, digit 1) plus the verdict | `No findings.` |
  | An approval naming the pyflakes unused-import code (capital F, then 401) | `No findings.` |
  | Round 2: "The repair for the second finding of round 1 holds", written with its id | `No findings.` |
  | Verdict as a bold summary heading and again as the last line | `No findings.` |
  | An id with a letter suffix (digit 1 then `a`) | A matching row |

- **Should have:** accepted the first four; the fifth is a strict-format choice.
- **Consequence:** the author must invent ledger rows for tokens that are not findings, or buy another round. Earlier rounds are re-checked the same way (288-289), so one such committed round blocks every later attestation until it is deleted.

**F4. Every real review run leaves `review.log`, which the gate treats as dirt and then as stale evidence.** `phase_verification.py:112, 341-343`; `review_tool.py:1139`.
- **What is wrong:** `watch` always opens `review.log` in the round folder (this round has one). `clean()` uses `--untracked-files=all`, so it refuses with "commit the tested tree, verification and review". If the author follows the hint and commits the log, it is not in the proof set and the result is `STALE_VERIFICATION`.
- **Consequence:** removing the log in a later commit does not help, because `changes(history=True)` still lists it. The test that adds then deletes `new.py` shows this. That leaves a history rewrite or a new paid round.
- **Scope:** dev-tools ignores `.planning/**/review.log`; no shipped skill gives adopters that rule. The guidance says only "keep private logs outside Git and the review folder".
- **Evidence:** read only. `fixture_round` never runs `run`, so no test has the file.

**F5. A unit whose diff touches a symlink cannot be attested.** `phase_verification.py:245-246`; `milestone_state.py:182`.
- **What is wrong:** `db.tree(tested, path)` is called for every changed path and refuses anything but a regular blob.
- **Evidence:** `Checkout(root, None).tree(HEAD, "skills/phase/process-phase/scripts/review_tool.py")` (a tracked symlink in this repository) returned `UNSAFE_PATH: expected ordinary tracked file`.
- **Consequence:** a phase that adds or retargets a symlink, or a submodule, refuses at review with no recovery. The rule protects evidence paths; here it is applied to product paths.

**F6. Record replay cannot match a multi-line gate output written as a block, or a slow gate with a note.** `phase_verification.py:406-415`; `milestone_state.py:335-342`.
- **What is wrong:** `record_header` accepts `output: |` but keeps the continuation indentation, and the new comparison requires equality with `verification.json`.
- **Evidence:** a block of `collected 2 items` / `2 passed in 0.01s` parsed to `'collected 2 items\n      2 passed in 0.01s'`, which is not equal to the JSON value. A `slow_gate` with `note:` (allowed by `record_fields`) parsed with a fourth key, so `== [dict(slow, exit="0")]` is false.
- **Consequence:** `complete` returns `BAD_VERIFICATION` "copy the selected gate results into the numbered record" for a record that did copy them. The record commit must be rewritten with a one-line quoted string, which the message does not say.

**F7. Replay accepts an attestation the live gate never issued (C3; read only).** `phase_verification.py:278-279, 397-398`.
- **What is wrong:** `inspect(live=False)` returns before the ledger, verdict, patch, settings, capture and safety checks. Every attestation field is derivable from committed files; `usage` is the constant `"observed"`.
- **Consequence:** a hand-written `attestation.json` committed with the record passes `complete`, `close` and `evidence-check`, even with an open blocking row in `FINDINGS.md` or no capture.
- **Reproduce:** after `verified_candidate`, write a ledger with an open blocking row, skip `attest`, write the JSON that `attest` would print, commit it with the record, and run `complete`.
- **Suggestion:** replay could at least re-run the public ledger and verdict checks.

**F8. A blocking finding in the latest round passes when marked fixed at a commit the reviewer already read.** `phase_verification.py:154-158`.
- **What is wrong:** only the upper bound of `Repaired at` is checked.
- **Evidence:** answer with one blocking finding and a changes-requested verdict; ledger row `yes | blocking | fixed | <the reviewed head>`. `findings()` accepted it, and also with `d421fc3a`. Control: `open` was refused.
- **Consequence:** the latest round's reviewed head equals the tested head, so any "fixed" row there names bytes the reviewer saw and still objected to. No test covers it.

**F9. The collection-only matcher is fitted to two spellings (standing check; hardening).** `phase_verification.py:33-34`, duplicating `milestone_state.py:404`.
- **Evidence:** `command()` rejected `pytest --co` and `pytest --collect-only tests`. It accepted `pytest --collectonly tests` (pytest's own alias), `pytest "--co" tests` and `pytest --co; true`.
- **Should have:** rejected all three as collection alone.

**F10. A unit can add the review settings file when the base has none (C2; read only).** `phase_verification.py:321-324`.
- **What is wrong:** `not original or original == current` permits a branch-added `.devtools/review_tool.settings.json`. The live check then certifies that the run matches that file.
- **Consequence:** a unit can set `claude_model` to the weakest model or `codex_effort` to `none` for its own review, and the attestation still says the configured model and effort were used. The tests cover a changed or deleted base file, not an added one.

**Style (no breaking input run):**
- `close_check` finds `dvt-close` with `strip().startswith` (446-449), a second matcher beside the `approval_at` one. A plan prose line beginning with that word would count as a second declaration.
- The refactoring reason is matched as a substring of the record section (416), so a rewrapped sentence would fail.

## 2. What I checked and found true

- **Brief and copies:** all hashes match, and the three scripts are identical across the source and four plugin locations per the brief's table.
- **This round's patch:** `diff.patch` equals the gate's diff command output for `d421fc3a..0c56f40b`.
- **Version floor:** `start` refuses a version 1 approval, amendments must keep the `verification` object, and `complete` on a version 2 unit calls replay.
- **Private input:**
  - It arrives on stdin, capped at 64 KiB, and reaches the child on stdin.
  - The child's argv carries only milestone, phase and harness, and its output is discarded.
  - Every failure collapses to one generic `CAPTURE_REQUIRED`, and the attestation carries only `usage: observed`.
  - The child loads `usage_capture.py` from the plugin with `-I -S`.
- **Roadmap capture binding:** `roadmap.01` / `phase-01` and `roadmap.07.1` / `phase-07` pass the capture tool's `SLUG` and `PHASE` patterns (ran).
- **Roadmap opt-in:** it survives deletion of the selection, and without a selection the old `phase_reach_evidence` path runs.
- **Protected settings:** a base settings file that is changed, deleted or overridden by an untracked copy is refused.
- **Reach gate:** a reach policy introduced during the phase is handled as an adoption trial.
- **Close:**
  - Sweep keys must equal plan questions plus recorded open-question lines.
  - The ruling and delegation are bound to the attestation digest.
  - A close record with open questions is refused.
- **Stale evidence:** `changes(history=True)` refuses side history and reverts after the tested head.

## 3. What I could not check

- The spec's test selection, `build_plugins.py --check` and the component index checks: they create files.
- End-to-end runs of F1, F4, F7 and F10 in a disposable repository, for the same reason. F1 rests on the status run above plus reading.
- The panel path against a real coordinator; `test_verified_native_required_panel` uses synthetic state.
- Live reviewers, real journals and hooks, excluded by the brief.
- Whether a large journal exceeds the 30-second limit in `driver_check`.

VERDICT: CHANGES_REQUESTED
