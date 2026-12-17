# Phase 1 — Check the prerequisites for a first result

## 1. Status

Delegated approval (auto=true) on 2026-12-15 under the [milestone intake](auto-intake.md). See the [gate](phase-1-gate.md). Implementation awaits a fresh measured turn in this checkout.

## 2. Provenance

[Plan](gnd-first-mvp-first-plan.md) §§0–10 at a9648259, [owner ruling](../002-plan.md) at b1bc7e9a, [plan review dispositions](reviews/plan-r1/FINDINGS.md) and the [frozen cases](phase-1-corpus/README.md) at 4e666c8e. The review covered only plan SHA-256 `df4ea39f9d01c3dfe4cb73ab40a8765dc32853fdb838a1f1b69976388cee09b6`. No independent review covers this spec. The owner selected automatic rulings and a single Gemini diff review per phase.

## 3. Obligations

| Source | Obligation | Discharge |
|---|---|---|
| §§1, 3, 4 · O1 | Inspect proposed prerequisites and their evidence before approval. Recheck the approved inputs before expansion. Keep proof and permission distinct. | D1–D3, T1–T4 |
| §§0, 5 · O6 | Paired delivery starts here. Both workflow choices, both packages, both clients, independent positive and refusal expectations. | D4, T1–T5 |
| §9 · C1 | “Add `gnd_first_core` cases in `tests/test_tools.py` for both workflows × both packages. Assert the GND rule ID and rejected edge, exit 1 for unsupported or stale proof and exit 0 for the corrected plan and necessary reader. Remove GND or alter the rule to show the check depends on it. Replay the listing and filtering controls.” | T1–T4 |
| §§6–8 and §10 | Bind evidence and refuse changed inputs. Vary examples. Preserve history, aliases and upgrade behavior. Decide the interface, evidence and diagnostics. | D1–D4, T2–T5 |
| F3, F6 and F9 | Show unselected behavior, listing after filtering and the affected baseline. The old hosted run was cancelled. | T3–T5 and [readiness](phase-1/readiness.md) |
| §3 checkpoint | Report input, output, command, exit, elapsed time and outstanding O2–O5 plus continuing O6 at the first focused implementation run or two hours, whichever comes first. On a miss stop expansion and isolate the smallest recovery. | §8 and the phase record |

## 4. Standing rules

| Rule | Binding |
|---|---|
| GND-first | T1 and T3 put the edge verdict in a single guarded rule. The host reads and verifies observations. |
| MVP-first | T1 uses the two existing files before any work on project settings. T4 preserves listing. |
| Structured inputs | T2 uses an unfenced declaration, strict JSON and typed GND output. Never parse rendered logs. |
| General repairs | T1 changes identifiers and order. T4 substitutes an always-filtering scanner. |
| Reuse first | §6 records each pair of searches and the selected components. |
| Executable evidence | T1–T4 compare allow, refusal and independent mutation against the answer key. |
| A script change comes with a test | T1–T4 cover the phase readers and rule checker. T5 covers the installed probe. |
| The plugins are rebuilt, and released under a new version | Run the release bump, regenerate both packages and check build and parity. No tag. |
| A wording change says what prompted it | The scanner's unnecessary export edge and the current optional roadmap warning motivate the check. |
| Shared skills stay general | Use arbitrary outcome IDs. The scanner and beast-3 belong to fixtures and project instructions. |
| Both agents read the same file | T5 verifies both harness paths, stable aliases and unchanged invocation controls. |
| Captures on the site are real output | Retain actual installed output for any changed capture. |
| The page that describes it is updated too | Update docs/milestone.html, docs/phase.html and docs/components.html with the affected skills. |
| Every feature ships in both plugins | Extend the independent parity inventory. Leave both transitional maps empty. |

## 5. Goal

In a disposable project, the installed check exits 1 for export → listing and 0 for the same plan after deferring export and proving the reader necessary. The filter still needs evidence of both filenames in order. No planning verdict changes execution authority.

## 6. Design

| Capability and searches | Receipts | Decision |
|---|---|---|
| judge plan rule facts / gnd population guarded constraint | `8f002451809647e5af4232544d4ef599`, `c377404922354f3fa10d1f888ae5fac9` | Adapt components.rules. Reuse model, judge, bindings and findings. The pinned GND runtime supports a guarded alternative. |
| manual milestone core proof / roadmap mvp dependency | `fe3b96e671d74323a94949b415d00c90`, `1bfacf069abb40368f26b3627cd8e0e2` | Adapt phase.state. Keep core_contract, verify_core, prototype_proof and the existing approval readers. |
| plugin parity cells / installed behavior probes | `7684439929944c95aad5fab543e92f35`, `d7f53f47f208485fb449362c1b488b8b` | Extend plugins.parity. Reuse isolated installations and paired fixtures. |

The index covers 48 of 48 modules with no external catalogue. The runtime observation below tests the existing branch rule's two alternatives. The proposed prerequisite semantics remain to be proved.

dvt-premises {"claims":{"guarded":{"kind":"measured","statement":"The pinned checker judges both shipped branch examples.","observation":"branches","input":{"revision":"31a88c748421527cfab973edaedd1bf3bc7d737a"},"command":"python plugins/dvtm/skills/components/scripts/rules_check.py test --branches --require","expected":"phase_work_branch_registered: fails example judged\nphase_work_branch_registered: passes example judged\n"}},"depends":["guarded"]}
dvt-observations {"branches":{"claim":"guarded","statement":"The pinned checker judges both shipped branch examples.","input":{"revision":"31a88c748421527cfab973edaedd1bf3bc7d737a"},"command":"python plugins/dvtm/skills/components/scripts/rules_check.py test --branches --require","actual":"phase_work_branch_registered: fails example judged\nphase_work_branch_registered: passes example judged\n","authorized":true,"artifact":{"path":".planning/milestones/gnd-first-mvp-first/notes/phase-1/guarded.txt","sha256":"8a9314000fd55055e2bf08296386736e8d77c304962d2f74245e29a254582f94"}}}

### Interface and order

1. Add `phase_tool.py check --prerequisites --milestone NAME` and `phase_tool.py check --prerequisites --phase NN`, with the existing root and JSON options. Require exactly one subject. Resolve the canonical milestone plan or roadmap CONTEXT through the existing planning root. A single unfenced line explicitly opts that unit in. The direct check requires the declaration. Unselected ordinary commands never infer selection from a plugin, PATH or hook.
2. In `skills/phase/process-phase/scripts/phase_tool.py` (100–180 lines), share `prerequisite_facts(root, data, *, revision)` and `check_prerequisites(root, data, *, revision, required=False)` across both workflows. Use the existing declaration scanner and strict JSON loader. Read the worktree for a proposal and compare with the retained approved selection for entry. In `milestone_state.py` (15–45 lines) connect the check to the approved plan binding and addition entry. In the roadmap use check_plans and the existing approved snapshot on advance, wave acceptance and adoption. Preserve historical unselected paths. Reject deletion of an approved selection. Reuse verified history on replay.
3. The one contract lives in `skills/components/references/rules.md`. Example shape, with placeholders for the full input commit and lowercase SHA-256 values:

```text
dvt-prerequisites {"version":1,"outcome":"list","input":{"revision":"REV","path":"sample","sha256":"TREE"},"command":"python scan.py sample","edges":[{"requires":"reader","proof":{"path":"evidence/reader.json","sha256":"DIGEST"}}]}
```

Each unique nonempty prerequisite points to the named outcome. The complete edges list is mandatory. An unsupported edge has `"proof":null`. Use literal project paths, reject symlinks and duplicate keys, and bind the input's tracked tree at the named ancestor. TREE hashes compact UTF-8 JSON of sorted pairs of relative file path and SHA-256 for the input directory, with no extra whitespace. Compare current files and membership. The evidence file is a regular file outside that directory. Its object repeats outcome, requires, input and command exactly. For `"kind":"omission"` require a digest-bound captured result and a locked comparison against the same required output with and without the prerequisite. A valid baseline must match. The omitted variant supplies support only on a demonstrated miss in a completed trial. For `"kind":"constraint"` require a prior scoped owner ruling binding this edge and input, with its path and digest. Never grant authority from a Boolean in the proposal. The owner judges legitimacy. Never execute a command found in evidence.

Omission fields alongside the shared keys are `{"kind":"omission","expected":{"path":"evidence/expected","sha256":"E"},"baseline":{"exit":0,"stdout":{"path":"evidence/full","sha256":"B"}},"omitted":{"exit":0,"stdout":{"path":"evidence/without","sha256":"O"}}}`. Require exact bytes, integer exits and separate paths. Hold incomplete trials and tool failures. For this bounded example a completed omission trial exits 0 with different output or 1 from the locked comparison with a recorded mismatch. An exit alone proves nothing. A matching omitted result supplies no necessity fact.

Constraint fields are `{"kind":"constraint","ruling":{"path":"evidence/constraint.md","sha256":"R"}}`. Require a committed, prior owner decision with one unfenced `dvt-constraint` JSON object containing the same four shared keys plus `"decision":"owner approved"` and a nonblank reason. Check against the referenced bytes and the approved snapshot. This checks scope and consistency. The owner still authenticates the ruling.

4. In `skills/components/scripts/rules_check.py` (45–95 lines) expose `prerequisite_rules(population, *, as_json)` through `check --prerequisites POPULATION --format json`. Reuse installed sibling resolution and the configured GND command. The host supplies a nonempty outcome inventory and per-edge facts for proposed, failed omission and approved constraint, keyed by outcome and prerequisite. Require a complete inventory, even for zero edges. The shipped `skills/components/references/phase-prerequisite-rules.json` (40–90 lines) owns `prerequisite_supported`. For every proposed edge require either matching fact. A second guard `outcome_inventory_complete` requires the selected outcome to have a completed edge scan. Only an explicit empty list with that positive verdict permits zero bindings of the edge rule. Reject missing or indeterminate verdicts and mismatched binding counts. Return the rule ID, endpoints and source location on rejection. Preserve exit 2 for CLI usage. A selected check exits 1 on unavailable runtime, bad evidence or an unsupported prerequisite. A successful planning check exits 0 without writing project state.
5. In `devtools/plugin_parity.py` (30–80 lines) add `prerequisite_probe(self, path)` with paired installed controls and independent expected cases in `tests/fixtures/plugin-parity/cells.json`. Keep offline absence checks independent of the real-GND focused lane. Review shared paths in `devtools/plugin_inventory.json`, the parity call sites in release, CI and tests, and their reviewed pins together. Regenerate through the release helper. Update the milestone planning and roadmap plan guidance, both phase protocols, and the pages in §4. Keep synced and installed script paths functional.

## 7. Decisions

| ID | Question and consequence | Ruling |
|---|---|---|
| D1 | Persistent selection now would preempt O2. How does phase 1 opt in? | 2026-12-15 · delegated (auto=true) · Select the unit explicitly. No persistent change. |
| D2 | Can a textual justification alone permit a retained edge? That would admit export. | 2026-12-15 · delegated (auto=true) · Require the bound omission result or applicable owner ruling. |
| D3 | Does the planning result release filtering? That would admit partial output. | 2026-12-15 · delegated (auto=true) · No. Preserve the independent proof and authorization checks. |
| D4 | Can matching package inventories replace independent behavior checks? That would miss equal regressions. | 2026-12-15 · delegated (auto=true) · No. Require the installed matrix and a changed-copy control. |

## 8. Tests and verification selection

Run the new cases first against unchanged product bytes on beast-3. Record the expected failures for missing behavior. Preserve the gate output and any gaps. Implement only after measured entry. Name all T1–T4 cases under `gnd_first_core` in `tests/test_tools.py` and collect their exact parameter IDs before credit. Run each plugin × workflow × harness combination in isolation. Check actual assertions, exits and postconditions using the [answer key](phase-1-corpus/answers.md).

| Case | Required observation |
|---|---|
| T1 · edges | Exit 1 for unsupported export and 0 for the corrected reader-only plan. Repeat with renamed edges, reversed order, a complete empty list and an applicable constraint. |
| T2 · evidence | Exit 1 independently for each stale binding, removed proof, duplicate key, missing inventory, invalid scope and changed approved selection. A fenced declaration is inert. |
| T3 · dependency | Missing GND, indeterminate report and missing rule exit 1. Alter just the consequent to reverse the reader result. Unselected commands preserve their baseline results and files. |
| T4 · proof | Exit 1 for addition entry after a partial listing or stale proof. Exit 0 after current complete proof and separate authority. Both scanner calls exit 0 with exact output. Forced filtering breaks the original test. |
| T5 · consumers | Installed probes and `tests/test_plugin_parity.py` detect one altered copy. Restore both to exit 0. Check the existing scanner and real plan-rule tests before and after. |

O1 focused command, expected runner exit 0 after implementation

uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k gnd_first_core

O6 and affected consumers, each expected to exit 0 after the change

uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k 'test_mvp_first_milestone or test_mvp_roadmap_listing or test_plan_rules_with_real_gnd'

uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugin_parity.py

uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base "$(git merge-base origin/main HEAD)"

uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict

bash devtools/ci_local.sh parity

Apply the [project gates](../../../../.devtools/project.md#gates) for release status, changed index, reachability against the retained start, staged checks and commit range. Record changed callers, executed IDs, skips and omissions. Freeze the expected cases before implementation. Additional affected callers require explicit coverage. Retain a separate phase report, one independent Gemini review of the tested diff and a refactoring review. Use the ordinary milestone record protocol. The 0.2.45 native phase verifier selects Claude for Codex, so the authorized Gemini round cannot be represented as native attestation. Private driver entry and completed usage remain mandatory.

dvt-verification {"driver":"codex","slow":{"command":"uv run --no-project --python 3.11 --with pytest python -m pytest tests -q","trigger":"Once at milestone close on beast-3","reason":"Keep the first result and each addition focused"}}

## 9. Out of scope

Persistent adoption modes, project migration, a general record reader, automated repair review, library policy work, client launches, extra reviews and release publication. No broad historical suite in this phase.

## 10. Size

dvt-estimate {"source":[190,400],"tests":[160,360],"fixtures":[45,150],"generated":[400,2600]}

## 11. Approval instrument

Use the committed [corpus](phase-1-corpus/README.md) and its independent [answer key](phase-1-corpus/answers.md) with this design. No optional spec review. A different gate outcome or new scope needs an amendment.
