# Phase 4 · Qualify predictive work partitioning offline

## 1. Status

Delegated approval under auto=true on 2026-12-13. [Phase ruling](phase-4-ruling.md). Implementation requires measured entry.

## 2. Provenance

Owner request and [anonymous plan](dependency-exposure-plan.md) §§0–10, SHA-256 `c816323acef77976bf0adc5189303a024f1119fb02e6dcf2b6553a78c2cf7773`. Plan gate [001](../001-plan.md) and [plan reviews](../README.md#independent-plan-review). The phase starts from `d60687a9a848434a534f03b7046adec5c57ec90d`. No separate external spec review. Append reproduced findings with their source.

## 3. Obligations

[Plan](dependency-exposure-plan.md) §4 assigns these criteria.

- **E4a** Add a documented optional experiment protocol to the skill, plus a reproducible offline packet builder and scorer. Freeze method version, eligible roster, attempt, wave inputs and question before observation. Validate independent sealed submissions against hashes. Prevent later plans, answer keys, outcomes and reviewer findings entering inputs. A seal is an integrity check. Use separate access-controlled storage and a separate evaluator for concealment. No autonomous provider calls.
- **E4b** Compare current declared prerequisites and write overlap, the phase 2 rules individually and combined, forecasts alone and forecasts added to that union. Use the same snapshots. Score deterministic controls and prewritten synthetic forecast submissions including misses, abstentions, duplicate guesses, false alarms, flipped order, missing attempts, matched and unmatched missing roles and a later repair. In the second wave of E1 the missing reader forecast matches the documented repair only when its artifact, role and failure mechanism all equal the independent event key. Change each field alone and require no match. Neither outcome changes any pair count. Include the solo case offline even though the live sampling frame excludes it. Demonstrate a failed integrity check and both outcomes of each decision rule. Record synthetic results as instrumentation evidence only.
- **E4c** Deliver a ready-to-run prospective protocol, Pages example, paired checks and a decision record. Without an authorized, complete live sample the recommendation stays unproven. Never count a scripted answer as model performance.

Plan §9 verification and impact

| Phase | Required proof | Consumers |
|---|---|---|
| 4 | T plus P and `uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_partition_forecast.py -q`. Test scoring boundaries, matched and unmatched missing roles excluded from pair metrics, attempt loss, access separation and a tampered forecast. | Experiment operators, reviewers and public readers |

[Phase 3](../004-phase-3.md) leaves verified events and missing roles here. Its comparison limits require explicitly unavailable first results and qualified incomplete evidence. Phase 2 supplies separate rule witnesses. Preserve the [replay limits](replay.md), including observations made after later scope changes. Plan §§2, 4 and 10 D5 supply the sampling, vote, cost and decision rules. Phase 1 supplies the reader failure and phase 3 the separate helper repair. No predecessor left a live trial authorized.

Plan §§0–3 and 5–10 bind the remaining decisions, opt-in boundary, risks R1–R6, gates and exclusions below. Earlier routing and context close decisions still apply. No retired pilot is reopened.

## 4. Standing rules

| Rule | Binding |
|---|---|
| Advice only | No admission, edit, scheduling, consent or spend follows from the report. Verify opt-out and refusals. |
| Freeze before observation | Independent answers and snapshot boundaries under tests/fixtures/dependency-exposure-phase-4. Bind each revision. Preserve earlier fixtures. |
| Show the witness | Separate directions, evidence and limitations. A pair does not prove a reader failure. |
| One contract across clients | One implementation and one optional skill. Compare installations and relocated sync. |
| A script change comes with a test | §6 surfaces have §8 behavioral controls in test_dependency_exposure.py and test_plugin_parity.py. The offline scorer has test_partition_forecast.py. |
| The plugins are rebuilt, and released under a new version | Run release_plugins.py bump for the changed skill, then G3 and G5. No tag. |
| A wording change says what prompted it | [Replay](replay.md) documents the missed directory and the consumer absent at the first attempt. Explain when the current evidence can mislead. |
| Shared skills stay general | Ownership, revision and observation rules apply to any roadmap project. Keep story data outside delivered skills. |
| Both agents read the same file | Verify dependency-exposure and process-roadmap-phase links and invocation controls in Claude Code and Codex, under both namespaces and sync. |
| Captures on the site are real output | Reproduce displayed examples in tests with the documented commands. Mark any projections. |
| The page that describes it is updated too | Update docs/dependency-exposure.html and the example README. Check phase.html and milestone.html for accurate workflow and limits. |
| Every feature ships in both plugins | Check the inventory, required cases, invocation, sync, pins and guarded baseline. Keep both transitional maps empty. |

## 5. Goal

A project can run the entire public trial offline and learn how to register a future shadow evaluation. The experiment must discriminate pair forecasts from missing roles and distinguish verified statements from events corroborated by different calls. Synthetic outcomes cannot establish model quality.

## 6. Design

| Capability | Searches, receipts and use |
|---|---|
| Offline scorer | partition forecast 91bc875375b945bfb4be244bf4236334 and forecast score 410637bec73d4200ae40deae6aef14c9. No matching component or git grep under devtools, skills or examples. New isolated scorer, decision c02febe6fc5a4f6a894f7997d1e7e00a. |
| Public inputs | wave_exposure f1a6c54a67bb4791b402cfe9200462ce and wave_producers df2c70339f6547b6a914f547bc309915. Adapt the examples and phase.state evidence shape, decision 1dd750a254ca447c9315dd7b8116776d. |
| Sealing and costs | sealed packet ed5cf9b03ed747d0b5d4abbd9207bbb8 and usage accounting 0c5c3d0010d4416588d23b43957e6a3d. Use standard library hashes. Review packets and usage ledgers have different permissions. Do not read either in this helper. |
| Delivery | plugin_parity 4364ba81b9614ef6866c5c92fec67147 and build_plugin 967124c7914f483bb0ba8a033c519f8a. Adapt installed controls and update independent inventory, counts and both callers. |

### Command and evidence contract

Add skills/dependency-exposure/scripts/partition_forecast.py as a standalone standard library module with main(), driven by JSON on stdin and printing JSON on stdout. Support packet construction, sealing, scoring and a cutoff calculation. Use `packet`, `seal`, `score`, `decision` as explicit subcommands. Exit 0 for a valid result including an abstention, a retained failed attempt or an inconclusive decision. Exit nonzero with a safe diagnostic on malformed or unbound input. No implicit provider, network, dispatch, workspace access, arbitrary code execution, file writes or approvals. Keep the helper and inputs usable without dev-tools' own repository. Add a skill reference with the exact final schema, commands, expected statuses and operator sequence. These are the required semantics and minimum shapes, with transport envelopes and supplementary fields to be documented at their one home in that reference.

1. Accept only a minimal, positive list of pre-dispatch data. Bind the method, question, stable wave identity (project, phase and wave), base, input digest, attempt, roster, allowed plan context and three call slots. Distinguish a restart from another wave. Each plan has a unique ID, content digest and useful safe pre-dispatch context such as declared relative files. Require a roster matching the frozen input. Keep later plans, rule answers, outcomes, keys and evaluations entirely outside this input. Reject unexpected fields at each boundary. Use a fixed question asking for the likely shared primitive or missing role and a grouping or ordering suggestion with a falsifiable reason. No tools. Do not publish raw forecasts. SHA-256 protects integrity only. Independent restricted storage for pins and forecasts, separated operator and evaluator and visible limitations of field filtering are mandatory.
2. Bind each independently retained call to the exact packet hash and call number. Shape `{"call":1,"status":"ok","risks":[]}` denotes a successful abstention, separate from a failed or missing call. Each statement is a directed pair of distinct initial owners or a missing role without invented plan IDs. Include interface, role, mechanism, reason and proposed partition. No more than two per call. Store independent digests outside the submissions and validate packet, identity, call, attempted roster and seals before use. Refuse altered payloads, duplicate call identifiers and mixed attempts. Missing calls stay in the denominator of attempts, with promotion inconclusive. Preserve call metadata, failures, costs and review effort separately. No secret fields in output.
3. Grade directed pairs on the first integration only. Use the same base, wave, roster and attempt for deterministic and prediction outcomes. Keep exact prerequisite and overlap baselines (expand symmetric overlaps both ways within roster), read, symbol, import and their three-rule union, each call, the two-distinct-call vote and the union augmented with the vote. Never pool calls as waves. Show hits, extra alerts, misses, possible pairs, precision and recall. Null means unavailable including zero denominators. Missing-role statements affect no pair metric. A later repair cannot supply first evidence. Partial or missing outcomes cannot become negative observations.
4. Count verified submitted statements separately, including duplicates. A risk matches only an independent documented repair with exactly the same interface, affected role and mechanism. Include the first roster pair for pair risks where applicable. Count an event once per method per wave, with two distinct calls required for forecast credit even if one mentions it twice. Pre-bind deterministic attribution to a specific rule witness naming the interface and relevant relation. No pair alone proves a schema failure. Subtract already-warned events before deciding whether a forecast adds anything. Preserve unverified and disputed cases with second adjudication. Document manual trust and any limitations of the scorer.
5. Decide on ten complete distinct eligible multi-plan waves, only the first working attempt of each. Reject or explicitly mark ineligible repeats and solo cases for promotion. Keep offline examples including the solo case. Never promote automatically. Report a privacy or budget breach as stop, missing evidence or failed calls as inconclusive. Use the cutoffs in the experiment below. Keep synthetic qualification and live evidence visibly separate.
6. Provide examples/dependency-exposure/forecast.py with main() running the two deterministic public bookshop cases from the checkout. Use original input identities and real rule evidence or a checked projection of the actual preview and comparison. Use separate scripted calls matching the frozen case meanings and independently pinned evidence. No test or private dependency. Keep controls and answers out of predictor packets. Link to it from the README and docs/dependency-exposure.html. Use a closed reveal, real output and accessible text. Preserve the first two puzzles. Extend the explicit skill and roadmap reference. Provide exact client, synced and optional instructions and explain that the shadow trial hides the preview too.

### Experiment registered before measurement

[Plan §4](dependency-exposure-plan.md) is binding including the proposed prospective design and budget. All live approvals are absent. Offline qualification uses tests/fixtures/dependency-exposure-phase-4 and the two public waves. Wave one has six possible directed pairs and no first hit. Wave two has none and one voted missing-role event. One out of three statements verifies in the first wave, two out of three in the second. This checks scoring only. The separate A/B/C control must change pair recall when the vote is added. Do not extrapolate or claim time savings. Review the phase record for actual outcomes and the ruling.

On ten complete eligible waves, revise the rules above half of possible ordered pairs or with zero verified repairs. Drop the model arm below two incremental voted events or below one third of all submitted statements verified, including zero submissions. Equality at each boundary qualifies only for considering a separately approved visible comparison. Two independent corroborations per event are required. Test both directions and abstention, loss, ties, duplicate claims, extra alerts and disputed outcomes. Any inability to distinguish them fails qualification.

### Distribution boundary

The starting inventory has 177 shared paths and 7 executable entries. Independent case groups contain 8 solo, 12 dual, 19 features, 135 documents, 33 observations. Review each changed path and digest against source. Exercise both installations, saved workflows, mixed histories and conflict refusals. Update build_plugins.py, plugin_inventory.json, plugin_parity.py, required cells, both independent pin callers ci_local.sh and release_plugins.py, tests and sync examples where affected. Preserve paired protocol aliases, guarded history and intentional invocation limits. Regenerate packages and refresh the component index. Check existing callers after line moves.

## 7. Decisions

| ID | Alternatives and cost | Delegated ruling, 2026-12-13 |
|---|---|---|
| D1 (plan D5) | A live trial would spend money and disclose project information. Offline cases test measurement only. | Qualify offline with zero live attempts. The owner retains prospective evaluation. |
| D2 | An event vote prevents one prolific call creating apparent agreement. Counting each verified statement tests precision. | Bind the two distinct votes and exact triplet match, retain every submitted statement. |
| D3 | Treating a solo wave as negative would inflate apparent effectiveness. | Include it as an offline missing-role control only. Incomplete live evidence remains inconclusive. |

## 8. Tests

A. tests/test_partition_forecast.py must grade the independent corpus and rejection boundaries, packet allowlist, external hashes, transposed calls, stale base, altered submission and leaked key, invented IDs, missing or duplicate calls, failures, attempt identity and stage swaps. Fail before implementation. Verify no external effects and no provider calls.

B. Verify all measured methods and exact outcomes. Change each missing-role match field separately. Include positive and negative pair controls, duplicates and reverse guesses, abstention, both event vote boundaries, deterministic witness attribution and subtraction. Test insufficient and complete samples, one versus two extra events, half and over half, exactly one third and below, zero statements, privacy and budget stops, and missing outcome. No synthetic promotion.

C. Test the public reproduction and displayed output, both isolated packages and renamed sync, opt-out and conflict. Add paired presence and refusal probes and an independent failing mutation in tests/test_plugin_parity.py. Bind all counts, catalog and invoking checks. Retain the old controls and focus the release, CI caller, entry inventory and index checks on changed surfaces.

### Verification selection ledger (r1)

| Obligation | Disposition | Command or evidence | Input boundary | Justification | Invalidation |
|---|---|---|---|---|---|
| E4 and earlier behavior | run | G1 | Frozen cases, plans, CLI, example and Python 3.11 | Exercise controls and real failures | Any changed input, parser or analyzed surface |
| Site | run | G2 and M1 | All pages, navigation, layout, text | Test links and controls | Page or style change |
| Distribution | run | G3, G5, G6, G7 | Sources, both installations, sync, guarded history, inventory, pins and Git | Catch coordinated loss and mismatched answers | Renderer, probes, callers or payload change |
| Components | run | G4 and strict changed against phase base | Source, component metadata, search receipts and locations | Reuse, drift and reach | Module, metadata or index change |
| Existing wave operations | run | G8 | phase_tool.py, CLI parsing and roadmap checks | Detect changed admission behavior | Any routing, parsing or wave change |
| Predictive scoring | run | G9 | Packets, submissions, keys and evaluator | Test qualification and cutoffs | Method, corpus or scoring change |
| Full regression | cadence | Close CI on main | Merged source, pinned GND, Linux and macOS matrix | Project CI policy | Expand focused tests on broader changes |

Each selected command must exit 0. Assert inner failures. Run focused controls before implementation to show the gaps.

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

G5 · exports

```sh
uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base "$(git merge-base origin/main HEAD)"
```

G6 · parity

```sh
bash devtools/ci_local.sh parity
```

G7 · packaging

```sh
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py tests/test_plugins.py tests/test_release_plugins.py tests/test_sync.py -q
```

G8 · wave

```sh
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_tools.py -k 'wave or plan_order or same_file' -q
```

G9 · experiment

```sh
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_partition_forecast.py -q
```

dvt-verification {"driver":"codex","slow":{"command":"uv run --no-project --python 3.11 --with pytest python -m pytest tests -q","trigger":"numbered close merged into main","reason":"project close CI matrix"}}

M1 uses local Chrome with remote resources blocked. Check the answers with Enter and Space at 375 and 1280 px and retain screenshots and overflow measurements. Recheck after page changes. Check hook readiness, admission, capture at entry and completion and the commit range separately.

## 9. Out of scope

No trial of actual models, silent packet logging, automatic scheduling, general program analysis, authorization store or new service. The prospective protocol only prepares a possible future decision. No publication, release tag, broad automation, live trial or revision of other milestones.

## 10. Size

Estimate 400–720 lines of offline helper logic, 100–210 public example lines, 100–230 reference and site lines and 350–640 tests and probes plus independent inventory and pins. Exclude generated copies. Measure the result in the record.

## 11. Approval instrument

Corpus first. Bind all inputs under `tests/fixtures/dependency-exposure-phase-4` by SHA-256 before implementation. Keep the expected answers separate from product logic. The coordinator checks scope and approvals before committing the failing tests. Retain any corrections as dated additions.

## Implementation findings · 2026-12-14

The original 23 focused regressions failed before implementation and exited 0 on the first version. The original operator guidance and scorer treated the optional pair as part of repair identity. The [review](reviews/phase-4-r1/review.md) exposed the ambiguity in §6.4. The words “Include the first roster pair for pair risks where applicable” refer to recording pair data for pair metrics only. Plan §4 and D2 govern repair identity. The exact key is interface, role and mechanism, regardless of pair. No approved answer changes.

On 2cfccc7f two corroborations with different pair annotations earned zero events while a duplicate key with different pair annotations could earn two. A project alias could count a repeated wave. See the [six dispositions](reviews/phase-4-r1/FINDINGS.md). Local data labeled live in a control exercises only the branch requesting owner review. No live trial ran.

The repaired version 2d179cbc refuses duplicate events with different annotations, counts pair and missing-role statements for one exact triplet as corroboration, flags a wave repeated under an alias and withholds totals after a failed call. A control with a simulated live label reaches owner review only on qualifying evidence. It makes no calls. Changing both repository location and alias can hide continuity, so the custodian must check it independently.
