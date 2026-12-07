I've finished reading and checking. Here is the review.

---

**SHA check:** All three files match the SHA-256 values in the brief. HEAD is `ccfb31defb19b6ab5235ca8f0015d1d237e599e0`. All three files are untracked in the worktree. I read only and wrote nothing. The only things I ran were pure in-memory Python checks of exception behaviour, plus `git`, `grep` and `shasum`.

## 1. Findings

**F1 — `phase-2-corpus/tuning.json:56-60` (`temporary-dynamic`, expected `unresolved`): the label conflicts with the corpus's own labels and with D1.**
- **What's wrong:** The unknown value is `delete=`.
  - If it is truthy, the file is deleted when the `with` block exits. That is the `temporary-managed` pattern, labelled `clear`.
  - If it is falsy, the name goes back to the caller. That is the `temporary-owned-by-caller` pattern (`held-back.json:21-24`), also labelled `clear`.
- So both possible values lead to `clear` under the corpus's own key. The case also contains no publication (`os.replace`). Plan C2 (`python-safety-contracts-plan.md:60`) defines the rule as "temporary output surviving a failed publication", so the rule has nothing to report here whatever `delete` is.
- D1 (`phase-2-spec.md:44`) keeps only "unknown callbacks and ambiguous aliasing" unresolved. An unknown argument value is neither.
- **What someone would see:** A checker that is more precise gets marked as a miss on one of the "both unsupported cases unresolved" items in C2. That pushes tuning toward the less precise behaviour. This is a control that follows from neither Python semantics nor the declared scope.
- **How to reproduce:** By reading. Compare this case against `temporary-managed` and `temporary-owned-by-caller`, and against the wording of plan C2.

**F2 — `tuning.json:50-54` (`temporary-finally`, labelled as a legitimate `clear` control): the program fails on every successful call.**
- **What's wrong:** After `os.replace(out.name, path)` succeeds, the file at `out.name` no longer exists. The `finally` then calls `os.unlink(out.name)`, which is documented to raise `FileNotFoundError` when the path is missing. So every successful publication ends in an exception.
- On Windows, replacing a `NamedTemporaryFile` that is still open also fails, so even the failure path is not the intended one there.
- "No leak" is technically true, but this is not legitimate code. It also does not represent the actual Phase 1 repair. That repair (`skills/commit-checks/scripts/reach_gate.py:220-229`) sets a sentinel `temporary = None` after the replace and only unlinks when `temporary is not None`. No tuning case models that sentinel.
- **What someone would see:**
  - The checker is tuned to accept an unconditional unlink, which is a broken pattern.
  - The repaired `reach_gate:main` history control needs sentinel-sensitive reasoning that no tuning case exercises. A checker that passes all of tuning can still report a finding or `unresolved` on the real repair.
- **How to reproduce:** By reading, against the documented behaviour of `os.replace` and `os.unlink`. I did not run it because plan mode forbids creating files.

**F3 — `phase-2-corpus/README.md:3` and `phase-2-spec.md:50`: the history controls have no labels, no pinned revisions and no rule binding, and the repaired `sync:cmd_check` is not clear.**
- **No answers or pins:** The README names `sync:cmd_check` and `reach_gate:main` "on the Phase 1 baseline and repaired revisions". It gives no expected outcome, no revision SHA, no source snapshot and no rule for each entry.
  - The spec says the corpus "includes the Phase 1 original source snapshot". It does not.
  - Plan C2 requires "both historic defects on their pinned sources".
  - For the record: `git diff 3144990 0dd174e` on `sync.py` and `reach_gate.py` is empty, so either commit works as the baseline. The repair is `ccfb31d`.
- **No rule binding:** `reach_gate:main` has five unguarded `json.loads` calls (lines 51, 110, 127, 162 and 165) in both revisions. Run under `escaping-json-decode`, it reports findings before and after the repair.
- **The repaired `sync:cmd_check` still has an unguarded decode:**
  - The call path is `cmd_check` (`devtools/sync.py:607`) → `pending` (`:770`) → `plan` (`:240`) → `read_json(project / JOURNAL)` → `json.loads` (`:206`).
  - The only handler around it is `except SyncError` (`:608`), and `JSONDecodeError` is not a subclass of `SyncError`.
  - The path is reached whenever `--receipt-only` is not given.
  - Phase 1 explicitly deferred journal decode errors (`phase-1-spec.md:84`).
- **What someone would see:** A correct checker reports a finding on the "repaired" `sync:cmd_check`. If the expected answer is `clear`, the checker gets marked wrong, or it gets tuned to stop seeing a real path.
- **How to reproduce:** I traced the call path statically (the `grep -n` results are cited above). I did not run the CLI, because that would need fixture files.

**F4 — the decode exception set is never defined, and the clear labels depend on what that set is (`tuning.json:15-18`, `held-back.json:9-12`).**
- D1 includes "the named decode exceptions … exercised in Phase 1". Phase 1 exercised both `JSONDecodeError` (S1) and `UnicodeDecodeError` (S2), and its repair catches both (`sync.py:213-216`).
- I ran `json.loads(b'\x80')` and `json.loads(b'\xff\xfe\x00')`. Both raise `UnicodeDecodeError`, which is not a subclass of `JSONDecodeError`.
- So if the rule's exception set includes `UnicodeDecodeError`:
  - `decode-catch` (catches only `except json.JSONDecodeError`) is not clear for `bytes` input.
  - `decode-tuple-handler` (catches `(TypeError, JSONDecodeError)`) is not clear either.
  - `decode-helper-catch` (catches `ValueError`) stays clear.
- No case exercises the `read_text` decode path that caused the original S2 incident.
- **What someone would see:** Two clear labels are right or wrong depending on a scope decision nobody has written down. The S2 half of the historical positive has no tuning counterpart.
- **How to reproduce:**
  ```
  python3 -c "import json; json.loads(b'\x80')"
  ```
  It raises `UnicodeDecodeError`. Also, `issubclass(UnicodeDecodeError, json.JSONDecodeError)` is `False`.

**F5 — `held-back.json:15-18` (`temporary-early-return`, expected `finding`) is outside the declared rule.**
- With `flag` true, the function returns `False` without an exception and without attempting a publication.
- The spec goal is "temporary-file failure paths" (`phase-2-spec.md:32`). C2 says "surviving a failed publication". Every tuning finding is a leak caused by an exception during a publication.
- **What someone would see:** A checker that implements the declared rule exactly misses this case, and the held-back result is reported as 1/2. Under D3 that would then be argued as a scope amendment, when the label itself was out of scope.
- **Fix, one of:**
  - Restate the rule as "a `delete=False` name that is neither published, removed nor returned on some path".
  - Replace the case with an exception-driven variant that uses an alias.
- **How to reproduce:** By reading.

**F6 — the held-back partition is not physically held back, and the labels sit next to the sources (`phase-2-corpus/*.json`, `README.md:3`).**
- **The files:**
  - `held-back.json` is in the same untracked folder as `tuning.json`, in the implementer's worktree.
  - Every case carries `"expected"` in the same object as its `"source"`.
- **What the rules require:**
  - Plan §9 says "The implementation receives only the tuning cases. Reveal the held-back variants at verification."
  - The spec's approval instrument (`phase-2-spec.md:62`) says to keep the answer key and the held-back variants separate from the tuning entry point.
  - Phase 1 used a separate answer file (`phase-1-corpus/answers.md`).
  - The README only asks that the cases be left out of test runs.
- **What someone would see:** The implementer can read both the held-back sources and their labels, so the held-back count is not independent evidence.
- **How to reproduce:** Run `ls notes/phase-2-corpus/`.

**F7 (weak control, no failure on its own) — `tuning.json:44-48` `temporary-managed` and `held-back.json:21-24` `temporary-owned-by-caller` are vacuous under C2.**
- Neither case contains a publication. A checker that fires only on `os.replace`/`replace` passes both without modelling `delete=` or ownership transfer.
- So the "explicit ownership … transfer" behaviour that C2 calls for is not tested against a publication.
- **Suggested fix:** A control that publishes inside `try`/`except`, with cleanup and then a re-raise, or one that transfers the name after a guarded replace.

## 2. What I checked and found true

- **Counts:**
  - Tuning has 4 findings (`decode-direct`, `decode-helper`, `temporary-direct`, `temporary-helper`), 4 clear and 2 unresolved, covering both families.
  - Held-back has 2 findings and 2 clear.
  - These match spec line 50 and plan C2.
- **`decode-direct` and `decode-helper`:** `json.loads` on an unknown `str` can raise `JSONDecodeError`, and nothing handles it. `finding` is correct, including through `from json import loads` and a helper.
- **`decode-helper-catch`:** `JSONDecodeError` is a subclass of `ValueError` (`True`, checked by running it). `clear` is correct for JSON decode errors, and the case is a good subclass discriminator.
- **`decode-dynamic`:** `callback(raw)` is an unknown callback. Per D1, `unresolved` is correct. It is not vacuous, because the four clear controls stop a checker from answering "unresolved" for everything.
- **`decode-mismatched-handler`:** `except TypeError` does not catch `JSONDecodeError`, so `finding` is correct, including through the `codec` module alias.
- **`decode-tuple-handler`:** `clear` is correct for `JSONDecodeError`, including through import aliases and the tuple handler. This is subject to F4.
- **`temporary-direct`:**
  - It mirrors the original `reach_gate.py:220-222` byte for byte in structure (`NamedTemporaryFile("w", delete=False)`, then `json.dump`, then `os.replace`).
  - A `json.dump` `TypeError` or an `os.replace` `OSError` leaves the file behind, so `finding` is correct.
  - The original `reach_gate:main` is therefore a sound positive history case for `temporary-publication-leak`.
- **`temporary-helper`:** An `OSError` from `replace` (for example, when the destination is a directory, which is the Phase 1 R1 stimulus) leaves the file behind, so `finding` is correct.
- **The original `sync:cmd_check` (`0dd174e`/`3144990`):** `read_json` → `json.loads` runs with no handler in `cmd_check`. It is a sound positive for `escaping-json-decode`.
- **The repaired `reach_gate` block** removes the temporary file on every exception raised after the name is captured. It is a correct negative for the temporary rule if sentinel tracking is in scope (F2).

## 3. What I could not check

- **Execution:** I did not run the file-system cases (`temporary-*`, sync fixtures). Plan mode forbids creating files, so those conclusions come from reading the code against documented Python semantics.
- **The rule definitions:** The checker does not exist yet, so the exact outputs of the rules (anchors, how an `unresolved` reason is shaped) cannot be checked.
- **The `app:entry` layout:** I could not check how the corpus is turned into `app.py`, because no harness or command is recorded. The spec says the command is to be recorded "after the implementability sweep".
- **Interpreter version:** I did not check behaviour on interpreters other than the system `python3`.

VERDICT: CHANGES_REQUESTED
