# Phase 1 — Accept an owner-held scope approval in CI and in the staged hook

## 1. Status

Approved by delegation (auto=true), 2026-12-19; see [phase-1-ruling.md](phase-1-ruling.md) and [auto-intake.md](auto-intake.md). Written by Claude Code (claude-opus-5-5). Not reviewed (D3). Phase admission d66d263c…, workflow check Ready. Plan gate: [001-plan.md](../001-plan.md), plan SHA-256 `63a2eb33f8ed30825359f728fd737488e2fa6da6e25fae0c5ca18198eff41748`.

## 2. Provenance

The [milestone plan](ci-scope-approval-plan.md) §§0–10, its review round [plan-r1](reviews/plan-r1/), issue [#235](https://github.com/vasiloglou/dev-tools/issues/235), ruling D3 of [required-component-index](../../required-component-index/notes/phase-1-ruling.md), and the code at base 596696d3 (`origin/main`): `skills/commit-checks/scripts/check.py`, `skills/components/scripts/components_index.py`, `.github/workflows/gates.yml`, `skills/commit-checks/references/components-check.yml`, `examples/components-check.yml`.

## 3. Obligations

| ID | Source | What binds this phase | Discharged by |
|---|---|---|---|
| O1 | Plan §1 O1, §2 CI; #235 Impact 2–3 | `check.py --range` takes the approval from the clone's configuration or `DEVTOOLS_COMPONENT_SCOPE_APPROVAL`; empty is absent; identical values are one; differing values conflict | D-A, T4–T6, T9 |
| O2 | Plan §1 O2, §2 Staged hook; plan-r1 F3 | Only an explicit reader argument makes the index the candidate; every other run keeps `HEAD:` | D-B, T1–T3, T7 |
| O3 | Plan §1 O3, §2 Approval value; plan-r1 F1, F5; owner ruling Q1 | `scope_sha256` is one digest or a nonempty list of unique lowercase digests; each commit matches one | D-C, T4, T5, T8 |
| O4 | Plan §1 O4, §§3, 5; #235 Expected 3–4 | Wire `gates.yml` `commits` and the delivered `components-check.yml` (both copies); write the format description in `references/build.md`; release steps in `CONTRIBUTING.md`; both plugins; index | D-D, T9–T11 |

dvt-obligation {"id":"O1","producer":"phase-1","consumer":"phase-1"}

dvt-obligation {"id":"O2","producer":"phase-1","consumer":"phase-1"}

dvt-obligation {"id":"O3","producer":"phase-1","consumer":"phase-1"}

dvt-obligation {"id":"O4","producer":"phase-1","consumer":"phase-1"}

Plan §0 rules bound here: **D3 stands** (D-A reads only the clone's configuration and the environment, T5 refuses a committed approval); **owner-controlled sources only** (D-A; the staged hook ignores the environment, T3); **every commit judged at itself** (D-C, T4 judges both commits of the range); **fail closed** (T2, T5). Plan §6 risks: writable source (T5 committed file), forged staged mode (T7), variable drift (T5 neither digest), forks (§7 below), pre-merge CI proof (T9). Plan §9 row: quoted by T1–T9. Plan §10: Q1 and Q2 ruled; #235 split carried in §9 below.

## 4. Standing rules

| Rule | Binding |
|---|---|
| A script change comes with a test | `check.py` `snapshot` (T1–T6, T9) and `components_index.py` `committed_scope_file`, `authorized_exclusions` and `changed` argument parsing (T1, T5, T7, T8); each test fails on the base. |
| The plugins are rebuilt, and released under a new version | Skills `components` and `commit-checks` change: `release_plugins.py bump`, `build_plugins.py --check` (T11). |
| A wording change says what prompted it | `references/build.md`: #235 Expected 4 (no description exists; line 46 says only "inspect the named real file"). `commit-checks/SKILL.md` and `components/SKILL.md` lines on the delivered workflow: plan O4. |
| Shared skills stay general | The variable name, approval value and release steps hold for any adopter; dev-tools' own release cadence goes to `CONTRIBUTING.md`, not a skill. |
| Both agents read the same file | The changed skills and the template carry no client-specific paths; T11 runs `build_plugins.py --check` and the parity cells for `components` and `commit-checks`. |
| Captures on the site are real output | No capture is replaced; any new example in `docs/components.html` is the output of T4's run. |
| The page that describes it is updated too | `docs/components.html` (component index and CI), `docs/adopt.html` (delivered workflow), checked against the diff in T11. |

Plugin contribution rule: success and refusal in both plugins (T11), transitional maps stay empty, `devtools/plugin_inventory.json` and `tests/fixtures/plugin-parity/cells.json` reviewed together.

## 5. Goal

A two-commit pull request that refreshes the generated-plugin scope pins passes the staged hook and the range check, with an approval naming both digests supplied only from outside the checkout, and every refusal in the `dvt-mvp` line still exits 2.

## 6. Design

### Reuse

The milestone search (receipts 4dbf5954…, 9eb5feccfd…, ea6a6c8d…) and the phase searches "scope approval environment variable" (receipt c814f370…) and "staged index candidate scope file" (receipt 7ddcc75b…) found the two owners, `commits.check` and `components.index`. Decisions: adapt `skills/commit-checks/scripts/check.py` (c1a31759…) and `skills/components/scripts/components_index.py` (0d78d90f…). No new module.

### D-A — Approval sources (`check.py` `snapshot`, about line 1045)

- `--staged`: install the clone's values as today; never read the environment.
- `--range`: read `DEVTOOLS_COMPONENT_SCOPE_APPROVAL`. Empty or unset is absent. If nonempty and byte-identical to one of the clone's values, nothing is added; otherwise it is added after them. The reader then sees two different values and refuses them as conflicting.
- The reader keeps reading only `git config --local --no-includes --get-all` in the isolated checkout; it never reads the environment.

### D-B — Index as the staged candidate (`components_index.py`)

Today the staged view builds a checkout with `HEAD` at the parent and the index and files at the candidate, and runs two index calls: the judgment `changed --base PARENT --strict --index-only` and, with `require_search`, `changed --staged`. Both reach `committed_scope_file`, which requires `HEAD:` to match, so a commit that changes `scope.json` or a ruling always holds `ambiguous_scope`.

- Add `--scope-from-index` to `changed` and `facts`, allowed with `--base`. `--staged` implies it.
- With it, `committed_scope_file` compares the file on disk with `:0:` only. Without it, unchanged: `HEAD:` and `:0:`.
- `check.py --staged` passes `--scope-from-index` to the judgment call; its search call already passes `--staged`.
- Nothing else sets the mode: no environment value, file or inherited state.

### D-C — Several digests (`authorized_exclusions`, line 3327)

`scope_sha256` is a 64-character lowercase hex string, or a list of one or more such strings with no repeats. The commit's `scope.json` digest must be one of them. Anything else, including an empty list, is `ambiguous_scope`. The single-string form keeps working.

### D-D — Delivery

- `gates.yml` job `commits`: step env `DEVTOOLS_COMPONENT_SCOPE_APPROVAL: ${{ vars.DEVTOOLS_COMPONENT_SCOPE_APPROVAL }}`.
- `skills/commit-checks/references/components-check.yml` and `examples/components-check.yml`: the same env on the range-check step; update the template's `check.py` SHA-256 pin to the new bytes.
- `skills/components/references/build.md`: a new section "Scope exclusions and their approval" (format of `scope.json`, ruling files, `ruling_sha256`, `inventory_sha256` over each member's path and bytes, the approval value, its two sources, never committed, steps after an excluded root changes, and a release that adds then prunes a digest); the `ambiguous_scope` line links to it.
- `skills/components/SKILL.md` and `skills/commit-checks/SKILL.md`: one sentence each where they name the delivered workflow, pointing at the variable.
- `CONTRIBUTING.md`: dev-tools' release steps for the local approval and the repository variable.

### Existing behavior the decision needs

dvt-premises {"claims":{"staged-head":{"kind":"assumption","statement":"The staged view's checkout has HEAD at the parent and the index at the candidate, so committed_scope_file refuses a changed scope.json."},"index-call":{"kind":"assumption","statement":"The staged hook's index judgment is called with --base PARENT --index-only, not --staged."}},"depends":[]}

Both are read from the base's code (check.py lines 1036–1046 and 854–862) and match the `--no-verify` commits of #232 and #234. T1 reproduces the first red at the base before any edit; the design does not wait on a separate probe.

## 7. Decisions for the owner gate

- **D1 Approval instrument.** Proposed: this spec's prose, with the refusal list in T5 as the enumerated cases. The exit-code shape would default to corpus-first; the cases are small fixtures inside the tests, and a separate corpus would repeat them.
- **D2 Reader flag name** `--scope-from-index` (D-B).
- **D3 Spec review.** Proposed: none.
- **D4 Commit-checks readiness.** `install.py --phase-readiness` exited 1: `core.hooksPath` is `~/.local/share/dev-tools/git-hooks`, whose `pre-commit` runs a Codex marketplace copy of `check.py`, not the project's hook line. Install the managed hook, or grant a phase-scoped exception recorded beside the exit.
- **D5 Forks.** Proposed: do not rely on forks receiving the variable; a fork pull request without it fails closed as today, and the build.md section says so. No test can reach GitHub's behavior; it is stated, not verified.
- **D-E Searches.** Recorded in §6 Reuse.

Delegated rulings (auto=true), 2026-12-19: D1 spec prose; D2 `--scope-from-index`; D3 no spec review; D4 not decidable by delegation (a hook exception is the owner's), held as a status entry in [auto-intake.md](auto-intake.md) — implementation proceeds, the phase record waits for it; D5 as proposed; D-E recorded.

## 8. Tests and verification selection

dvt-verification {"driver":"claude","slow":{"command":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_commit_checks.py -k fresh_clone_ci_job","trigger":"At milestone close on beast-3 with focused tests only","reason":"Runs the commits job's own shell step from gates.yml in a fresh clone with only the environment approval, the closest proof before merge"}}

All on beast-3. New tests in `tests/test_commit_checks.py` carry `scope_approval` in their names; reader tests in `tests/test_tools.py` carry `ambiguous_scope`.

| Test | Case | Expected |
|---|---|---|
| T1 | staged commit changing `scope.json` and a ruling, clone approval naming the new digest | exit 0; red at base (`ambiguous_scope`) |
| T2 | same, clone approval missing / naming the old digest only | exit 2 `ambiguous_scope` each |
| T3 | staged, no clone approval, environment naming the digest | exit 2: the hook ignores the environment |
| T4 | two-commit range (code change, then pin refresh), fresh clone with no configuration, environment naming both digests | exit 0, index judged at both commits |
| T5 | same range, refusals: no value; empty value; malformed JSON; empty list; repeated digest; uppercase digest; list naming neither; clone and environment differing; approval only in a committed file | exit 2 `ambiguous_scope` each |
| T6 | clone value and identical environment value | exit 0 |
| T7 | reader `changed --base` and `check.py --range` with `scope.json` staged but not committed | exit 2: no inherited staged mode |
| T8 | single-string approval (today's form) | exit 0, existing `tests/test_tools.py` scope cases unchanged |
| T9 | `fresh_clone_ci_job`: extract the `commits` step's script from `gates.yml` and the range step from both `components-check.yml` copies, run each in a fresh clone with only the environment approval | exit 0; without the variable exit 2 |
| T10 | template pins: the `check.py` SHA-256 in both workflow copies equals the delivered file | equal |
| T11 | `build_plugins.py --check` after `release_plugins.py bump`; `tests/test_plugin_parity.py` for the `components` and `commit-checks` cells; `components_index.py changed --base 596696d3 --strict` | exit 0 each |

Requirements and commands:

```sh
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_commit_checks.py tests/test_tools.py -k "scope_approval or ambiguous_scope"
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_commit_checks.py -k scope_approval
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k ambiguous_scope
uv run --no-project --python 3.11 python devtools/build_plugins.py --check
```

Broader suites (`test_commit_checks.py` and `test_tools.py` whole files) are not selected: the change is confined to the approval read, the scope-file comparison and the argument parser, all exercised above. No full suite.

## 9. Out of scope

Growing excluded folders and a committed approval (#235 Impact 1, Expected 1–2), which stay a carryover candidate and refused by D3; which roots are excluded; the generated-plugin pins; automatic variable updates; secrets; other `gates.yml` jobs; a hosted CI run before merge.

## 10. Size

dvt-estimate {"source":[60,200],"tests":[250,550],"fixtures":[0,60],"generated":[300,1500]}

Production lines in `skills/`, `devtools/` and the workflows, excluding generated copies, tests, docs and planning.

## 11. Approval instrument

Spec prose (D1), approved by delegation under the owner's instruction "run with auto=true and don't stop" (2026-12-19).
