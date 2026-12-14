# Phase 1 · Diagnose a submit in the wrong checkout

## 1. Status

Owner-decided by delegation (auto=true), December 13, 2026. Corpus-first including the 14 approved cases and answers. All obligations in §3 adopted. The ruling in phase-1-ruling.md binds this spec.

## 2. Provenance

December 13, 2026. [#145](https://github.com/vasiloglou/dev-tools/issues/145), the owner's direction to include `dvtp`, [the approved plan](unattended-phase-progress-plan.md) §§0–10 at SHA-256 `bc83a15fa300bef494bc3bb1456b34fcc16ce750ab68b84e171b02b9fa21c234`, main `f1b498de7c8d80d83f45ecbb13eaf9a70c10c516`, released dvtm 0.2.14. The planning draft at 5ace863ac438da2e965469c8c4e30e0f244e8f2b3fc37f1af1e8e94b9d511063 cited the original plan. The [plan gate](../001-plan.md) covers the revised design, including the separate pilot and installed journeys. No earlier phase or independent spec review.

The baseline probe used temporary synthetic journal data, two registered Git roots and a real `check` subprocess. For both harnesses, A returned an open run. B listed zero and entry exited 1 with “start a fresh driver prompt after arming”. There was no live assistant launch. That advice is the change under review.

## 3. Obligations

| Source | Obligation | Discharge |
|---|---|---|
| Plan §§1–2, §4 1A, #145 acceptance 3 | Make a linked checkout mismatch actionable. Distinguish a specific clue from uncertainty. | §6 order and M/N/L, §8 T1–T3 |
| §4 1B, `enforce-phase-token-tracking/002-phase-1.md`, Verification and Refuted premises | Preserve all existing positive, listing and completion proofs. Expose no foreign observations. | §6 isolation, §8 T4–T6 |
| §4 1C, §§3, 5 and `plugin-feature-parity/notes/close-dispositions.md`, Guard maintenance | Real paired behavior, pin and caller review, source guidance, two site pages. | §§4, 6, 8 T7–T8 |
| §4 residual | A journal can reveal a conflicting open run. It cannot prove that the current client can submit or stop a turn in the target worktree. | §9 boundary. Carry into phase 2. |
| §9 phase 1 | “Run G1–G5. In linked B refuse the A-only run with one correction, preserve exact local success and private recovery, and catch the old advice in either or both installations.” | §8 selection ledger and C01–C14 |
| §§0, 6–8 | Discharge R1–R5 and F1–F6. Keep implementation measurements and review independent. | §§4, 8–9 |
| §10 D2 and `ask-phase-capture-hooks/003-close.md`, Refuted premises | Settle the evidence threshold and advice at the owner gate. No assumption that desktop trust moves a submit. | §§6–7 and 11 |

Prior milestone paths start under `.planning/milestones/`. There is no earlier record for this phase. The project hook inspector reported an active managed hook and enabled reachability on the baseline. The separate passive GND report returned required but unavailable on PATH. At phase entry the pinned GND 0.7.1 is on PATH. Admission, reuse, resolution and managed-hook inspection exited 0. No Python safety policy was present there.

## 4. Standing rules

| Rule | Application |
|---|---|
| R1 · Exact checkout | Compare registered root keys and project identity inside the existing refusal. T1–T4. |
| R2 · Fresh evidence | Leave the positive entry and completed-run requirements intact. T4–T5. A controller must separately show freshness in phase 2. |
| R3 · Bounded authority | Read one selected journal with no launch, settings edit or move of an event. T6. |
| R4 · Private observations | Emit only fixed diagnostics. C13 checks output and state. |
| R5 · Paired delivery · Every feature ships in both plugins | Add independent success and refusal observations to the existing probe. T7 and G3–G4. |
| A script change comes with a test | T1–T6 exercise `check_phase` and the new diagnostic predicate, T7 exercises `Probes.usage_capture` and the affected callers. |
| The plugins are rebuilt, and released under a new version | Run the project bump after the skill change, regenerate the index, then G3–G5. No tag in this phase. |
| A wording change says what prompted it | The reproduced A-only submit in §2 prompted M and the no-evidence alternative N. Two matching B rows cannot identify one run, prompting L. |
| Shared skills stay general | Use arbitrary project, worktree and session values and both supported harnesses. No path, issue or model specific to dev-tools enters the product. |
| Both agents read the same file | Check `skills/coders/SKILL.md` through Claude Code's plugin root and Codex's resolved absolute plugin root. Keep synced names, guards and invocation permissions intact. T8. |
| Captures on the site are real output | Change explanatory text only. If a terminal capture is affected, regenerate it from a real redacted invocation. |
| The page that describes it is updated too | Update `docs/coders.html` and `docs/token-accounting.html` with the diagnostic and its limit. Check existing `docs/milestone.html` advice for consistency. T8. |

## 5. Goal

For a valid implementation binding in B with no open local match and one qualifying foreign run, `check` exits 1 with M. For an exact single open local match it exits 0 with B's ID. For every case, the selected journal remains byte-identical and no additional permission is exercised.

## 6. Design

| Capability | Searches, components and evidence | Decision |
|---|---|---|
| Explain a missing entry | `worktree binding` and `verify phase capture`. `coders.capture` receipts `d23fa5cad0134559ba4768a16e78a5ae`, `e28abcb5c0404ecaa40dfe686c2dac69` | Adapt `check_phase` at its existing entry refusal. Decision `c95945f91707484f9bfc9532b6c01230`. |
| Identify a sibling worktree | `worktree roots` and `coders usage`. `coders.usage` receipts `83daa72027b64394bc8a433422593bae`, `d4906eef0275494093ffeed467cfa769` | Reuse `worktree_roots`, `git_owner`, `project_identity` and `digest`. Decision `5f05210552e34a5f829348fd723fa8a0`. |
| Test both distributions | `paired behavior` and `capture cli`. `plugins.parity` receipts `641ae11bc4a749dead4d65af1452adca`, `0fd2cde14be541cb804f23b0e73fd572` | Adapt the existing installed probe. Decision `cdf2c0db31fe44279012d8a569a7be82`. |

[Planning searches](phase-1-search/receipts/) and [decisions](phase-1-search/decisions/) describe the baseline. No external entries or unassigned modules. `phase.state` and `plugins.parity` call capture. `plugins.release` runs the parity gate. The following refreshed pairs under the index will accompany the implementation. No new product module is proposed.

- worktree roots and coders usage · 5e8085202d884086a27621da836f1b73, a226f6a5204a461f954c25a3ab75983a, da832855013545369f3cd63b6e89a74c
- worktree binding and verify phase capture · 0d87388e30d54e0cb86e13a9aa5b8260, b51b1e9313ec483596e4e2e74f934bfc, baea9786ba8943069813b05f65920669
- paired behavior and capture cli · 8111ba82e18040f7876f0a5e963366ea, 953b9bb8ea7d42b1bc4d134552fcb807, ddc257da32c349569ae05fe384a5f15a

### Entry diagnostics

`skills/coders/scripts/usage_capture.py` owns this order. Keep `check_phase(location, repo, milestone, phase, harness, session, completed, list_runs)` and `main(argv=None)` unchanged in signature. Add a private predicate `_other_worktree_open(state, *, worktree, project, harness, identity) -> bool`. Here `identity` is the existing hashed session and `worktree` is the canonical requested Git root. Do not add a CLI switch or journal field.

1. Preserve existing root, private path, read, exact binding, role, activation and session checks in their current order. Use the selected journal only. Keep the original exact local candidate list. The new predicate handles only a successfully read state. Validation of arbitrary corrupt journals is outside this change.
2. `--runs` returns that list's coverage as before. `--completed` keeps its exact ID, terminal status, measurement, implementation row and error handling. Neither invokes the new predicate.
3. For an entry request, exactly one local open match returns its ID, even when a separate worktree has an open row. Several local matches give L. Invoke the new predicate only for zero local matches.
4. From the same state snapshot select only dictionary rows with `status=open`, `role=implementation`, matching harness, hashed session and project. Exclude the target key. Require the other key to be the digest of a distinct root in `history.worktree_roots(worktree)`. Require an existing root that resolves to itself through `git_owner` and has the same project identity. Never turn an arbitrary journal key into a path. An unregistered, retired or foreign root cannot qualify.
5. For each foreign row compare its project, milestone, phase, role and nonempty activation to the current binding for its own root. Its milestone and phase may differ from B's. Count qualifying rows, including duplicates. Exactly one gives M. Zero, several or an unavailable additional Git lookup give N. Do not swallow errors from the original target validation. A stale open row can persist, so M describes a recorded observation only.
6. Return no location or foreign evidence. Use the existing `ValueError` to CLI exit 1 path. Preserve the `usage capture: ` prefix on stderr and empty stdout on refusal. The product message refers to the requested checkout without echoing its path. The calling skill can identify the owner-selected target in its local response.

| Label | Proposed message after the prefix |
|---|---|
| M | `This driver has an open run in another worktree. Reopen the requested worktree as the driver's checkout.` |
| N | `No matching open run in this worktree. Check the driver's submit location, hook and journal.` |
| L | `Multiple open runs match this driver. Inspect --runs before resuming.` |

### Delivery

Extend `devtools/plugin_parity.py`, `Probes.usage_capture(self, path)`. Retain the existing synthetic coverage and wrong-phase cases. Add a disposable linked Git checkout and private synthetic state for both harnesses. Test local entry and M, verify the empty foreign listing and unchanged state, and compare independent observations. Keep the runner offline. Never arm or invoke a real client in parity. Scope the new wording to the CLI and link to its guidance in `skills/coders/SKILL.md`. Review the case catalog, document digests, `CASE_SHA256` and both pinned callers in plan §5. Existing export counts must remain unchanged. No change to `devtools/plugin_inventory.json` is expected.

## 7. Decisions

| ID | Proposed choice | Other reading and cost | Ruling |
|---|---|---|---|
| D1 | Use the separate casebook and answer key at the gate. | Prose alone saves case preparation but makes the diagnostic and privacy branches harder to challenge. | Adopted by delegation, 2026-12-13 |
| D2 · plan D2 | Require one current, registered foreign match. Give N otherwise. | Inferring a mismatch merely from an empty B listing gives the wrong remedy when no submit occurred. Both exit 1. | Adopted by delegation, 2026-12-13 |
| D3 | Preserve exact local success. Require dispatch freshness separately in phase 2. | Refusing all simultaneous sibling runs changes existing entry 0 to 1 for independent worktrees. | Adopted by delegation, 2026-12-13 |
| D4 | Omit optional independent spec review. Keep required plan, diff and close reviews. | Another spec round requires its own authorization and budget. It cannot verify live client behavior. | Adopted by delegation, 2026-12-13 |

## 8. Tests and verification selection

Proposed cases use disposable repositories. Run each direct CLI scenario for `codex` and `claude`. Exit values in the table are for the inner commands. The containing test must assert the exit, effect and absence of prohibited effects and exit 0. A missing test, skip or collection-only result cannot discharge the row.

| ID | Test file and proposed case | Contract and expected exit |
|---|---|---|
| T1 | `tests/test_usage_capture.py` · `test_entry_in_linked_checkout`, C01–C02 | 1A, F1. M exits 1 in either direction including different units. Observe the wrong diagnostic on the original code before repair. |
| T2 | Same file · `test_entry_without_reliable_location`, C03–C07 | 1A, F1–F2. N exits 1 on missing, unrelated, ineligible and ambiguous signals. Exercise each predicate independently with one field changed. |
| T3 | Same file · `test_entry_precedence`, C08–C09 | 1A–B. One local match exits 0. Several give L and exit 1. A stale local binding or absent identity retains its original exit 1. |
| T4 | Same file · `test_foreign_run_stays_private`, C10 | 1B. Local listing exits 0 with only B rows. Foreign completion exits 1. Exact observed completion exits 0. Assert no new lookup in either mode. |
| T5 | Same file · existing exact activation, child-only, interruption and installed capture cases, C11. `tests/test_tools.py` · `test_verified_native_evidence` and `test_verified_native_roadmap` | 1B, F5. Invalid usage exits 1 at the capture CLI and the installed gate refuses missing evidence. Retain exact observed completion and public replay success. |
| T6 | `tests/test_usage_capture.py` · `test_entry_read_only`, C12–C13 | 1B, F3–F4. Error exit 1 with no secret disclosure or state change. Check successful reads too. Confirm no hook, controller or reviewer is started. |
| T7 | `tests/test_plugin_parity.py` · `test_capture_checkout_mutations`, C14. `tests/test_ci_local.py` and `tests/test_release_plugins.py` · existing parity behavior cases | 1C, F6. Healthy probe exits 0. A wrong result, leaked listing or restored generic answer in one or both packages makes the gate exit 1. Check the observation itself when an earlier parity check also refuses. |
| T8 | `tests/test_plugin_parity.py` · document checks, plus human comparison of both rendered skills and the site with C01, C03 and C08 | 1C. G3 and G4 exit 0 on reviewed bytes. Unreviewed document mutation exits 1. Verify the advice by reading the actual delivered wording and resolving its links. |

### Commands and selection ledger

For the proposed installed v2 selection use the actual Codex driver at the gate or amend before ruling. The declaration authorizes no launch.

dvt-verification {"driver":"codex","slow":{"command":"uv run --no-project --python 3.11 --with pytest python -m pytest tests -q","trigger":"CI when the numbered close record reaches main","reason":"Focused gates cover changed behavior during each phase."}}

Commands below correspond in order to V1 through V9. Use Python 3.11 or newer on PATH for the parity shell command. Map 1A to V1, 1B to V1 and V2, and 1C to V3, V4, V5, V6, V7, V8 and V9. Each must exit 0 on the final candidate. Keep each exact command and output separately.

```bash
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_usage_capture.py -q
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_tools.py -k verified_native -q
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py -q
bash devtools/ci_local.sh parity
uv run --no-project --python 3.11 python devtools/build_plugins.py --check
uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base "$(git merge-base origin/main HEAD)"
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_ci_local.py tests/test_release_plugins.py -k parity_behavior -q
uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict
uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged
```

| Obligation | Disposition and gate | Boundary, justification and invalidation |
|---|---|---|
| 1A–B · G1 | Run V1 | Both harness fixtures, Git, capture, history and CLI readers. Re-run for any input, writer or diagnostic change. |
| 1B · G2 | Run V2 | Installed usage consumer, native progress, review inputs and roadmap selection. Rerun on fixture, binding, settings or attestation changes. |
| 1C · G3 | Run V3–V4 | Both isolated packages, probe, document pins and independent matrix. Recheck with every build, expectation, test configuration or interpreter change. |
| 1C · G4 | Run V5, V6 and V7 | Inventory, generated files, base history, shell and release pins. Rerun for changed inputs, target movement or changed parity output. |
| 1A–C · G5 | Run V8–V9 | Component coverage, selected staged tree and reachability. Recompute on staged or baseline changes. Run V9 with actual proposed inputs staged, never as an empty-tree substitute. |
| Whole suite | Cadence per the declaration | Matrix on main after a numbered close. No historical replay or live acceptance selected here. Broader parser or global fixture changes require reevaluation before the gate. |

**Execution prerequisites.** Retain phase admission, hook inspection and the applicable reachability anchor and phase result in addition to V1–V9. For native execution use `notes/phase-1-REACH-START.json` through the installed phase tool. Otherwise use the released reach gate with `origin/main` and that phase-specific state file at begin and phase. Resolve the installed launcher path and exact commands when the phase starts. Before the final checks run `uv run --no-project --python 3.11 python devtools/release_plugins.py bump` once for the skill change and `uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py write` for the updated catalog. Obtain independent diff review and complete the refactoring review. Retain the private measured turn checks before accepting the phase record. No prior result is inherited.

**Feasibility.** Existing capture tests already create a linked checkout, simulate submits and inspect the private journal. The parity harness has a disposable repository with an initial commit and an existing synthetic usage probe. It can add a sibling root and vary the independent answers. All new branches can be exercised offline. The real client turn that measures this phase remains a separate prerequisite.

## 9. Out of scope for this phase

No new controller, live client qualification, automatic retry, setup change, trust change, cross-journal search, permission storage, journal migration or change to the success contract. F3–F5 receive only read-only and regression controls here. Phases 2–4 own the dispatch, recovery and real journey evidence. An open row may outlive a client. A journal can reveal a conflicting open run. It cannot prove that the current client can submit or stop a turn in the target worktree.

## 10. Size

Estimate 35–55 source lines in `usage_capture.py`, 25–45 in `devtools/plugin_parity.py`, 10–25 changes to the catalog and caller pins, 130–200 test lines across the two named test files and 12–24 lines of guidance. Measure generated copies and index churn separately at record time.

## 11. Approval instrument

Use corpus-first because the change introduces a diagnostic predicate and exact refusal text. Read the [14 cases](phase-1-corpus/README.md) before the [proposed answers](phase-1-answers.md). Rule on the cases, their answers, D1–D4 and the exact spec bytes at the owner gate. Preserve the approved corpus and show the intended red behavior in the executable harness before product code. A later change to an expected answer returns to the gate. The original draft labels in the casebook and answer key are superseded by this ruling. No expectation changed. Feasibility confirmed against the journal binding, worktree registry and public probe interfaces. Use the ordinary released phase protocol and its direct reach gate here.
