**Phase 1 review, round 1 (`phase-1-r1`): approve, with two hardening findings and one note for phase 2.**

All 39 SHA-256 values in the brief match, and `git diff 4ee8bf92 HEAD` reproduces `diff.patch` byte for byte. I did not run V1–V9 or any pytest or parity command, because they create temporary repositories and this session was read-only. My reproductions ran `main()` in memory on the new and base `usage_capture.py`, with the journal state patched in and this repository's real registered worktrees as A, B and C. No plan file was written, since the brief asks for a review and not a change.

## Findings

F1. Hardening, not blocking. `skills/coders/scripts/usage_capture.py:102-106`. A malformed entry for another worktree makes B's entry check print a raw Python error instead of N.
- **Inputs and results:** each has B armed, zero local runs and one open run by this driver recorded under A.

  | Sibling entry in the journal | New code prints after `usage capture: ` |
  |---|---|
  | A's binding is `null` | `argument of type 'NoneType' is not iterable` |
  | A's binding is a list | `list indices must be integers or slices, not str` |
  | the run's `worktree` is a list | `unhashable type: 'list'` |
  | the run's `worktree` is an object | `unhashable type: 'dict'` |

- **Base behaviour:** the base code printed its one fixed message for all four.
- **What still holds:** exit 1, empty stdout, no journal content in the message, and `--runs` still returns `[]`.
- **Why not blocking:** the C06 answer says "No CLI claim for a structurally corrupt journal", and spec §6 step 1 puts corrupt journals outside this change.
- **Why report it:** R4 says "Emit only fixed diagnostics", and `.get(key, {})` handles the fixture's deleted binding but not a null one.
- **Fix:** treat a non-dict binding or a non-string key as not qualifying.

F2. Hardening, minor, simulated. `skills/coders/scripts/usage_capture.py:113`. One registered worktree with a non-UTF-8 path makes the predicate return N where M applies.
- **Cause:** `history.digest(str(root))` raises `UnicodeEncodeError` inside the `try`, so the predicate returns False for every root.
- **Reproduction:** with the real roots the predicate returned True; adding a simulated root `/srv/checkouts/caf\xe9` to `worktree_roots` made it return False.
- **Limit:** macOS cannot create such a path, so the registry entry was simulated. It can exist on Linux. It fails toward N, never toward a wrong M.

F3. Completeness, for the owner or phase 2, not a change request. `skills/coders/scripts/usage_capture.py:155-159` and `skills/coders/SKILL.md:60`. The new diagnostics no longer mention a fresh prompt after arming.
- **Case 1:** B holds an open run by this driver from an older activation (re-armed in the same prompt). Result: N.
- **Case 2:** the same, plus one open row in A. Result: M, which points away from B although the journal shows the driver submitted in B.
- **Status:** both follow the approved spec (§6 step 3 and the wording table). The remedy survives in `docs/coders.html:101` and in the process-phase skill.

## Checked and found true

**C1 (one qualifying sibling run, no leak)**
- One qualifying run in A gives M; no runs gives N; a missing binding for A gives N.
- A qualifying plus two rows in C gives N.
- A qualifying plus a row under an unregistered key gives M, as the spec counts only qualifying rows.
- A milestone-scope run in A (phase null) gives M; an activation of integer `0` gives N.
- Paths come only from Git's registry (line 112), never from a journal key.
- The three messages are fixed literals.

**C2 (existing behaviour preserved)**
- One local open run plus one in A returns B's ID, same as base.
- The `--runs` and `--completed` branches are untouched in the diff; the predicate is reached only for an entry request with zero local matches.
- The binding and session refusals still come first.
- The one script caller, `skills/phase/process-phase/scripts/phase_verification.py:65-71`, uses only the completion and listing calls.
- No caller matches on the old text; it survives only inside the mutation test.
- `check_phase` opens no transaction; the predicate adds only the three read-only Git lookups.

**C3 (both packages, both harnesses, guidance)**
- Both plugin copies of `usage_capture.py` are byte-identical to the source, and the new SKILL paragraph is the same in both.
- The pins in `devtools/ci_local.sh:42-43`, `devtools/release_plugins.py:196-197` and `CASE_SHA256` equal the actual hashes; the document digests in `cells.json` match.
- `plugin_parity.py:1171-1176` compares each provider to `cells.json` by exact text, so a change made to both copies is caught.
- The mutation test covers all four C14 mutations for each harness, on one side and on both.
- The link anchor `capture-usage-by-phase` exists; the version is 0.2.15 in `PLUGIN_VERSION` and both `plugin.json` files.
- The guidance agrees with the "If entry refuses" paragraph in the process-phase skill.

**Standing check, matchers tried**
- `state["worktrees"].get(key, {})` with null and list bindings: F1.
- The run's `worktree` used as a dict key, with a list and an object: F1.
- `run.get("activation")` truthiness with `0`: N, correct.
- `history.digest(str(root))` with a non-UTF-8 root: F2.
- `rpartition('if __name__ == "__main__":')`, `startswith("This driver has…")` and `body.count(line) == 1` in `tests/test_plugin_parity.py`: test scaffolding, read only, style.
- `worktree_roots` parsing with `item[9:]`: an existing helper, unchanged and reused.

## Could not check

- **V1–V9:** not run. The author's `evidence/phase-1/gates.md` records exit 0 for V1–V4, among the entries I read, on tree `bf4c5a99`. That tree differs from HEAD only by `.devtools/reach-evidence.json`. I did not audit the whole log.
- **C12 path and permission refusals, and the parity probe's snapshot after `git worktree add` and `remove`:** read only.
- **Rendered site pages:** I read the HTML source only.
- **Live client behaviour:** out of scope per spec §9.

VERDICT: APPROVE
