# Phase 1 — Review new Python regex calls from a trusted baseline

## 1. Status

owner-decided (2026-12-16)

## 2. Provenance

[Issue #173](https://github.com/vasiloglou/dev-tools/issues/173) · [Approved plan](python-regex-review-plan.md) §0 through §10 at 79db1d19, SHA-256 `dd60fba2d8e5b424ed2225534138624d6eba8397091037b303bf04c6ec35b7c4` · [Owner ruling](../001-plan.md) at ccca4021 (o). The ruling supersedes the frozen draft status. Phase 1 starts from that ruling on `codex/python-regex-review`. No prior phase or transferred waiver.

The ruling identifies the three agy answers and exact digests at 4d48e3f5, 0fd7b8aa and 3907c351. The last covered `ee54375fdb09d7fe99afb093cea065cd3c8242badf36a346ecd07aeca020c87b`. Tags (r2) identify the final repairs accepted by the owner. Neither those repairs nor this spec have an independent review. The owner stopped plan reviews.

## 3. Obligations

| Source | What phase 1 owes | Discharge |
|---|---|---|
| §1, §4 C1, O1 | Reproduce self-approval with public data. Resolve calls in selected paths and count excess occurrences. | §5, §6 reader, A1–A5, MVP and CALLS |
| §2 through §4, O2 | Separate target approval from inventory and candidate policy. Check both views, real hook, duplicate after integration and attempted self-approval. | §6 selection through reporting, B1–B6, H1–H5, E1–E2, CALLS and CHECKS |
| §0, §4 and §5, O5 | Ship both providers, sync, upgrade, setup and instructions with the checker. Measure affected pins at execution. | §4, §6 delivery, S1 and SHIP through REACH in §8 |
| §6 risks | Circular trust, absent hook, false confidence, wrong view | B4 and S1 use an independent runner. A1 observes Git. B1 identifies the invisible case for phase 2. A2, B3, B6 and H2 distinguish false positives. |
| §7 and §8 | Exclusions, manual gate, private observations, tests first, verification and record | §8 through §11. Retain limits and elapsed time before phase 2. |
| §9 and §10 | First example and all exit cases, schema, signatures, dynamic limits, binding and drift | §5 through §8 and split corpus. D1–D6 approved (o) 2026-12-16. |
| §1 prior records | [Held by checks](../../held-by-checks/009-phase-6.md) and [close](../../held-by-checks/010-close.md), [consumer readiness](../../consumer-readiness/008-close.md), [structured Prove parsing](../../structured-prove-parsing/006-close.md) | Distinguish local state from history and observed execution from passive setup. No automatic activation, transferred approval, residual or parser expansion. |

dvt-obligation {"id":"O1","producer":"phase-1","consumer":"phase-1"}
dvt-obligation {"id":"O2","producer":"phase-1","consumer":"phase-1"}
dvt-obligation {"id":"O5","producer":"phase-1","consumer":"phase-1"}

> **Phase 1 · MVP, CALLS, HISTORY.** Author and run the exact MVP node, then all `regex_review` cases in `tests/test_commit_checks.py`. Exercise §2 and this matrix through staged and cumulative checks in a linked worktree wherever both apply. Include direct imports, aliases and canonical imports. Preserve refused commits in disposable histories. Test Git’s hook refusal separately from checker exits.

> **Both phases · SHIP.** Use [project gates](../../../../.devtools/project.md#gates) for build, merge-base parity, isolated behavior with success and refusal mutations, strict and changed index, staged and range checks and applicable reachability evidence. Bump and regenerate with skill changes. Recheck previous-release upgrade and relevant focused suites. Exact new fixture selectors beyond the declared commands remain for the specs.

## 4. Standing rules

| Rule | Constraint and control |
|---|---|
| Separate decisions from candidates | Only the identical M and T policy supplies decisions. B4 replaces the candidate checker too. |
| Compare source structurally | The AST reader compares per-identity counts. A2–A5 distinguish moves from copies. |
| Name the running checker | Capture resolved executable, adjacent checker and companion paths and digests in A1 and S1. Exercise an unavailable companion. |
| Preserve opt-in | B1 and B3 keep absent selection and project rules independent. |
| A script change comes with a test | §8 maps the reader, checker, installer, workflow and parity runner to tests including negative controls. |
| The plugins are rebuilt, and released under a new version | Skill changes require a bump and both generated exports. BUILD and EXPORT check them. Publication needs separate authority. |
| A wording change says what prompted it | #173 reports a green hook despite a changed inventory. Explain the difference between test success and owner approval using A1. |
| Shared skills stay general | Root choices, decisions and inventory names belong to each project. No consumer paths or policy defaults. |
| Both agents read the same file | Check the shared commit-checks skill with Claude Code’s `${CLAUDE_PLUGIN_ROOT}` and Codex’s resolved release path for both providers in S1. |
| Captures on the site are real output | Retain logs of A1 and B5 for any capture. Omit captures without a corresponding run. |
| The page that describes it is updated too | Update `docs/rules.html` and `docs/adopt.html` with the skill and exercise their commands in S1. |
| Every feature ships in both plugins | Check both installations, empty transitional maps, success, refusal and a removed runtime file in parity. |

## 5. Goal

(o) Within the first 60 minutes of implementation show a linked worktree with A1. The fictional inventory test exits 0, delivered `check.py --staged` exits 1 naming both files, `parse`, line 3 and `compile`, and the restored index exits 0. Report the first focused run or time limit, whichever comes first, with elapsed time and remaining work. Require the real hook refusal and matching cumulative verdict for C1. Hold phase 2 until the verified record.

## 6. Design

| Capability | Recorded searches and receipt IDs | Result and decision |
|---|---|---|
| Python call comparison | regex pattern calls `2905efdd2589460ab71871baaf22607f`, python import aliases `cca03201939a45b8b172ce46281c4366` | **new** `e0ac6d50f58744afa99953291b02a5f9`. `components.index` reads imports and `components.reach` binds names in a reach worker. Neither supplies standalone lexical call counts. Add one standard-library companion beside canonical `commits.check`. |
| Index and history | staged snapshot commit `4ab9c576bd3e49bdb4db89d5c7f0531b`, cumulative range history `f92c9fa2b3a947908ed80248246e10aa` | **adapt** `f3e328d0f4244f6e8d673b610a21f91b`. Share `check.py` snapshot and pinned range. Use the policy drift comparison in `python_contracts.py` as precedent. |
| Trusted binding | trusted target policy `c8828002640b4ec0bc32974bffe1e731`, hook installation binding `b4138d307b8d400cb879beb084b4b567` | **adapt** `41d0e2250f3141f68a0e15696ad75d2d`. Use `commits.install` project resolution and runtime list. |
| Both deliveries | plugin parity `a8e4a89936b843828259de4a0374e085`, sync delivery upgrade `1510873bddbb409592f21a672bf57bd4` | **adapt** `6d9a3bd182fa46d98950bf8e4c0cf87d`. Extend `plugins.parity` with actual installed checks and existing sync and upgrade fixtures. |

Search via `components_index.py search --record`. The fallback `git grep -Ei 'regex_review|regex.inventory|pattern.inventory|regex.calls' HEAD origin/main -- skills devtools tests` found no equivalent. Stage receipts and decisions with the product change.

dvt-premises {"claims":{"delivery":{"kind":"assumption","statement":"The existing delivery helpers may suffice to ship the companion."}},"depends":[]}
dvt-observations {}

The design requires explicit delivery and verifies actual bytes even if the helpers need adaptation. It takes no existing recognition, binding, downstream report or checker exit on trust. The following is the proposed contract. On implementation, the **Python regex review** section of `skills/commit-checks/SKILL.md` owns semantics. Site pages summarize and link there.

### Policy and enrollment

Use `.devtools/regex-review.json` relative to the project. The [literal fixture](phase-1-corpus/policy.json) gives all required fields. Empty decisions are valid.

```json
{"version":1,"roots":["src"],"inventory":["tests/test_patterns.py"],"decisions":[]}
```

Read UTF-8 JSON objects with exactly the specified keys, unique keys and exact types. Reject unknown versions, duplicate entries, booleans as integers and blank text fields. The roots field is a nonempty list of directory prefixes, with `.` for the whole project. Match complete path components, once per file, case sensitively. Allow an absent directory for source additions and deletions. Inventory is a nonempty list of mandatory regular file paths. Use literal project-relative POSIX paths without empty, dot or parent segments, backslashes or NUL, except for the whole-project root above. Never follow links. Reject non-tree ancestors, gitlinks in scope, or non-regular required files. Read all tracked `.py` blobs under the roots, including inventory if selected.

Each decision has exactly the sample fields and types. Require an in-scope Python path, qualified symbol, supported operation, one literal pattern (`{"str":"x"}` or `{"bytes":"78"}` with lowercase even-length hex), flags (`{"int":0}` for a nonnegative integer), positive integer `max_count` and nonblank `owner`, `rationale` and `review`. Allow empty patterns. Reject duplicate identities. Land decisions separately on the protected target. The project verifies the named reviewer and the flat-token rationale.

`skills/commit-checks/scripts/install.py` (~80–130 lines). Extend `main()` with exclusive `--bind-regex-target REF --root DIR`. Resolve via `unit_location(root)` and call `bind_target(repo, prefix, *, ref)` in the companion. Trusted setup only, no automatic enrollment by sync or install. After refreshing the owner-selected ref, create or refresh both records atomically per file. Exit 0 on success, 2 on bad input or failed write. A partial pair is unusable. Require explicit owner replacement to change the chosen ref by removing the previous enrollment and rebinding. Never derive the choice from checkout files.

Key files by SHA-256 of the UTF-8 project prefix (`.` at root). Store `devtools/regex-review/<key>/selection.json` under the absolute Git common directory and `devtools/regex-review/<key>/binding.json` under the current absolute Git directory. Each contains this shape with real values.

```json
{"version":1,"repository":"/example/root/.git","prefix":".","ref":"refs/remotes/origin/main","commit":"0123456789abcdef0123456789abcdef01234567"}
```

Require the canonical common directory, exact prefix, direct fully qualified `refs/heads/` or `refs/remotes/` ref, valid full commit ID for this repository and equality of both records to the independent selection. Reject symbolic refs, the current branch, abbreviated names and revision expressions. A refresh accepts only the existing selected ref. A sibling ref at the same commit fails equality. Each worktree binds separately and refreshes after the target advances. Local metadata and setup are owner-controlled. Neither file authenticates an owner against someone who controls both. An independent trusted preflight supplies the intended ref in phase 2.

### Execution order and surfaces

`skills/commit-checks/scripts/check.py` (~90–150 lines). Keep `main()`, `git(root, *args, env=None, data=None)`, `run_check(root, env, label, argv)`, `check_view(root, env, parent, paths, staged, sha, merge)` and `snapshot(repo, prefix, temp, env, staged, sha, parent, merge)`. Add `regex_status(repo, prefix, *, tree, head, target, parents) -> int`. Print the standalone verdict before project commands. Use an absolute sibling from the trusted delivery. Keep a minimal policy and local-record presence probe in the dispatcher so an absent companion cannot silently disable selected checks. Unselected legacy projects need no companion.

`skills/commit-checks/scripts/regex_review.py` (~650–1,050 lines, including binding). Internal standard-library API. No imports from the candidate. A successful comparison returns 0 or 1. Catch input and evaluation errors at the dispatcher, print the failed input and remedy, and return 2. Preserve later independent checks where a snapshot is usable.

1. **Freeze the view.** For staged checks take HEAD and the selected index once, including `GIT_INDEX_FILE`, before governed checks or an absent-project skip. Share the tree produced from the private copy. For a pending merge use a temporary virtual commit with that tree, HEAD and all validated `MERGE_HEAD` parents for ancestry in the isolated object store. For a range, resolve BASE to T and TIP to the candidate once. Evaluate cumulatively once even for an empty range, then keep existing replay and parent checks. The CI caller supplies T independently. No local binding needed for a range.
2. **Select.** `resolve_target(repo, prefix, *, head, tree) -> str | None` implements staged selection. (r2) Any enrollment or binding requires both matching records and a matching resolved commit, even against an unselected target. Otherwise any policy entry at HEAD or in the index requires setup, exit 2. With neither sign return 0 unselected locally. Treat inspection errors as 2. A fresh clone can miss remote activation. Require independent CI and phase 2 preflight before protected use.
3. **Compare policy.** `compare(repo, prefix, *, target, tip, tree) -> int` uses all best merge bases of T and the actual or virtual tip. Require exactly one M under protection or any policy indication. Preserve unrelated legacy behavior otherwise. Compare absence, regular-file status and raw policy bytes at M and T. Drift gives 2 with reconcile advice. Both absent gives 0 pending if the candidate has an entry, otherwise 0 unselected. Otherwise `read_policy(data: bytes) -> dict` validates the shared policy. Ignore proposed edits and deletions for authorization. Missing protected history, including an unborn HEAD without M, gives 2.
4. **Read and count.** `calls(path: str, data: bytes) -> list[dict]` parses Python source bytes with the running Python AST parser, respecting coding cookies. No import, evaluation, pattern compilation or inventory execution. Decode failures, syntax errors and missing required objects give 2. Scan M and the candidate tree by prefix using Git tree entries and blob IDs. Compare inventory separately as below.
5. **Report.** `findings(before, after, *, decisions) -> list[dict]` groups by path, qualified symbol, operation, pattern and flags. Sort by path then source position. For old count b, new count n and trusted ceiling c (default 0), report exactly `max(0, n - max(b, c))` excess occurrences from the end. Show ordinal, total, path, symbol, operation, one-based line and Unicode character column of the call start. Label unresolved syntax. Cite the matched review on covered increases. Show inventory notices even when no findings remain. One or more outstanding calls gives 1. A higher-priority evaluation failure gives 2.
6. **Compose.** (r2) Keep raw command exits, normalize command results other than 0 and 1 to 2, and apply an applicable scoped override only to its own 1. Take the maximum across regex, governed, reach, safety and project checks. Preserve existing early refusals without lowering a prior result. Git rejection is a separate observation.

### Reader limits

`resolve_calls(tree, *, path)` tracks `import re [as alias]` and absolute `from re import name [as alias]`, including flag names. Resolve simple module attributes and imported names. Use lexical scope with function locals predeclared, enclosing function bindings, `global` and `nonlocal`, sequential module and class bodies and separate lambda and comprehension locals. Function bodies skip class locals. Evaluate defaults and decorators in the defining scope. Bind parameters, assignment targets, imports, definitions, loop targets, exception names, context managers and captures. A definite local replacement hides an import. Merge possible bindings at control-flow joins. If a supported import remains possible, flag a new uncertain call for review. No inference from wildcard imports alone, runtime module replacement, wrappers or attribute chains.

Use `<module>` at top level, otherwise dot-join class and function names including nested definitions. Use `<lambda>` and `<comp>` for anonymous scopes. Repeated identical names aggregate. No line numbers in identities. Operation is the resolved short name. First positional argument or `pattern=` supplies the pattern. Extract `flags=` or the following one-based slot.

| Operations | Flags slot |
|---|---|
| compile | 2 |
| match, fullmatch, search, findall, finditer | 3 |
| split | 4 |
| sub, subn | 5 |

`argument_key(node, *, kind, bindings) -> tuple` uses decoded literal values, integer flags, omitted flags as zero, resolved standard `re` flag constants and bitwise OR of known flags. For ambiguous argument assignment, unpacking or missing pattern use the structural argument list. For other unknown values use the individual expression. Use attribute-free `ast.dump` with an explicit unresolved tag, retaining expression text structure but excluding positions. Keep unresolved and uncertain identities distinct from approvable literals. Input text, replacement and count normally do not affect identity. An unchanged name can resolve to a different pattern at runtime. Changes in dependencies, monkey patches and wrapper internals can escape observation. Record those limits.

### Inventory history

`inventory_events(repo, *, target, tip, base, paths) -> list[dict]` requires readable regular inventory blobs at M and the candidate. Report net entry differences (mode and blob ID) and walk all commits reachable from the candidate outside T’s ancestry, including virtual staged changes. Compare a non-merge to its parent or empty tree. Compare a merge to its own unique merge base with T. A clean incoming inventory update is neutral. An old entry retained against it is visible even if later reverted. Missing historical entries are values, missing objects are errors.

(r2) `historical_entry(repo, bases, *, path)` handles several best bases at an earlier merge only. Use a unanimous entry directly. Otherwise collect changes in the union of the bases’ ancestry, including creation, deletion and any difference from at least one parent. Discard changes ancestral to another retained change. Compare with the unanimous surviving value. On disagreement emit an uncertain notice naming the path and conflicting bases without attributing authorship. Preserve independent edits. Never use timestamps or parent order. Cache reads by object and path. Missing required ancestry gives 2. This algorithm never replaces M for policy or calls.

### Delivery and pins

- Extend `install.py` `RUNTIME` and confirm `delivery_sources(origin, adoption)`, `reach_adopt.py` companion copying, sync destinations and `references/upgrade-prior.json` against actual outgoing hashes. Check `reach_upgrade.py` verifier scope. Never accept edited previous files as stock.
- In `skills/commit-checks/references/components-check.yml` (~30–60 lines), use a trusted workflow and protected runner for policy at T or any base, even when reach and safety are absent. Check for the known capable checker and companion before invocation against the independent SHA pair. Fail unavailable evaluation with 2. Preserve governed release verification. Select the independent runner for proposed activation too. Check actual runner and companion digests against a release manifest supplied independently of the candidate, including when another gate already chose the runner. Missing or mismatched digests give 2. Test a changed candidate workflow and checker against the separately supplied job. Leave the repository’s own selection unchanged.
- Extend `devtools/plugin_parity.py` `Probes.check(self, path)` and add `Probes.regex_review(self, path)` (~70–120 lines). Register the runtime, positive and refusal cases in `devtools/plugin_inventory.json` and `tests/fixtures/plugin-parity/cells.json`. Measure and reconcile actual runner, catalog, workflow and document pins in `devtools/ci_local.sh` and `devtools/release_plugins.py`. Regenerate both exports and component pages from source, including graph and any required reach evidence. No hand edits to generated plugins.

## 7. Decisions

The owner approved all six proposals (o) 2026-12-16. The plan already requires an independent target, separate decisions, opt-in and the three checker exits.

| ID | Proposed ruling | Alternative and cost | Ruling |
|---|---|---|---|
| D1 | Strict version 1 schema, literal directories, at least one mandatory inventory and exact identities. | Optional inventory permits 0 when evidence is missing. Globs add matching and overlap rules. | Approved (o) 2026-12-16 |
| D2 | Nine operations, lexical import resolution and the qualified names above. Count same-name siblings together. | Occurrence-specific scope IDs split siblings but inserting a definition can turn a move into exit 1. | Approved (o) 2026-12-16 |
| D3 | Structural unknowns can give 1 and require clarification into reviewable literals. Unchanged expressions can hide runtime changes. | Authorizing unresolved syntax allows 0 across runtime value changes. Rejecting all dynamic calls with 2 blocks unchanged projects. | Approved (o) 2026-12-16 |
| D4 | Pin owner-selected ref and commit outside the worktree with per-worktree refresh. Stale binding gives 2. | Pinning only a ref reduces refresh work but cannot diagnose a stale per-worktree commit. | Approved (o) 2026-12-16 |
| D5 | Byte equality for target policy and ancestry-based inventory notices. Keep mode changes visible for inventory. | Parsed policy equality would permit whitespace-only drift to exit 0 and require a canonicalizer. Ignoring modes loses entry changes. | Approved (o) 2026-12-16 |
| D6 | Adopt the split corpus, focused commands, Codex driver, slow cadence and estimate. No spec review. | Prose alone costs less to prepare but leaves the serialized input and individual exit combinations less visible. | Approved (o) 2026-12-16 |

## 8. Tests

### Cases and outcomes

Create tests only after the owner gate. Use the [stories](phase-1-corpus/README.md) and [separate key](phase-1-corpus/expected.md) as the branch matrix. Run the MVP node first and retain the initial failure. Implement the narrow path for that example, then add the remaining failing cases before implementing their behavior. Run both views wherever applicable. For schema controls vary each required key and type independently, reject invalid hex and negative or boolean counts, and test a valid empty pattern, overlapping roots, root `.` and literal bytes. For runtime controls assert no sentinel side effects from source or inventory during comparison. Make disposable commits independently of the rejecting hook and preserve the history for replay.

| Cases | Proposed test in `tests/test_commit_checks.py` | Expected observed result |
|---|---|---|
| A1 | `test_regex_review_staged_inventory`, `test_regex_review_hook_refusal` | Inventory 0, staged 1, Git nonzero with HEAD unchanged, restored 0 |
| A2–A5 | `test_regex_review_scopes`, `test_regex_review_signatures`, `test_regex_review_dynamic`, `test_regex_review_counts` | Neutral 0, new or changed 1 with exact occurrence and labels |
| B1–B3 | `test_regex_review_selection`, `test_regex_review_binding` | Local absence 0, incomplete or mismatched 2, pending 0, protected addition 1 |
| B4–B6 | `test_regex_review_authority`, `test_regex_review_ceiling`, `test_regex_review_selected_index` | Candidate cannot authorize 1, drift 2, reconciled 0 with reference, excess 1, clean index 0 |
| H1–H2 | `test_regex_review_history`, `test_regex_review_pending_merge` | Inventory alone 0, retained call 1, notices distinguish inherited and reverted edits |
| H3–H5 | `test_regex_review_historical_bases`, `test_regex_review_drift` | Ambiguous tip 2, historical resolution 0 or uncovered 1, drift and missing required history 2 |
| E1 | `test_regex_review_unavailable`, `test_regex_review_policy_format` | Each isolated failure 2 with input and remedy |
| E2 | `test_regex_review_combined_exits` | Assert both diagnostics and each of 24 totals in the key plus the unrelated and zero controls |
| S1 | `test_regex_review_trusted_workflow` | Independent runner 1 despite replacement, missing protected capability 2, clean 0 |

Add `tests/test_commit_install.py` cases `test_regex_review_enrollment` and `test_regex_review_delivery` for B2 and S1 (success 0, invalid setup or unavailable required runtime 2). Exercise installed callers in `tests/test_plugin_parity.py` with `test_regex_review_mutations` (each broken provider rejected), `tests/test_sync.py` with `test_parity_upgrade_sync` and `tests/test_reach_upgrade.py` with `test_parity_upgrade_reach` and its edited-checker control (stock upgrade succeeds, local edits preserved or refused). Cover both clients, protected workflow selection and stale pins. A green suite with any missing required variant is insufficient.

### Verification selection

Run on beast-3 via SSH from a disposable checkout of the exact candidate with selected fixtures and history, Python 3.11, project defaults and pinned GND where required. Preserve the anchor and ref. During preparation run `uv run --no-project --python 3.11 python devtools/release_plugins.py bump` and `uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py write`. Reconcile component descriptions against the diff. Stage required changes for staged and phase gates, and check the committed range too.

Each **run** row expects exit 0 for the command on the corresponding line below, in order. Record actual command, input revision, nonempty summary, executed counts and skips. Reconsider each row whenever the named inputs change. No inherited results. Rerun affected commands after repairs. No broad historical replay is selected.

| Requirement | Obligation and disposition | Inputs, reason and invalidation |
|---|---|---|
| MVP | O1 run | First public refusal, rerun for fixture, reader, snapshot or policy edits |
| CALLS | O1 and O2 run | All call, binding, HISTORY and exit variants, rerun for any comparison or workflow change |
| CHECKS | O2 and O5 run | Existing dispatch, install, reach and safety consumers, rerun for changed runtime, settings or command composition |
| SHIP | O5 run | Paired installed probes and release pins, rerun for package, catalog, case or runner changes |
| SYNC | O5 run | Sync and prior release delivery, rerun for source maps, upgrade rules or hashes |
| CLIENTS | O5 run | Paired client and CI wiring, rerun for provider, documentation, invocation or pin changes |
| BUILD | O5 run | Generated bytes, rerun after source or version changes |
| EXPORT | O5 run | Merge-base retention, rerun on target or export changes |
| PARITY | O5 run | Installed positive and refusal probes, rerun on runtime or harness changes |
| INDEX | O5 run | Strict generated pages, rerun after module or generator changes |
| IMPACT | O5 run | Merge-base coverage, rerun after source, evidence or description changes |
| CHANGED | O5 run | Integration comparison, refresh before PR and rerun on target changes |
| STAGED | O2 and O5 run | Actual staged component ownership and search checks, repeat on index changes |
| RANGE | O2 and O5 run | Each committed comparison, rerun if any commit or target changes |
| REACH | O5 run | Staged phase reachability, repeat for graph, source, policy or target changes and retain the investigation report |
| Full suite | O5 cadence | Milestone close on beast-3 for complete integration with pinned GND. Hosted matrix at numbered close on main or workflow trigger. Check required GitHub results when available. |

```sh
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_commit_checks.py::test_regex_review_staged_inventory -q
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_commit_checks.py -k regex_review -q
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_commit_checks.py tests/test_commit_install.py tests/test_reach_gate.py tests/test_python_safety_workflow.py -q
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py tests/test_release_plugins.py -q
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_sync.py tests/test_reach_upgrade.py -k parity_upgrade -q
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugins.py tests/test_ci_local.py -k 'paired or parity_wiring' -q
uv run --no-project --python 3.11 python devtools/build_plugins.py --check
uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base "$(git merge-base origin/main HEAD)"
bash devtools/ci_local.sh parity
uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict
uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base 31a88c748421527cfab973edaedd1bf3bc7d737a --strict
uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base origin/main
uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged
uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --range origin/main..HEAD
uv run --no-project --python 3.11 python skills/commit-checks/scripts/reach_gate.py phase --target origin/main --state .planning/milestones/python-regex-review/notes/phase-1-reach-start.json
```

dvt-verification {"driver":"codex","slow":{"command":"uv run --no-project --python 3.11 --with pytest python -m pytest tests -q","trigger":"milestone close on beast-3","reason":"Run the full local suite once at close with pinned GND"}}

## 9. Out of scope for this phase

Reserve trusted external readiness, doctor and hand-off reports, managed versus manual dispatch diagnosis, recovery demonstrations and coverage guidance for phase 2 (O3, O4, O6). The checker cannot detect a missing hook on its own. Keep this repository opted out. No real consumer activation, automatic grammar judgment, arbitrary data flow, third-party engines, candidate execution by the reader, live branch protection edits, push, publication or release.

## 10. Size

Estimates count added lines once. Source includes skill, workflow and site prose. Generated copies, manifests and index pages are separate. Compare with observed additions in the phase record and explain any category exceeding twice its upper estimate.

dvt-estimate {"source":[1050,1800],"tests":[850,1500],"fixtures":[80,320],"generated":[2100,5400]}

## 11. Approval instrument

The owner selected **corpus-first** (o) 2026-12-16 for serialized policy, validation and exit behavior. Read [phase-1-corpus/README.md](phase-1-corpus/README.md) with [policy.json](phase-1-corpus/policy.json). The [answer key](phase-1-corpus/expected.md) is separate from the entry point. Bind these SHA-256 values with the spec at the owner gate.

| Artifact | SHA-256 |
|---|---|
| README.md | `475ae6196d03ba7e75a0186b1b1c7f3fae32864f3a5c7504e69014093a2590a8` |
| policy.json | `bc0048907b63120373820f6fc5c3ade9331fb7566186f9131c613077167cd71d` |
| expected.md | `deb0baa8c11f6fdfe39a71ba18e12b024d904c508d34dcc806a15ea39d1dcfe8` |

The [owner ruling](phase-1-ruling.md) covers D1–D6, estimates and verification (o) 2026-12-16. The [entry evidence](../evidence/phase-1/planning.md) and [planning reach start](../evidence/phase-1/planning-reach-start.json) carry no approval. The owner requested phase 1 implementation (o) 2026-12-16. Preserve the approved corpus before code. Require private capture arm and fresh driver entry before implementation, matched completed-run evidence before advancement, then authorized independent diff review, refactoring review and a numbered record with actual cost, residual limits and open questions. No waiver transfers.

## Implementation findings and delivery amendment · 2026-12-16

**Delegated approval (auto=true).** The original §6 delivery list named the reference workflow. The two governed workflow tests require an identical copy at `examples/components-check.yml`. Add that public copy to the approved paths and change both together. The helper that upgrades an installation also uses a digest catalog. Test the catalog against actual released blobs before relying on it. These are additions to O5 and S1. Retain the original spec at a3e35e04, D1–D6, corpus, estimates, all fifteen commands, Codex driver and slow cadence.

| Requirement | Selection and expected result | Impact and invalidation |
|---|---|---|
| GOVERNED | O5 run, exit 0 | Protect the existing independent judgment on adoption and combined policy. Repeat on workflow or dispatch changes. |
| CATALOG | O5 run, exit 0 | Check previous-release hashes and both exports. Repeat on inventory, prior catalog or supported release changes. |

```sh
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_governed_completion.py -k 'delivered_pr_judges_with_target_reader or r1_governed_pr_with_python_safety' -q
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_reach_upgrade.py::test_upgrade_prior_catalog -q
```

These controls can run against the checkout's mirrored workflow and historical Git objects. An edited workflow or invented digest must be detected. The extra checks make no change to the required results of any approved story.

## 12. Owner amendment on 2026-12-16

Adopt [explicit uncertainty](phase-1-uncertainty.md) at SHA-256 `6a6733acd3c848073b06c14863474538ef4e93992f7c107620cbea167bc380ea` for the reader and acceptance outcomes. Where precision conflicts with §6 or §8, the two-pass lexical classification and the revised controls in that design govern. Preserve each supported positive and definite shadow, review ambiguous bindings, and report a reason and remedy outside identity. Keep the original verification selection and all other obligations.
