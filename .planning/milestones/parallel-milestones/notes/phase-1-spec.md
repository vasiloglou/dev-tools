# Phase 1 · Preview the six milestones

## 1. Status

owner-decided (2026-12-15) · [Owner ruling](phase-1-gate.md) (o)

## 2. Provenance

[Owner ruling](../001-plan.md) at `bee7427f` approves [the plan](parallel-milestones-plan.md) at `f11d1bf7`, SHA-256 `90c7db935b365558ba15f147d73f696660a46c49bd14641bbb7234432bbd5973` (o). [Gemini round 1](reviews/plan-r1/FINDINGS.md) reviewed only `2d2e8c6e`, SHA-256 `82a7e288f8547897c32bb0d565d96c801403ff09b286796858e62ca09318ff92` (r1). The repaired plan and this spec have no independent review opinion. [Entry evidence](../evidence/phase-1/entry.md) records the reader versions. The [#171](https://github.com/vasiloglou/dev-tools/issues/171) example follows the GND sources at `b6e27ecb196ba81c736c9bd147e566d544991f79` cited in plan §1. All proposed Git histories here are synthetic.

## 3. Obligations

| Source | Required observation or boundary | Discharge |
|---|---|---|
| §1, 2, 4 · A1, O1 | Six milestones, 16 phases, first proof in 90 minutes. Full graph, subset, sibling refs, alternative root, missing decisions, invalid graphs and no effects | §6 order 1–5, §8 G1 |
| §1–4 · O2, F1, F3, F4 (r1) | Distinguish gates from unverifiable evidence. Verify exact refs, ancestry, bytes, consumption links and separate plan identities. Reads must work from a third checkout | §6 order 2–5, §8 histories and gates |
| §3, 5 · O8, A6 increment | Sample, instructions, discovery, both installations, sync, old workflows and pin sites | §6 delivery, §8 G5 |
| §0, 6 · F2 (r1) | No progress past a blocked phase. Show shared path waits, uncertain workers and stale generations. Offline tests confer no live qualification | §4, 6 and §8 effects. Phase 2 owns exclusion, transitions and F5 refresh |
| §7, 8, 10 and 001 (o) | Plan D1–D3 settled. No prior phase, residual or separate phase question. Preserve close questions. F6 rejected, F7 stays with phase 4 | §7–11, manual gate |

Plan §9 G1 and G5, verbatim

> | G1 | 1 · Exact MVP command above, then all of `tests/test_process_roadmap.py` | Compare every fixture phase against a hand-authored table. Reject a cycle through an internal predecessor and an unknown prerequisite before effects. |
>
> | G5 | Every phase · Focused plugin parity regression, build check, merge-base parity, `bash devtools/ci_local.sh parity`, strict index and applicable reachability, release and commit checks. | Paired effects and refusals, no skipped cases, generated exports current and no lost legacy invocation. |

dvt-obligation {"id":"O1","producer":"phase-1","consumer":"phase-1"}
dvt-obligation {"id":"O2","producer":"phase-1","consumer":"phase-1"}
dvt-obligation {"id":"O8","producer":"phase-1","consumer":"phase-1"}

## 4. Standing rules

| Rule | Application and check |
|---|---|
| Schedule across milestones | Graph includes every immediate predecessor and close. Test the cycle that disappears if phase order is dropped. |
| Treat the manifest as data | Decode strictly. Test forged facts and changed evidence. |
| Keep one active worker per milestone | Never propose an active worker again. Test conflicting observations, busy paths and no slots. |
| Keep private journals, grants, tokens and transcripts outside the repository | Only public summaries. Seed private values and assert absence from both streams. |
| A script change comes with a test | §8 maps the reader, builder, parity probes, count checks and callers to cases. |
| The plugins are rebuilt, and released under a new version | Skill change requires `python3 devtools/release_plugins.py bump`, then G5. Publishing needs its own ruling. |
| A wording change says what prompted it | #171 needs a way to distinguish starting 31 from starting its third phase. Use that distinction in discovery and the example. |
| Shared skills stay general | Use project settings and arbitrary slugs. Rename every fixture slug and change the planning root in tests. |
| Both agents read the same file | Check the same skill in Claude Code with `${CLAUDE_PLUGIN_ROOT}` and Codex with the resolved plugin root, plus sync paths. |
| Captures on the site are real output | No capture proposed. Any added capture must cite the retained installed run. |
| The page that describes it is updated too | Update `docs/milestone.html`. Check adoption, contribution and discovery text against both installed examples. |
| Every feature ships in both plugins | G5 runs paired success and refusal probes, with one installation isolated from the other. |

## 5. Goal

G1 exits 0 when the public preview reproduces both [proposed examples](phase-1-answers/README.md), accounts for every phase, and preserves the repository and host. Only 31 phase 1 becomes eligible after DuckDB qualifies. A valid wait exits 0. An invalid request exits 2.

## 6. Design

| Capability | Component searches and receipt IDs | Decision |
|---|---|---|
| Compute cross-milestone readiness | dependency preview `90f9fc12d8f94a1286ef673573e86d14` · cross milestone graph `66752f20e6b5460f93a996d4b37ee69c` | New. `git grep` across skills and devtools at HEAD and origin/main found only a link to dependency-exposure for a numbered roadmap. Neither that forecast nor feature choices owns this graph. |
| Read proofs by revision | native milestone progress `faea1e45251649329d53923e5f96b130` · complete phase `b9a887c47cda4931b2cad56f58b8123e` | Reuse `phase.state` and `review.rounds` for their existing subjects. Adapt their inputs at the boundary. Keep separate snapshot caches per ref. |
| Resolve workflow | workflow routing `57ff1a77d4b849b49033ca477c2db841` · configure workflow routing `8e1dd0d78ff049e1a6340c2015e61abb` | Reuse `routing.setup` resolve. |
| Report activity | read prompt hook context `4d9f2f8dc1d049ae8ca1264647727194` · worktree identity `07406836834944d5ba7ba5b9e57a4348` | New observation adapter. Prompt hints, audit history and grant presence cannot prove live worker ownership. Reuse `milestone_execution.overlaps` for normalized paths. |
| Ship and probe | build plugins `e928806e88d843d2bc0264a6124fcbff` · verify installed `73b0b404f7f34d2e86eb35c3181486c0` | Adapt `plugins.build` and `plugins.parity`. |
| Deliver synced copies | sync skills `f80aea653bd849ebb455c67bfced53ee` · copy skills into project `1e2d58c3548d400b875bbaea874cd08e` | Reuse `sync.copies` and test the selected destination. |

### Surface

One skill `skills/milestone/process-roadmap/SKILL.md` and its `references/preview.md` (90–160 lines combined). The reference becomes the sole product home for this contract. The skill routes and links to it. Offer explicit `/dvtm:process-roadmap NAME [preview] [select=SLUG,...]` and the equivalent dvtp entry. Bare NAME previews. Use the installed Python launcher with bytecode disabled, `scripts/roadmap.py NAME [preview] [--select SLUG,...] --harness {claude,codex}`, at project root. No dispatch fallback.

One new module under that skill, `scripts/roadmap.py` (450–750 lines). Public surfaces are `main(argv, *, observer=None) -> int` and `preview(root, name, *, harness, selected=None, observer=None) -> str`. Internal boundaries are `decode(raw, *, selected) -> dict`, `graph(manifest, *, orders) -> dict`, `observe(root, manifest, *, planning, observer) -> dict` and `render(rows, *, name, live) -> str`. An optional trusted caller supplies read-only observations in process. No hook or module path from the project may select that caller. Exercise the same main entry with and without it.

### Evaluation order

1. Resolve the requested milestone workflow, configured planning root and trusted delivery. Read `roadmaps/NAME.json` beneath that root at the observer HEAD. Use only literal local refs, paths and Git objects. Reject malformed requests before returning any partial result. Never run commands from documents, fetch missing objects, use a worktree file to satisfy a proof or write caches.
2. Decode UTF-8 JSON with unique keys. [Full v1 shape](phase-1-corpus/derivation-backends.json) fixes the field names. Require integer `"version":1`, nonempty ordered `milestones` and arrays `outputs` and `inputs`. Reject extra fields, repeated IDs, duplicate or ambiguous refs, duplicate edges, unknown units and invalid or repeated selections. Use lowercase ASCII slug segments separated by hyphens. Each topic is a distinct full local branch. Base is exactly `{"ref":"refs/heads/main"}` with a valid local ref substituted or `{"output":"duckdb"}` naming a phase 1 base input. Require nonempty write arrays for all units including close. Permit shared scopes across units. Require literal repository-relative paths, trailing slash only for directory scopes. Reject traversal, metadata paths, aliases, symlinks and unsafe destination overlaps. Normalize comparisons by NFC and case folding. Both produced files and artifact destinations must lie inside their respective declared writes.
3. Verify the phase inventory against effective plan order when available. For missing plans display declared units as blocked. Build all predecessor and final phase → close edges plus named output edges, including unselected producers. Reject self-dependencies and cycles before crediting any result. Validate the whole graph even under selection. Preserve manifest order for rows and input order for reasons. Resolve input IDs before checking whether the named base appears among them. Derive order from the plan, never from JSON object order. For a missing plan, list numbered declarations in numeric order for display only.
4. Capture one commit ID per ref, including HEAD. A demonstrably new topic can use its declared starting base for plan and gate reads only. If prior existence is uncertain, hold for reconciliation. A missing producer cannot supply a result (r1 F1). Use trusted installed readers with `Checkout(revision=...)`, `Milestone.binding` and `completion` for applicable native facts. Check the declared topic independently of the observer's current branch. For ordinary facts and close, require the workflow's verified decision bound to the project, slug, unit, plan and record revision. Without a verifier show a wait. Never substitute prose, a simulator flag or a different protocol for proof.
5. Verify record ancestry, cited path and SHA-256 of the regular blob at the proof revision. Walk committed input history with the plan §2 bindings and predecessor links, including each producer's own inputs. Hold missing, changed, rewritten or competing proofs for recheck (r1 F3). `digest` requires the cited bytes. `qualified` additionally requires `{"decision":"qualified"}`. `decision` accepts `{"decision":"supported"}` or `{"decision":"refused","reason":"unsupported operator"}` with a nonblank reason. Require matching bytes and ancestry at the consumer for `base`. For `artifact` verify at source and check the distinct scoped destination without copying. Recheck observed tips before returning. On movement return a wait for a new observation without publishing stale eligibility.

### Reporting

Use the [two byte examples](phase-1-answers/README.md) for spacing, ordering and absent fields. Each row shows selection (`selected` or `evidence`), first unfinished unit, last verified unit, worker, ordered phase states, verified output IDs, all immediate blockers and next action. Use the numeric phase suffix for reasons. List predecessor first, then missing inputs, then current gates and live restrictions. Identify a missing plan, plan review, plan ruling, spec or spec ruling separately. Check only the current unit's gates. A changed plan invalidates its own current ruling and dependent proof claims (r1 F4).

Credit `done` only for a verified prefix. Show confirmed `active` even if recheck is needed. Otherwise use `wait` for unmet dependency, uncertainty or resource contention, `gate` for a pending decision and `eligible` for a selected candidate with prerequisites met. An unselected candidate stays `evidence`. Close appears as current or last, outside the phase count. Resource waits must identify capacity or the conflicting path. Unknown host state (`unavailable` or `stale`) gives `?` for worker and free slots and requires a live check before eligibility. Never infer a free slot. Authorization remains unchecked even when live observations are current.

dvt-premises {"claims":{"snapshot":{"kind":"assumption","statement":"The installed proof readers may cover only some historical or ordinary project facts."},"host":{"kind":"assumption","statement":"Some callers may supply no live observations."}},"depends":[]}
dvt-observations {}

Neither capability is presumed. A missing or unsuitable reader returns an explicit wait. Do not conflate missing activity data with unavailable workflow proofs. The positive native case must independently exercise actual reader integration before acceptance. The offline host supplies only the scoped observations in the stories.

### Delivery and pins

Adapt `devtools/build_plugins.py` (`SKILLS`, milestone `WORKFLOWS`, invocation policy), `devtools/plugin_parity.py` (`Probes.roadmap(self, path)` returning the success/refusal pair, `check()` and reviewed digest), `devtools/ci_local.sh` and `devtools/release_plugins.py` summary checks (70–150 lines combined). Keep transitional maps empty. Recount actual exports and probes at implementation. Review `devtools/plugin_inventory.json`, `tests/fixtures/plugin-parity/cells.json`, document hashes, independent counts and gate callers together. Add the sample manifest, preview discovery and component entry. Generate plugins and marketplace, never hand edit them. Resolve trusted companion paths in the two plugin layouts and the configured sync layout. Keep `scope="roadmap"` and all existing entry points intact.

## 7. Decisions

| ID | Recommendation | Alternative and cost | Ruling |
|---|---|---|---|
| D1 | Adopt the v1 manifest and two proof predicates beyond raw digests. Require an explicitly reasoned refusal. | A digest alone also credits failed jobs. A verifier per backend adds project-specific execution. | Approved (o) 2026-12-15 |
| D2 | Use the phase table, exit 0 for a valid preview with waits and 2 for bad input, route conflict or unsupported operation. | A separate nonzero wait result makes scripts special-case draft roadmaps. | Approved (o) 2026-12-15 |
| D3 | Use read-only observations and hold uncertain claims. Show unknown activity when the trusted host is unavailable. | Refusing all offline previews would hide dependency information outside a supervisor. | Approved (o) 2026-12-15 |
| D4 | Use the stories and answers as the approval instrument, omit the optional spec review and adopt the estimates and focused checks. Originally manual Codex capture. Use the [measured controller](phase-1-gate.md#capture-amendment) for phase 1 (o). | A separate independent spec round costs a reviewer invocation and needs its own scope. Prose alone leaves bytes and exits untested. | Approved (o) 2026-12-15 |

## 8. Tests

All cases below are proposed. Each pytest invocation must exit 0. Keep the repository's default selection. Run local CI on beast-3 via SSH in a prepared project environment with pinned GND. Capture exact command, exit, elapsed time, output and relevant revisions. No reuse of earlier verification on changed inputs.

**G1 checkpoint.** Within the first 90 minutes of authorized implementation run

~~~sh
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_process_roadmap.py::test_early_duckdb_preview -q
~~~

Retain both printed results and the measured interval. Compare to the two frozen files, not a computed oracle. On a missed result hold additions for the shortest repair or a new ruling.

**Cases in `tests/test_process_roadmap.py`** use disposable histories under `tests/fixtures/process-roadmap/`. Parameterize each variant independently. Repeat effect assertions on refusal paths.

| Case | Branches and expected preview exit |
|---|---|
| `test_early_duckdb_preview` | Stories 1 and 2 through the public entry, bare and explicit preview, separate observer checkout, alternate root. Exit 0 and exact bytes. |
| `test_selection_and_gates` | Story 3, renamed slugs and default root, absent plan, review pending, reviewed plan awaiting ruling, missing spec, unruled spec, verified native phase and withheld ordinary decision. Exit 0 with the matching reason or verified result. |
| `test_decisions` | Story 4, reverse decision order, supported pair, blank refusal, silence, failure, wrong digest and unqualified 28. Exit 0. Assert each blocker independently and no copies. |
| `test_histories` | Story 5, existing versus uncreated versus lost ref, diverged siblings, changed base bytes, bad ancestry, orphaned, stale and forked pins, changed ruling and moving tip. Exit 0, hold affected claims and preserve independent ones. |
| `test_invalid_graph` | Story 6 plus missing manifest, invalid UTF-8 or JSON, duplicate keys, boolean version, unknown fields, duplicate identities, invalid selection, self-edge, missing scope, invalid ref, alias, symlink, traversal, collision, invalid mode, output or unit, wrong plan order, invalid graph outside selection and conflicting workflow. Exit 2, one diagnostic and no partial rows. |
| `test_observations` | Current, missing, stale, conflicting and active reports, occupied last slot, path conflict, pending close, absent authority and private markers. Exit 0. Assert explicit waits, no hidden data and no second candidate for an active milestone. |
| `test_no_effects` | Check both valid and rejected inputs. Compare tracked, untracked and ignored bytes, index, refs, worktrees, private state and host call log. Fail on lock, grant, launch, staging, network, project code execution or other write, even if undone. Exit 0 or 2 per input. |

**Verification selection.** For compactness `PY` below expands to `uv run --no-project --python 3.11 python` and `TEST` to `uv run --no-project --python 3.11 --with pytest python -m pytest`. All run rows expect exit 0. Each row repeats when its listed inputs change.

| Obligation | Disposition and command | Inputs, invalidation and reason |
|---|---|---|
| G1 first proof | run · checkpoint above | Public reader, synthetic proofs, clock and expected bytes establish early entry. |
| G1 full preview | run · `TEST tests/test_process_roadmap.py -q` | Graph, ref, protocol, observation, formatter or fixture changes affect the table above. |
| O2 downstream | run · `TEST tests/test_milestone_actions.py tests/test_workflow_routing_setup.py -q` | Protect existing native actions and conflicting selectors when resolving companions and routes. |
| G5 isolation | run · `TEST tests/test_plugin_parity.py tests/test_plugins.py tests/test_sync.py tests/test_release_plugins.py tests/test_ci_local.py -q` | New skill, installation paths, sync, export and digest callers. First demonstrate a failing missing or hollow probe mutation. Assert both clients and old invocations with no manifest. |
| G5 exports | run · `PY devtools/build_plugins.py --check` and `PY devtools/build_plugins.py --check --parity-base "$(git merge-base origin/main HEAD)"` | Recheck renderer, source, inventory, generated bytes, release version and target history for drift or lost exports. |
| G5 behavior | run · `bash devtools/ci_local.sh parity` | Both isolated packages, reviewed cases, runner and caller hashes. Require paired success and refusal with zero skips. |
| G5 index | run · `PY plugins/dvtm/skills/components/scripts/components_index.py --check --strict` | Regenerate after module or documentation changes. Check newly assigned code and line references. |
| G5 reachability | run · `PY plugins/dvtm/skills/commit-checks/scripts/reach_gate.py phase --target origin/main --state .planning/milestones/parallel-milestones/evidence/phase-1/reach-start.json` | Staged proposal, original anchor, target and investigation evidence. Preserve the start ref across transfer and retain report. |
| G5 commit checks | run · `PY skills/commit-checks/scripts/check.py --staged` and after authorized commits `PY skills/commit-checks/scripts/check.py --range origin/main..HEAD` | Stage receipts with the corresponding decisions and module. Check each proposed commit against current history. |
| Slow suite | cadence · `TEST tests -q` at the numbered close on main | Project matrix owns full coverage. Revisit if workflow triggers change. No broad historical replay or live route claim. |

Also record `PY devtools/release_plugins.py status` as an observation. Exit 1 with a fresh version ready after merge is expected for an unpublished change. A required bump or stale export blocks completion. Check required GitHub results when a PR exists.

**Implementability sweep.** The consumer's own record can cite an input file containing earlier proofs without including its own future commit ID. The fixture constructs evidence before observation and moves a ref through an independent writer between reads. Two siblings need no shared checkout. The cycle uses 31 phase 3 → 26 phase 1 and depends on internal order. Host activity is injected separately from Git facts. Existing native, ordinary and unverified cases have distinct paths. Static refusal, a legitimate wait and eligibility can each be observed without dispatch.

## 9. Out of scope

Plan §7 applies. No workers, locks, grants, copy or refresh operations, paid reviews, status or resume implementation, live route qualification, GND engine runs, integration or publication. Later phases own durable writes, replacement processing, coordination and recovery.

## 10. Size

Estimated added lines, including documentation, independent tests, examples, index and paired exports. Recount on the accepted diff. The checkpoint measures time to first proof only.

dvt-estimate {"source":[610,1150],"tests":[420,900],"fixtures":[130,450],"generated":[1150,2600]}

## 11. Approval instrument

Proposed corpus first. [Stories and input](phase-1-corpus/README.md) stand alone. [Answers and exits](phase-1-answers/README.md) are separate for independent reading. The owner chooses the instrument, optional spec review and D1–D4. No delegation. Bind the exact plan, spec, estimates and corpus in the ruling. Commit the approved examples and failing harness before product code when authorized. Record the component decision against the retained receipts before creating the module.

The owner retained manual gates and amended the capture method on 2026-12-15 (o). The released controller owns arming and verified live entry for each measured Codex turn in this checkout. The original manual prompt requirement remains in the ruling history at 7552fda1. Require completed usage evidence before acceptance, then the independent diff and refactoring reviews and a numbered record. Further reviewer launches and commits require their own authority.
