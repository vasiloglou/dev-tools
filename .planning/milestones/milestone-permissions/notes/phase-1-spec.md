# Phase 1 · Compare the permissions a milestone needs

## 1. Status

Delegated approval (auto=true) on December 13, 2026. See [phase 1 ruling](phase-1-ruling.md).

## 2. Provenance

[Issue #144](https://github.com/vasiloglou/dev-tools/issues/144), requested behavior 1–3 and acceptance cases 1, 3 and 4. [Milestone plan](milestone-permissions-plan.md) §§0–10, baseline `f1b498de7c8d80d83f45ecbb13eaf9a70c10c516`, released dvtm 0.2.14. Plan round 1 reads only the plan at SHA-256 `d2350ce85bb4f5337afe60f06dadcdadd42be35690bcbcd37184391fdcbb3a26`. The revised plan is `e8e910ee0b36137e3ddc96b8ee866629fec6a1173a8f22ffce4c2efac5fd4513` (r1). This spec incorporates D2’s worktree boundary and grouped differences. No review opinion covers these spec bytes or the revised plan. The owner approved the revised plan in 001-plan. There is no prior phase record.

## 3. Obligations

| Source | Obligation | Discharge |
|---|---|---|
| §§1, 2, 4 · 1A | Reject malformed comparisons and unsupported action names, including attempts at publication. | §6 input contract and §8 T1 |
| §§1, 2, 4 · 1B | Isolate single changes. Preserve denials, omissions, exact matches and subsets. Keep eligibility separate from scope. | §6 ordered comparison, T2–T4 |
| §§3–5 · 1C | One dependency-free helper in both installed namespaces, with no action or changed consent flow. | §6 delivery, T5–T6 |
| §9, phase 1 | “Run the scope corpus and paired probes. Exact matches yield no questions, single changes yield one field, and invalid input yields no match. Both installations refuse the permissive mutation through G.” | §8 T1–T6, G1–G6. A mutation is detected by the paired gate on each installation. |
| §§0, 5–7 | Preserve all five rules, pin sites and private limits. Cover R1–R6 or bound what this phase cannot prove. | §§4, 6, 8–9 |
| §§8, 10 D1–D2 | No grant by delegation, one-time default, field-level differences. Retain review, approval, capture and attribution gates. | §§7–8, 11 |
| `auto-workflow-gates/002-phase-1.md` refuted premises and `003-close.md` boundaries | An intake note cannot authenticate a choice. Use executable comparisons with synthetic inputs. | §§5–6, T4–T5 |
| `plugin-feature-parity/notes/close-dispositions.md`, Guard maintenance and Usage and proof | Keep proof of the original union and reviewed expectations. Public evidence cannot establish private permissions. | §§4, 6 and G2–G5 |

There is no earlier phase residual assigned to phase 1. The prior native firing limit belongs to phase 3. All earlier milestone paths in this table start at `.planning/milestones/`.

## 4. Standing rules

| Rule | Application and evidence |
|---|---|
| Owner authority | `compare_scope` accepts no owner identity claim and produces no permission. T4 and T5. |
| Independent evidence | No capture, budget reservation, invocation or owner ruling follows from a result. T5. |
| Bounded effects | Pure comparison with bounded records. Check that both input objects and the disposable project stay unchanged. T1, T5. |
| Private by default | Closed result vocabulary even on malformed input. No value echoes. T1 and T5. |
| Paired delivery · Every feature ships in both plugins | Run the canonical and stable paths in each installation. Require a negative control against both edited copies. T6 and G2–G5. |
| A script change comes with a test | T1–T5 cover `compare_scope` and its validation. T6 exercises `Probes.milestone_permissions`, `check` and the parity callers with wrong answers. |
| The plugins are rebuilt, and released under a new version | Add the shared helper, bump and regenerate with G1. Check both exports with G2–G4. No tag. |
| A wording change says what prompted it | #144 reports a full repeat questionnaire. Describe only the scope comparison in this phase. No new consent instruction. |
| Shared skills stay general | T2–T5 use arbitrary opaque scope values, no project path, branch policy or model default. |
| Both agents read the same file | Verify the same module via each resolved installation path for Codex and Claude Code. No frontmatter, legacy invocation or workflow guard change. |
| Captures on the site are real output | No CLI capture in this phase. Do not turn a fixture into a transcript. |
| The page that describes it is updated too | Add a short implementation boundary to `docs/milestone.html` in the same change. Standing consent remains unavailable until phase 5. |

## 5. Goal

The focused tests and unmodified paired gate exit 0. Every valid comparison produces exactly the result specified below. Every invalid comparison raises the same safe exception. A permissive installed mutation makes the paired gate exit 1. The helper performs zero external actions.

## 6. Design

| Capability | Planning searches and observed components | Decision |
|---|---|---|
| Compare requested actions to bounded alternatives | `search grant permission`, `search authorize consent`, `search validate scope`, `search compare authorization`. `review.rounds` binds a single panel packet. `phase.coder_pool` merges trial settings. `phase.state` checks phase obligations. `git grep` found no general standing permission matcher in skills or devtools on main or the earlier intake, hook and parity branches. | Decision 2226a2bcb01b482291ad4355ca16a2cc on receipts 04a371f1f65f42cab27cf72490671e36, 1fa46674c4df4b298c9c8baf7a77bd44, 578a310346ee427ebeb0df8ca112915a and 3f10a57a4d7b4c04888ea84b597e501a. New comparison module. Reject reuse of panel or trial authorization for this purpose. Both have their own, narrower meanings. |
| Verify installed semantics | `search plugin parity`, `search installed behavior`. `plugins.build` copies canonical resources and stable paths. `plugins.parity` loads helpers in isolation. `plugins.release` checks the summary before tagging. | Decision b0f2c53a747040f99de476ff50759e0a on receipts 8506c78bd8964cecb45e1409aad3c526 and 1d6a4ae2fd4a4fe48a529f0482896c51. Adapt `Probes` and the existing control counts. Reuse the builder and release checks. |

The index covers 38/38 modules and lists no external entries. The six project plugin searches with `--record` exited 0 before the module existed. Keep the evidence with the change.

### One comparison per requested action

Proposed single home for comparison semantics is `skills/milestone/process-phase/scripts/milestone_permissions.py` (90–140 lines, mode 0644, standard library, no command entry). Public interface for this phase only

```text
compare_scope(*, action: str, requested: dict[str, str] | None, alternatives: tuple[dict[str, str], ...], blocked: bool, exhausted: bool) -> tuple[str, tuple[str, ...]]
```

The caller supplies a normalized request and complete alternatives for **one** action within the same previously verified repository, client and worktree. An alternative is a coherent set of terms, such as a recipient and the data that recipient may read. These are internal comparison inputs, never serialized credentials. Phase 2 owns canonicalization, owner verification, context restrictions and generation. Phase 4 owns balances and actual spending. Phase 5 owns the question, current owner decisions and permission UI. No caller may use a comparison as a grant. Avoid a checkout-loadable configuration reader in this module.

| Action | Exactly these keys in every non-null row, in output order |
|---|---|
| `capture` | `source`, `data` |
| `setup` | `source`, `data`, `commands` |
| `controller` | `source`, `data`, `commands`, `budget` |
| `review` | `reviewer`, `data`, `budget` |
| `commit` | `branch`, `commit_scope` |

Each value is a 64-character lowercase hexadecimal SHA-256 string representing one complete normalized field. For example, the private upstream `reviewer` field includes route, model, effort and subject scope. `data` covers read, send and retention boundaries. `budget` represents the agreed terms at both levels. Its digest excludes fluctuating balances. `commit_scope` covers operation and path limits. Current parent and staged bytes are checked again at execution. Do not hash or print raw values in the comparator. Trusted upstream code owns field separation. A change in one field must not perturb another field's digest.

A valid synthetic `commit` row has this shape.

```json
{"branch":"aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa","commit_scope":"bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb"}
```

**Normative order**

1. Validate every argument before comparison, including unused alternatives. Use exact built-in types. Require a supported action, both booleans, `None` or a complete request dictionary, and a tuple of 0–128 complete alternatives. Keys and values must be plain strings. Reject extra, missing or malformed fields and `exhausted=True` for an action without `budget`. Raise only `ValueError("invalid scope comparison")` for invalid argument values. Do not echo input or return partial matches.
2. A null request returns `("omitted", ())`. The caller issues no question or effect. An explicit denial, ineligible context or unavailable authority on a requested action must be supplied as `blocked=True`. Return `("blocked", ())` before considering allowances. The caller retains the reason privately. A missing initial choice in an eligible context is represented separately by zero alternatives.
3. With no alternatives return `("unselected", ())` for an eligible request. Otherwise compare each complete row independently. Select the fewest unequal fields. Break ties by the lexicographically smallest tuple of unequal field positions in the table, ignoring input order. A match requires equality with one complete alternative. Never combine grants across rows.
4. If `exhausted` is true, include `budget` exactly once alongside any differences. Return `("changed", fields)` in table order for a nonempty field tuple and `("matched", ())` otherwise. All strings are fixed labels. An owner amendment must bind the entire resulting tuple, even if the UI highlights only the difference. Do not infer a new alternative from a response to a different row.

A subset means fewer requested actions or an already enumerated exact alternative. No prefix, glob, path inheritance, inferred discount or field-wise union. Reordering alternatives cannot change the result. A reduced limit that requires new terms is an explicit change. (r1 F1, F7) Keep each approved branch tied to its enrolled worktree. Phase 2 filters alternatives before comparison. Phase 5 groups all actual differences including any out-of-scope worktree or consequent billing change. A narrower project restriction is independently enforced.

### Installed paths and pin sites

The existing builder copies the module to `skills/process-milestone-phase/scripts/milestone_permissions.py` and `skills/process-phase/scripts/milestone_permissions.py` under each provider. Check both copies against shared source bytes. Add both relative paths to `devtools/plugin_inventory.json` and the runner’s `ADDITIONS`. Keep the reviewed 168-path union and both empty transitional maps intact. File mode and a behavioral probe are separate. No executable bit or new skill.

In `devtools/plugin_parity.py` add `Probes.milestone_permissions(self, path)` (20–40 lines) using the installed loader. Require the observed exact match and a changed-branch refusal to match. Return the pair as JSON-equivalent arrays `[["matched",[]],["changed",["branch"]]]`. Register both paths under the existing milestone feature with `@milestone_permissions` and one independently authored answer pair in `tests/fixtures/plugin-parity/cells.json`. Require actual function results. Change the project snapshot on neither path.

Recount the entire path and probe sets during execution. Baseline assertions are 176 paths and 42 executable pairs. Two new probed paths imply 178 and 44 if there are no other additions. Check `check()` in the runner, the summary in `devtools/ci_local.sh` and `devtools/release_plugins.py`, `tests/test_plugin_parity.py` and `tests/test_release_plugins.py`. Update `tests/test_toolchain.py`'s stable script inventory. Review the case catalog, then its `CASE_SHA256`, then the runner and both pins in the local and release callers. No change to the approved CI workflow or its digest is planned. Recheck paired release and historical fixtures against the unchanged baseline. Update the component entry and generated module pages.

## 7. Decisions

D1–D5 approved by delegation (auto=true). These choices do not establish a grant.

| ID | Delegated ruling | Alternative and cost |
|---|---|---|
| D1 · plan D1 | Scope reuse to explicitly delegated milestones. Direct and manual calls keep existing choices. | Extending to manual calls changes their permission behavior and needs a separate policy decision. |
| D2 · plan D2 | Return only ordered changed field names for a complete alternative. Keep exact and subset behavior. | One yes/no decision per workflow repeats the checklist. Combining fields can turn an unapproved tuple into a match. |
| D3 | Use opaque normalized fields with a 128-alternative bound. Fail closed outside the format. | Parsing raw data here duplicates validation and exposes identifiers. A larger supported set needs a new boundary test. |
| D4 | Prefer the nearest complete alternative with deterministic tie handling. Bind an amendment to the whole request. | Asking the owner to select an alternative avoids tie resolution at the cost of another question. |
| D5 | Use the narrated cases and separate answer key as the approval instrument. No optional spec review assumed. | Prose alone makes malformed inputs and ties easier to miss. A spec review requires distinct authorization. |

## 8. Tests and verification selection

Write the executable tests first after the phase owner gate. Retain the initial failure against the missing feature and prove each mutation fails for the intended reason. The narrated corpus anchors meaning. Add adversarial cases with different field values, order and legal combinations. Every T row expects the selected pytest command to exit 0 on the repaired tree.

| ID and case | Expected branch and effect | Coverage |
|---|---|---|
| T1 · `tests/test_milestone_permissions.py`, input matrix | Iterate every action and key. Missing, extra, invalid length, uppercase, newline, nonhex, wrong container, subclass, non-string, integer flag, unsupported action, non-budget exhaustion, 129 alternatives and malformed rows after a match raise only the safe ValueError. Accept 128 valid rows. | 1A, R1, R5 |
| T2 · Same file, action matrix | Null request, denied action and empty eligible choice yield omitted, blocked and unselected respectively. Exact and repeated matches and a subset of requested actions leave no question. Include blocked and exhausted together. | 1B, R2 |
| T3 · Same file, field matrix | Change each field of each action separately and each nonempty combination. Assert exact tuple order. Exhaust each budget with equal and unequal terms, including a simultaneous model change. No double budget label. | 1B, R2, R4 comparison only |
| T4 · Same file, correlated alternatives | A cross-row combination cannot match. Reverse order and tie, then add a complete matching row. Validate that a disallowed action stays blocked even on a match. | 1A–B, R1–R2 |
| T5 · Same file, privacy and isolation | Seed private canaries, compare caller inputs before and after. Fail on file, environment, process or network use by the comparator. Assert the entire result and exception text. No capture, journal, ledger or launch. | 1C, R3–R5 absence only |
| T6 · `tests/test_plugin_parity.py` plus `tests/test_toolchain.py` | Verify source and all four installed copies. Mutate one path in each provider in turn, then both providers together, to match a changed branch. Paired runner exits 1 for divergence or wrong answer. Missing probe, missing export, stale pin or skipped result must also fail. The good setup exits 0. | 1C, R6 |

### Selection ledger

Commands G1–G6 below run from the project root. G1 prepares the change once under the phase's release rule. Keep these mutating commands outside the repeatable verification selection. G2–G6 are repeatable checks. Require exit 0 for the selected commands. Record the release diagnostic separately. Do not run them during planning.

| Gate | Disposition and purpose | Input boundary, rationale and invalidation |
|---|---|---|
| G1 | Run · produce the release candidate and component pages | Rebuild after any changed source, inventory, renderer or version. Regenerate the index after source or entry changes. |
| G2 | Run · T1–T6 and stable script inventory | Helper, probe, independent cases, generated files, Python 3.11, fixtures and loader. Recheck any changed input. |
| G3 | Run · coupled release, migration and CI callers | Builder, catalog, pins, fixtures, Git history and scripts. Reselect if callers or fixtures change. |
| G4 | Run · build, base comparison, offline installed parity | Generated bytes, modes, merge base, active providers and required expectations. No inheritance after regeneration. |
| G5 | Run · strict index check | Index settings, generated graph and release versions. Repeat on module or version changes. |
| G6 | Run · sync and installed compatibility | Script distribution paths and skill selection. Revisit if availability, links or invocation controls change. |
| Phase protocol | Run at entry and before recording | Resolve the actual base, paths, branch and measured driver at admission. Retain hook readiness, reach start and phase checks, strict component change check, staged/range checks and attribution per project rules. See the ruling for the exact phase base and commands. |
| Full regression | Cadence · CI on the numbered close reaching main | No full-suite result inherited. The focused set covers the helper and its delivery. No historical replay, production credentials, real hook change or paid test is selected. |

G1

```sh
uv run --no-project --python 3.11 python devtools/release_plugins.py bump
uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py write
```

G2

```sh
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_milestone_permissions.py tests/test_plugin_parity.py tests/test_toolchain.py::test_shipped_entry_inventory_smoke -q
```

G3

```sh
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_release_plugins.py tests/test_ci_local.py -k parity -q
```

G4

```sh
uv run --no-project --python 3.11 python devtools/build_plugins.py --check
uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base "$(git merge-base origin/main HEAD)"
bash devtools/ci_local.sh parity
```

G5

```sh
uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict
```

Record `uv run --no-project --python 3.11 python devtools/release_plugins.py status` as a diagnostic outside the native requirements. After a payload change and successful bump, expect exit 1 with the new version ready for tagging after merge. An outstanding bump or stale build needs repair. Exit 2 means the check could not run. No tag is authorized.

G6

```sh
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_sync.py tests/test_plugins.py -q
```

Approved driver and slow cadence. No native adoption or execution is implied.

```text
dvt-verification {"driver":"codex","slow":{"command":"uv run --no-project --python 3.11 --with pytest python -m pytest tests -q","trigger":"CI when the numbered close record reaches main","reason":"Focused tests and installed parity cover each phase"}}
```

### Readiness

The comparison uses only built-in data, no later phase state, and the existing builder has both destinations. Control counts and consumers are identifiable. G2 names planned tests. No gate result, measured usage or known red is asserted. See the ruling for entry evidence. Arm the actual driver and require entry and completed observations for each implementation turn. Use the separately authorized independent diff review, then record the refactoring review, boundaries, evidence digests and actual exits.

## 9. Out of scope for this phase

Enrollment, key custody, signature verification, persistence, clock and expiry handling, host trust, prompt rendering, launch and spending, local commits as a product feature, hook migration and driver authorization belong to later phases. No changes to current consent, invocation or roadmap behavior. T5 tests absence of effects only.

## 10. Size

Estimate 90–140 lines of comparison code, 20–40 lines of probe logic, 20–50 lines across pin and inventory callers, 180–280 test lines and 10–20 lines of documentation. Count generated products, index pages, corpus and approved expectation data separately in the phase record.

## 11. Approval instrument

Delegated corpus-first approval. Read the [narrated cases](phase-1-corpus/README.md) before the [separate answer key](phase-1-answers.md). The case digest is `0663f54c33cfafddb19b14ce053484ec6046a41ab7ae0a8346a5155bfb8ed8c3` and the answer digest is `38b2c3ddaf0a6253750f2dadaf9fdc897a9344afbbfb6585e74dcf15884766b3`. The ruling adopts those exact drafts. Preserve the initial failing tests before implementing the helper. Any later change of an expected answer returns to the owner. Optional independent spec review, local commits and the implementation workflow each retain their own authority.

## Implementation findings · December 13, 2026

The preceding spec is the exact input at 4719d205. The [ruling](phase-1-ruling.md) binds that revision. I accept these impact findings by delegation under auto=true. No criterion, API, expected answer or review authority changed.

- At ede50ca1 all 52 selected cases failed for absent files or probes. At f0416feb the installed gate exercised the intended mutations. Changing just one provider's bytes stops at the shared payload guard. To also prove the behavioral control, the disposable mutation uses the installed path to change the answer while keeping shared bytes equal.
- Adding two paths also affects the migration inventory in tests/test_plugins.py. Registering the parity call changes the graph and count in tests/test_own_index.py. G6 already includes the inventory. Add the graph consumer with `uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_own_index.py -q`. The original 168-path union and two empty transitional maps remain binding.
- The component check suggested three possible overlaps. Reject reusing check_rule_decs, which checks declarations, for an installed behavior probe. ignored_inventory selects hand-off files and cannot replace a release preflight. bind_names tracks Python names and cannot compare permission alternatives. Keep the two recorded decisions.
- The release diagnostic returned exit 0 with untracked exports. On the committed candidate it exited 1 and reported 0.2.15 ready after merge. Use the latter for this phase. No tag was created.
