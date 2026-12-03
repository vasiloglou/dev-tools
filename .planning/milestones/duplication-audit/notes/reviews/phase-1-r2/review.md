# Review: phase-1-r2 (round 1 F1–F7 fixes)

All 18 files match the SHA-256 values in the brief. The round 1 findings ledger isn't in this checkout: there is no `reviews/phase-1-r1/`. So I judged F1–F7 by the brief's one-line labels, the spec, and the code. Nothing in the repository was edited. My probe projects ran in a scratch folder, and I deleted it afterwards. `git status` shows the same 17 entries as at the start.

## 1. Findings

**F1 (hardening): a phase folder named in decomposed Unicode (NFD) can't be adopted as legacy.**
- **Where:** `skills/phase/process-phase/scripts/phase_tool.py:1077`, and the same comparison at `:1162` and `:2461`.
- **What's wrong:** the legacy plan set's paths come from `git ls-tree -rz`, which Git stores in composed form (NFC) on macOS, where `core.precomposeunicode=true`. They are compared as plain strings against `rel(pl.root, marker.parent)`, which keeps whatever form the name has on disk.
- **What I ran:** I renamed `01-scan` to `01-scän` in NFD (`'01-sca\u0308n'`), committed, set `gaps_found`, and ran `dedup-init 01 --approved-rev <HEAD>`.
- **What happened:** exit 1, "revision has no previously approved plan set for this phase". It should exit 0. `git ls-tree` lists `01-sc\303\244n/01-01-PLAN.md`, which is the NFC form.
- **Coverage:** the committed Unicode test only covers NFC, which Python writes by default. Even if adoption succeeded, the dictionary lookups at `:1162` and `:2461` would miss in the same way. An unchanged legacy plan would then be treated as changed.

**F2 (hardening): a valid Python candidate that isn't UTF-8 is refused.**
- **Where:** `phase_tool.py:1216`, which calls `data.decode()` with UTF-8 only.
- **What I ran:** a candidate `src/widget/job.py` containing `# -*- coding: latin-1 -*-\n# caf\xe9\ndef submit():`, cited at `line: 3` with `reuses`.
- **What happened:** exit 1, "'utf-8' codec can't decode byte 0xe9…". It should exit 0, since `ast.parse(data)` accepts this file. The same applies to non-Python candidates in any encoding other than UTF-8.

**F3 (completeness): some error messages still don't name the field at fault.** Error text from Python exceptions reaches the user unchanged (`:1300`).
- A deferred candidate object with no `"plan"` key (`:1208`) gives the message `plan ## Reuse: 'plan'`.
- A capability line that isn't valid JSON (`:1193`) gives `plan ## Reuse: Expecting property name enclosed in double quotes: line 1 column 20 (char 19)`. It doesn't say it was a `capability:` row, or which one.
- By contrast, `adds` errors do name the task and field.

**F4 (completeness): three behaviours the spec lists have no test.** In each case the code is correct; I checked it by probe only.
- **Case E**, a null candidate with no `search` (or a blank one): exits 1 correctly.
- **Case J**, an `--approved-rev` from an unrelated orphan history: exits 1 correctly.
- **Case M**, an accepted receipt that is tampered with and committed in a completed phase: exits 1 with "damaged historical plan receipt".

**Style, with no breaking input:** when an explicit `--approved-rev` isn't reachable, the message (`:1000`) says "make the initial commit before planning". That remedy doesn't fit this case.

## 2. What I checked and found true

- **Committed removal:**
  - `dedup_read` refuses a tracked file that is missing or changed, and a path that appears in `HEAD` history but is now gone.
  - `test_committed_removal_cannot_readopt_phase_as_legacy` passes.
  - The contract can't be recreated through `dedup_init`, because it calls `dedup_read` before publishing.
- **Legacy gate preserved:**
  - With no contract, the dedup check is skipped unless the phase is at `tests_approved` or is `gaps_found` with plans.
  - With a contract, unchanged legacy plans are skipped at the gate. An explicit `check --plan` keeps the old result.
  - The DEC override works for legacy phases and is refused for adopted ones (the parametrized test N).
  - Advancing without Git was already refused by the old tool (exit 2, branch check), so the new lock (exit 1) is not a regression. I compared the old and new tool side by side.
- **A–N coverage:**
  - The 12 new named tests pass (12 passed in 39.7s).
  - Each case has at least one test; the gaps are listed in F4.
- **Physical source lines:**
  - The form-feed test passes.
  - In my probes, lone `\r` line endings, a UTF-8 BOM, and a decorated `def` line were all accepted, and the excerpt matches the line Python's parser reports.
- **Unicode Git paths:**
  - A candidate named `src/widget/jöb "q".py` is accepted. The code reads only the `mode type oid` part of `ls-tree` and `ls-files` output, so Git's quoting of the path doesn't matter.
  - `ls-tree -rz` is used for the legacy set, and pathspecs are `:(literal)`.
- **Single validation:**
  - `check_plan_reuse` has exactly two callers: `check_doc_file`, and `gate_problems` once per plan.
  - `advance_locked` calls `gate_problems` once and publishes the collected `accepted` results without validating again. It rechecks only the plan's digest under the lock.
- **Other:**
  - An unreachable or abbreviated `--approved-rev` is refused, and so are upper-case IDs.
  - `build_plugins.py --check` exited 0, and the source and plugin copies of `phase_tool.py` are byte-identical.
  - The reference text, the template, the SKILL text and the site paragraph are in place.

**Matchers I tried, with the input:**

| Matcher | Input | Result |
|---|---|---|
| `dedup_revision` full-ID pattern | `"00"*40`, `HEAD`, an upper-case SHA | all refused, as they should be |
| `## Reuse` section pattern and `capability:` row pattern | malformed JSON row | refused, but see F3 |
| `dedup_path` | `../jobs.py`, list value | both refused |
| Physical-line split | `\r`, `\x0c`, BOM | correct |
| Legacy plan-name pattern and parent comparison | NFD folder | fails (F1) |
| `ls-tree` output split | quoted Unicode path with spaces | correct |

## 3. What I could not check

- **Round 1's exact findings:** the ledger is absent, so I relied on the brief's one-line labels.
- **Windows (`msvcrt` locking, CRLF checkouts):** not run on this macOS machine.
- **Concurrent advances beyond the existing two-thread registration test:** not exercised.
- **Full suites:** not run, as the brief asked.

VERDICT: APPROVE
