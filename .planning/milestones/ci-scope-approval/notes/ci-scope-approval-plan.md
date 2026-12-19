# CI-verifiable component scope approval

**Status** — Draft, 2026-12-19. Not reviewed: no plan review has run on these bytes. No plan ruling. Driver: Claude Code (claude-opus-5-5). Evidence lane at the owner's choice (2026-12-19, in conversation).

**Goal** — The manually dispatched **Commit checks** pass for a pull request whose commits keep or change `.devtools/components/scope.json`, and the staged commit hook accepts a commit that changes it, without ever taking the scope approval from the checkout (ruling D3 of `required-component-index`).

**Completion** requires O1–O4 in the single required phase, the independent close review, a question sweep, a separate owner ruling and a verified numbered close record.

dvt-mvp {"version":1,"outcome":"A release-style commit that refreshes the generated-plugin scope pins passes both the staged hook and the range check, with the approval supplied only from outside the checkout","core":["phase-1"],"requirement":"O1","command":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_commit_checks.py -k scope_approval","expected":"The staged hook exits 0 for a commit that changes scope.json under a matching local approval; check.py --range exits 0 with the approval supplied through DEVTOOLS_COMPONENT_SCOPE_APPROVAL in a clone with no local configuration; both refuse with ambiguous_scope when the approval is missing, malformed or names another digest, and when the only approval is in a committed file","checkpoint":"First focused run or 90 minutes of phase-1 implementation, whichever comes first"}

dvt-close {"phases":["phase-1"],"questions":["Which approval sources did the staged hook, the local range check and the CI job each accept, and which did they refuse?"],"requirements":{"commit-checks":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_commit_checks.py -k scope_approval","index":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k ambiguous_scope"},"slow":{"command":"gh workflow run gates.yml -f pr_number=<this milestone's PR>","trigger":"Once at milestone close, with the owner's request for that run and the repository variable set","reason":"Only the hosted runner shows the variable reaching the Commit checks job"}}

dvt-plan-review {"driver":"claude"}

dvt-prerequisites {"version":1,"outcome":"O1","input":{"revision":"596696d352dc69d54ab8174e481869fa4bf6bf97","path":".devtools/components/scope-rulings","sha256":"88e05b73756763d53a0ca41734984bac38be189a33c462e4d000abad63383b26"},"command":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_commit_checks.py -k scope_approval","edges":[],"adoption":{"mode":"incremental","decisions":["scope-approval-source","staged-scope-candidate"],"consumer":"components_index.authorized_exclusions","application":"first"}}


## 0. Binding design rules

- **D3 stands.** The approval is independently provisioned by the owner and is never read from the checkout, a commit, a pull request or the scope file itself. The checkout still supplies only `scope.json` and its rulings, and their digests must match the approval exactly.
- **Owner-controlled sources only.** Locally, the clone's `git config --local devtools.componentScopeApproval`, as today. In CI, a GitHub Actions *repository variable* the owner sets; a pull request cannot change it. The workflow passes it to the check, which installs it in the isolated checkout's local configuration exactly as it now copies the local one.
- **The candidate is what is judged.** In the staged view the candidate commit is the index, so the scope file is compared with the index, not with the parent `HEAD`. In the range view each commit is judged at itself.
- **Fail closed.** A missing, malformed, conflicting or stale approval stays `ambiguous_scope` (exit 2). No inference from ownership, CI context or a passing earlier commit.
- Apply the [standing design rules](../../../../.devtools/project.md#standing-design-rules) by name at the spec gate, including paired plugin coverage.

## 1. Scope, sources and authority

| ID | Source and observed constraint | Proposed obligation and proof |
|---|---|---|
| O1 | Observed 2026-12-19: manual run 50461064186 of #232 and a fresh clone of `main` at 596696d3 both stop the component index on `ambiguous_scope`, because `skills/commit-checks/scripts/check.py` (about line 1045) copies the approval only from the invoking clone's local configuration, which a runner never has. [Ruling D3](../../required-component-index/notes/phase-1-ruling.md) requires an independently provisioned digest. | Phase 1: `check.py` also accepts the approval from the `DEVTOOLS_COMPONENT_SCOPE_APPROVAL` environment variable, set by the CI job from the owner's repository variable; the reader is unchanged in what it trusts. |
| O2 | Observed 2026-12-19 on #232 and #234: the staged hook builds its checkout with `HEAD` at the parent, and `committed_scope_file` in `skills/components/scripts/components_index.py` (line 3297) requires `HEAD:` and `:0:` both to equal the file, so no commit that changes `scope.json` can pass it. Every release changes it (the generated-plugin inventories), and has needed `--no-verify`. | Phase 1: in the staged view the scope file and rulings are compared with the index; outside it the existing `HEAD` and index comparison stands. |
| O3 | Observed: one approval value names one digest, so a pull request whose commits change `scope.json` fails the per-commit range check on every commit but the one matching the approval. | Phase 1, per the owner's ruling on Q1 (§10). |
| O4 | [Project gates](../../../../.devtools/project.md#gates); `.github/workflows/gates.yml` job `commits`; contribution rules. | Phase 1 wires the variable into the `commits` job, documents how the owner sets and renews it at each release, ships the change in both plugins, and refreshes the index and generated packages. |

The owner chose the design on 2026-12-19: a repository variable for CI, and the index as the staged candidate. The alternative of no longer pinning the generated plugin folders was not chosen and is out of scope (§7).

## 2. Proposed behavior

- **CI.** The `commits` job runs `check.py --range` with `DEVTOOLS_COMPONENT_SCOPE_APPROVAL: ${{ vars.DEVTOOLS_COMPONENT_SCOPE_APPROVAL }}`. `check.py` adds that value to the isolated checkout's local configuration, as it does for the clone's own. A clone value and an environment value that differ give two approvals, which the reader refuses as conflicting.
- **Staged hook.** `check.py --staged` marks its view as staged; the index reader then reads `scope.json` and each ruling from the index (`:0:`) and requires the working file to match, instead of requiring `HEAD:`.
- **Release.** After refreshing the generated-plugin pins, the owner sets the local approval and updates the repository variable to the new `scope.json` digest before dispatching the manual checks. Nothing else changes for a release.

## 3. Dependencies and artifact homes

The component index search for this milestone (2026-12-19) found the two owners to extend, and nothing to add: `commits.check` (`skills/commit-checks/scripts/check.py`, builds the staged and per-commit views and copies the approval) and `components.index` (`skills/components/scripts/components_index.py`, `authorized_exclusions` and `committed_scope_file`). `skills/commit-checks/scripts/check.py`, `skills/components/scripts/components_index.py`, `.github/workflows/gates.yml`, their tests (`tests/test_commit_checks.py`, `tests/test_tools.py`) and generated copies under `plugins/`. Public test observations under `evidence/phase-1`. The repository variable is owner-held configuration on GitHub, outside Git.

## 4. Required phase and criteria

### Phase 1 — Accept an owner-held scope approval in CI and in the staged hook

dvt-obligation {"id":"O1","producer":"phase-1","consumer":"phase-1"}

dvt-obligation {"id":"O2","producer":"phase-1","consumer":"phase-1"}

dvt-obligation {"id":"O3","producer":"phase-1","consumer":"phase-1"}

dvt-obligation {"id":"O4","producer":"phase-1","consumer":"phase-1"}

One phase: the environment approval source (O1), the staged candidate (O2), the per-commit rule the owner selects (O3), and the workflow, documentation and both plugins (O4). The phase spec defines the focused checks, including the refusals in the `dvt-mvp` line.

## 5. Documentation, skills and compatibility

Document in the components skill's scope section and `CONTRIBUTING.md` where the approval may come from, that a committed value is never accepted, and the release step for the variable. A clone without the variable or local approval behaves as today. Rebuild both plugins from their shared sources.

## 6. Risks and controls

- **A writable approval source.** Only repository variables are used, never a value from the pull request, a workflow input or a committed file; a test plants the approval in a committed file and expects refusal.
- **Variable drift.** A stale variable fails closed with `ambiguous_scope`; the release step says to update it.
- **Release churn remains.** Each release still changes the generated-plugin inventories and so needs a renewed approval in two places. Accepted by the owner's design choice.

## 7. Out of scope

No change to which roots are excluded, to the generated-plugin pins, to the scope and ruling formats, or to D3 itself. No automatic update of the variable, no secrets, no change to other jobs of `gates.yml`.

## 8. Execution, approval and review

Plan review: one independent round with agy (Gemini), the owner's standing choice for this project's reviews, before the plan ruling. Implementation follows the phase spec's owner gate; `auto=false`. Commits, pushes and the pull request on the owner's request.

## 9. Verification story

Focused tests on beast-3: the staged hook accepts a scope change under a matching approval and refuses a missing or stale one; the range check passes in a clone with no local configuration given the environment value and refuses without it, with a malformed or mismatched value, with two different values, and with a committed approval file only; the existing `ambiguous_scope` cases in `tests/test_tools.py` still hold. At close, one owner-requested manual dispatch of `gates.yml` for this milestone's pull request shows the Commit checks job passing with the variable set.

## 10. Owner decisions and open questions

- **Q1 (O3), needs a ruling.** How should the per-commit range check treat earlier commits of a pull request whose `scope.json` differs from the approved one? Proposed: judge the component index at a commit only when its `scope.json` equals the approved digest, and otherwise only at the pull request's tip, reporting the skipped commits. Alternatives: let the variable hold several digests; or require each pull request to change `scope.json` in its last commit only.
- **Q2, needs a ruling.** Name of the repository variable: proposed `DEVTOOLS_COMPONENT_SCOPE_APPROVAL`, holding the same JSON object as the local configuration.
- **Owner action at close.** Set the repository variable before the close dispatch.
