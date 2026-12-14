# Phase 1 · Diagnose one checkout

**Delegated approval (auto=true) · 2026-12-13.** Implementation awaits a fresh measured driver prompt in the linked checkout. See [ruling](phase-1-ruling.md).

## 2. Provenance

Derived from [consumer-readiness](consumer-readiness-plan.md) §§0–10, approved SHA-256 `c5986fa6389c8b32bf0274d3bcc4d4d175edf617ca10a3ddb10f99607d2a0a99`, [issue #142](https://github.com/vasiloglou/dev-tools/issues/142) and its [assessment](https://github.com/vasiloglou/dev-tools/issues/142#issuecomment-7674126447). The baseline is `f1b498de7c8d80d83f45ecbb13eaf9a70c10c516`, with the released dvtm 0.2.14 protocol. This is the first phase. There is no prior phase dependency within the milestone. See §3 for the inherited limits and [the milestone index](../README.md) for review bindings. Claude Code requested changes on draft `2ddfa5b4905340cc18a88a3507d4e991c3dcce47ce2e8ee2d46a23ad9bccd519`. The following r1 revisions of 2026-12-13 carry no prior opinion. Round 2 requested changes on spec `bcd28c371a69b007fac3c192544ed7799e46ba67a5b9f569fb29165025c4e18d`. The r2 and delegated changes dated 2026-12-13 have no independent review opinion. Mark changes at their site with the review round or owner ruling and date. A later edit requires a new digest and carries no earlier opinion.

## 3. Obligations

The plan §1 table gives full source paths. Prior milestones below are under `.planning/milestones/`. There is no separate project question register assigning phase 1 work.

| Source | Binding obligation or limit | Discharge |
|---|---|---|
| Goal, predicate 1, §4 P1A, #142 proposal 1 | One passive table and JSON with deterministic exits and a single next action per gap | §§5–6, D1–D3, T1–T5 |
| §4 P1B, predicates 2 and 4 | Each workflow and client, mixed and partial delivery, fresh checkout, custom destinations and invalid inputs | §6 resolution, T1–T8. The consumer population belongs to phase 2 |
| §4 P1C | Keep both legacy modes compatible. No target changes. Show paired outcomes | T6–T10 |
| §4 residual | Passive inspection cannot prove hook execution, capture of a particular turn, index freshness or successful trial execution. | §6 verification field, T2, T4, T5 |
| §9 G1 | Both isolated plugins and a relocated sync report the expected feature rows and exits on healthy, incomplete and malformed inputs. Legacy output stays compatible. No project, Git configuration or private journal changes. | T1–T10, V1–V6 |
| O1 · reliable-phase-checks/003-phase-2.md | A managed hook may coexist with unconfigured checks. An empty legacy doctor result proves nothing | §6 hook, rules and reachability, T2, T4, T7 |
| O2 · sync-reports/004-close.md Q1–Q3 | Show a missing unit even when no version delta is reported. Selection may differ by client | T1, T2, T3 |
| O3 · ownership-modes/003-close.md and #126 | Separate graph, policy mode, time-limited grace and fresh verification | T3, D3 |
| O5 · ask-phase-capture-hooks/003-close.md, enforce-phase-token-tracking/003-phase-1-review-repair.md | An earlier stream observation and a handler declaration cannot establish live capture. Do not arm or waive it | T5–T6, D2 |
| O4, O8, O9 · #142 requests 4–5 | Identify setup for attribution, capture and trials. Defer actual coverage, comparison and project discovery | T5, §9 |
| §0, O10, §5 and plugin-feature-parity/011-close.md | Review both plugin manifests, inventory, installed case catalog, runner and both pins, skill guidance and adoption page | §4, §6 packaging, T8–T10, V3–V6 |
| §6 R1, R2, R7 | Redact local values, prevent execution, reject unsafe inputs and expose common-mode regressions | T2–T6, T8–T10 |
| §§2, 7, 10 Q1 | A choice has only its existing scope. An unresolved decision needs one safe action | D1–D3, T3–T5 |
| §§3, 8–9 G0, predicate 6 | Keep planning separate. Gate work on approval, live capture, focused verification, independent diff and refactoring reviews, then record | §8 selection, §11. G7 remains at close |

## 4. Standing rules

| Rule | Binding and check |
|---|---|
| Separate policy from observation | `feature_report` distinguishes selected intent, observed setup and unverified behavior. T2 and T4 remove one supporting input |
| Preserve existing authority | Keep target-base reachability precedence and refuse to infer exceptions from sync choices. T3–T5 |
| Keep private evidence local | No private reads by default. Even an authorized settings inspection emits only fixed categories. T5–T6 |
| Reuse the existing verifier | Use the trusted route, location and reachability readers. Compare the hook facts against phase readiness in T4 and T7 |
| Ship both plugins together | Same command and schema across both managed installs and relocated sync. T1, T8, T9 |
| Every feature ships in both plugins | Check unchanged export paths, no transitional entries, both providers against independent expectations, altered installations and pin callers. T8–T10 |
| A script change comes with a test | Installer dispatch, observation, rendering and exits map to T1–T7. Checker location adapter maps to T1, T3–T4 and T6. Parity probe and caller pins map to T8–T10 |
| The plugins are rebuilt, and released under a new version | Run `uv run --no-project --python 3.11 python devtools/release_plugins.py bump` for the changed skill, then V4–V6. Tagging stays with the owner |
| A wording change says what prompted it | The baseline empty list and successful readiness with two unconfigured checks motivate the new mode and the limits in the skill. T2, T7 |
| Shared skills stay general | Use the adopting project's actual route, scope, destination and policy. T1 and T3 exercise non-defaults |
| Both agents read the same file | Check `skills/commit-checks/SKILL.md` in each build. Show Claude Code's `${CLAUDE_PLUGIN_ROOT}`, Codex's resolved installation path and a sync invocation. T1, T8 |
| Captures on the site are real output | No image planned. Any published terminal excerpt must come from the isolated example in T1 with its command retained |
| The page that describes it is updated too | Update `docs/adopt.html` alongside the skill. Distinguish the hand-off doctor and link the capture limits in `docs/coders.html`. Check links and invocations in T10 |

## 5. Goal

For one selected checkout, target and client, print all nine feature rows in a stable order. Exit 0 for complete setup or applicable existing choices, 1 for any unresolved setup and 2 for an invalid request or unsafe or malformed input. The same fixture must have the same verdict in both deliveries when the effective inputs agree. Every passive verification is explicitly unverified. Zero files, hook invocations, local config writes or journal updates are allowed in the inspected project.

## 6. Design

| Capability | Two component searches and receipt IDs | Found | Decision |
|---|---|---|---|
| A · Inspect hook and checks | `doctor hook readiness` · `b0ba8214b31f47c7bd7de014ac0ce772` <br> `inspect project rules reachability` · `3f71c2b86a4f42c68565e53e10cdbfe2` | commits.install, commits.check | **adapt** Compose existing passive hook and policy probes under a separate feature report. |
| B · Resolve delivery and provider | `sync receipt declined units` · `97a840061ab14124ba53afa98bbe646c` <br> `select workflow plugin provider` · `46867bd878da4680810fbfefeaf28f76` | sync.copies, routing.setup | **adapt** Use trusted location and route checks with explicit handling of partial copies. |
| C · Locate pages and policy | `strict check stale graph` · `6444af4b09c9482ca9560e397419da7c` <br> `ownership policy admission` · `b040b14511dc4808926ad831a44ea4af` | components.index, components.ontology | **reuse** Use strict validation during authorized audit and keep graph and policy separate. |
| D · Recognize capture setup | `live capture implementation journal` · `0a7129dd686340f59e6c200c4e311121` <br> `recover historical token observations` · `540de2d79ad1439e8c50ddd9fe803045` | coders.capture, coders.usage | **reuse** Keep private live checks and scoped historical imports separate from passive inspection. |
| E · Identify coding and trial paths | `coder attribution trailers` · `91222951ef8c420bbe50bb8c6184da99` <br> `compare trials coder pool` · `b05672ad55964f75ad616f78e3b19912` | coders.attribution, phase.coder_pool | **adapt** Use existing attribution and trial evidence. Extend comparison without granting launch authority. |
| F · Probe paired installations | `plugin parity installed probes` · `6d3de23975114e4f93588a1080481c0b` <br> `paired behavior inventory` · `fd48258f10af4ef3a888bcf46a4c4596` | plugins.parity | **adapt** Exercise the report and refusals in both installations. |

[Planning searches](component-search.json) retain the full hits and decisions, including G–J for later phases. The searches located reusable work. A source search for doctor entry points found no combined report. Refresh recorded searches and decisions on the phase base before writing functions. Stage required implementation evidence with any new module. No new module or runtime dependency is proposed. C–E supply existing contracts. Deeper validation and changes to the coder comparison belong to later phases.

### Interface and order

`skills/commit-checks/SKILL.md` is the normative home of the new report contract. The adoption guide illustrates it. Existing policy readers remain authoritative within their own domain. Use a trusted copy of the installer, including when the inspected sync omitted it.

```text
RELEASE/bin/dvt-python -I -B PATH/TO/install.py --doctor --features --root PROJECT --target REF --harness codex [--inspect-local] [--delivery-root DIR] [--effective-hooks-stdin] [--json]
```

1. Extend `main()` in `skills/commit-checks/scripts/install.py`. Require `--doctor`, a nonempty target and exactly one harness from `codex` or `claude` for `--features`. Root defaults to the current directory. The new mode is always passive. Accept redundant `--passive`. Reject new-only arguments outside the mode, conflicting modes and invalid values before dispatch. Keep `install(root, *, doctor=False, passive=False, after_sync=False, prepare_manual=False, target=None)` unchanged for existing invocations. Never fall through to installation.
2. Validate the repository, target, current HEAD or matching unborn branch and all merge bases under the existing readiness rules. Identify the checkout locally by its canonical root, HEAD and effective target. Keep absolute paths out of output. Distinguish checked-out changes from target policy. Read only validated regular files under the project, Git metadata and the authorized delivery exception below. Reject path traversal, symlink escapes, malformed documents before making a positive claim. An externally located custom hook stays uninspected and unknown.
3. Resolve the requested client's route, delivery, provider and version from explicit project selection and available manifests or receipt evidence. Use one trusted routing implementation. The invoking installation is evidence of the inspector only. An omitted client or an unresolved provider yields a gap. (r1) Preserve routing Conflict as exit 1 with select_workflow, including dual histories and contradictory choices. A mixed installation can succeed only with coherent selection per client. InvalidInput such as malformed provider tables exits 2. For sync resolve logical source to actual destination and report missing units even on a no-op update. A project can legitimately use different clients with different deliveries. Keep a missing trusted resolver in a standalone copy explicit, with an action to rerun from a complete release.
   (r1) Without local permission, use only saved public workflow and sync facts via the trusted resolver's saved_route and project_workflow. Do not call project_route, locations or requirements on a path that can read provider settings. Add a keyword-only restricted path through these readers with existing behavior as default. Unknown private selection yields a gap. With permission restrict provider reads to the requested client. Prove both paths with file-open traps.

   (r1) For plugin evidence require the owner or trusted caller to explicitly supply an absolute delivery root alongside inspection permission. Inspect only its validated manifest and expected regular files, binding the provider to independently resolved project enablement. This single authorized directory is the only client-home exception. Never follow a handler-supplied path outside it. The inspector may be the delivery only when explicitly supplied and matched. Absent grant or mismatch yields unknown, unsafe input exits 2. A sync uses project files only. Add keyword-only `delivery_root: Path | None = None` to both feature_report and feature_context and `inspect_local: bool = False` to feature_context.

4. Examine the nine rows below using the resolved locations. Read in-project client declarations and local trial policy only with `--inspect-local` and the owner's permission for this checkout. Never access journal, transcript, unrelated client files, environment secrets or global client state. Use only trusted sibling code. Do not run project scripts, hooks, custom GND commands, a Python discovered on the consumer's PATH, network fetches or admission. Disable Git lazy fetching, external helpers and optional locks for inspection. Treat a legacy launcher requiring execution or an unsupported dispatcher as unknown.
5. Reduce setup states to the exit code, then render the same result in either format. On an invalid request exit 2 with a fixed diagnostic on stderr and no partial report. On a valid request print one report on stdout. Never copy raw parse errors, user-supplied strings or suggested shell fragments into it. Reject unsafe metadata even if another row would already exit 1.

### Observations and output

Proposed additions in `skills/commit-checks/scripts/install.py` (280–400 lines including dispatch and adapter calls) and `skills/commit-checks/scripts/check.py` (30–60 lines for a passive location adapter). Preserve all existing function call forms.

```python
# install.py
def feature_report(root: Path, *, target: str, harness: str, effective_hooks: dict | None = None, inspect_local: bool = False, delivery_root: Path | None = None) -> dict: ...
def feature_rows(root: Path, *, context: dict, inspect_local: bool) -> list[dict]: ...
def feature_exit(report: dict) -> int: ...
def print_features(report: dict, *, as_json: bool) -> None: ...
# check.py
def feature_context(root: Path, *, harness: str, inspect_local: bool = False, delivery_root: Path | None = None) -> dict: ...
```

Reuse `unit_location`, `managed_hook_readiness` and the pure portions of `readiness_report`. In the checker use `locations`, `requirements`, `reachability_status` and the trusted resolver's client selection. Do not call the mutating installer or the existing interpreter probe. The context returns route facts and resolved files privately. For a complete sync without a bundled resolver, use the existing native sync mapping when unambiguous. Require the complete inspector for ambiguous routes. Never import code by a path found in the inspected project.

The report has version 1, a local checkout scope, one client and a fixed-order array. `head` and `target` are resolved full Git object IDs or null for the matching unborn case. Distinguish linked worktrees in the private audit inventory. Do not export these identifiers. `workflow` is `phase`, `milestone` or `unknown`. `delivery` is `plugin`, `sync`, `mixed`, `source` or `unknown`. `provider` is `dvtp`, `dvtm` or null. Record the trusted inspector version and the observed delivery version separately as numeric dotted strings or null. A numeric release alone supplies no feature evidence.

The envelope has these exact keys. This shape example uses an unborn branch and omits the nine rows for space. An empty array is invalid output.

```json
{"version":1,"as_of":"2026-12-13","harness":"codex","workflow":"milestone","delivery":"plugin","provider":"dvtm","inspector_version":"0.2.14","delivery_version":null,"head":null,"target":null,"action":null,"features":[]}
```

Each row uses exactly these fields. Example for a fresh clone with a declared check unit and no active hook.

```json
{"feature":"hook","intent":"selected","setup":"missing","verification":"unverified","evidence":"absent","action":"install_hook"}
```

- `intent` is `selected`, `declined` or `undecided`. Report explicit selections separately from observations. A static setup can be present without a project decision. Phase 3 will bind the full dated choice format.
- `setup` is `configured`, `declined`, `missing`, `broken` or `unknown`. Absent prerequisites are missing. A partial or internally inconsistent installation is broken. Lack of permission or an unsupported inspection is unknown. Declined requires an applicable existing explicit choice. Configuration does not authorize spending.
- `verification` is always `unverified` in this mode. `evidence` uses the positive tokens in the table or `absent`, `partial`, `expired`, `unread`, `unsupported`, `choice`. Emit one reason per row. A refusal to inspect takes precedence over guessing absence.
- `action` is null for configured or validly declined rows and the listed action otherwise. Render action IDs through a static map in the shared skill and CLI. For a safe existing command show a template with trusted path placeholders. For example, `install_hook` suggests `RELEASE/bin/dvt-python RELEASE/skills/commit-checks/scripts/install.py --root PROJECT` for an absent hook. On a conflict it routes to reviewing manual wiring. No interpolated consumer text. Resolve a missing route first with the guided action `select_workflow` at report level, otherwise the report-level action is null.
- Exit 1 for an unresolved route, missing, broken or unknown row. Otherwise exit 0. A disabled optional feature may be declined. A sync exclusion or an enabled base cannot supply a new exception. Invalid syntax or unsafe input takes precedence with exit 2.

| Feature in order | Required passive observation and evidence token | Action for a gap |
|---|---|---|
| `index` | Resolved component tooling, configured/default docs root, nonempty COMPONENTS.md and referenced module pages, `pages`. Do not infer coverage | `inspect_index` · check component scope and generation |
| `graph` | Nonempty graph.md at the same resolved destination, `graph`. It may exist while the index is broken | `inspect_graph` · inspect generation with the components skill |
| `ownership` | Recognize the tracked policy at HEAD. Preserve `required`, `advisory`, `disabled` and `grace` with UTC validity. Only a valid disabled policy gives a decline. Legacy recognized policy gives `legacy`. Expired is broken. No current ownership claim | `review_policy` · select or renew the owner's mode |
| `hook` | Effective executable hook, dispatch and checker for this worktree, `managed` or `manual`. Custom unrecognized wiring is unknown | `install_hook` · install or inspect existing manual wiring |
| `project_rules` | Explicit project setting and installed reader, `rules`. An installed reader alone is missing configuration. No custom executable probe | `review_rules` · choose whether to enable rules |
| `reachability` | Enabled `base` before `checkout`, then existing applicable decline. Missing protected policy in checkout is broken even if a decline is present | `inspect_reach` · use reach upgrade inspect against the selected target |
| `capture` | Visible matching UserPromptSubmit and Stop declarations for the selected harness, same journal and trace scope and delivered observer, `handlers`. A lone handler is broken. External controllers remain unknown without evidence | `review_capture` · review local lifecycle setup with coders |
| `attribution` | Coder stamp/check tooling in the selected delivery and a declared attribution scope or recognized defaults, `tooling`. No history conclusion | `inspect_coders` · inspect coder delivery and counted scope |
| `comparison` | For phase work, a selected pool and valid local trial configuration, `trials`. For milestone work, a declared same-brief trial track with a matched primary, `track`. A pool, panel or agents bundle alone is insufficient | `review_trials` · review trial selection, limits and consent |

Without permission to inspect a local file, emit `unknown` with `unread`. (r1) In linked Codex checkouts inherited producers can be invisible. Report unknown with unread and review_capture until effective sources are established. Never recommend adding a duplicate. In standalone checkouts with explicit inspection, no declaration in the selected location means missing local setup there. A visible unsupported controller remains unknown. Never log command text, path values, model names, raw policy, branch names or secrets. Read only structural trial declarations in the selected planning root. For milestone work consider the selected active phase's committed approval at HEAD. Match `execution.waves` by `trial_of`, primary ID, requirements, paths and addition budget with distinct coders in the same wave. Without a uniquely identifiable active phase report unknown. An old completed trial supplies no current setup. Exclude candidate work, budget values and private logs from output.

### Decision details (r1)

For each row set intent to selected for an explicit project declaration of that feature, declined for an applicable explicit choice and undecided otherwise. Sources in row order are component scope, graph generation selection, tracked ownership mode, selected check unit, project_rules, effective reach policy, selected handler pair, attribution settings and trial configuration. A missing tool with a retained explicit selection is broken. A missing local Git binding remains missing even when the tools are present. For ownership use the literal evidence tokens required, advisory, disabled, grace and legacy. For enabled reach use base or checkout. Evaluate expiry on the recorded UTC inspection date, exposed as `as_of` (YYYY-MM-DD) alongside the envelope keys above. Freeze that date in tests. Preserve explicit false rules and unit refusals as legacy intent, without treating them as a dated feature exception. Only valid disabled ownership and applicable reach declines count before phase 3. Expect incomplete real projects and inactive milestone tracks to return 1 in phase 2. Report PR enforcement as unverified in the text legend. JSON version 1 is limited to local setup. The audit runner owns PR evidence.

### Round 2 decisions (r2 · delegated 2026-12-13)

- Resolve an explicitly disabled requested client before provider discovery. Emit delivery disabled, the saved workflow, null provider and nine inapplicable rows with intent declined, evidence choice, verification unverified and no action. Exit 0 for that client only. Never use this to admit work or imply working features. This extends the enums in §6. Keep ordinary route conflicts at 1.
- With local permission, accept optional `--effective-hooks-stdin` for a trusted client caller only. Its private JSON object contains version 1, current canonical checkout, harness, session binding and the effective submit and stop handler lists. The caller checks freshness and binds the active session. Match each definition to its selected delivery and count both inherited and local sources. Never echo the input. Absent or stale evidence in linked Codex worktrees remains unknown. One matching pair resolves configured. A duplicate or mismatched pair is broken. No automatic installation. This passive declaration cannot substitute for the live check. The fixture supplies the caller. Phase 5 owns live qualification.
- For an out-of-root observer emit selected, unknown, unsupported without following it. Explicit false rules yield declined, missing, choice. A sync unit refusal alone leaves dependent features undecided, missing, absent when no other selection or delivery exists. Neither excuses required checks. See C28–C33 and the revised C2 for exact expected outcomes.
- Use the trusted launcher and Python 3.11 or newer. Preflight the interpreter independently of refusal cases. T1, T2, T5 and T6 include the additional cases below.

### Packaging and documentation

Extend `Probes.install(self, path)` in `devtools/plugin_parity.py` by 40–70 lines with the active case and a refusal, preserving the existing probe. Check the install cell in `tests/fixtures/plugin-parity/cells.json` and extend its expectations as needed. (r1) Refresh both locked skill document hashes in the catalog and update `CASE_SHA256`. Recompute reviewed runner and catalog pins in `devtools/ci_local.sh` and `devtools/release_plugins.py`. Check the caller workflow digest if that input changes. No workflow edit, runtime file addition or inventory export change expected. Verify `devtools/plugin_inventory.json` and both transitional maps. Regenerate both plugins from source and the component index with the project copy. Update the skill and adoption page as bound in §4.

## 7. Decisions

| ID | Delegated decision | Selected reading and cost | Alternative and cost |
|---|---|---|---|
| D1 · Q1 · delegated 2026-12-13 | What does exit 0 promise? | Structural setup or an applicable choice. A caller must still request deep verification | Require live success. A passive invocation could never return 0 |
| D2 · delegated 2026-12-13 | Which local settings may be examined? | Explicit `--inspect-local` for project-local handlers and trial setup only. Default exit 1 when unknown | Read implicitly. Fewer prompts at the cost of inspecting private settings on every invocation |
| D3 · Q1 · delegated 2026-12-13 | How do incomplete legacy choices count? | Honor valid scoped ownership and reachability decisions. Missing optional setup without a recorded choice exits 1. Use a guided action when consent is needed | Treat an omitted unit as a decline. This could turn an unconfigured checkout into exit 0 and hide mandatory capture gaps |
| D4 · delegated 2026-12-13 | Which command should users learn? | Extend the existing installer, retaining one trusted delivery surface and a longer invocation | Introduce a new launcher. Shorter command, new export and packaging obligations |
| D5 · delegated 2026-12-13 | How should the owner judge the contract? | Corpus first with blinded inputs and a separate key. Requires preparation before approval | Prose gate. Faster, with more ambiguity about mixed delivery and partial setup |

## 8. Tests and verification selection

Proposed test names describe new cases. Existing file and selector names in the command list bound the selection at drafting. Each ordinary test command must exit 0. For refusals below assert the inner command's exit, reason, output channels and an unchanged snapshot. Independently construct the expected nine rows. Mutate one input at a time starting from a reachable all-configured fixture. (r1) T1 includes an explicitly supplied older plugin with a newer inspector and distinct versions. T2 adds conflicting routes and linked inherited hooks with exit 1. T6 traps client settings reads without consent and checks unsafe delivery roots. Repeat the core 0, 1 and 2 cases on all three installations, including a complete sync moved from its initial location.

| ID · source | Test file and case | Expected branch and exit |
|---|---|---|
| T1 · P1A/B, O2 | `tests/test_commit_install.py` · feature_matrix | Both clients × both workflows, selected plugin, source, relocated complete sync, split-client delivery and mixed provider. Use explicit local inspection in controlled fixtures. Exit 0 for complete declarations. Assert text/JSON equivalence, exact keys, row order, nulls, version sources, and unborn HEAD handling |
| T2 · P1A/B, O1/O2 | `tests/test_commit_install.py` · feature_absence | Bare clone, no route, missing resolver, omitted checker, removed observer, one missing client or custom destination without unit each exit 1. Available inspector alone never supplies project intent. Omit setup rows in a mutated renderer and require test failure |
| T3 · P1A/B, O2/O3 | `tests/test_commit_install.py` · feature_components | Isolate missing index, partial module pages, missing graph, graph without policy, untracked choice and expired grace, each 1. Exercise custom docs root, older pages and policy modes including current grace and disabled, each 0 with otherwise complete setup. Never assert freshness. Malformed policy exits 2 |
| T4 · P1A/C, O1 | `tests/test_commit_checks.py` · feature_effective_checks | Managed, exact manual, protected base, working enable and legitimate reach decline each 0 in complete fixtures. Absent, conflicting, external, unsupported legacy, broken launcher, unconfigured rules, missing rules reader, removed base policy and invalidated decline each 1. Malformed policy or bad target exits 2. Compare the shared facts against readiness |
| T5 · P1A, O4/O5/O8 | `tests/test_commit_install.py` · feature_local_scope | No opt-in, one event, mismatched handlers, controller only, wrong harness, missing attribution tooling, omitted trials, unmatched trial, reviewer panel only and declined agents each 1. Matched handler pair plus scoped tooling and a real local trial declaration or matched milestone track gives 0 for complete setup, with no verification or launch. Inspect both harnesses |
| T6 · P1B/C, R2 | `tests/test_commit_install.py` · feature_isolation | Invalid argument combinations, unknown harness, invalid project, malformed provider tables, invalid JSON/TOML, symlink and parent escapes each 2 even when another row is missing. Seed private sentinels and command traps. For each exit 0/1/2 compare files, modes, Git refs, index, local config, journal and subprocess trace. No unapproved local read, command execution from target, raw input in diagnostics or new cache |
| T7 · P1C, O1 | `tests/test_commit_install.py` · legacy_modes and `tests/test_handoff.py` · commit doctor and synced takeover | Preserve legacy passive JSON list, including empty list with 0. Preserve phase readiness object with managed 0, missing hook 1 and bad target 2. Installation, preparation, after-sync and manual wiring retain their existing effects in disposable fixtures. Hand-off cases exit 0 |
| T8 · P1B/C, O10 | `tests/test_plugin_parity.py` · feature_install and `tests/test_sync.py` · example hook cases | Both isolated builds and moved sync yield 0/1/2 for the three core inputs. Verify custom hook preservation and relocation. Real parity exits 0 |
| T9 · P1C, R7 | `tests/test_plugin_parity.py` · feature_mutations, `tests/test_ci_local.py` and `tests/test_release_plugins.py` · parity cases | Suppress a row, invert a refusal, change both implementations identically and invalidate each reviewed pin. Require the offline parity runner to exit 1 for behavioral mutations and verify pin refusals at each caller. Unchanged controls exit 0 |
| T10 · P1C, O10 | `tests/test_plugins.py` · feature_instructions and installed examples | Check both manifests, shared rewrites, invocation examples and local links in the changed guide. Examples return their stated 0 or 1. Packaging and index gates exit 0 |

**Selected verification ledger.** No prior outcomes inherited. Each V row marked run needs fresh evidence and exit 0. Commands follow in row order. Use Python 3.11 and default test selection. Keep Git target, phase start, environment and generated inputs in the record. Reconfirm the base before approval and rerun affected gates after repairs. A moved base requires re-selection before claiming evidence for the new range.

| ID · obligation | Disposition | Input boundary | Justification and invalidation |
|---|---|---|---|
| V1 · P1A/B/C, T1–T7 | run | Installer, checker, hook, settings, Git and isolated fixtures | All report and refusal paths. Rerun on parser, policy or input changes |
| V2 · P1B/C, T4, T7–T8 | run | Sync, hand-off, upgrade consumers and example projects | Detect changed behavior at callers. Reselect for changed delivery or wiring |
| V3 · O10, T8–T10 | run | Probe, runner, pin callers, cases, skill text, examples | Reject mirrored faults and stale pins. Reselect for any catalog, runner, documentation or packaging change |
| V4 · O10 | run | Shared source, plugin version, builder and outputs | Detect stale generated bytes after any rebuild |
| V5 · O10 | run | Both manifests and exports, merge base | Detect dropped exports after any packaging or target change |
| V6 · G1, O10 | run | Clean committed HEAD, CI runner, isolated installs, reviewed cells | Verify shipped behavior. Repeat after a new tested commit or pin change |
| V7 · G0 | run | Catalog, module definitions and generated pages | Validate complete coverage after any module or index edit |
| V8 · G0 | run | Component decisions and branch diff | Check change scope again on base movement or new definitions |
| V9 · G0 | run | Actual staged tree, requirements and reach evidence | Before each authorized commit. Repeat after restaging. Preserve the actual staged result |
| V10 · G0 | run | Each proposed commit, protected base and reach policy | Detect bypassed local checks on the actual committed range. Repeat after a history or target change |
| V11 · G0 | run | Counted changes, coder settings, trailers and actual commit range | Verify attribution after the tested commit. Repeat after any new commit or rewrite |
| S1 · G7 | cadence | Hosted Linux and macOS matrix on milestone close | Phase impact is bounded by V1–V11. A workflow change triggers the project's additional CI cadence |

```bash
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_commit_install.py tests/test_commit_checks.py -q
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_sync.py tests/test_handoff.py tests/test_reach_upgrade.py tests/test_tools.py -k 'phase_entry_uses_custom_commit_checks_destination or example_hook or example_sync or commit_doctor or synced_takeover or sync_noop or synced_mapped or paired_mode_reach' -q
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py tests/test_plugins.py tests/test_release_plugins.py tests/test_ci_local.py -k 'test_plugin_parity or feature_instructions or scripts_are_copied or no_text_points or paired_mode or paired_catalog or parity_behavior or parity_wiring or parity_job or parity_release_refusal' -q
uv run --no-project --python 3.11 python devtools/build_plugins.py --check
uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base "$(git merge-base origin/main HEAD)"
bash devtools/ci_local.sh parity
uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict
uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base origin/main --strict
uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged
uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --range origin/main..HEAD
uv run --no-project --python 3.11 python plugins/dvtm/skills/coders/scripts/coders_tool.py check --base origin/main
```

At the phase gate bind the actual phase base for the component comparison as well if it differs from the PR base. Refresh required safety and reach anchors at phase entry under the released protocol. Run V9 on the staged change and V6 and V10 only after the tested work is committed with authorization. An empty staged set or a parity run on an earlier HEAD supplies no evidence for a later diff. Retain component decisions and search receipts against the actual base. Verify counted commit attribution under the coders protocol. If the impact reaches additional callers, amend the ledger before the owner gate or obtain a scoped amendment afterward.

Codex driver and cadence under the released procedural workflow. The following selection is compatible with native version 2. No native checkpoint or change to project workflow is selected.

```text
dvt-verification {"driver":"codex","slow":{"command":"uv run --no-project --python 3.11 --with pytest python -m pytest tests -q","trigger":"Hosted milestone-close CI on main","reason":"Each phase runs its focused selection and affected callers."}}
```

## 9. Out of scope

No consumer inventory, recovery import, strict audit of real projects, settings writes, setup offer, new decision file, startup hook, enforcement, phase execution, trial run or comparison report. No claim that any observed handler fired, CI ran, or project history was correctly attributed. G2–G6 own these separate outcomes.

## 10. Size

Estimate 350–530 authored Python lines across installer, checker and parity runner, 10–30 pin or catalog lines, 500–750 test lines and 70–120 lines of skill and guide text. Report generated plugin and component churn separately. Measure the actual diff and explain substantial deviations in the phase record.

## 11. Approval instrument

(r2 · delegated 2026-12-13) Adopt corpus-first approval with [blind cases](phase-1-corpus/README.md) and the separate [answer key](phase-1-answers.json). The answer key includes the exact baseline rows and scoped overrides. No optional spec review. The first measured implementation commit must exercise the cases against the absent mode and establish a failing baseline, including diagnostic checks for exit 2. No case may succeed merely because an unrecognized flag exits 2.

The delegated plan ruling is in ../001-plan.md. Bind this spec and corpus in the phase ruling. Require the driver check before editing, completed observed usage, focused verification, independent diff and refactoring reviews and a numbered record before advancing.

## 2026-12-13 · Delegated amendment to O5, P1B and G1

Following the owner's disabled-hook investigation, add C34–C38 to T5, T6 and T8 under the existing V1 and V3 gates. The original 33 cases retain their meanings. This amendment extends the evidence vocabulary of §6 for capture only. Coders source, client handlers and actual event delivery remain separate observations.

1. Keep the existing permission, path safety and effective-source rules. Without permission, do not inspect handlers. Never evaluate command text or expand arbitrary variables. A trusted effective view may supply a resolved observer target and explicit enabled state per event. No home-directory scan or reads of client trust stores.
2. An explicitly disabled client remains C28. On an active client, a trusted view showing both capture handlers disabled yields handlers_disabled. One enabled handler, mismatched targets or a partially updated pair yields partial. Neither case authorizes re-enabling anything.
3. Within C31, distinguish a provably outdated version reference by comparing normalized literal components of both handler targets to an independently selected versioned plugin root. Require the same trusted distribution, provider and observer suffix with an older version component. Emit stale_reference. Never stat the previous root or claim it was deleted. Preserve C31's unsupported verdict for an arbitrary outside path without this proof. The observer_missing token is reserved for a known absent file inside the authorized delivery.
4. For stale_reference, review_capture directs the owner to replace both event paths with the selected observer and review trust. For observer_missing, inspect or repair the selected delivery. For handlers_disabled, state that capture is off and preserve the user's choice. Never add a second producer or execute a remedy. The repaired pair yields setup configured with verification unverified. No local paths in output.

Independently check text and JSON results and unchanged settings, Git state and journal. Include an inaccessible old path and assert zero attempts to read it. A different inspector version alone remains C27. The [phase 4 carryover](phase-4-capture-regressions.md) owns live turn identity and the missing Stop regression. Include it in the phase 1 record for subsequent harvest.
