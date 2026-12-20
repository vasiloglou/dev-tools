# CI-verifiable component scope approval

**Status** — Draft, amended 2026-12-19. The first draft (SHA-256 `8ca3132229112c7d75b29321a196c6bc66e605bc30fa0a7518bc92fe144d6472`, commit bfe07363) was reviewed once by agy (gemini-4-neon-high), round [plan-r1](reviews/plan-r1/), verdict CHANGES_REQUESTED, six findings. Amendment 1 (e5b505d0) applies the owner's ruling on Q1 and repairs F1–F6; amendment 2 adds [#235](https://github.com/vasiloglou/dev-tools/issues/235) (the delivered CI template and the missing format description). **The amended bytes are not reviewed.** No plan ruling. Driver: Claude Code (claude-opus-5-5). Evidence lane at the owner's choice (2026-12-19, in conversation).

**Goal** — dev-tools' manually dispatched **Commit checks** and an adopting project's delivered components check pass for a pull request whose commits keep or change `.devtools/components/scope.json`, and the staged commit hook accepts a commit that changes it, without ever taking the scope approval from the checkout (ruling D3 of `required-component-index`), and without breaking `main` or other open pull requests during a release.

**Completion** requires O1–O4 in the single required phase, the independent close review, a question sweep, a separate owner ruling and a verified numbered close record.

dvt-mvp {"version":1,"outcome":"A two-commit release-style pull request that refreshes the generated-plugin scope pins passes the staged hook and the range check, with the approval naming both the old and the new scope digest and supplied only from outside the checkout","core":["phase-1"],"requirement":"O3","command":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_commit_checks.py -k scope_approval","expected":"The staged hook exits 0 for a commit that changes scope.json under a clone approval naming its digest; check.py --range exits 0 over both commits in a clone with no local configuration when DEVTOOLS_COMPONENT_SCOPE_APPROVAL names both digests; each of these refuses with ambiguous_scope: an approval naming neither digest, a malformed or empty list, an empty variable with no clone approval, a clone value and a variable that differ, an approval only in a committed file, and a direct or --range run whose scope.json is staged but not committed","checkpoint":"First focused run or 90 minutes of phase-1 implementation, whichever comes first"}

dvt-close {"phases":["phase-1"],"questions":["Which approval sources and digest lists did the staged hook, the local range check and the simulated CI job each accept, and which did they refuse?"],"requirements":{"commit-checks":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_commit_checks.py -k scope_approval","index":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k \"workflow_index_verification or workflow_directory_alias_guard or scope_check\""},"slow":{"command":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_commit_checks.py -k fresh_clone_ci_job","trigger":"At milestone close on beast-3 with focused tests only","reason":"Runs the commits job's own shell steps from gates.yml in a fresh clone with only the environment approval, which is the closest proof available before merge"}}

dvt-plan-review {"driver":"claude"}

dvt-prerequisites {"version":1,"outcome":"O1","input":{"revision":"596696d352dc69d54ab8174e481869fa4bf6bf97","path":".devtools/components/scope-rulings","sha256":"88e05b73756763d53a0ca41734984bac38be189a33c462e4d000abad63383b26"},"command":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_commit_checks.py -k scope_approval","edges":[],"adoption":{"mode":"incremental","decisions":["scope-approval-source","scope-approval-digests","staged-scope-candidate"],"consumer":"components_index.authorized_exclusions","application":"first"}}

## 0. Binding design rules

- **D3 stands.** The approval is independently provisioned by the owner and is never read from the checkout, a commit, a pull request or the scope file itself. The checkout still supplies only `scope.json` and its rulings, whose digests must match an approved digest exactly.
- **Owner-controlled sources only.** Locally, the clone's `git config --local devtools.componentScopeApproval`, as today. In CI, a GitHub Actions *repository variable* the owner sets; a pull request cannot change it. The staged hook reads only the clone's configuration.
- **Every commit is judged at itself.** In the range view each commit's `scope.json` must match one approved digest; none is skipped. In the staged view the candidate commit is the index.
- **Fail closed.** A missing, empty, malformed, conflicting or unmatched approval stays `ambiguous_scope` (exit 2). No inference from ownership, CI context or a passing earlier commit.
- Apply the [standing design rules](../../../../.devtools/project.md#standing-design-rules) by name at the spec gate, including paired plugin coverage.

## 1. Scope, sources and authority

| ID | Source and observed constraint | Proposed obligation and proof |
|---|---|---|
| O1 | Observed 2026-12-19: manual run 50461064186 of #232 and a fresh clone of `main` at 596696d3 both stop the component index on `ambiguous_scope`, because `skills/commit-checks/scripts/check.py` (about line 1045) copies the approval only from the invoking clone's local configuration, which a runner never has. [#235](https://github.com/vasiloglou/dev-tools/issues/235) Impact 2–3 reports the same for an adopter: the approval must be set by hand in every clone, and CI cannot see it. [Ruling D3](../../required-component-index/notes/phase-1-ruling.md) requires an independently provisioned digest. | Phase 1: `check.py --range` also takes the approval from the `DEVTOOLS_COMPONENT_SCOPE_APPROVAL` environment variable, under the rules in §2. |
| O2 | Observed 2026-12-19 on #232 and #234: the staged hook builds its checkout with `HEAD` at the parent, and `committed_scope_file` in `skills/components/scripts/components_index.py` (line 3297) requires `HEAD:` and `:0:` both to equal the file, so no commit that changes `scope.json` can pass it. Every release changes it (the generated-plugin inventories), and has needed `--no-verify`. | Phase 1: only when the reader is called with its explicit `--staged` or `--scope-from-index` argument are the scope file and rulings compared with the index; every other run keeps the `HEAD:` and index comparison, and `--scope-from-index` with `--range` exits 2. |
| O3 | Observed: the reader (`components_index.py` line 3329) accepts one digest, so during a release either the release pull request or `main` and every other open pull request fail, and a release pull request's commits before the pin refresh fail too (plan-r1 F1, F5). Owner ruling 2026-12-19: several approved digests. | Phase 1: `scope_sha256` may be one digest or a nonempty list of unique digests; a commit passes when its `scope.json` matches one of them. |
| O4 | [Project gates](../../../../.devtools/project.md#gates); `.github/workflows/gates.yml` job `commits`; contribution rules. [#235](https://github.com/vasiloglou/dev-tools/issues/235) Impact 3 and Expected behavior 3–4: the delivered `skills/commit-checks/references/components-check.yml` runs `check.py` on `pull_request` in a fresh clone with no approval source (checked 2026-12-19), and nothing in `skills/components/SKILL.md`, its `references/`, the commit-checks skill or `CONTRIBUTING.md` describes `scope.json`, its rulings or the approval (`references/build.md` line 46 says only "inspect the named real file"). | Phase 1 wires the variable into dev-tools' `commits` job and into the delivered `components-check.yml`, writes the format description and release steps (§5), ships the change in both plugins, and refreshes the index and generated packages. |

The owner chose the design on 2026-12-19: a repository variable for CI, the index as the staged candidate, and (after plan-r1) several approved digests. The alternative of no longer pinning the generated plugin folders was not chosen and is out of scope (§7).

## 2. Proposed behavior

- **Approval value.** `{"owner": "<name>", "scope_sha256": "<digest>"}` as today, or with `"scope_sha256": ["<digest>", ...]`: a nonempty list of unique lowercase SHA-256 values. Anything else is malformed.
- **CI.** The delivered `components-check.yml` passes the same variable to its `check.py` step, so an adopting project sets one repository variable. The `commits` job runs `check.py --range` with `DEVTOOLS_COMPONENT_SCOPE_APPROVAL: ${{ vars.DEVTOOLS_COMPONENT_SCOPE_APPROVAL }}`. In `--range`, `check.py` installs the approval in the isolated checkout's local configuration: the clone's value if present, else the environment value. An empty environment value (an unset variable renders as `""`) is absent. A clone value and a nonempty environment value that are byte-identical are one approval; if they differ, both are installed and the reader refuses them as conflicting.
- **Staged hook.** `check.py --staged` ignores the environment variable, installs only the clone's value, and passes `--scope-from-index` to the reader's judgment when the reader offers it (its search call keeps `--staged`). The reader then reads `scope.json` and each ruling from the index (`:0:`) and requires the working file to match. No checkout file, environment value or other inherited state selects this mode.
- **Release.** After refreshing the generated-plugin pins, the owner adds the new `scope.json` digest to the local approval and to the repository variable, keeping the old one, then dispatches the manual checks. After the release merges, the owner removes the old digest from both. `main` and other open pull requests keep passing throughout.

## 3. Dependencies and artifact homes

The component index search for this milestone (2026-12-19) found the two owners to extend, and nothing to add: `commits.check` (`skills/commit-checks/scripts/check.py`, builds the staged and per-commit views and copies the approval) and `components.index` (`skills/components/scripts/components_index.py`, `authorized_exclusions` and `committed_scope_file`). Also `.github/workflows/gates.yml`, the delivered template `skills/commit-checks/references/components-check.yml` (and the `check.py` digest it pins), the tests (`tests/test_commit_checks.py`, `tests/test_tools.py`) and generated copies under `plugins/`. Public test observations under `evidence/phase-1`. The repository variable is owner-held configuration on GitHub, outside Git.

## 4. Required phase and criteria

### Phase 1 — Accept an owner-held scope approval in CI and in the staged hook

dvt-obligation {"id":"O1","producer":"phase-1","consumer":"phase-1"}

dvt-obligation {"id":"O2","producer":"phase-1","consumer":"phase-1"}

dvt-obligation {"id":"O3","producer":"phase-1","consumer":"phase-1"}

dvt-obligation {"id":"O4","producer":"phase-1","consumer":"phase-1"}

One phase: the environment approval source (O1), the staged candidate (O2), several approved digests (O3), and the workflow, documentation and both plugins (O4). The phase spec defines the focused checks, including every refusal in the `dvt-mvp` line.

## 5. Documentation, skills and compatibility

No description exists today. Write one in `skills/components/references/build.md`, linked from its `ambiguous_scope` line: the `scope.json` format, the ruling files and their `ruling_sha256` and `inventory_sha256` (every member's path and bytes), the approval value, where it may come from (the clone's configuration, or the repository variable in CI), that a committed value is never accepted, and the steps after a change to an excluded root (new inventory digest, new approval). Add dev-tools' two release steps (add the new digest before dispatch, remove the old after merge) to `CONTRIBUTING.md`. An existing single-digest approval keeps working unchanged. A clone without the variable or a local approval behaves as today. Rebuild both plugins from their shared sources.

## 6. Risks and controls

- **A writable approval source.** Only the clone's configuration and a repository variable are read, never a value from the pull request, a workflow input or a committed file; a test plants the approval in a committed file and expects refusal.
- **A forged staged mode.** Only the reader's explicit `--staged` or `--scope-from-index` argument relaxes the `HEAD:` comparison, and never for `--range`; tests show `--range` and direct runs with a staged-only `scope.json` still refuse.
- **Variable drift.** A list missing the current digest fails closed with `ambiguous_scope`. A list that keeps an old digest after merge only widens approval to bytes the owner already approved; the release step says to prune it.
- **Pull requests from forks.** Whether a repository variable reaches a `pull_request` workflow from a fork is checked at the spec gate against GitHub's documentation; where it does not, the check fails closed with `ambiguous_scope`, as today.
- **Pre-merge CI proof.** Before merge, `gh workflow run` loads the default branch's `gates.yml`, and `gates.yml` (lines 122–128) runs the merge base's `check.py` when `.devtools/reachability.json` exists, as it does on `main`. A hosted run therefore cannot exercise this change until it is merged. The close relies on the fresh-clone simulation of the job's steps; the first hosted run after merge is a residual named at close.

## 7. Out of scope

No change to which roots are excluded, to how an inventory digest covers a root, to the generated-plugin pins, to the scope and ruling file formats, or to D3 itself. The approval value changes only as §2 says. No automatic update of the variable, no secrets, no change to other jobs of `gates.yml`.

- **Growing excluded folders (carryover candidate, source [#235](https://github.com/vasiloglou/dev-tools/issues/235) Impact 1, Expected behavior 1).** An inventory digest locks every member's bytes, so an append-only folder such as per-phase evidence needs a new ruling and approval whenever a file is added. Covering later files needs its own design ruling and is left for a later milestone.
- **A committed or signed approval record** (#235 Expected behavior 2) stays refused by ruling D3.

## 8. Execution, approval and review

Plan review: one independent round with agy (Gemini), the owner's standing choice, ran as plan-r1. These amended bytes are unreviewed; a second round runs only if the owner asks for it. Implementation follows the phase spec's owner gate; `auto=false`. Commits, pushes and the pull request on the owner's request.

## 9. Verification story

Focused tests on beast-3: the staged hook accepts a scope change under a matching clone approval, ignores the environment variable, and refuses a missing or unmatched one; the range check passes over a two-commit release-style range in a clone with no local configuration given a two-digest environment value, and refuses with no value, an empty value, a malformed or empty list, a list naming neither digest, differing clone and environment values, and a committed approval file only; identical clone and environment values pass; `--range` and direct reader runs with a staged-only `scope.json` refuse; the existing `ambiguous_scope` cases in `tests/test_tools.py` still hold. At close, the fresh-clone test runs the `commits` job's steps from `gates.yml` with only the environment approval.

## 10. Owner decisions and open questions

- **Q1 (O3), ruled 2026-12-19:** several approved digests, the reviewer's F1 and F5 having ruled out the other options.
- **Q2, ruled 2026-12-19 with Q1 ("go with your rec"):** the variable is `DEVTOOLS_COMPONENT_SCOPE_APPROVAL`, holding the same JSON object as the local configuration.
- **#235 split, proposed 2026-12-19:** this milestone takes Impact 2–3 and the missing description; growing excluded folders is a carryover candidate (§7). The issue gets a reply only with the owner's approval.
- **Close repair, 2026-12-19 (raised at close and by close-r1 F3 and F4; for the owner's close ruling):** the `dvt-close` requirement `index` read `uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k ambiguous_scope`, which selects no test (exit 5): `-k` matches test names, and the reader's scope approval cases are `test_workflow_index_verification`, `test_workflow_directory_alias_guard` and `test_scope_check_ignores_the_supervisors_own_files`. The requirement now names them. The `dvt-mvp` command read `uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_commit_checks.py tests/test_tools.py -k "scope_approval or ambiguous_scope"`; its `tests/test_tools.py` half selected nothing, so it now names `tests/test_commit_checks.py -k scope_approval` only. The phase-1 record's refuted premise IF-1 (the scope applies only to a routed, plugin-delivered index) needs no plan text. IF-2 does (close-r1 F4): O2, §2 Staged hook and §6 A forged staged mode named only `--staged`, and read respectively "only when the reader is called with its explicit `--staged` argument are the scope file and rulings compared with the index; every other run keeps the `HEAD:` and index comparison.", "and passes `--staged` to the reader." and "Only the reader's explicit `--staged` argument relaxes the `HEAD:` comparison;". They now name `--scope-from-index` as well, which the staged hook's judgment and `workflow-check` use, and its refusal with `--range`.
- **Owner action at close:** set the repository variable; after merge, dispatch the manual checks once for the first hosted proof (residual).
