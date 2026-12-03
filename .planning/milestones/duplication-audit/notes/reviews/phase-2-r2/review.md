I reviewed round 2 of phase 2. **No new blocking regressions.** Every round-1 finding marked fixed holds up against the bytes. Four small issues remain, none blocking, plus the deferred refactoring.

All 20 SHA-256 values in the brief match the files, so I reviewed the bytes it names. I ran only the three named tests (3 passed). `build_plugins.py --check` exited 0. The working tree was the same afterwards. All probes ran in throwaway projects built with the test suite's own `new_project`, `planned`, `phase` and `commit` helpers.

## 1. Findings

**F1. Hardening. A JSON fence without the `json` tag is rejected.**
- **Where:** `skills/phase/process-phase/scripts/phase_tool.py:2531`. The pattern is `^```json[ \t]*\r?\n(.*?)\r?\n```[ \t]*$`.
- **What is wrong:** `AUDIT_INSTRUCTIONS` and the dedup BRIEF ask for "exactly one fenced JSON object". Neither says the fence must be tagged `json`.
- **What you see:** a valid response in a plain fence, in a `JSON` fence, or in a `~~~json` fence makes `check --dedup` exit 1 with "expected one JSON reviewer response". `run.json` is immutable, so a reviewer that followed the instructions costs another `--round` and another model run.
- **To reproduce:** I ran a one-row audit with the same answer in four fences. The `json`-tagged fence exited 0. The other three each exited 1.
- **Fix:** either accept any fence and parse it as JSON, or state the exact fence in the instructions.

**F2. Hardening. Round-1 F5 can still happen when the old definition's own `def` line also changes.**
- **Where:** `phase_tool.py:2422`, `other[len(previous)-len(existing):]`.
- **To reproduce:**
  - Before: `import os\n\n\n\ndef submit(a):\n    return a\n`.
  - After: `import os\nif os.environ.get('FAST'):\n    def submit(a):\n        return 0\ndef submit(a, b=1):\n    return a\n`.
- **What you see:** the inventory is `[('submit', 5)]`, which is the old, modified definition. The added conditional `submit` is at line 3. When no old `def` line matches, the code assumes the unmatched old definitions are the earliest ones in the file. The reviewer is sent to the wrong line, though the packet's diff still shows the change.

**F3. Style. The SUMMARY pattern accepts only the `- ` bullet.**
- **Where:** `phase_tool.py:2491`.
- **What you see:** a bare line or a `- ` bullet resolves the finding (exit 0). The same line as a `* ` bullet or an indented `  - ` bullet leaves it unresolved (exit 1). The documented form is the bare line, so this is only a trap for authors.

**F4. Style (read only, not run). The dedup brief contradicts itself.**
- **Where:** `review_tool.py` `brief_text`.
- **What is wrong:** it says "Do not read planning records", but the packet it tells the reviewer to read is under `.planning/phases/NN-*/NN-EVIDENCE/dedup/audits/…`. A strict reviewer could refuse to read it. I could not run a live reviewer, so there is no observed consequence.

## 2. What I checked and found true

**Ledger, row by row**
- **F1 (fixed):** I committed the evidence after a one-row audit that had a review. `check --dedup 01-01` with no arguments then exited 0. The named test also covers the case with no rows, and a later product change still exits 1. Ancestry and product inputs are compared field by field.
- **F2 (fixed):** the new `dedup` subject writes a brief without the generic "read anything" text or the prose verdict format. The checker:
  - re-renders the brief with `brief_text` and requires it to equal `BRIEF.md`;
  - requires the exact question and the packet's hash.

  A `json`-tagged response passes all of it (exit 0).
- **F3 (rejected):** consistent with the owner's rule.
  - Every changed non-Python path outside `tests`, `.git`, `.devtools`, `.codex`, `.claude`, `.github`, the planning folder and the index folder gets a `<file>` row.
  - Reading the code: a deleted non-Python file resolves with `definitions: []` and a reason.
  - A deleted Python module gives an empty inventory and no model run (named test 3).
- **F4 (fixed):** every index page read from the working tree must match its bytes at the candidate commit, compared line by line. A change to the working-tree index is still refused (test 1).
- **F5 (fixed for the reported case):** a new definition before an unchanged same-name definition is now reported at the new line. The `Second`/`Second.submit` test passes. What is left is F2 above.
- **F6 (fixed, read only):** the brief, the run metadata and the answer are checked to be objects. Wrong-shaped rows, counterparts or definitions now raise `TypeError` or `KeyError`, which `cmd_check` turns into a `dedup` issue. I found no remaining path to an `AttributeError`.
- **F7 (fixed):** tests now cover an addition to an existing module, separate same-name methods, and a repair in round 2 that keeps round 1's packet byte-for-byte. The live rehearsal stays in phase 3.
- **F8:** fixed for `- `; see F3 above.

**Copies and delivery**
- The source and plugin copies of `phase_tool.py` hash the same, and so do all three `review_tool.py` copies.
- The two `implement.md` copies differ only in the build's path rewrites.

**Matchers I tried, and the inputs I used**

| Matcher | Input | Result |
|---|---|---|
| JSON fence regex (`:2531`) | plain fence, `JSON` fence, `~~~json` fence | All rejected (F1) |
| `dedup-retain` regex (`:2491`) | bare, `- `, `* `, indented `  - ` | First two pass, last two fail (F3) |
| Line mapping for same-name definitions (`:2422`) | conditional new definition plus a changed old signature | Wrong line (F2) |
| Scope regex | — | States a flat grammar; fine |
| Full commit-ID regex | — | States a flat grammar; fine |

**Refactoring disposition.** The ledger defers round-1 F9 to the close, and I agree. The three items are still there and harmless:
- `audit_commit` repeats most of `dedup_revision`.
- `cmd_dedup_audit` calls `audit_scope` twice and builds the helper path twice.
- The reviewer choice repeats `pick_reviewer`.

The repair adds a fourth item of the same kind, style with no breaking input. The audit lists the index pages itself (`:2365-2368`) next to the existing `index_paths()`/`INDEX_FILES`, and binds only the catalog, `modules/*.md` and `graph.md`. Fold it in at the close as well.

**Ledger note.** The "Repaired at" column says "Round 2 brief", not a commit or tag as the ledger's header requires. The repairs are still uncommitted.

## 3. What I could not check
- A live `review_tool.py run` with Codex or Claude, so I can't say whether a real model's output parses or follows the restrictions in the brief.
- Plugin mode (`PLUGIN` true); I only read that code.
- The full test suite: the brief said not to run it.
- How the phase 3 admission gate will call the checker. Without `--candidate`, a later plan's product change on the same branch makes an earlier plan's audit stale by design.

VERDICT: APPROVE

The probe that just reported "killed" was my first attempt. It hung in the background and hit its time limit. I had already re-run the same probes in the foreground, and that run completed. Those are the results in the review above, so nothing changes.

A second background job was only waiting on the first probe's output file, which will stay empty. It does nothing and will hit its own time limit too.

My review stands: no new blocking regressions, `VERDICT: APPROVE`.

The leftover background job, which was waiting on the dead probe's output file, has now stopped as well. Nothing from either background attempt is in the review. The findings and `VERDICT: APPROVE` come from the foreground run, which completed.
