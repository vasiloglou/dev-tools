# Review of phase 1, round 1 (`phase-1-r1`): `HEAD` c2b0a86 plus the working tree, against `phase-1-spec.md`

I ran this read-only. All 17 files the brief names have the SHA-256 the brief gives, so I read the bytes it names. I ran my reproductions in `/private/tmp/rv74-scratch` and a baseline copy taken with `git archive HEAD` into `/private/tmp/rv74-base`, both outside the repository. The working tree is unchanged.

**I recommend not approving phase 1 yet.** Three findings are blocking: two are faults in how a phase adopts the new check or keeps an old approval, and one is missing tests the spec requires.

## 1. Findings

**F1 (blocking: adoption and provenance). Removing a committed contract is not an error, and a legacy re-init then grandfathers unapproved plans.**
- **Where:** `skills/phase/process-phase/scripts/phase_tool.py:1033`, `:1140` and `:1066–1070`.
- **What is wrong:**
  - `dedup_read` only notices a missing contract while the Git index still tracks it. After `git rm` and a commit, the contract reads as absent (None).
  - For a completed phase, `dedup_plan` then returns None, so the plan gets only the old component check.
  - In a gap phase, `dedup-init --approved-rev` accepts any reachable full commit, including the current `HEAD`. It does this even when the phase already has accepted receipts.
- **What it breaks in the spec:**
  - Case G: "Removing a committed contract remains an error."
  - D6: "Do not infer historical approval from the current working tree."
  - D6: "A missing tracked contract … in an adopted phase is an error."
- **Reproduction (R1, R1b), both observed:**
  - Adopt phase 01 with a plan that has no `capability:` rows. While the contract is tracked, `check --plan` exits 1.
  - Run `git rm` on the contract and commit, then mark phase 01 complete. `check --plan` now exits **0**.
  - Second variant: in an adopted phase at `gaps_found`, add a new `01-02-PLAN.md` with no rows. `check --plan` exits 1.
  - Commit the removal of the contract, then run `dedup-init 01 --approved-rev <HEAD>`. It exits 0 and records both plans as legacy. `check --plan` on `01-02` then exits **0**.

**F2 (blocking: compatibility). Previously approved legacy plans are now hard-blocked at the gate by the old reuse rules, and a DEC cannot waive it.**
- **Where:** `phase_tool.py:2428–2434`.
- **What is wrong:**
  - `gate_problems` runs the whole of `check_plan_reuse` on every plan. That includes its old `searched:`, `external:` and `reuse:` checks, which were never conditions of the gate before.
  - It does this even for a grandfathered plan whose bytes match the approved revision.
  - Every problem prefixed `dedup:` counts as hard, so a DEC override cannot waive it.
- **What it breaks in the spec:**
  - D6: "identical bytes retain the old validation outcome."
  - D7: legacy phases keep the existing gate, including its DEC behaviour.
- **Reproduction (R2), observed:**
  - Write a legacy plan without an `external:` line, commit it, and set the phase to `gaps_found`.
  - Run `dedup-init 01 --approved-rev <that commit>`, then `advance --to plan_approved`.
  - It refuses with `hard: ["dedup: plan ## Reuse: missing external: line"]`.
  - Baseline `HEAD`, same input: the only problems are the two `missing artifact:` entries and `hard: []`, so a DEC can waive them.

**F3 (blocking: completeness against the approved spec). The new tests cover a fraction of cases A to N.**
- **Where:** `tests/test_tools.py:3948–4025`.
- **What exists:** three tests. They cover part of A, C, E and K, plus one direct-gate refusal.
- **What is missing:**
  - B: a declared function in an existing module.
  - C: a missing file and an out-of-range line.
  - D: `new because` with a checked candidate.
  - F: a missing receipt together with a valid row.
  - G: legacy `check --plan` on valid and invalid old plans, and an interrupted retry.
  - H: the generated plugin and a freshly synced project.
  - I: a conflicting retry and an out-of-order phase.
  - J: a missing or unrelated revision.
  - L: partial and concurrent retries.
  - M: all of it.
  - N: the DEC behaviour in both modes.
- **Why it blocks:** the spec says "Cases A–N specify the required implementation gates." F1 and F2 got through because of these gaps.
- **How I checked:** by reading the tests.

**F4 (hardening: a matcher fitted to its examples). The recorded excerpt can be the wrong line.**
- **Where:** `phase_tool.py:1198` and `:1205`.
- **What is wrong:** `data.decode().splitlines()` splits on `\x0c`, `\x1c`–`\x1e`, `\x85` and `\u2028`. The AST's `lineno` counts only newlines, so the two numberings drift apart.
- **Consequence:** the accepted receipt records the wrong excerpt and digest, which phase 3 will consume. The line-range check also counts lines wrongly.
- **Reproduction (R3), observed:**
  - Candidate file: `"X = 1\x0c\ndef submit():\n    return 1\n"`, with a row pointing at `line: 2`.
  - The check exits 0 but records `excerpt: ''`. It should record `'def submit():'`.
- **Fix:** split the raw bytes with `data.splitlines()`.

**F5 (hardening: a matcher fitted to its examples). The legacy init fails for a phase folder with a non-ASCII name.**
- **Where:** `phase_tool.py:1068`.
- **What is wrong:** `git ls-tree -r --name-only` runs without `-z`. Git quotes non-ASCII paths in that output, so the parent and name comparison never matches.
- **Reproduction (R6), observed:**
  - Roadmap slugs aren't restricted to ASCII, so a phase folder can be `01-scän`.
  - `dedup-init 01 --approved-rev <HEAD>` exits 1 with "revision has no previously approved plan set". The plans are in that revision, so it should exit 0.

**F6 (hardening). The new diagnostics don't say what is wrong or where.**
- **Where:** `phase_tool.py:1106`, `:1183` and `:1273`.
- **What is wrong:** `adds` is parsed as raw JSON, and the broad `except` turns parse errors and missing keys into bare messages.
- **Reproduction (R5), observed:** write `- **adds:** \`[{"target":"src/widget/scan.py"}]\`` with backticks, the style every other task field uses. The check reports `plan ## Reuse: Expecting value: line 1 column 1 (char 0)`, naming neither the task nor the field.
- **By reading only:** a row that lacks `"candidate"` would surface as just `'candidate'`.

**F7 (style: the refactoring review).**
- Advance validates each plan twice, once in `gate_problems` and again at `:2510`. Running it once and passing the results through would be simpler.
- The `## Reuse` section regex now exists in three copies: `parse_plan`, `check_plan_reuse` and `dedup_plan`. `dedup_plan` could take the body `check_plan_reuse` already extracted.
- `dedup_publish` is a second atomic-publish helper beside `rehearsal_store` (`:2834`).
- `dedup_plan` is about 80 lines that mix resolving which base applies (contract, legacy, supplement, accepted or retained) with building the inventory and validating rows. It would split cleanly into those parts.
- Catching `TypeError`, `KeyError` and `AttributeError` broadly can hide programming errors as messages to the user.
- The old prefix "could not read the component search configuration or receipt:" was dropped.
- In the `NN-\d+-PLAN.md` pattern the dot isn't escaped.
- By reading only, with no failing input built: a glob entry under `files`, such as `src/widget/*.py`, would be treated as a missing module that needs its own row.

## 2. What I checked and found true

- **Tests:**
  - `tests/test_tools.py`: 245 passed, 3 skipped, including the 3 new tests. My scratch file imported the suite by wildcard, so pytest ran it there against the same working tree.
  - `test_phase_branches.py`, `test_search_requirement.py` and `test_plugins.py`: 57 passed. My first attempt at these hit the 10-minute background limit and was stopped; the rerun finished.
- **Generated files:**
  - `build_plugins.py --check` exited 0.
  - The plugin copy of `phase_tool.py` has the same hash as the source.
  - `components_index.py --check --strict` exited 0.
  - The `dvt-milestone` plugin has no `phase_tool.py`, so its version bump alone is correct.
- **Behaviour that matches the spec:**
  - Deferred producers (case M, observed): an earlier-wave transitive prerequisite exits 0; a same-wave producer, a missing dependency and an undeclared producer symbol each exit 1.
  - In an adopted phase, `dedup:` problems are hard and a DEC cannot waive them.
  - The candidate is pinned to the base: changing the file in the working tree doesn't change the result.
  - The public signatures are kept: `check_doc_file` is unchanged and `check_plan_reuse` only gains an optional argument.
  - `advance` and `dedup-init` share the existing `registration_lock`.
- **Matchers tried:**
  - The full-commit regex (40 or 64 lowercase hex): it states the whole token, which is fine.
  - `dedup_path` with `../jobs.py` (rejected, also in the new test), an absolute path (rejected by reading) and a symlink in the base tree (rejected by reading).
  - The `capability:` line regex: it requires the prefix at the start of a line, so the template's HTML comment is not read as a row.
  - `Path.is_relative_to('.')` for a flat layout: True.
  - The `\x0c` input (F4), the non-ASCII folder name (F5) and backticked `adds` (F6).
- **Ruled out:** a project without Git. The change refuses `advance` there, but baseline `HEAD` already refuses it (`BRANCH_SCAN`, exit 2), so it isn't a regression.

## 3. What I could not check

- **Case L** (concurrent transitions): I didn't run two processes against each other.
- **Windows** (the `msvcrt` lock path): no Windows host here.
- **Case M, second half:** a completed phase whose base commit is no longer available. I didn't build that fixture.
- **Codex:** I didn't run the skill under it.
- **`docs/phase.html`:** I read the change but didn't render the page.
- **The full cross-platform suite:** this project runs it at milestone close.

VERDICT: CHANGES_REQUESTED

This is only the monitor I set closing. It reports the result I already used in the review: 57 passed in the three remaining suites. My review stands as written, and the verdict is still CHANGES_REQUESTED.
