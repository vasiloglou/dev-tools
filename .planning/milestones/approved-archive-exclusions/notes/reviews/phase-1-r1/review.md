# Review: phase-1-r1, approved-archive-exclusions

All 24 SHA-256 values in the brief match the files, and `git diff HEAD` hashes to the briefed `diff.patch`. I read files and ran only `shasum` and read-only git commands; no project code, tests or remote commands ran.

**Answer:** by reading, the changed rule meets the spec's D1–D3 and admits only the #238 shape. It does not open any other link, any source root, or scope-refresh beyond its existing contract. The findings are one residual on how the planning link is identified and three test and wording gaps; none shows the rule to be wrong.

## 1. Findings

Classes are suggestions; the ledger assigns them.

**F1. The exception follows the spelling `.planning`, not the project's planning folder.** Suggested class: hardening. Read only, not run.
- **Where:** `skills/components/scripts/components_index.py:3360` and both plugin copies.
- **What is wrong:** the workflow resolver takes the planning folder from `planning_dir` (`skills/workflow-routing/scripts/setup.py:314-320`), and the reader itself reads that setting at `components_index.py:1603-1605`. The new test compares the alias with the literal `root / '.planning'`.
- **Input a:** `.devtools/phase_tool.settings.json` holds `{"planning_dir":"plans"}`, with a tracked `plans -> .history` and an approved content-pinned row `.history/milestones/demo/evidence`. The reader returns `unsafe_path plans`. Plan section 7 rules this ("renamed link"), so it is as decided, but `build.md` does not say so.
- **Input b:** the same project also has a tracked root link `.planning -> vendor` and an approved content-pinned row `vendor/milestones/x/gen`. The baseline returned `unsafe_path .planning`; the new rule admits it, although `.planning` is not that project's planning folder.
- **Consequence:** in a project with a renamed planning folder, the exception reaches a link by name only. It is bounded: the row still needs the owner's approval, a content pin, the `milestones/NAME/dir` shape and two-way disjointness from source roots.
- **Repair:** D1's wording permits this and the spec forbids new path resolution, so record it as a residual in the close answer to "Which paths became eligible", or have the owner rule on it.

**F2. The nine structural refusals and scope-refresh run against dvtm only.** Suggested class: completeness (style by the brief's definition: no observable consequence today).
- **Where:** `tests/test_tools.py:266-311`; both tests use `WORKFLOW_READER` (lines 290, 292 and the refresh test).
- **What is wrong:** the spec's "Both agents read the same file" promises the same paired acceptance and refusal cases for both copies. Only `test_approved_planning_archive` is parametrized by provider. The observations' "11 cases" is 2 + 9, which confirms it.
- **Consequence:** dvtp's T4 refusals and refresh rest on byte identity, which I confirmed (`00546ae1…` for all three copies), not on a run.
- **Repair:** parametrize the provider as the acceptance test does.

**F3. The guards assert the cause only, not the path refused.** Class: style.
- **Where:** `tests/test_tools.py:291, 293`.
- **What is wrong:** any `unsafe_path` from elsewhere would satisfy them. `evidence/phase-1/observations.md` records that the phases guard was first stopped by `route_conflict` before the reader.
- **Checked:** by reading, each of the nine cases stops returning `unsafe_path` if its own condition is removed, so none passes for the wrong reason today.
- **Repair:** assert `.planning` or `mirror` in the recovery text.
- **Untested inputs, refused by reading:** `docs/.planning -> ../.history`; a `.planning` link whose target is inside the archive; a row equal to `target/milestones`.

**F4. The guide no longer states two refusals the reader still makes.** Class: style.
- **Where:** `skills/components/references/build.md:42-50` and `docs/components.html:112`.
- **What is wrong:** line 42 dropped "including their ancestors", and neither text says the link must be at the repository root.
- **Input:** `docs/.planning -> ../.history` with the documented archive returns `unsafe_path docs/.planning`, while the guide reads as if the exception applied.

## 2. Checked and found true

- **Decision owner:** `authorized_exclusions` (3353-3363) is the only place the overlap rule is judged. Its one caller is `workflow_scope:3634`, and scope-refresh reaches it through `workflow_scope:3403`. No other `.py` file calls it, so the keyword-only `source_roots` breaks no caller.
- **No new refusals:** the new condition accepts a superset of the baseline, and overlap with the link itself is refused first, as before.
- **Other links:**
  - A second alias over the archive is refused whichever sorts first (`mirror`, or `.claude/x`).
  - A non-root `.planning` is refused.
  - A link inside the linked tree pointing into the archive is refused.
  - The vendor cases (`above-exclusion`, `excluded`, `in-exclusion`) use a link named `alias` and stay refused.
  - `.planning -> vendor` with row `vendor/mirror` is refused, as it is not under `milestones`.
- **Shape:** a row equal to the target, `target/milestones` or `target/milestones/NAME`, a file, a paths-only pin and a missing directory are all refused. A row named through the link is refused earlier by `safe_index_path` (3127-3131).
- **Source roots:** `roots` is `package_dir` plus every `extra_source_dirs` entry, and `overlaps` is two-way, so above, equal and below are refused. The catalog check that follows is unchanged.
- **Scope-refresh:**
  - The overlap check precedes the inventory comparison, so a refused shape writes nothing even with a stale pin.
  - Writes go to real paths through `replace_all`.
  - A refreshed scope still needs a new approval, which the refresh test asserts.
- **Retarget:** an unstaged retarget fails the blob comparison in `directory_aliases`. A staged one changes the binding and so the inventory, giving `stale_proof`.
- **Matchers tried, by reading:**
  - `alias != root / '.planning'`: with the F1 inputs, and with `.Planning` on a case-insensitive volume, which is refused.
  - `is_relative_to(target / 'milestones')`: with `.history/phases/01/result`, `.history/Milestones/…` and `.planning -> .history/milestones`; the first two are refused and the third is consistent.
  - `len(parts) < 2`: with zero, one and three segments.
  - `overlaps(directory, source)`: with a source root spelled in another case on a case-insensitive volume. It compares lexically and would not see the overlap, the same pre-existing weakness as the root and module checks. Style, not run.
- **Tests:** archive names vary (`.history/milestones/demo/evidence`, `.plans/milestones/old/notes/run-2`), with Java, shell and Python members. The proof is asserted unchanged across every refusal in the paired test.
- **Pins and delivery:**
  - `ruling_sha256` in `scope.json` equals each ruling file's hash.
  - The `ci_local.sh`, `release_plugins.py` and `CASE_SHA256` pins equal the current runner and catalog hashes.
  - The `cells.json` guide pin moved from the old plugin-copy digest to the new one (`ea0e0bca…` to `761d02f3…`).
  - The version is 0.2.105 in all three places.
  - The `#scope-approval` anchor exists.
- **GND-first:** the diff holds exactly the declared decision `planning-archive-overlap` in its declared consumer. There is no second owner, undeclared policy or new setting. No model rule exists for it, as the plan gate accepted.

## 3. Could not check

- **Issue #238 itself.** No remote access and no local copy; I relied on the plan's quoted reproduction.
- **Every run-only claim.** That covers the red-first failure, the 11, 12 and 51 case counts, the parity run, the build, the strict index and the `../repro.py` replay. `observations.md` appeared during this review and is not hash-bound by the brief.
- **Staged and range commit checks (T6).** The observations do not record them. The new `scope.json` digest `bc51ae8d…` is not among the eight digests in this clone's approval, and `verification.json` is unchanged, so the search proof is pending owner scope approval, as the brief says.
- **The first-hour checkpoint.** The observations say no clock was kept.
- **The phases guard under dvtm.** Whether `--workflow phase` routes cleanly needs a run.
- **Components-only sync delivery.** With no workflow resolver and no workflow requested, I read `workflow_route` (3179-3182) as still raising `unsafe_path .planning/STATE.md` on a linked planning folder. Plan section 7 keeps this, so #238's layout stays refused there.

VERDICT: APPROVE
