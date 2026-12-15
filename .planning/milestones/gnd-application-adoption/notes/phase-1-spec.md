# Phase 1 · Recover a library renewal decision

Approved by delegated ruling under auto=true on 2026-12-14. See [execution authority](auto-intake.md).

## 2. Provenance

[Adoption plan](gnd-application-adoption-plan.md) §§0–10 at SHA-256 `e1c9253947aabd1cd0a7a2fbc74cb701cedb7d6c037580876d36594e0fa85cc7`. Based on dev-tools `22393e38`, 2026-12-14 and the [pinned GND guide](https://github.com/vasiloglou/gnd-public/blob/391db8dea8f0fd488d1e07fce7fae34d3579bb52/docs/guides/evolution-and-recovery.md). The owner approved parallel experiments. Phase 2 alone owns the integration gate.

## 3. Obligations

| Source | Obligation | Discharge |
|---|---|---|
| #160 criterion 1, plan §§1–4 and 9 A1 | Approved boundary, GND-free app, tests, public interface and original evidence | §6 fixture, T1 and T2 |
| #160 criterion 2, recovery guide and A1 | Account for the source behind every recovered claim and every approved requirement | §6 mapping, T2 and T6 |
| #160 criterion 3, A2 and plan §6 | Preserve original results and unrelated files while moving a decision | §6 integration and T3–T5. A3 changes behavior later. |
| #160 criterion 4, standalone refusals | Check local comparison and refusal rules before integration | T5–T6 and D3. A4 owns both installed runs. |
| Plan §§0, 5, 8 and 10 | Standing rules, private checks and approval | §§4, 7, 9–11 |

## 4. Standing rules

| Rule | Phase evidence |
|---|---|
| Recover before changing | T1–T2 bind the original inputs and claims before integration. |
| One decision owner | T4 changes only the model and then removes it. Review the host branch removal. |
| Protect unrelated files | T5 compares the entire tree including the independent summary module. |
| Explain every requirement | T6 checks IDs and rejects unsupported claims. All loan facts are native. |
| A script change comes with a test | T1–T6 exercise the fixture entry point, renewal adapter and baseline comparison in §6. |
| The plugins are rebuilt, and released under a new version | Fixture and test changes only. Phase 2 owns the skill bump, rebuild and parity checks. |
| A wording change says what prompted it | #160 needs a reproducible comparison on a nonempty project. Fixture instructions explain that case. |
| Shared skills stay general | No shared skill edits. Keep application names and fixture rules out of the eventual shared contract. |
| Both agents read the same file | No invocation change here. Phase 2 tests the shared explicit invocation in both clients. |
| Captures on the site are real output | No site capture in this phase. Save actual replay output separately. |
| The page that describes it is updated too | No public feature shipped here. Phase 2 owns the three pages in plan §5. |
| Every feature ships in both plugins | No exports in phase 1. Both installed trials and the catalog mutation remain mandatory in phase 2. |

## 5. Goal

The focused gate exits 0. Four renewal cases, one unrelated summary and one malformed input give identical observable results before and after adoption. The recovered model's claims verify. An intentionally disconnected model cannot supply successful verification.

## 6. Design

| Capability | Component searches and fallback | Decision |
|---|---|---|
| Static recovery | `gnd application model predicate`, `transition conformance population`, Git search for `recovery inventory` and `recovery verify` | Use upstream recovery. `components.reach` establishes paths through Python, not business meaning. |
| Isolated baseline and ownership | `incremental adoption baseline`, `overwrite manifest preserve`, Git search for `def snapshot` | Compare against the frozen host independently. `sync.copies` is limited to managed units. |
| Existing application | Same searches and [prior example](../../../../examples/gnd-application/README.md) | New small GND-free fixture. The prime and badge applications already contain models. |

**Order.** This section defines the experiment. Establish a standalone host and independent tests, freeze their revision and expected outputs, then start adoption in a copy. Separate the fixture authoring and recovery evidence. Keep the answer table and original files outside the candidate. A GND dependency in the baseline invalidates the trial.

**Fixture contract.** Proposed root `tests/fixtures/gnd-existing-applications/library/`. Use `src/library.py` (~30 lines) with `main(argv)`, `src/renewal.py` (~10 lines) with `renew(loan)`, `src/summary.py` (~8 lines) with `summary(loan)`, `tests/test_library.py` (~40 lines) and `docs/behavior.md` (~12 lines). Invoke `python src/library.py renew loan.json` or replace `renew` with `summary`. Each process reads a single loan and never writes it. Freeze exact stdout, stderr and exit for each case. Example input:

```json
{"id":"L7","overdue":false,"reserved":true}
```

| ID | Before and after adoption | Expected effect |
|---|---|---|
| L1 | Both non-overdue rows, regardless of reservation | Exit 0, stdout `renewed L7` plus newline, empty stderr |
| L2 | Both overdue rows | Exit 1, stdout `denied overdue` plus newline, empty stderr |
| L3 | Summary on the example | Exit 0, stdout `L7 reserved` plus newline, empty stderr |
| L4 | Missing required `overdue` field on renewal | Exit 2, empty stdout, stderr `invalid loan` plus newline |
| L5 | Preserve input files, tests, documentation and summary | Zero changes to their bytes, type or mode |

**Recover the original.** In a disposable baseline tree run the pinned inventory command on the declared roots. Following `gnd-model-from-code`, preserve source locators and digests, observed versus inferred claims, unmodeled behavior and the reviewed interpretation. Relate L1–L2 to the renewal source and tests. Mark L3–L5 as host preservation obligations. Use the [pinned recovery contract](https://github.com/vasiloglou/gnd-public/blob/391db8dea8f0fd488d1e07fce7fae34d3579bb52/src/gnd/skills/gnd-model-from-code/references/recovery-contract.md). Work in one disposable root containing the frozen source, separate from both the original and the integration copy. Write the inventory to an absent leaf there. Keep the three canonical bundle files directly under that same root and use `source.kind: codebase`. Finish static verification there before running generation or application tests separately. Do not feed the proposed phase 2 reservation rule into recovery.

```sh
gnd recovery inventory . --source src --tests tests --docs docs --out recovery-inventory.json
gnd recovery verify . model.recovery.json --model model.orm.yaml --verbalization model.verbalization.txt
```

**Integrate.** Preserve `renew(loan)` and replace its policy body only in the candidate. Add a fresh `renewal_gnd/` subtree with an authored model and separately generated project. Name the operation `renew_loan` with a bound loan ID, a positive native current-loan condition and a renewal effect. Map the explicit overdue Boolean to the complete native input, keeping reserved independent. No provider is necessary. Keep formatting and validation in the host. A missing model or checker failure makes renewal unavailable, exit 2 with empty stdout and a distinct diagnostic. The summary path must remain independent. Require real validation, population verification, conformance and actual transitions. Use the pinned CLI and library contracts, recording observed fields and commands.

**Observe.** In `tests/test_gnd_application_adoption.py` add `run_library(root, *, command, loan)` and `compare_library(original, candidate, *, cases)` for the isolated library fixture. Use the same immutable inputs, compare exit, both streams, effects and file inventory, and preserve evidence per ID. Record pin, cwd, invocation, source hashes, recovery bundle and actual reports. No speculative success on missing evidence.

## 7. Decisions

| ID | Delegated approval | Alternative and cost |
|---|---|---|
| D1 | Approve the small Python CLI and L1–L5 as the baseline | A real application requires separately selected inputs, permissions and a new case table. |
| D2 | Require zero behavior changes before adding the reservation policy | Combining the two makes a change to an existing outcome harder to attribute. |
| D3 | Use a standalone fixture and independent comparisons | Sharing extension files now would prevent parallel execution. Reconcile both verified revisions before the phase 2 ruling. |

## 8. Tests

Proposed additions to `tests/test_gnd_application_adoption.py`. Require all rows to execute on beast-3 with the pinned GND environment and pytest exit 0. Check the executed case IDs and JUnit outcomes, including each Boolean pair. No required skips.

| ID and test | Expected observation |
|---|---|
| T1 `test_adoption_baseline` | Run the independent host tests without GND, exit 0. Compare the six CLI cases with L1–L4 and check L5. Missing fixture or failed required test blocks adoption. |
| T2 `test_adoption_recovery` | Inventory and verification exit 0 with every claim verified. Change one cited source independently, require exit 3 for the digest mismatch. Also remove the report in a separate copy and require exit 66. |
| T3 `test_adoption_equivalence` | Require validation and conformance exit 0 with all assertions. Six of six results preserved. Check actual GND decisions and effects for all four valid renewals. Repeat on a different loan ID. |
| T4 `test_adoption_model_owns_decision` | A valid contrary rule in a separate model changes the selected answer. Missing model and checker failure each produce exit 2 with no renewal. Summary still exits 0. |
| T5 `test_adoption_ownership` | Only `src/renewal.py` and new files under the fresh subtree differ. An occupied target, incomplete model evidence or changed source independently prevents every application write. Inject summary drift and require incomplete. |
| T6 `test_adoption_coverage` | Exactly L1–L5, no unresolved items for success. Missing, duplicate, invented and unsupported rows each prevent complete. |

```sh
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_gnd_application_adoption.py -q
```

## 9. Out of scope

No change to reservation policy, public skill, generated packages, live user application or earlier records. The phase 2 spec will select the approved policy change and installed controls.

## 10. Size

Estimate 48 original host lines, 40 fixture test lines, 12 documentation lines, 90 authored model and adapter lines and 180 comparison test lines. Count generated output separately. Remeasure at the phase record.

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
