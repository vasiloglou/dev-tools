# Pin generated folders by their file list, and refresh pins by command

**Status:** Draft, amended 2026-12-21, at the plan gate. The first draft (SHA-256 `14d92bbc9efd8c754a100ee39151aaac4d6c7b1e87e3bfe02c03502349cc0d22`, commit 13144224) had one review, by agy (gemini-4-neon-high), in round [plan-r1](reviews/plan-r1/): CHANGES_REQUESTED, six findings. [Its ledger](reviews/plan-r1/FINDINGS.md) classified them at 2a091bd5. Amendment 1 (afd94e03) repaired them. Amendment 2 shortens the plan at the owner's request without changing the design. **Neither amendment is reviewed.** No plan ruling. Driver: Claude Code (claude-opus-5-5). Evidence lane, at the owner's choice. Source: [#247](https://github.com/vasiloglou/dev-tools/issues/247). Branch `milestone/247-generated-scope-pins` from `main` at 016de540.

**Goal:** a change to a script under `skills/`, and a plugin version bump, no longer change `.devtools/components/scope.json`, so neither needs a new owner approval. Adding, removing or renaming a generated script still does. Pins are never recomputed by hand again. Other exclusions keep their content pins.

**Completion:** O1–O5 and O7 met in their phases (O6 only if Q2 is ruled (b)). Then the close review, the question sweep, the owner's close ruling and a verified close record.

dvt-mvp {"version":1,"outcome":"An exclusion row pinned by its file list stays valid when a member's bytes change and is refused when a member is added, removed or renamed, while a content-pinned row is still refused on any byte change","core":["phase-1"],"requirement":"O1","command":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_commit_checks.py -k scope_pin","expected":"With an approval naming the scope digest: workflow-check exits 0 after a byte change to a member of a paths-pinned folder, leaves the scope.json digest unchanged and keeps the committed workflow proof valid; it exits 2 with ambiguous_scope after a member of that folder is added, removed or renamed, after a byte change to a member of a content-pinned folder, for a pin value other than the string paths (including null), for a row with pin whose ruling lacks it, for a ruling with pin whose row lacks it, and for a row and ruling whose pins differ; the staged hook accepts a commit that changes only a paths-pinned member's bytes with the clone approval unchanged","checkpoint":"First focused run or 90 minutes of phase-1 implementation, whichever comes first"}

dvt-close {"phases":["phase-1","phase-2","phase-3"],"questions":["Which member changes did the paths-pinned and content-pinned rows accept and refuse, and did the scope.json digest stay fixed for a skill script change and a version bump in dev-tools' own tree (phase-3 evidence)?","Which rows did the refresh command rewrite, and which did it refuse without writing?"],"requirements":{"pins":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_commit_checks.py -k scope_pin","refresh":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_commit_checks.py -k scope_refresh","approval":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_commit_checks.py -k scope_approval","index":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k \"workflow_index_verification or workflow_directory_alias_guard or scope_check\"","plugins":"uv run --no-project --python 3.11 python devtools/build_plugins.py --check","parity":"bash devtools/ci_local.sh parity"},"slow":{"command":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_commit_checks.py -k fresh_clone_ci_job","trigger":"At milestone close on beast-3 with focused tests only","reason":"Runs the commits job's own shell steps from gates.yml in a fresh clone with only the environment approval, over a fixture that holds a six-key row"}}

dvt-plan-review {"driver":"claude"}

dvt-prerequisites {"version":1,"outcome":"O1","input":{"revision":"016de5403ee3e253566dd875c29954d06d77e665","path":"examples/python-safety","sha256":"6dac80c41257297538000c66bb63cd6baf40a9ac2fed5859b1c98e8b147c19aa"},"command":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_commit_checks.py -k scope_pin","edges":[],"adoption":{"mode":"incremental","decisions":["scope-pin-mode","scope-pin-refresh"],"consumer":"components_index.authorized_exclusions","application":"first"}}

The prerequisite input, `examples/python-safety`, is a content-pinned exclusion that must stay content-pinned: the control for the content-side refusals.

## 0. Binding design rules

- **D3 stands.** The approval stays outside the checkout. No command this milestone adds writes an approval; the refresh command only prints the new digest.
- **The reader runs no repository program** to vouch for an exclusion (Q1).
- **The ruling says which pin applies.** A paths pin is written in both the row and the ruling. A row without it keeps today's content pin, byte for byte.
- **A paths pin needs a committed check that proves the bytes**, as `build_plugins.py --check` does for `plugins/`. Hand-authored files keep content pins.
- **Fail closed.** Any pin value or presence mismatch, or a member set that differs from the pin, is `ambiguous_scope` (exit 2).
- **Shared skills stay general.** Nothing in `skills/` names `plugins/` or dev-tools. Apply the [standing design rules](../../../../.devtools/project.md#standing-design-rules) at each spec gate, including paired plugin coverage.

## 1. Scope, sources and authority

Today `inventory_sha256` (`authorized_exclusions`, `skills/components/scripts/components_index.py` lines 3313–3371) hashes every member's path and bytes. Recomputed at 016de540, it reproduces both plugin pins (58 files each). Of the 39 `scope.json` changes since 2026-12-14, 33 changed only plugin bytes. `devtools/ci_local.sh`'s content pin changed in 23 of them (Q2).

| ID | Obligation | Phase |
|---|---|---|
| O1 | The reader accepts `"pin": "paths"`, with `inventory_sha256` over sorted member paths only (#247 "Proposed"). | 1 |
| O2 | `skills/components/references/build.md` documents both pins and when a paths pin is allowed. Today it documents only the content pin. | 1 |
| O3 | dev-tools' `plugins/dvtm` and `plugins/dvtp` rows move to paths pins. `CONTRIBUTING.md` "A release changes the component scope" and `docs/components.html#scope-approval` are rewritten to match. | 3 |
| O4 | A command refreshes a changed exclusion's pins (#247 "Proposed", last paragraph). | 2 |
| O5 | Phase 1 ships in both plugins. | 1 |
| O6 | Only if Q2 is ruled (b): `devtools/ci_local.sh` moves to a paths pin, as an owner exception to §0. | 3 |
| O7 | Phase 2 ships in both plugins. | 2 |

## 2. Proposed behavior

- **Format.** A six-key row adds `"pin": "paths"`, and its ruling repeats it. Only the string `"paths"` is valid. The key must be present in both the row and the ruling, or in neither, checked by presence. Five-key rows and their digests do not change.
- **Paths inventory:** `sha256(wire(sorted(member paths)))`, over today's member census. Byte edits leave it unchanged. Additions, removals and renames change it, and those renew the approval as today.
- **`scope-refresh [--root ROOT ...]` (phase 2).** It first runs the reader's full validation and refuses anything except a stale inventory (exit 2, nothing written). So a ruling edited without its digest is refused, not re-signed. It rewrites only the inventory and digest fields of the stale or named rows, writes all files or none, and prints the new `scope.json` digest for the owner to add beside the approved ones. It never adds, removes or re-pins rows. The phase-2 spec fixes the details.

## 3. Dependencies and artifact homes

The component search (2026-12-21) found `components.index` to extend, and no existing refresh command. The milestone also touches:

- `tests/test_commit_checks.py`: its `ruled`/`exclude` fixtures and `fresh_clone_ci_job`.
- `tests/test_tools.py`.
- `build.md`, and the generated `plugins/`.
- In phase 3: dev-tools' `scope.json`, its rulings, `CONTRIBUTING.md` and `docs/components.html`.

`commits.check` (`check.py`) is unchanged. Evidence goes under `evidence/phase-N`.

## 4. Phases

### Phase 1: Pin an exclusion by its file list

dvt-obligation {"id":"O1","producer":"phase-1","consumer":"phase-1"}

dvt-obligation {"id":"O2","producer":"phase-1","consumer":"phase-1"}

dvt-obligation {"id":"O5","producer":"phase-1","consumer":"phase-1"}

Criteria:

- The `dvt-mvp` cases, including a hand edit to a paths-pinned member being accepted (§6).
- A six-key row in the `fresh_clone_ci_job` fixture.
- Existing scope tests still pass.
- dev-tools' own `scope.json` is unchanged.

### Phase 2: Refresh pins by command

dvt-obligation {"id":"O4","producer":"phase-2","consumer":"phase-2"}

dvt-obligation {"id":"O7","producer":"phase-2","consumer":"phase-2"}

Criteria (`-k scope_refresh`):

- It refreshes a stale paths row and a stale content row, and the reader accepts both under the printed digest.
- Matching rows are left byte for byte, and "nothing to refresh" writes nothing.
- It refuses every case the reader refuses, with files unchanged: a ruling edited without its digest, a row/ruling mismatch, an unknown root, a memberless row.
- It rolls back after an injected write failure.

### Phase 3: Move dev-tools' rows

dvt-obligation {"id":"O3","producer":"phase-3","consumer":"phase-3"}

dvt-obligation {"id":"O6","defer":"phase-3, only if the owner rules Q2 (b)"}

**When it starts:** after the owner tags a release carrying phase 1, and the installed dvtm here and on beast-3 is at that release (§6).

**Criterion (repaired at close, 2026-12-21):** `evidence/phase-3/scope-digest.md`, from a disposable worktree. It records the `scope.json` digest and the exit of `workflow-check` at three points: at the phase head, after a skill-script edit and rebuild with the index proof regenerated, and after `release_plugins.py bump`. The clone approval stays unchanged. The three digests are equal and every exit is 0.

> Repair provenance: `004-phase-3.md`, "Refuted premises". The prior wording, retained here, omitted the proof regeneration: "...at three points: at the phase head, after a skill-script edit and rebuild, and after `release_plugins.py bump`. The three digests are equal and every exit is 0." Any edit to an indexed source makes the proof stale (exit 3), whatever the pins.

Inherited residual from `ci-scope-approval`: the first hosted run of the manual checks after merge.

## 5. Documentation and compatibility

- `build.md` changes in phases 1–2. `CONTRIBUTING.md` and the site change in phase 3, with the rows.
- Wording changes cite #247.
- Readers older than phase 1's release refuse six-key rows, so a project adopting paths pins needs that release. `build.md` says so.

## 6. Risks and controls

- **A hand edit inside a paths-pinned folder passes the reader.** Allowed only where another committed check proves the bytes (§0). A test and `build.md` state it.
- **Which reader judges a six-key row** (Q4, settled by reading the code). `check.py`'s `snapshot` runs each judged commit's own reader, so CI accepts the format change. The installed plugin (0.2.103) does not, and dev-tools' admission and search use it. Hence phase 3 waits for the installed release.
- **Approvals during the milestone.** Phases 1 and 2 change the index script, so each needs one approval, as today (one if delivered together, Q6). Phase 3 needs one. After that, edits and bumps need none.

## 7. Out of scope

- Binding the exclusion to a builder (Q1 B).
- Growing evidence folders (#235 Impact 1).
- Adding, removing or re-pinning rows by command.
- The #246 branch.
- How the approval is read.

## 8. Protocol

- One plan round (plan-r1, agy) has run; the owner rules on these bytes.
- Each phase gets an owner-gated spec, `auto=false`, with sampling per `.devtools/project.md`.
- Focused checks run on beast-3.
- Commits, pushes, PRs, tags and posts happen only on the owner's word.
- Budget: one working day per phase.

## 9. Verification

Each phase runs its §4 criteria plus the `dvt-close` requirements that exist by then, on beast-3. Close adds the slow fresh-clone check. Affected consumers: the staged hook, `check.py --range`, `workflow-check`, ontology admission and search, and the plugin parity harness, which pins `build.md` (repaired at close, 2026-12-21, from `002-phase-1.md`, "Refuted premises"; the prior list ended at "search").

## 10. Owner decisions

- **Q1 (recommend A):** pin the file list. Binding to the builder would mean the gate either runs builder code the PR can rewrite, or trusts a check it cannot see.
- **Q2 (recommend (a)):** keep `ci_local.sh`'s content pin. (b) would end most remaining approvals but drop the gate on a hand-written script.
- **Q3 (proposed):** the names `pin`/`paths` and `scope-refresh`.
- **Q5 (recommend):** approve #246's digest now. This milestone does not unblock it.
- **Q6 (recommend):** deliver phases 1 and 2 in one PR, for one approval.
