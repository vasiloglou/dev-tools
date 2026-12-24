# Phase 3 — Verify the rules used to build both plugins

## 1. Status

awaiting the delegated ruling (auto=true)

## 2. Provenance

[Plan](reliable-delivery-plan.md) §4 phase 3, SHA-256 710c892bf22f550965336520837eb0289d60bc562e706227aed44569cc4e4448,
approved in [001](../001-plan.md). Source ticket [#290](https://github.com/vasiloglou/dev-tools/issues/290) F1 and F2.
Delegation: [intake](auto-intake.md). No independent reviewer has read this spec.
Observed before writing: the pinned revision is a3d23770 and beast-3 has it. The owner's Mac has 391db8de.

## 3. Obligations

| Source | Requirement | Discharged in |
|---|---|---|
| §4, `manifest` | Verify the installed GND revision against the pin before any write | §6.2, T1 |
| §4, `manifest` | A versioned manifest binds models, evaluator, verified revision and results | §6.1, T1 |
| §4, `manifest` | One renderer for packaging, source-only exports and reachability replay | §6.3, T1, T3 |
| §4, `manifest` | Offline build without GND. Refuse missing inputs, stale outputs, edited tables, unverifiable generation | §6.2, T1, T2 |
| §4, `manifest` | Repeated builds are byte identical | T1 |
| §4, `consumption` | Both installed readers against independent answers. Detect a reader that ignores the table | T1 |
| §4, `consumption` | 40 local tokens, 900 foreign excluded, shared prompt ID. Delegated refusal and out-of-window malformed rows | T1, T4 |
| §4, `consumption` | Compare with the version-only release | T5 |
| §0 | `decision_manifest_valid` controls `build` | §6.2, T2 |
| §0 | Keep `claude_file_scope` and `claude_import_diagnostics` with their Boolean replays | §6.4, T4 |
| §5 | Export instructions, toolchain pins, migration and rollback guidance | §6.5 |

dvt-obligation {"id":"manifest","producer":"phase-3","consumer":"phase-3"}
dvt-obligation {"id":"consumption","producer":"phase-3","consumer":"phase-3"}

## 4. Standing rules

- **A script change comes with a test.** `build_plugins.py` and the reader's stamp use T1–T4.
- **The plugins are rebuilt, and released under a new version.** The reader's stamp and the new manifest ship. The branch's 0.3.2 is unreleased. Rebuild and check.
- **A wording change says what prompted it.** #290: a build stamped forty `a` characters as its GND revision, and a source-only export shipped an edited table. Both checks exited 0.
- **Shared skills stay general.** The skills gain one generated data file and no project rule.
- **Both agents read the same file.** One manifest, copied unchanged into both plugins.
- **Captures on the site are real output.** No capture changes.
- **The page that describes it is updated too.** The builder is described in `CONTRIBUTING.md`. No site page describes it.
- **Both plugins.** T1 exercises both installed readers. The inventory gains one shared path.
- **GND-first, Incremental.** `decision_manifest_valid` is the one new decision.

## 5. Goal

`tests/test_plugins.py::test_decision_manifest_parity` exits 0. A wrong GND revision stops the build with
nothing written, a source-only export with an edited table fails its check, and a clean build needs no GND.

## 6. Design

| Capability | Component searches | Decision |
|---|---|---|
| Installed GND revision | `installed GND revision probe` | reuse `commits.check` `gnd_revision`, comparing its observed commit with `toolchain.json` |
| Evaluate one Boolean rule | `replay a gnd decision` | reuse `rules_check.decide` |
| Render and check | `build plugins` | adapt `plugins.build`. The trusted comparator runs `build_plugins.py` alone, so the renderer stays in that file |

A signature over the reader alone was rejected. It cannot show which GND produced the values.

### 6.1 Manifest

`skills/coders/references/gnd-decisions.json`, generated, sorted JSON:

```json
{"version":1,"revision":"<40 hex>","evaluator":"<sha256>","decisions":{"claude_file_scope":{"model":"<sha256>","fact":"delegated","table":"CLAUDE_FILE_SCOPE","results":{"false":false,"true":true}}},"sha256":"<fingerprint of the rest>"}
```

It sits under `skills/` because source-only exports and the reachability replay copy that folder.

### 6.2 `decision_manifest_valid`

| Group | Required facts | Not met |
|---|---|---|
| `intact` | `format=supported`, `results=complete`, `digest=equal` | damaged |
| `current` | `model=equal`, `evaluator=equal`, `revision=equal` | stale |

`model` is `equal`, `different` or, without `.devtools/`, `absent`. A source-only export has no models, so the
operation reads `model=equal` from the manifest's own digest there and the digest stays the only proof.

| State | `build` with the policy folder | `build` without it | `--check` |
|---|---|---|---|
| valid | render from the manifest, no GND | the same | exit 0 if every output matches |
| damaged or stale | verify the GND revision, evaluate, render | refuse | exit 1 |

Generation refuses if the observed revision is not the pin or cannot be established. `render` finishes before
`write`, so a refusal leaves every file as it was. `--check` generates in memory where GND is verified, so it can
name each stale file, and otherwise exits 1 saying which input is stale and that a build needs the pinned GND.

### 6.3 One renderer

`toolchain_outputs` renders the reader's block from the manifest on every path. The block's stamp is the
manifest digest. An edited table differs from the rendered bytes and fails the check in every export.

### 6.4 Kept guards

Both rules, their consumer functions and `claude_scope_tables` stay. Generation calls the consumer functions.

### 6.5 Guidance

`CONTRIBUTING.md` gains "When a decision table or the GND pin changes": rebuild where the pinned GND is
installed, commit the manifest with the reader and both plugins, use a source-only export, roll back by reverting
the model, manifest and outputs together. Update the `plugins.build` component entry.

## 7. Decisions

| Id | Question | Readings and cost | Ruling |
|---|---|---|---|
| D1 | Approval instrument | Exit codes suggest corpus-first. The states are few and T1 and T2 list them all | open |
| D2 | Existing test that a changed pin rebuilds with the old GND | It asserts the defect in F1. Keep it as a refusal | open |
| D3 | Ship the manifest in the plugins | One small extra file. Excluding it needs a new packaging exception | open |
| D4 | An edited manifest with a recomputed digest | Offline it looks valid. T1's independent answers and a rebuild with GND catch it. A signature needs a key | open |

## 8. Tests

| Id | Case | Can fail |
|---|---|---|
| T1 | `test_decision_manifest_parity`: two builds, source export and replay layout, wrong and unknown revision before writes, inverted model, both readers against literal answers, a reader that ignores its table, 40 against 900 tokens | every §3 row |
| T2 | `test_decision_manifest_controls`: each group's facts at a fixed input, the shipped table equals the model, a changed requirement changes `build` | a bypassed rule |
| T3 | reachability cases that build from a replay copy | a missing input |
| T4 | the existing Claude build, scope, delegated and malformed-row cases | lost guards |
| T5 | evidence run: both readers against 0.3.1 with only the stamp line removed | changed accounting |

```sh
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugins.py::test_decision_manifest_parity
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugins.py
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_capture.py -k claude
uv run --no-project --python 3.11 python devtools/build_plugins.py --check
```

Both obligations run command 1. Command 2 covers the builder and command 3 the accounting consumers. Installed
parity runs separately as the slow command. MODEL is `notes/phase-3-model/model.orm.yaml`. PROJECT is a disposable
directory outside Git on beast-3.

dvt-verification {"driver":"claude","slow":{"command":"bash devtools/ci_local.sh parity","trigger":"after changes to installed behavior and at close on beast-3","reason":"Verify both packaged installations offline"}}

## 9. Out of scope

Other decision tables, a signing key, the pinned revision itself, and the GND installed on the owner's Mac.

## 10. Size

dvt-estimate {"source":[90,170],"tests":[120,220],"fixtures":[0,20],"generated":[60,140]}

## 11. Approval instrument

This prose (D1).
