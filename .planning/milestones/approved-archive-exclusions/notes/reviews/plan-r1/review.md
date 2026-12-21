# Review: plan-r1, approved-archive-exclusions

The plan file's SHA-256 matches the brief (`f90ccd10…0a3c`) at HEAD `125ea91a7c77`. I only read files and ran read-only git commands; no project code or tests ran, and nothing was edited.

**Answer to the question:** the design in section 2 can meet #238 and keeps the four protections by construction. The findings are about what the plan's frozen close commands actually prove and about two boundary statements the plan gate is asked to decide. None shows the design to be wrong.

## 1. Findings

Classes below are suggestions; the ledger assigns them.

**F1. The `guards` close command no longer runs the existing approval, ruling and inventory refusals** (plan line 12, `dvt-close.requirements.guards`). Suggested class: hardening.
- **What is wrong:** `-k workflow_directory_alias` does not select `test_workflow_index_verification`. Its `scope` case (`tests/test_tools.py:484-527`) is the direct reader test for absent approval, a stale member byte, a staged altered ruling, a duplicated approval value, unrelated source beside an exclusion, and a symlinked member. The phase edits `authorized_exclusions` (`skills/components/scripts/components_index.py:3314-3381`), which is the function that case judges.
- **Consequence:** all five declared close commands can exit 0 with that case never run against the changed reader, although O2 (plan line 72) names those protections. The `pins` command covers part of this through the commit-check tests, but not the duplicated approval value or unrelated source beside an exclusion.
- **Reproduce:** compare the selector with the test names at `tests/test_tools.py:152-476`. The prior close ran `-k 'workflow_directory_alias or workflow_index_verification'` (`verified-directory-aliases/003-close.md`, fourth gate, 51 passed).
- **Repair:** restore that selector.

**F2. The `build` close command does not check what O4 and section 9 promise** (plan line 12 against lines 74 and 125). Suggested class: hardening.
- **What is wrong:** O4 says "verify exports, parity" and section 9 says "Verify the build against origin/main". The declared command is plain `build_plugins.py --check`, which only says the plugins match the skills. The export comparison is the separate gate `--check --parity-base "$(git merge-base origin/main HEAD)"` (`.devtools/project.md`, Gates table).
- **Consequence:** the close can record `build` exited 0 with no export comparison. The staged and range `check.py` gates in O4 are also prose only.
- **Reproduce:** read `devtools/build_plugins.py:5-6, 990-996`. `run_command` (`milestone_state.py:577-587`) accepts `$(...)`, so the parity form can be declared.

**F3. The boundary is bound to `milestones/<name>/`, and the plan does not say what happens to the phase layout** (plan lines 41-44; section 7, lines 100-102). Suggested class: completeness.
- **What is wrong:** O1 claims both plugin readers. The phase workflow keeps its work under `<planning>/phases/NN-slug/`, including `NN-EVIDENCE` (`phase_tool.py:451-461, 4142`). The planning folder name is also configurable (`components_index.py:1605`), while the exception is keyed to the literal `.planning`.
- **Consequence:** a roadmap project with the same aliased planning folder and an approved archive under `phases/` still gets `unsafe_path .planning` after release. The shared `build.md` text both plugins ship would describe only the milestone case.
- **Reproduce:** read only. Section 10 sends this boundary to the plan gate, so the plan should either list `phases/` and a renamed planning folder in section 7 with a reason, or widen the rule.

**F4. "Outside every configured source root" reads one way only** (plan lines 42-44). Suggested class: hardening.
- **What is wrong:** the reader's other disjointness tests are two-way (`overlaps`, `components_index.py:3483`; the catalog test at 3357-3358). The plan's wording allows a spec that tests only "archive inside a root".
- **Consequence:** an archive directory that contains a configured extra source root could be admitted with the alias in place, hiding that root's uncounted files. The existing `modules.intersection(members)` test catches counted modules only.
- **Reproduce:** read only, not built. Repair: say "disjoint in both directions" and add one negative case to O2.

**F5. The plan does not say where the new fixture bytes and the reproduction live** (plan lines 11, 24-25, 61-63, 95-96). Suggested class: completeness.
- **What is wrong:** the prerequisite input is `inputs/host` only. O1 also needs Python, shell and Java archive members, a scope file, a ruling and an approval. Section 1's baseline cites `../repro.py`, which is outside the repository and has no digest.
- **Consequence:** any `.py`, `.sh` or `.java` file committed under dev-tools' own `.planning` is a census candidate (`components_index.py:3604-3625`).
  - Under `required-component-index/notes/phase-1-corpus/`, it changes a content-pinned row of dev-tools' `scope.json`.
  - Under this milestone, it needs a new row.
  - Either way the milestone stops for an owner approval that `auto=true` does not cover. Section 6 foresees the hold but leaves the choice open.
- **Reproduce:** read `.devtools/components/scope.json` (the `required-component-index/notes` row) beside the candidate rule.
- **Repair:** state that the archive fixture is generated in `tmp_path` at test time, as `exclude()` does in `tests/test_commit_checks.py`, and record the digest of `repro.py` wherever it is kept.

## 2. Checked and found true

- **The blocker:** the refusal is `components_index.py:3353-3355`. An exclusion beneath an alias target raises `unsafe_path` naming the alias, which matches the plan's second output line. Nothing else in `workflow_scope` refuses that layout.
- **Real directory:** a ruling or row that names the path through the link is already refused (`safe_index_path`, 3127-3131), so "the ruling must name the real directory" holds today.
- **Vendor protection:** the `above-exclusion`, `excluded` and `in-exclusion` cases (`tests/test_tools.py:236-250, 282`) use a link named `alias`; the rule in section 2 leaves them refused, and `guards` selects them.
- **Retarget (O3):** an unstaged retarget is `unsafe_path` (3513-3517). A staged one changes the binding (3540, 3629) and so the inventory, giving `stale_proof` (3804-3805).
- **Scope-refresh:** it calls `workflow_scope` with `stale` (3395), so it takes the same checks without separate code.
- **Content pin:** a row with no `pin` is content-pinned; only `"paths"` is accepted otherwise (3349, 3476-3480).
- **Views and plugins:** staged and historical views are isolated checkouts carrying only the outside approval (`check.py:997-1057`). The three reader copies are the same length, and both plugins ship the routing scripts.
- **Prior contract:** section 2 of the earlier alias plan forbids overlap at either end including ancestors, and its close lists no open questions.
- **Pinned input:** the `host` tree id is identical at `34e4d29a`, `079922cf` and HEAD.
- **Declarations:** `"application":"first"` with one decision is valid (`phase_tool.py:1877, 1913-1920`). Treating a structural check as not a Boolean rule follows `generated-scope-pins/notes/phase-1-spec.md:61`.
- **Other facts:** plugin version is 0.2.104. The `pins` selectors exist, as does `ci_local.sh parity`. The docs sentences to correct are `build.md:41-42` and `docs/components.html:112`. The four-call ceiling matches `auto-intake.md`.

## 3. Could not check

- **Issue #238 itself.** The brief forbids remote access and there is no local copy. I could not confirm the issue's expected result, its fixture layout, or whether it asks for anything beyond `milestones/<name>/` (this bears on F3).
- **`../repro.py` and its beast-3 run.** The script is not in the repository.
- **Run-only claims.** "55/55 modules", the `cleanup.scan` staleness and the admission digest need commands I was told not to run.
- **An adjacent refusal, read only.** In a components-only sync delivery with no workflow requested, `workflow_route` probes `.planning/STATE.md` through `safe_index_path` (3179-3182), which I read as raising `unsafe_path` when `.planning` is a link. Plugin readers do not reach that branch, so it is outside this plan, but it is a second place a linked planning folder is refused.
- **The directory digest** in `dvt-prerequisites`. I checked tree identity instead of recomputing it.

VERDICT: CHANGES_REQUESTED
