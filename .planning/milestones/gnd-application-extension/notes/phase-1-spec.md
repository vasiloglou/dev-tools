# Phase 1 · Extend the badge application's roster input

Approved by delegated ruling under auto=true on 2026-12-14. See [execution authority](auto-intake.md).

## 2. Provenance

[Extension plan](gnd-application-extension-plan.md) §§0–10 at SHA-256 `6341e7637c9088703bd0f6f9754013f3fac8b78a941129cf3ad4ccde6c824b9b`. Sources at `22393e38`, 2026-12-14. [Prior trial](../../gnd-application-skill/notes/phase-2/trial/evidence/README.md) and [binding amendment](../../gnd-application-skill/notes/phase-1-spec-amendment.md). The owner approved parallel experiments. Phase 2 alone owns the integration gate.

## 3. Obligations

| Source | Obligation | Discharge |
|---|---|---|
| #160 criteria 1–2, plan §§1–4 and 9 E1 | Approved scope, working baseline, interfaces, native and external facts, tests and ownership | §6 inventory and T1 |
| #160 criteria 2–3, E2 | ID equality, minimal extension, retained CLI behavior and unrelated files | §6 rows and T2–T4 |
| #160 criterion 4, E3 and §6 risks | Regression, ambiguous overwrite, stale inputs and incomplete evidence | T5–T7. E4 repeats through both installations. |
| Badge B1–B5 and U1, prior close question sweep, amendment F1–F5 | Typed observation, honest empty state, no unbound enumeration, actual pin and no skips | T1–T4 and T7 |
| Plan §§0, 5, 8 and 10 | Project rules, scope and record, owner choices | §§4, 7, 9–11 |

## 4. Standing rules

| Rule | Phase evidence |
|---|---|
| Baseline before edits | T1 captures the old CLI including the new format's initial rejection. |
| Preserve ownership | T4 and T6 check the only allowed adapter change and a no-write refusal. |
| Account for every ID | T7 rejects missing, duplicate and extra rows. |
| GND owns decisions | T2 and T3 inspect the typed lookup, failed precondition and published effect. |
| A script change comes with a test | T1–T7 exercise the proposed provider fixture and the comparison functions in §6. |
| The plugins are rebuilt, and released under a new version | Fixture and test changes only. Phase 2 owns the skill bump, rebuild and parity checks. |
| A wording change says what prompted it | #160 needs a reproducible comparison on a nonempty project. Fixture instructions explain that case. |
| Shared skills stay general | No shared skill edits. Keep application names and fixture rules out of the eventual shared contract. |
| Both agents read the same file | No invocation change here. Phase 2 tests the shared explicit invocation in both clients. |
| Captures on the site are real output | No site capture in this phase. Save actual replay output separately. |
| The page that describes it is updated too | No public feature shipped here. Phase 2 owns the three pages in plan §5. |
| Every feature ships in both plugins | No exports in phase 1. Both installed trials and the catalog mutation remain mandatory in phase 2. |

## 5. Goal

The focused gate exits 0 with every required case executed. Demonstrate admission, denial and unavailability separately, a regression caught despite working new inputs and a refusal with zero attempted application writes.

## 6. Design

| Capability | Component searches and fallback | Decision |
|---|---|---|
| Bound roster and real transitions | `gnd application model predicate`, `transition conformance population`, Git search for `gnd conformance` and `fixture_provider` | Reuse the badge app and replay. `components.rules` checks repository rules. |
| Baseline and selective edits | `incremental adoption baseline`, `overwrite manifest preserve`, Git search for `def snapshot` | Adapt the trial snapshot for fixture comparisons. `sync.copies` manages delivered files only. No general patch engine. |
| Interpreter and evidence | Same GND searches, [pin probe](../../../../tests/test_gnd_application.py) | Reuse the source and commit check and subprocess approach. Keep collection usable without importing GND. |

**Order and files.** This section owns the phase experiment. The future skill owns production instructions. Never modify the historical trial. Copy the complete trial including hidden files to temporary storage. Write observations and new inputs to separate paths. Suppress incidental bytecode files. Freeze a tree comparison including relative path, type, mode, link target and file SHA-256. Inspect parent links and the generated manifest. Classify the model, native fixtures, generated files, architecture contract, `service/badge.py` and the authored provider. Confirm the old CLI, source revision and original replay before any edit. A missing pin, failed required case or unresolved ownership blocks changes. From the trial copy in the pinned environment run the first command below with a fresh external output path. Run the next two from each copied `app/` root with the appropriate input path. Require all four conformance assertions to run, no findings and an empty entry relation in the original native population.

```sh
python evidence/replay.py "$REPLAY_OUTPUT"
gnd conformance model.orm.yaml service --format json
python -m service.badge --native fixtures/native.json --roster "$ROSTER" --person Ada
```

**Proposed change plan.** Preserve B1–B5 as written in [badge-plan.md](../../gnd-application-skill/notes/phase-2/trial/badge-plan.md) for every original fixture. Add R1 to accept one additional JSON representation of the same authoritative membership list, and R2 to reject invalid envelopes. Use `{"members":["Ada"]}` or `{"members":[]}`. Require exactly the key `members` and an array of strings. Keep array semantics, existing errors and flags. R1 explicitly changes the original response for well-formed envelopes. The independent U1 plan still asks for unsupported enumeration.

**Candidate.** Proposed fixture `tests/fixtures/gnd-existing-applications/extension/roster.py` (~24 lines), applied only as `app/service/roster.py` in a disposable copy. Preserve `fixture_provider(path)` returning `contains(*, person)` with strict Boolean output. Parse JSON, unwrap the exact supported object, validate the whole list and report membership. Python reads the external roster because the native population lacks it. Keep `rostered(person: String)` partial and leave `record_entry`, the two preconditions and effects in GND. No model or codegen edit. Test a second name and escaped Unicode. No policy branches on a fixture value.

**Comparison.** In `tests/test_gnd_existing_applications.py` (~220 lines) propose test-only `snapshot(root)`, `run_badge(root, *, person, native, roster)`, `stage_candidate(root, *, baseline, replacement, write)` and `compare_cases(expected, actual, *, before, after)`. Check every path before calling the injected writer. A refusal records its cause and makes zero writer calls. For each ID retain text, preserve/change, paths, model element, observation and necessity, case, expected/actual outcome, evidence and status. Compare unique IDs and the whole expected case set before returning `complete` or `incomplete`. Keep output under `notes/phase-1/` for the recorded run. Test helpers establish fixture feasibility only.

## 7. Decisions

| ID | Delegated approval | Alternative and cost |
|---|---|---|
| D1 | Approve B1–B5 plus R1–R2 above and separate U1 | A model edit first needs a new baseline and evolution proof. Phase 2 owns that proof. |
| D2 | Reject envelopes with additional keys, exit 2 | Ignoring extra fields can turn malformed input into admission, exit 0. |
| D3 | Stop on any failed required baseline or ambiguous ownership | Allowing exceptions requires a separately approved baseline and comparison policy. |

## 8. Tests

All rows belong to `tests/test_gnd_existing_applications.py`. Pytest must exit 0 after checking each observation. Prove the old adapter fails R1 first. Use the pinned environment in plan §3 on beast-3. Retain commands, cwd, input hashes, both streams, exit and actual report per case.

| ID and proposed test | Required observations |
|---|---|
| T1 `test_extension_baseline` | Original replay, validation and conformance exit 0. R1 envelopes both exit 2 before edits. Break pin and baseline separately, each must block staging. |
| T2 `test_extension_membership` | Old and new forms each give on/off/on exits 0/1/0. Only exit 0 publishes the exact entry. Check a single typed call, true/false rows, partial coverage and the failed roster condition. |
| T3 `test_extension_boundaries` | Membership true with missing enrollment exits 1. Empty native entry state is actually verified. Wrong key, extra key, non-list, mixed types, malformed JSON, unavailable source, absent provider, exception and non-Boolean each exit 2 with the correct diagnostic. No effect for 1 or 2. |
| T4 `test_extension_scope` | Exactly the adapter changes. Hidden and unrelated sentinels, modes, manifest, model and original tree match. Conformance exits 0 and runs all assertions. |
| T5 `test_extension_regression` | Break array handling alone, then alter only an unrelated sentinel in a separate run. Each makes the comparison incomplete while R1 works. |
| T6 `test_extension_refusal` | Ambiguous generated ownership, link escape and changed target after baseline independently refuse with zero writer calls and identical before/after tree. |
| T7 `test_extension_coverage` | Exact B1–B5 plus R1–R2 complete. Omit, duplicate or invent an ID, omit a case or request U1 independently. Each is incomplete with a reason. |

```sh
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_gnd_existing_applications.py tests/test_gnd_application.py -q
```

Inspect the collected and executed parameter IDs against T1–T7 and retain a JUnit report. Zero skips or missing rows. An exit 0 without cases is inadequate.

## 9. Out of scope

No installed skill, sync change, model evolution, public site change or automatic overwrite of a working project. Paired end-to-end acceptance remains in phase 2.

## 10. Size

Estimate 24 fixture lines, 220 test lines and 30 replay guidance lines, excluding recorded output. Measure at record time.

## 11. Approval instrument

The prose and exact case table are the instrument for this experiment on an existing CLI. The executable examples first establish the original behavior and a failing control. This phase introduces no shared software interface. D1–D3 are approved under the owner's delegation. The measured driver is Codex. Gemini independently reviews the phase diff. One reviewer is one reviewer.

### Verification selection

Run §8 on beast-3 against the pinned runtime and the complete fixture after every material repair. Check collected IDs against the executed report. Missing coverage, a changed pin, a skipped case or changed trial inputs invalidate the result. Keep failed observations and recheck neighboring cases. No inherited outcomes. The corpus covers callers, ownership and adverse inputs together. The host, model and effects are independently observable. Distribution checks belong to phase 2. The broad suite runs once at close.

Run the following repository gates with expected exit 0. Refresh the index if indexed code changes. Use the released helpers for the phase reachability comparison and coder attribution against the start revision.

```sh
uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict
uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base cf581af6 --strict
```

```text
dvt-verification {"driver":"codex","slow":{"command":"uv run --no-project --python 3.11 --with pytest python -m pytest tests -q","trigger":"milestone close","reason":"Focused application and delivery gates cover each phase."}}
```
