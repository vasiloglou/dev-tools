# Phase 1 — Select the Python runtime and identify the tested GND revision

**Status — awaiting owner review.** This draft incorporates F5. The plan gate and this phase’s owner gate are open.

## Provenance

The [milestone plan](reliable-phase-checks-plan.md) assigns P1.1 and P1.2 here. Baseline is `7a3b194a9386903ecfbd4d3e97ba9d4b29da4c15` (plugins `0.1.54`). On macOS, `/usr/bin/python3` reported 3.9.6. It started the phase driver’s help and failed on the reach gate’s top-level `tomllib` import. Python 3.12.13 started the reach gate’s help. The README explicitly advertises 3.9 for the phase state tool, review helper and hand-off script. Changing that promise needs an owner ruling. Claude’s plan review covers the original plan identified in the [findings ledger](reviews/plan-r1/FINDINGS.md). F5 is addressed by the copied-CI guidance and T8 in this draft spec.

## Obligations

| Source | Requirement | Discharged here |
|---|---|---|
| #87, plan §§1–5 and P1.1 | One minimum, a configurable interpreter, clean startup, corrected agent commands and minimum-version CI | Runtime contract and T1–T4 |
| #93, plan §§1–5 and P1.2 | One GND pin, doctor comparison for the actual configured command, drift coverage for scripts, CI and docs | GND contract and T5–T7 |
| Plan §9 | “A synced adopter, each isolated plugin and the minimum-version CI smoke exercise the normal launch routes. A configured Python succeeds, an old Python exits with a diagnosis, and doctor distinguishes matching, mismatching and unknown GND identity. A disposable adopter with a matching local GND and an older copied CI pin follows the documented comparison and update procedure. A custom workflow keeps its other changes.” | T1–T8 |
| Plan review F5 | Demonstrate the copied-workflow check and update, including a custom workflow with unrelated edits | Copied CI workflows, D4 and T8 |
| Plan §§0, 5–6 and 10 | Apply all seven standing rules, preserve custom mappings and passive doctor, rule on the 3.9 migration and drift severity | Standing rules, D1–D4, T3–T8 |
| [Reachability upgrade phase 3](../../reachability-upgrade/004-phase-3.md) and [close sweep](../../reachability-upgrade/notes/close-sweep.md) | Preserve the owner’s test interpreter for replay and the trusted base runner in enabled projects | Runtime contract and T4 |
| [Project gate cadence](../../../../.devtools/project.md#gates) | Run a focused minimum-version smoke inside the existing PR job. The hosted full matrix belongs to milestone close. | Verification selection |

## Standing rules

| Project rule | Application in phase 1 |
|---|---|
| A script change comes with a test | Exercise launch selection, `check.py::readiness`, installer rows and nested reach execution with subprocess fixtures T1–T6. |
| The plugins are rebuilt, and released under a new version | Change the sources and build rules, run the version bump, check both generated distributions and refresh the component index. |
| A wording change says what prompted it | #87 supplies the macOS failure. #93 supplies the differently pinned project command that a version-only doctor accepts. |
| Shared skills stay general | The caller selects its tool Python. The repository owns its CI routing and the project owns its replay environment. |
| Both agents read the same file | T3 checks the command when Claude Code expands `${CLAUDE_PLUGIN_ROOT}`, when Codex uses the resolved installation path, and from a custom sync destination. |
| Captures on the site are real output | Re-run the install/doctor example when replacing captures in the adoption and rules pages. |
| The page that describes it is updated too | Update the README runtime promise, adoption instructions, component and rules references, public site and corresponding example commands. |

## Goal

Every supported dev-tools entry starts under the documented minimum or its caller’s selected newer Python. An unsupported selection gets a diagnostic before any project operation. Given two GND installations with the same reported version and different commits, doctor identifies which one ran when local provenance supplies the commit.

## Design

| Capability and index searches | Existing owner and proposed reuse | Search receipt |
|---|---|---|
| Select a tool Python. Searched `select python interpreter runtime` and `launch script subprocess plugin sync`. | Adapt `plugins.build`, `sync.copies` and the existing use of `sys.executable` in `phase.state` and `commits.check`. The reach worker’s `python_for_gnd()` selects a specialized environment. A source search found no general-purpose `DVT_PYTHON` selector. | [e32b66ee470d4d69900e15693e199205](../../../../.devtools/components/receipts/e32b66ee470d4d69900e15693e199205.json) |
| Resolve GND identity. Searched `gnd command version requirements` and `inspect installed rule checker pin`. | Adapt `commits.check` command resolution and version readiness, `commits.install` doctor rows, `components.rules` settings and `handoff.notes` passive inspection. | [ba7d7859d6a64988a1dc849ea665bc0d](../../../../.devtools/components/receipts/ba7d7859d6a64988a1dc849ea665bc0d.json) |
| Deliver the launcher, pin and invocation examples. Searched `install deliver sync plugin scripts` and `launch script subprocess plugin sync`. | Adapt `plugins.build`, `sync.copies` and `install.py::delivery_sources`. Exercise single-file mappings and the local hook bundle. | [918330ff210c42ca9ed60ff8b17dec73](../../../../.devtools/components/receipts/918330ff210c42ca9ed60ff8b17dec73.json) |

### Runtime contract

- Proposed public launcher is `dvt-python [-I] [-B] SCRIPT [ARG ...]`. The source is `devtools/dvt-python`. Build it into `bin/dvt-python` in each plugin and map it to `.devtools/bin/dvt-python` in the sync examples. Use literal launcher and script paths in skill allowlists. Ship the launcher wherever an installed hook needs it.
- `DVT_PYTHON` is one executable name or path chosen by the caller. Preserve paths containing spaces and the script argument vector. When unset, use `python3` from the caller’s PATH. An explicit missing, non-executable or older selection exits 2, names the failed selection and explains how to choose Python 3.11+. Do the minimum check before loading the requested script. A valid selection propagates the script's exit code.
- Direct `<supported-python> script.py` remains a supported entry. Direct startup on the formerly supported Python 3.9/3.10 must report the minimum before importing `tomllib` or evaluating newer runtime features. Use a startup guard or a parse-compatible entry stub where required. Inventory the source and delivered entry points, including the Python hook and JSON-stdin workers. Smoke each with its real protocol.
- Use the selected `sys.executable` for dev-tools children. Preserve explicit `--gnd-python` for GND inference and the owner-selected project environment for replay. Exercise the hand-off script’s remote stdin invocation on a local stand-in with an independently selected remote Python. A local absolute path may have no equivalent on the receiving host.
- For sync projects that map one script or relocate the unit, support a direct interpreter invocation during upgrade. Recognize a working legacy manual hook line. If its `python3` is below the minimum, report the replacement line and preserve the owner’s hook. Resolve paths using the sync receipt/configuration and installer. A fresh clone or isolated plugin must work after the source checkout is removed.

### GND contract

Propose this content for `devtools/toolchain.json`, the one hand-edited release declaration.

```json
{
  "requires-python": ">=3.11",
  "gnd-revision": "391db8dea8f0fd488d1e07fce7fae34d3579bb52"
}
```

Use it to supply the installation requirement and tested revision to checkers, doctors, both plugins, synced units, the workflow templates and local CI. Standalone copies can carry generated values from that declaration. The drift check covers install messages, current reference examples and docs. Historical records retain their original pins. The dependency set of a trusted-base verifier must come from that base, including when replaying a revision that predates the declaration.

Extend `check.py::readiness(root, required, command, env, passive=False, *, provenance=False)`. The explicit doctor opts into provenance for a required or explicitly configured GND command. Keep its existing version/availability result and add a revision object with keys `state`, `tested`, `observed` and `source`. States are `match`, `mismatch` and `unknown`. The observed value is a resolved commit or JSON null. Surface the same facts in the detail returned by `install.py::gnd_rows(root, passive=False)` and hand-off doctor, preserving existing row keys.

For supported plain executables and configured `uvx --from` commands, identify the distribution behind that command and use its local VCS installation metadata or an equivalent verified resolution. A tag may resolve to the tested commit. A declared ref, another environment’s package metadata, or `--version` output alone cannot establish the observed commit. For an opaque wrapper or an installation without verifiable provenance, return `unknown` and explain why. Passive inspection never starts a custom command. Keep the existing required-GND behavior for a missing or incompatible installation.

### Copied CI workflows (F5)

Use `skills/commit-checks/SKILL.md` as the home for the adopter procedure. Link to it from the public adoption guide and rules reference.

1. Run local doctor and take the tested GND commit from the selected dev-tools release. This result is scoped to the locally configured GND command. Find the GND install step in the actual PR workflow, including a referenced workflow if it owns installation, and compare its resolved commit or literal full SHA against the tested commit. An expression or tag needs a resolved value from the Actions run or release configuration before claiming a match.
2. For a receipt-managed workflow with no local edits, use ordinary sync and inspect the resulting workflow diff. For a manually maintained or edited workflow, update the GND reference in its existing install step and review the diff. Preserve the checkout, base-runner selection, dependency setup, and project steps. Rerun the PR check before treating the new CI pin as exercised.
3. Demonstrate the procedure against a copied workflow with an older literal pin. Document the direct comparison with the copied install step so it works even when local doctor reports a match. The chosen remedy is documentation and a tested upgrade procedure for known copies. Reuse the existing sync conflict checks.

## Decisions for the owner

| ID | Proposed ruling | Cost or alternative |
|---|---|---|
| D1 | Require Python 3.11+ across dev-tools and use the explicit launcher selector. | Existing 3.9-only installations need a newer tool interpreter. Continuing dual support requires supporting and testing both runtime families. |
| D2 | Keep GND revision mismatch and unknown provenance diagnostic. Show the tested and observed commits whenever available. | Making drift a mandatory refusal would change commit and CI exits for custom commands and distribution packages. |
| D3 | Exercise public entry points at 3.11 inside the existing Linux PR job. | This adds a bounded PR smoke. Deferring it to close would let a broken minimum land before that check ran. |
| D4 | Use documented comparison and refresh for adopter CI copies (F5). | This covers managed, manually maintained and edited workflows without adding a workflow parser to doctor. A separate CI diagnostic would need its own support policy for reusable workflows and dynamic install expressions. |

## Tests and verification selection

All cases below are proposed acceptance cases. A focused pytest selection is expected to exit 0 when it observes the specified product behavior.

| Case | Fixture and expected outcome |
|---|---|
| T1 · Entry inventory | Add `tests/test_toolchain.py`. Discover shipped CLI entries, hook and stdin workers. On 3.11 exercise each using help, read-only operation or valid protocol input as appropriate. Record exercised/discovered counts with zero omissions. On 3.9/3.10 exercise early refusal, exit 2 with a minimum-version message. |
| T2 · Selection | In `test_toolchain.py` exercise unset, a newer named interpreter, an absolute path with spaces, missing executable and too-old executable. Check child interpreter identity, argument fidelity and exit propagation. Unsupported cases exit 2 before a sentinel script can write. |
| T3 · Distribution and hook | Extend `tests/test_plugins.py`, `test_sync.py` and `test_commit_install.py`. Run from isolated `dvtp`, `dvtm`, a mapped sync and a single-file installation. Execute an installed hook and a recognized legacy manual chain in a disposable repo. Eligible checks execute once. |
| T4 · Specialized runtimes | Extend `tests/test_reach_upgrade.py`, `test_reach_gate.py` and the stdin-transport cases in `test_handoff.py`. Show an enabled phase calling the chosen tool Python, the selected GND worker, and a replay with a dependency available only to the selected project environment. An old enabled base still selects its own runner. An incomplete receipt refuses, the valid receipt exits 0. |
| T5 · Actual GND identity | In `tests/test_commit_checks.py` and `test_commit_install.py`, test a verified commit, a tag resolving to it, the same version at a different commit, a different `gnd` first on PATH, an opaque wrapper, and a package with no VCS metadata. Assert the exact state and observed commit/null. A completed doctor inspection exits 0 and reports drift in the row. |
| T6 · Passive and missing tools | In `tests/test_handoff.py` and `test_commit_checks.py`, make the custom command write a sentinel if invoked. Passive doctor reports unknown and leaves the sentinel absent. Keep the existing refusal for required, unavailable GND in staged and range checks. |
| T7 · Pin and minimum CI | Extend `tests/test_ci_local.py` and `test_plugins.py`. Change only the declaration in a disposable copy, regenerate materialized consumers, then compare requirements and doctor guidance. A deliberately stale consumer trips the drift check. Run the minimum smoke in the existing PR job and exercise each generated layout. |
| T8 · Copied CI pin | Extend `tests/test_sync.py` and use the adopter workflow fixture. Start with local doctor showing a match and a committed copy of `components-check.yml` carrying an older literal pin. The documented comparison finds the older pin. An untouched receipt-managed copy updates through ordinary sync at exit 0. An edited copy makes normal sync exit 3 and keeps its bytes. Change only its pin using the documented manual procedure. Assert the SHA matches the release and all other workflow bytes, including the custom step, are preserved. Exercise the resulting workflow shell in the affected-consumer fixture. |

The first direct gate is proposed as `uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_toolchain.py -q` once the cases exist. The phase also selects the named consumer cases above, the plugin build check, the strict component-index check and the applicable enabled-policy reach checks. The final test selectors depend on the implementation diff. Reserve the full suite and hosted matrix for milestone close.

## Out of scope for phase 1

Hook admission policy, reachability opt-outs, wave overrides, changed-function search and dispatch suggestions belong to phases 2–5.

## Size

Planning estimate is 250–450 lines of source, launcher and delivery changes, plus 250–450 lines of tests. Command examples and generated copies are additional. Measure changed lines in the phase record.

## Approval instrument

Propose corpus-first approval because this phase changes command exits and doctor output. Review the [fixture scenarios](phase-1-corpus/README.md) and their separate [expected outcomes](phase-1-corpus/expected.md). The owner rules on the spec, the proposed corpus and D1–D4 before implementation. The executable fixtures follow the approved cases.
