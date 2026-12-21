# Phases 1 and 2: Pin an exclusion by its file list, and refresh pins by command

## 1. Status

Awaiting the delegated ruling (auto=true), 2026-12-21. This one spec covers phase 1 and phase 2, at the owner's direction: "write one combined spec for phases 1 and 2". Each phase still gets its own review round and its own numbered record.

## 2. Provenance

- The approved plan, `notes/generated-scope-pins-plan.md`, SHA-256 `5a271acf80b8c21e2f94f372d02c0f2fb0948848c178b3933075e81261261b6a`, §2 and §4 Phases 1–2. Its plan-gate record is [001-plan.md](../001-plan.md).
- The owner's rulings on Q1, Q2, Q3 and Q6, in [plan-questions-ruling.md](plan-questions-ruling.md).
- No review has read this spec. Phase reviews read the diffs.

## 3. Obligations

| ID | Source | Discharged by |
|---|---|---|
| O1 | Plan §1 and §4 Phase 1; dvt-mvp | D-A, D-B; tests T1–T9 |
| O2 | Plan §1 and §5 | D-D: the `build.md` section |
| O5 | Plan §1 | D-D: both plugins rebuilt, bump, T1–T9 run against dvtm and dvtp |
| O4 | Plan §1 and §4 Phase 2 | D-C; tests R1–R8 |
| O7 | Plan §1 | D-D for phase 2; R1–R8 run against both plugins |
| Plan §0 | D3; no repository program; ruling repeats the pin; the pin needs a check that proves the bytes; fail closed; shared skills general | §4 |
| Plan §6 | A hand edit inside a paths-pinned folder passes the reader | T4, and the `build.md` text |
| Plan §6 | Approvals during the milestone | §9: this branch changes `components_index.py`, so its `scope.json` digest changes once, as today |
| Inherited | First hosted run after merge (`ci-scope-approval`) | Residual for the close |

dvt-obligation {"id":"O1","producer":"phase-1","consumer":"phase-1"}

dvt-obligation {"id":"O2","producer":"phase-1","consumer":"phase-1"}

dvt-obligation {"id":"O5","producer":"phase-1","consumer":"phase-1"}

dvt-obligation {"id":"O4","producer":"phase-2","consumer":"phase-2"}

dvt-obligation {"id":"O7","producer":"phase-2","consumer":"phase-2"}

Requirements, one command each:

```text
O1 O5 uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_commit_checks.py -k scope_pin
O4 O7 uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_commit_checks.py -k scope_refresh
O2 uv run --no-project --python 3.11 python devtools/build_plugins.py --check
```

## 4. Standing rules, bound to this work

- **D3 stands.** `scope-refresh` reads the approval only to validate, as the reader already does. It never writes git configuration, a repository variable or an approval file. R7 asserts that the clone's approval is byte-identical after a refresh.
- **No repository program.** The reader computes the paths inventory itself. Nothing calls `build_plugins.py`.
- **The ruling repeats the pin.** D-A compares the presence and value of `pin` in the row and the ruling (T6–T8).
- **A paths pin needs a check that proves the bytes.** This is documentation in `build.md`; the reader cannot verify it (plan §6). T4 shows the consequence.
- **Fail closed.** Every new branch exits 2 with `ambiguous_scope` (T5–T8, R3–R6).
- **Shared skills stay general.** `build.md` and the reader name no dev-tools path.
- **A script change comes with a test.** It changes `authorized_exclusions`, `workflow_scope` and a new `scope_refresh` in `skills/components/scripts/components_index.py`. T1–T9 and R1–R8 fail without the change.
- **The plugins are rebuilt and released under a new version.** A skill script and a reference change, so the branch runs `release_plugins.py bump` and the `build_plugins.py --check` gate exits 0.
- **A wording change says what prompted it.** The `build.md` change cites #247: every script fix needed a new scope approval.
- **Shared skills stay general.** The new `build.md` text holds for any project with a generated folder and a check that proves its bytes.
- **Both agents read the same file.** `build.md` names no `${CLAUDE_PLUGIN_ROOT}` path and no client-specific invocation. The reader is the same bytes in both plugins.
- **Captures on the site are real output.** No capture changes.
- **The page that describes it is updated too.** `docs/components.html#scope-approval` describes approval, not pin kinds, and stays true until phase 3, which rewrites it with the rows.
- **Plugin contribution rule** (paired success and refusal in both plugins). T1–T9 and R1–R8 are parametrized over `plugins/dvtm` and `plugins/dvtp`. The scope check has no separate parity cell; `tests/fixtures/plugin-parity/cells.json` keeps its components cell unchanged (D4).
- **GND-first** (Incremental, decisions `scope-pin-mode` and `scope-pin-refresh`). Both are structural validations of JSON, not Boolean policy facts a GND rule would own. They are procedural for the rule model, and their consumers are `authorized_exclusions` and `scope_refresh`.

## 5. Goal

`uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_commit_checks.py -k "scope_pin or scope_refresh"` exits 0 on beast-3, with every case in §8. `-k scope_approval`, `-k fresh_clone_ci_job`, the `tests/test_tools.py` index selection, `build_plugins.py --check` and `components_index.py --check --strict` also exit 0.

## 6. Design

### Reuse

| Capability | Searches (receipts) | Found | Decision |
|---|---|---|---|
| Pin a folder by paths | "scope ruling digest refresh" (`1a58323c…`); "scope exclusion inventory" (plan) | `authorized_exclusions`, `index_digest` | adapt |
| Write several files atomically | "rewrite json file atomic" (`9b2f6e39…`), "write files rollback temporary" (`b0c79cf7…`) | `workflow_entry`'s `mkstemp` then `replace` for `verification.json` (one file) | new: no multi-file write with rollback exists; it follows the same temp-beside-target pattern |
| Census of excluded members | plan search | `workflow_scope` | reuse, with one keyword argument |

### D-A: the row and ruling format (`authorized_exclusions`)

```text
FIVE = {'root', 'reason', 'ruling', 'ruling_sha256', 'inventory_sha256'}
row keys == FIVE                      -> content pin (today, unchanged)
row keys == FIVE | {'pin'} and row['pin'] == 'paths'  -> paths pin
anything else                          -> IndexHold('ambiguous_scope', scope.json)
```

The expected ruling is today's dict, plus `pin='paths'` exactly when the row has it. `decision != expected` already refuses a ruling with an extra, missing or different key, so a ruling-only `pin` and a row-only `pin` are both refused. `version_one(decision, …)` is called with the field set that matches the row.

### D-B: the inventory (`authorized_exclusions`)

```python
def exclusion_inventory(root, members, pin):
    if pin == 'paths':
        return index_digest(list(members))  # members are already sorted
    return index_digest([[p, hashlib.sha256(safe_index_path(root, p).read_bytes()).hexdigest()] for p in members])
```

### D-C: `scope-refresh` (`components_index.py scope-refresh [--root ROOT ...]`)

- **Parser:** `commands.add_parser('scope-refresh', allow_abbrev=False)`, with `--root ROOT` as `action='append', dest='refresh_roots'`. `--root` is already the global checkout option, so the per-row option is named `--exclusion ROOT`: `scope-refresh [--exclusion ROOT ...]`. That changes Q3's wording but not its names, and is recorded as D1.
- **Collect instead of hold:** `workflow_scope(root, routing=None, *, stale=None)` passes `stale` to `authorized_exclusions`. With `stale` a dict, an inventory mismatch on a row records `stale[root] = (row, new_inventory)` and treats the members as excluded, instead of raising. Every other check (approval, `committed_scope_file`, schema, order, aliases, overlaps, ruling bytes against `ruling_sha256`, ruling agreement) still raises. So refresh runs only from a committed `scope.json` that the clone's approval names: an approved state with stale inventories.
- **Select:** with `--exclusion`, an unknown root exits 2 and writes nothing. The named rows are rewritten only if stale. Without it, every stale row is rewritten. With nothing stale it prints `nothing to refresh` and exits 0.
- **Rewrite:** for each stale row it loads the ruling and sets `inventory_sha256` in place. Python dicts keep key order, so the existing order is kept. The ruling is serialized with `json.dumps(..., indent=2, ensure_ascii=False) + '\n'`, then the row's `inventory_sha256` and `ruling_sha256` are updated, then `scope.json` is serialized the same way. D2 checks that this reproduces the current files byte for byte.
- **Write:** it writes every new file to `tempfile.mkstemp(dir=target.parent)` first. It replaces the rulings, then `scope.json`, keeping the old bytes in memory. On any `OSError` it writes back every replaced file's old bytes, removes leftover temporaries and exits 2.
- **Output** (stdout; exit 0):

```text
refreshed <root>: <old inventory> -> <new inventory>
scope.json sha256 <digest>
approve it beside the digests already approved: devtools.componentScopeApproval scope_sha256 [..., "<digest>"]
```

### D-D: delivery and docs

`build.md` "Scope exclusions and their approval" gets:
- the `pin` field;
- the paths inventory;
- when an approval is renewed for each pin;
- the rule that a paths pin needs a committed check that proves the bytes, and that otherwise a hand edit passes;
- `scope-refresh` and its precondition (a committed, approved `scope.json`);
- that a reader older than this release refuses six-key rows.

The release bump and rebuild follow, and the component index is refreshed. `skills/components/SKILL.md` already links `build.md` for `ambiguous_scope`, so it is unchanged.

### Existing behavior the decision needs

dvt-premises {"claims":{"census":{"kind":"assumption","statement":"workflow_scope computes the candidate set before calling authorized_exclusions, so a collecting mode sees the same members the reader judges."},"order":{"kind":"assumption","statement":"dev-tools' scope.json and rulings are json.dumps with indent=2 plus a newline, in insertion order."}},"depends":[]}

Both were read in the code at 016de540 (`workflow_scope` lines 3436–3521). The second is checked by D2's test, not assumed by the design.

## 7. Decisions (delegated, auto=true)

| ID | Question | Readings and cost | Ruling |
|---|---|---|---|
| D1 | The per-row option of `scope-refresh` | `--root` collides with the global `--root` checkout option, and argparse would bind it there; `--exclusion` avoids that. Exit codes are unchanged. | `--exclusion` (delegated, 2026-12-21) |
| D2 | Serialization | Write `indent=2`, insertion order and a newline, which is what dev-tools' `scope.json` and all its rulings already are (checked 2026-12-21: each reserializes byte-identical), or detect each file's existing format. Detecting costs code for no current user. A file in another format is reformatted when it is rewritten. | `indent=2`; R8 checks that a no-op writes nothing (delegated, 2026-12-21) |
| D3 | Refresh from an unapproved or uncommitted `scope.json` | Allowing it would need a second validator; requiring approval reuses the reader whole and closes plan-r1 F1. Cost: a second refresh before commit exits 2. | Require committed and approved (delegated, 2026-12-21) |
| D4 | The parity harness (`devtools/plugin_parity.py`) | A new scope scenario in both installations offline would need a Git fixture inside the parity harness. Running T1–T9 and R1–R8 against both built plugins gives paired success and refusal for both. | The tests cover both plugins; `cells.json` is unchanged (delegated, 2026-12-21) |

## 8. Tests and verification selection

All tests are in `tests/test_commit_checks.py`, parametrized over `plugins/dvtm` and `plugins/dvtp`, built on the `scoped` fixture with `ruled(..., pin=None)`. "Exit 2" means `workflow-check` prints `ambiguous_scope`.

| Case | Setup | Expected |
|---|---|---|
| T1 `scope_pin_byte_edit` | paths pin on `vendor/gen`; edit `a.py` | workflow-check exit 0; scope.json digest unchanged |
| T2 `scope_pin_proof_stays` | as T1, without re-verifying | the committed proof still verifies (exit 0) |
| T3 `scope_pin_member_set` | add, remove, rename a member (3 cases) | exit 2 |
| T4 `scope_pin_hand_edit_passes` | paths pin; hand-insert a function into a member | exit 0 (the documented limit) |
| T5 `scope_pin_bad_value` | `pin` = `"content"`, `null`, `1` (3 cases) | exit 2 |
| T6 `scope_pin_row_only` | row has `pin`, ruling lacks it | exit 2 |
| T7 `scope_pin_ruling_only` | ruling has `pin`, row lacks it | exit 2 |
| T8 `scope_pin_content_control` | content-pinned row; edit a member | exit 2 |
| T9 `scope_pin_staged_hook` | paths pin; commit a member byte change with the clone approval unchanged | check.py --staged exit 0 |
| R1 `scope_refresh_paths` | paths row; add a member; refresh | exit 0; reader exit 0 under the printed digest |
| R2 `scope_refresh_content` | content row; edit a member; refresh | exit 0; reader exit 0 under the printed digest |
| R3 `scope_refresh_unknown` | `--exclusion nope` | exit 2; files unchanged |
| R4 `scope_refresh_tampered` | ruling `reason` edited without its digest; a stale member | exit 2; files unchanged |
| R5 `scope_refresh_mismatch` | row and ruling differ in `pin` presence | exit 2; files unchanged |
| R6 `scope_refresh_unapproved` | approval does not name scope.json | exit 2; files unchanged |
| R7 `scope_refresh_rollback` | `os.replace` fails on scope.json (monkeypatched, in process) | exit 2; every file byte-identical; approval unchanged |
| R8 `scope_refresh_noop` | nothing stale | exit 0, `nothing to refresh`; files byte-identical |

The fixture also gains a six-key row for the existing `fresh_clone_ci_job` (slow) and a two-plugin parametrization.

Verification selection (focused, on beast-3): `-k "scope_pin or scope_refresh"`, `-k scope_approval`, `tests/test_tools.py -k "workflow_index_verification or workflow_directory_alias_guard or scope_check"`, `build_plugins.py --check`, `components_index.py --check --strict`, and `bash devtools/ci_local.sh parity`. Broader historical suites are not selected; nothing else consumes the scope format.

dvt-verification {"driver":"claude","slow":{"command":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_commit_checks.py -k fresh_clone_ci_job","trigger":"At milestone close on beast-3 with focused tests only","reason":"Runs the commits job's own shell steps from gates.yml in a fresh clone with only the environment approval, over a fixture that holds a six-key row"}}

## 9. Out of scope for these phases

- dev-tools' own `scope.json` rows (phase 3).
- `CONTRIBUTING.md` and `docs/components.html` (phase 3).
- `ci_local.sh` (Q2 ruled (a)).
- Adding, removing or re-pinning rows by command.
- The parity harness (D4).

This branch's own `scope.json` changes once, because `components_index.py` changes the content-pinned plugin bytes. That needs one owner approval before the commit hook accepts it (plan §6, Q6).

## 10. Size

dvt-estimate {"source":[70,160],"tests":[220,420],"fixtures":[0,0],"generated":[300,1500]}

## 11. Approval instrument

This prose. The phase shape is an exit-code contract, for which corpus-first is the default. The cases in §8 are small and enumerated with their exits, so a fixture corpus would repeat them.
