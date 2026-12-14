# Phase 3 · Compare the first candidate with a repair

## 1. Status

Delegated approval under auto=true on 2026-12-13. [Phase ruling](phase-3-ruling.md). Implementation requires measured entry.

## 2. Provenance

Owner request and [anonymous plan](dependency-exposure-plan.md) §§0–10, SHA-256 `c816323acef77976bf0adc5189303a024f1119fb02e6dcf2b6553a78c2cf7773`. Plan gate [001](../001-plan.md) and [plan reviews](../README.md#independent-plan-review). The phase starts from `6559521f6a719ae7b9cba2623c270a634b982f79`. No separate external spec review. Append reproduced findings with their source.

## 3. Obligations

[Plan](dependency-exposure-plan.md) §4 assigns these criteria.

- **E3a** Implement the comparison in §2. At the phase 3 spec gate extend the corpus with a separately approved track manifest and key. In disposable repositories construct separate sibling track commits and integrated snapshots from the same base, including unlisted and overlapping edits. Pin identities independently of the analyzer, then exchange two labels as a negative control. Reject mismatched identities and non-descendant candidates. Show a new cross-track import, an existing-name control, a new helper with no consumer and a duplicate use counted once. Separate exact import sites from plan-pair hits.
- **E3b** Run the example through both snapshots. A later corrective plan cannot earn first-dispatch credit. A missing owner is recorded separately. Include an unlisted consumer and overlapping tracks with a visible attribution limit.
- **E3c** Add the comparison to the skill, optional integration guidance and public example, with distribution gates. Keep schema checks as explicit project tests. The analyzer does not run them.

Plan §9 verification and impact

| Phase | Required proof | Consumers |
|---|---|---|
| 3 | T plus P. Replay first and repaired candidates, compare exact witnesses and excluded scopes. Deliberately swap track and candidate bindings and require refusal. | Supervisors, reviewers and existing wave acceptance |

[Phase 2](../003-phase-2.md) left first-candidate attribution here. Its findings require meaningful identifiers, committed directories, qualified ambiguity, flat roots and conservative handling of partial imports. Extend the approved bookshop with the [track assignment](../../../../tests/fixtures/dependency-exposure-phase-3/README.md). Plan D4 asks how a missing first candidate affects credit. The existing acceptance path records version, phase, wave, base, candidate and tracks. Its write operations and final verdict have no role in a comparison.

Plan §§0–3 and 5–10 bind the remaining decisions, opt-in boundary, risks R1–R6, gates and exclusions below. Earlier routing and context close decisions still apply. No retired pilot is reopened.

## 4. Standing rules

| Rule | Binding |
|---|---|
| Advice only | No admission, edit, scheduling, consent or spend follows from the report. Verify opt-out and refusals. |
| Freeze before observation | Independent answers and snapshot boundaries under tests/fixtures/dependency-exposure-phase-3. Bind each revision. Preserve earlier fixtures. |
| Show the witness | Separate directions, evidence and limitations. A pair does not prove a reader failure. |
| One contract across clients | One implementation and one optional skill. Compare installations and relocated sync. |
| A script change comes with a test | §6 surfaces have §8 behavioral controls in test_dependency_exposure.py and test_plugin_parity.py.  |
| The plugins are rebuilt, and released under a new version | Run release_plugins.py bump for the changed skill, then G3 and G5. No tag. |
| A wording change says what prompted it | [Replay](replay.md) documents the missed directory and the consumer absent at the first attempt. Explain when the current evidence can mislead. |
| Shared skills stay general | Ownership, revision and observation rules apply to any roadmap project. Keep story data outside delivered skills. |
| Both agents read the same file | Verify dependency-exposure and process-roadmap-phase links and invocation controls in Claude Code and Codex, under both namespaces and sync. |
| Captures on the site are real output | Reproduce displayed examples in tests with the documented commands. Mark any projections. |
| The page that describes it is updated too | Update docs/dependency-exposure.html and the example README. Check phase.html and milestone.html for accurate workflow and limits. |
| Every feature ships in both plugins | Check the inventory, required cases, invocation, sync, pins and guarded baseline. Keep both transitional maps empty. |

## 5. Goal

Given a frozen preview and a separately pinned candidate inventory, show which initial pairs actually acquired a new imported definition and exactly where attribution fails. Keep each observation independent. Run the public demonstration without credentials.

## 6. Design

| Capability | Searches, receipts and decisions |
|---|---|
| Candidate and tracks | wave_replay c656f8acc57442f6841fc97979aa10a4 and wave_producers 5614e314c28c4642860d33785e922294. Adapt phase.state data shape only. Keep audit and acceptance separate. |
| Definition and import sites | audit_definitions 720da8907c2d416f89c0df9a3ddea3f7 and _exposure_imports ee5d8863fa3045b3b3118b5ad7403911. Reuse validated frozen trees, plan scope, AST and known module limitations. Decision 42196bc233a946d6b2db281c4d27ee09. |
| Distribution and presentation | wave_exposure bae49f01637f46e88e05e874e1d234ad and plugin_parity 7857b39b6d8f4704bd1a4a7eda4315f5. Extend the explicit skill, guarded tool, paired probes and Pages story. |
| Interactive example | round trip 6e51c176d895409bbc79fb17dc3d558d and candidate replay 88f240d57163414ea4f30f096e4fa861. git grep found no wave comparison example in skills or examples. New disposable Git helper, decision 605a545256434ff9b18cf59b9e0e9570. |

### Contract and order

Keep phase_tool.py and cmd_wave_exposure(pl, args) as the single command home. Add an explicit mode on the existing preview command. Use `--candidate FULL_SHA --stage first|repair --manifest FILE --manifest-sha256 HEX` together. Without these flags retain exactly the phase 2 behavior. Include a way to request an explicitly missing first observation, for example `--missing-first` without a candidate. Distinguish it from invalid partial arguments. The comparison is read-only.

1. Bind the trusted route, existing preview, source root, phase, wave and full base ID. Require a regular, unredirected manifest in the project, a separately recorded SHA-256 of the exact bytes and duplicate-key rejection. Use a unique attempt per admission. A minimum frozen comparison manifest is shown below. Bind it to the original preview. When acceptance evidence is available, the operator may extract the matching identifiers from the actual receipt and record the stage separately. Never invent an earlier stage or infer acceptance. Include the manifest digest, attempt, candidate and stage in the returned identity.

```json
{"version":1,"input_id":"HEX","attempt":"wave-a","stage":"first","base":"FULL_SHA","candidate":"FULL_SHA","phase":"01","wave":1,"tracks":{"01-01":"TIP_A","01-02":"TIP_B","01-03":"TIP_C"}}
```

2. Check every binding and full commit ID, exact labeled roster, distinct track tips for multi-plan cases and real ancestry from base. Support a solo candidate. Use the same safe Git and metadata-only boundaries as phase 2. No hook, filter, checkout, import, verification or mutation. Explicit refusal with nonzero exit on unsafe or mismatched inputs. A trusted pin binds what the operator captured. It cannot prove a dishonest mapping true. Hold it independently of the manifest. Reject swapped labels under the original pin. Reject a different candidate even when it exists.
3. Compare the first assembled tree or a separately identified repair to the immutable base. Identify new top-level functions, async functions and classes, excluding pre-existing names and unrelated helpers. Resolve exact absolute from-import sites in the candidate including renamed imports. Count each directional cross-plan pair once with all witnesses. Keep locations and definition lines, names and relative paths. Check pre-existing use and unresolved or ambiguous changes explicitly. Distinguish planned ownership by frozen scopes from observed paths changed on each track since the base. Expose unlisted, untracked and overlapping paths and show both owner sets for each site. A unique track path is evidence of a path change only. Never infer line authorship, count a self-edge or force a shared path to a single owner.
4. Return a comparison under data alongside preview results with stage, candidate identity, sites, distinct planned and track pairs, matches, extra alerts, missed pairs, exclusions and qualified coverage. Preserve unavailable outcomes as unknown including missing first. A later plan stays outside the initial roster. Keep any later outcome separate from first metrics. Retain text and JSON output. Do not execute a schema test.
5. In examples/dependency-exposure/compare.py expose `main()` for `python3 examples/dependency-exposure/compare.py` from the checkout. Use only public example snapshots and the installed CLI. Create a temporary Git repo, a saved roadmap route, sibling histories, separate candidate pins and both comparisons. No dependency on tests or private data. Show which interfaces were added after the first integration. Explain the bookshop result with real replay output on the site, worked command in the README and the exact comparison instructions in the skill and roadmap reference. Keep sync and both client instructions accurate.

### Distribution boundary

The starting inventory has 177 shared paths and 7 executable entries. Independent case groups contain 8 solo, 12 dual, 19 features, 135 documents, 33 observations. Review each changed path and digest against source. Exercise both installations, saved workflows, mixed histories and conflict refusals. Update build_plugins.py, plugin_inventory.json, plugin_parity.py, required cells, both independent pin callers ci_local.sh and release_plugins.py, tests and sync examples where affected. Preserve paired protocol aliases, guarded history and intentional invocation limits. Regenerate packages and refresh the component index. Check existing callers after line moves.

## 7. Decisions

| ID | Alternatives and cost | Delegated ruling, 2026-12-13 |
|---|---|---|
| D1 (plan D4) | Accepted code can be easier to find than the initial candidate, but swapping them awards hindsight. | Preserve unknown when first evidence is missing. A repair earns no first credit. |
| D2 | Inferring owners from only the final tree hides extra edits. Recording tracks costs work. | Require an independently pinned assignment and disclose overlapping, unowned and changed files. |
| D3 | Automated re-admission could bind a receipt but changes authority. | Read the operator's snapshot only. Use an existing acceptance receipt as an optional source and document exact matching. |

## 8. Tests

A. In tests/test_dependency_exposure.py run both snapshots and the cross case. Verify sibling histories against the independent assignments, then freeze each manifest and pin before invoking the command. Assert every independent site, line, pair, ambiguous ownership and exclusion. Add a solo case, absent first, new helper without a consumer, duplicate import, new class, existing-name control and late corrective plan. Check that repair credit cannot appear under first.

B. Refuse swaps, stale digest, wrong roster, unrelated commit even with a valid digest, malformed fields, duplicate keys, partial options, unsafe links and path escapes. Verify frozen bytes, refs and receipts are unchanged. Keep syntax and unidentified targets explicitly unknown. A dirty working copy cannot replace a committed input.

C. Replay the public command and compare displayed results. Include delivery and refusal through both isolated installs and a renamed sync. Extend existing independent probes in devtools/plugin_parity.py and cells.json. Exercise a removal mutation in tests/test_plugin_parity.py before implementation. Retain all opt-out and conflicting-provider controls.

### Verification selection ledger (r1)

| Obligation | Disposition | Command or evidence | Input boundary | Justification | Invalidation |
|---|---|---|---|---|---|
| E3 and earlier behavior | run | G1 | Frozen cases, plans, CLI, example and Python 3.11 | Exercise controls and real failures | Any changed input, parser or analyzed surface |
| Site | run | G2 and M1 | All pages, navigation, layout, text | Test links and controls | Page or style change |
| Distribution | run | G3, G5, G6, G7 | Sources, both installations, sync, guarded history, inventory, pins and Git | Catch coordinated loss and mismatched answers | Renderer, probes, callers or payload change |
| Components | run | G4 and strict changed against phase base | Source, component metadata, search receipts and locations | Reuse, drift and reach | Module, metadata or index change |
| Existing wave operations | run | G8 | phase_tool.py, CLI parsing and roadmap checks | Detect changed admission behavior | Any routing, parsing or wave change |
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

dvt-verification {"driver":"codex","slow":{"command":"uv run --no-project --python 3.11 --with pytest python -m pytest tests -q","trigger":"numbered close merged into main","reason":"project close CI matrix"}}

M1 uses local Chrome with remote resources blocked. Check the answers with Enter and Space at 375 and 1280 px and retain screenshots and overflow measurements. Recheck after page changes. Check hook readiness, admission, capture at entry and completion and the commit range separately.

## 9. Out of scope

No native milestone analysis, source execution, inferred integration receipt, semantic equivalence checking, full call graph, key migration or forecast scoring. No publication, release tag, broad automation, live trial or revision of other milestones.

## 10. Size

Estimate 220–420 command lines, 100–180 example lines, 55–140 documentation lines, 210–420 regression and probe lines plus metadata. Exclude generated copies. Measure the result in the record.

## 11. Approval instrument

Corpus first. Bind all inputs under `tests/fixtures/dependency-exposure-phase-3` by SHA-256 before implementation. Keep the expected answers separate from product logic. The coordinator checks scope and approvals before committing the failing tests. Retain any corrections as dated additions.

## Implementation findings · 2026-12-13

The pre-implementation run produced 24 failing comparison controls. The working example at dce2d477 matched the first and repaired keys. The diff review found that an indirect definition could be mistaken for a verified negative and a move could receive first credit. Separate temporary Git projects confirmed the re-export, conditional definition, move, competing assignments and incomplete missed-pair result. See the [ledger](reviews/phase-3-r1/FINDINGS.md). The first prediction also needs to remain meaningful when a reader can see subsequent sections. Hide the comparison answer until requested.

Repair c139686d keeps confirmed lower bounds distinct from unknown totals. A six-case independent Git replay showed partial coverage and withheld first credit on a re-export, conditional definition, possible move, pattern capture, global assignment and relative import. The originally direct example still shows the repair separately. The sandbox browser launch failed. The coordinator verified all three disclosures in local Chrome at both widths.
