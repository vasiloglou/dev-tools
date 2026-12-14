# Phase 1 · A spending limit stops the book import

## 1. Status

Owner-decided under delegated approval (auto=true), 2026-12-13. See [the ruling](phase-1-ruling.md). Implementation still requires measured entry.

## 2. Provenance

Owner request, 2026-12-13. [Plan](dependency-exposure-plan.md) §§0–10, initial SHA-256 `2d66a45a4a104ad2d8232d3c1d476bf988ffe623730c7c6580a6ec17ed7cf684`. Baseline `f1b498de7c8d80d83f45ecbb13eaf9a70c10c516`. [Replay](replay.md) §§1–3. Plan review r1 included the initial spec SHA-256 `79bdae6d6bea3561a4d66b1038cff517e80b6148c378697bbe5e54c869af1fc2`. F1 and F4 prompted §8 changes. Plan SHA-256 at review `7bdb68c2ac4a3209bf6925ad49d71e9e29395d4faf17eadf623f0c195b7f8bce`. The owner approved the anonymized adaptation in [001-plan](../001-plan.md). Neither revision inherits an earlier opinion. The delegated ruling below followed the plan gate. No separate spec review. Record any plan review and its precise scope in the [milestone status](../README.md).

## 3. Obligations

| Source | Discharge |
|---|---|
| Plan §§1, 4 E1a and replay §§1–2, directory ownership and chronology | §6 A, §8 A–B. Separate plan evidence and later answers. |
| §4 E1b and replay §3, strict reader | §6 B, §8 C–E |
| §§3–5 E1c, real Pages example and links | §6 C and §8 F. Pin sites are docs/index.html, docs/dependency-exposure.html and the example README. Measure all references during execution. |
| §9 “T verifies parsed ownership, an unrelated control, all reader outcomes and public reproduction. Run the shared navigation test in the phase 1 spec. Separately retain keyboard, desktop and narrow layout observations.” | §8 A–F and selection ledger |
| §§0, 6 R1–R6, 7–8 and project standing rules | §§4, 8–11. No shipping analyzer or trial. |
| §10 D2 and review-convergence, executable instrument | §7 D1–D2 and §11 |
| Routing 006-close, residuals, and context 006-close, question sweep | No private pilot, no release, no inferred permission or savings. §9 |
| Milestone phase protocol, harvest and capture | §8 readiness. Resolve open review rows and applicable changes before the phase gate. No preceding phase residual. |

## 4. Standing rules

| Rule | Binding here |
|---|---|
| Advice only | The fixture supplies a discussion prompt. No admission command executes. Assert unchanged plans and refs. |
| Freeze before observation | A manifest binds each snapshot by relative path and SHA-256. Keep the answer key and later revisions out of the base input. |
| Show the witness | Report specific plan paths and rejected fields. Existing imports and later helper names are separate observations. |
| One contract across clients | Use phase.state readers. Run the same fixture in both isolated installed readers and a relocated sync. |
| A script change comes with a test | Tests A–F exercise round_trip.py, its functions and the document commands. |
| The plugins are rebuilt, and released under a new version | No skill or agent changes in phase 1. Verify the unchanged build. Apply the release rule from phase 2. |
| A wording change says what prompted it | The first replay score omitted a directory and the first integration rejected a new field. Explain both. |
| Shared skills stay general | The bookshop lives under examples, outside delivered skills. |
| Both agents read the same file | No changed skill. Demonstrate paths using both package copies without harness-specific content. |
| Captures on the site are real output | Generate captures from the example in a temporary directory and compare displayed text with actual stdout. |
| The page that describes it is updated too | Ship docs/dependency-exposure.html, index link and README together. No feature preview presented as shipped. |
| Every feature ships in both plugins | No exported path or installed behavior changes here. Verify fixture compatibility in both. Existing pins and maps stay unchanged. |

## 5. Goal

The public example runs offline with Python 3.11. A reader sees an unchanged consumer reject a new key with exit 1 and accept the corrected configuration with exit 0. The regression suite exits 0 only when it observes the expected outcomes, including refusals, and independently reproduces the plan ownership.

## 6. Design

| Capability | Recorded searches and decision |
|---|---|
| Read a plan and locate its scope | `wave_layout` ecf60556d25748cabb2c84d3c33ffb6f and `plan order` c332faddb2214381ba4ada14a3234b70. Reuse `phase.state` parse_plan, dedup_declarations and overlap in tests. Decision 86acf57b4f3249bc98e1260ffec92f22. |
| Show a strict consumer | `writer reader contract` 8292addb4be84a2db6a6698143b8c439 and `configuration validation` 43f2af7429b245719cee47358ac68376. Existing validators cover unrelated formats. No stop notice application in git grep of skills, tests, devtools and examples. New example. Decision 3c5d7ce73c7947dbaa1f5d8588028279. |
| Replay and document | `fixture rehearsal` b20ad7b2ec25435a99e12e69f5d533b6 and `protocol parity` dd3adda99fec413ea888c8dd5486ba00. Reuse disposable project pattern from tests/test_tools.py and existing site navigation. No new renderer. |

The index covers 38/38 modules at planning time, no external catalog. Use standard-library json, argparse, ast, pathlib and tempfile. The phase.state callers include the commit checks, component rules, Codex gate and plugin parity probes. Do not change their behavior.

### A. Separate the question from the outcome

Under `examples/dependency-exposure/`, provide `before/`, `first/` and `repair/` as independent trees of ordinary files, without Git metadata. Keep `tests/fixtures/dependency-exposure/expected.json` and the file manifest separate. Each manifest row uses a POSIX relative path, snapshot name and lowercase SHA-256. Test the manifest against complete sorted inventories. A disposable repository can commit the snapshots in sequence in later phases. These are valid plan-reader fixtures, not approved dispatch receipts.

Each tree contains `.planning/phases/01-book-import/` with plan files `01-01-PLAN.md` through `01-03-PLAN.md`. Use the existing phase plan syntax, wave 1, disjoint writes, no sibling prerequisites. 01 owns `src/books/stops/`, 02 owns `src/books/translate.py` and reads `src/books/stops/policy.py`, 03 independently owns `src/books/covers.py`. Initially the translator imports an existing policy from that directory. No new helper at first integration. During repair 01 defines `ask_limit` in `src/books/stops/offers.py` and 02 imports it. Preserve the first three plans. Expected ordered alerts before work are 01 → 02 for read and import, no others. Expected newly imported pairs are empty at first and 01 → 02 at repair. Add a distinct before/repair plan-only fixture for a second wave. Its writer begins alone and later gains a reader plan after the broken configuration. No retroactive ownership. Keep this exercise separate from the Python pair count. Under delegated approval, the coordinator checks expectations before the separate implementation driver sees the key.

### B. Run the reader

Use `examples/dependency-exposure/round_trip.py` as the sole definition of the fictional schema. One invocation uses a fresh temporary directory for a real UTF-8 JSON write/read. Keep results independent of working directory. The caller supplies only enumerated scenario and reader choices.

- `write_config(path: Path, *, scenario: str) -> None` writes `{"limit": 5}` for `base`. Add `"stop_policy": "ask"` for `policy`, `"stop_notice": "Ask before spending"` for `notice`, both for `both`, and only `"unexpected": true` to the base for `unknown`.
- `read_config(path: Path, *, reader: str) -> dict` requires an object with positive integer limit, excluding bool. The `original` schema allows only limit. The `repaired` schema also accepts optional nonempty string policy and notice. Validate the set of extra keys first, sorted, then required fields and types. Raise ValueError for invalid inputs. No key-specific exceptions beyond the two schema definitions.
- `main(argv: list[str] | None = None) -> int` takes two positional choices, scenario then reader. Print one JSON object with `scenario`, `reader`, `accepted` boolean and `unexpected` sorted array. Return 0 for acceptance, 1 for unknown keys. Invalid CLI choices exit 2 through argparse. Example expected data for the independent key is `{"scenario":"notice","reader":"original","accepted":false,"unexpected":["stop_notice"]}`. Compare parsed JSON for semantics. Capture bytes separately. Unexpected I/O failures must surface as errors, never as a successful schema demonstration.

### C. Let the reader make a prediction

In `docs/dependency-exposure.html` put three owner lanes over a shared spending limit. Ask which two plans need a conversation. Use a native details disclosure to reveal the existing import and later helper, plus plain text explaining the independent cover task. Let readers predict whether the old reader accepts a new notice. Place real failing and repaired terminal output side by side, stacking on narrow screens. Explain that disjoint writes can still share an interface. Keep the source project anonymous throughout. No private paths, IDs or source. Link from the body of docs/index.html. Copy the common site navigation and verify it against every page. Provide equivalent text and exact commands in the example README. The site is plain HTML. Use existing assets and no remote dependencies.

## 7. Decisions

| ID | Question and cost | Delegated approval (auto=true), 2026-12-13 |
|---|---|---|
| D1 (plan D2) | Public faithful abstraction or private project reproduction? A synthetic case sacrifices full repository fidelity and removes the private dependency. | Synthetic bookshop, omit public attribution per owner ruling. |
| D2 | Approve prose or freeze the key first? A separate key costs review time and can reject a misleading demonstration. | Corpus first, including all CLI exits. |

## 8. Tests and verification selection

Automated cases A–F in `tests/test_dependency_exposure.py` plus the existing navigation test. Each outer test must exit 0. Assert the named inner outcome. Before implementation, demonstrate failing controls on the approved cases.

| ID | Cases and expected outcomes | Covers |
|---|---|---|
| A | Parse all plans with the existing readers for both isolated installs and relocated sync. Assert exact wave, read paths, scopes, empty overlap and independent covers. Remove a trailing slash or exchange owners and require a failing assertion. | E1a, R2, R5 |
| B | Parse source with AST independently from future analyzer code. Check existing policy link, absence at first integration, repaired new cross-directory import and writer-only vs writer-plus-reader rosters. Refuse altered, missing or extra manifest entries and a base containing a later answer. | E1a, R1, R6 |
| C | `base` exits 0 with each reader. `policy`, `notice`, `both` each exit 1 with original and 0 with repaired. Check sorted keys and round-trip values. | E1b, R2 |
| D | `unknown` exits 1 with both readers. Test arbitrary extra names, malformed JSON, non-object, missing, zero, bool and wrong limit type, empty and nonstring optional values. Invalid CLI choices exit 2. A simulated I/O failure produces no acceptance. | E1b, R6 |
| E | Run from a different directory, vary names and unrelated source, verify no network, plan mutations, surviving output or ref changes. Ensure real refusal with a deliberately unrecognized key. | E1a–b, R4–R5 |
| F | Replay public commands, compare actual captures and links, assert semantic disclosure markup and text alternatives. Include a broken-link control. | E1c, R3–R4 |

### Verification selection ledger (r1)

Each G command below is selected to run with expected exit 0. D6 proposes the record-based protocol. The verification line preserves the proposed driver and slow cadence as data only. Changing the driver requires updating the selection before the phase ruling.

| Obligation | Disposition | Command or evidence | Input boundary | Justification | Invalidation |
|---|---|---|---|---|---|
| E1a–c | run | G1 | Snapshots, approved key, example, parser, Python 3.11, sync and site text | Reproduces A–F including failures | Any input or reader change |
| E1c | run | G2 | All docs HTML, shared navigation extractor, Python 3.11 | Cross-page invariant | Any page, extractor or navigation change |
| E1a compatibility | run | G3 | Skill sources, builder, inventory, generated copies | Detect incidental release drift | Any export or renderer change |
| E1a reuse | run | G4 | Components, index settings, modules and line locations | Check existing coverage and baseline | Catalog, module or setting change |
| Full regression | cadence | Close CI on main, Linux 3.11 and 3.14, macOS 3.14 | Merged source, pinned GND, CI configuration | No shipped parser or runtime change in this phase | Expand focused checks for changes beyond examples, docs or tests |

G1 · example

```sh
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_dependency_exposure.py -q
```

G2 · navigation

```sh
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_disk_cleanup.py::test_t83_every_page_has_the_same_navigation -q
```

G3 · build

```sh
uv run --no-project --python 3.11 python devtools/build_plugins.py --check
```

G4 · index

```sh
uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict
```

dvt-verification {"driver":"codex","slow":{"command":"uv run --no-project --python 3.11 --with pytest python -m pytest tests -q","trigger":"numbered close merged into main","reason":"project close CI matrix"}}

**Manual evidence M1 (r1).** Retain browser, revision, viewports, screenshots and observations in `notes/phase-1/layout.md`. At 375 and 1280 px, open and close both disclosures using the keyboard, check text alternatives and focus, verify that the independent lane remains visible and that the example reads without clipping or color cues. Missing or failed observations leave E1c incomplete. Repeat after layout, asset or content changes. G1 and G2 do not claim a browser result.

No historical pilot suite or remote benchmark. Reassess impact before the phase owner gate. Check hook readiness, phase admission and required token capture, including the completion check before the record.

## 9. Out of scope

No shipped CLI, agent invocation, historical repository access, formal attribution of time savings, new public skill, release or automatic phase execution in phase 1. Later phases own these product integrations within plan scope.

## 10. Size

Estimated 70–100 lines of demonstration Python, 160–240 test lines, 180–300 fixture lines and 120–180 site and README lines. Measure actual sizes in the record.

## 11. Approval instrument

The three snapshot trees including Python-shaped example inputs are inert corpus data to freeze before approval. Keep executable demonstration code outside that corpus. Later phases add separate sibling trees with independent keys and must not change these inputs. Corpus first approved. During phase preparation author `tests/fixtures/dependency-exposure/README.md` as an input-only entry point with the separate expected key and manifest in that directory. Bind the approved corpus and spec digests at the owner gate. Obtain any required commit authorization before retaining the failing cases in Git. No model or private fixture is needed.

## Implementation findings · 2026-12-13

On 7eff1962 the example met all frozen outcomes. The [diff review](reviews/phase-1-r1/review.md) exposed false negatives in the page tests, valid syntax that they rejected, an ambiguous CLI exit and an index note that narrowed a site-wide convention. I reproduced each, including the write error and the missing first import explanation. Repair 41f8e436 adds a distinct diagnostic exit 3 for I/O errors. The documented schema and argparse outcomes remain unchanged. Revised G1 exited 0 on 28 tests. The walkthrough page itself is unchanged after M1.
